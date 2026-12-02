#!/usr/bin/env python3
"""台股公開行情資料快照。資料不足即明示，不製造價格。僅使用 Python 標準函式庫。"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

TZ = ZoneInfo('Asia/Taipei')
TARGETS = ('00922', '00918', '00878', '0056', '00929', '3481', '00701', '2330')
ETF_CODES = ('00922', '00918', '00878', '0056', '00929')
# 這些網址已核對服務名稱／端點；是否於實際部署主機可用，仍須第一次線上實跑。
ENDPOINTS = {
    'twse_stocks': 'https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL',
    'twse_index': 'https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK',
    'twse_institutional': 'https://www.twse.com.tw/rwd/zh/fund/T86?date={date}&selectType=ALLBUT0999&response=json',
    'twse_margin': 'https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date={date}&selectType=ALL&response=json',
    'taifex_futures': 'https://openapi.taifex.com.tw/v1/DailyMarketReportFut',
    'taifex_put_call': 'https://openapi.taifex.com.tw/v1/PutCallRatio',
    'taifex_institutional': 'https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate',
    # TPEx 的端點名稱可能更新，失敗會在 sources 明確留下紀錄，不會被當成已核實。
    'tpex_stocks': 'https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes',
}
US_SYMBOLS = {'sp500': '^GSPC', 'nasdaq': '^IXIC', 'dow': '^DJI', 'nasdaq100': '^NDX',
              'sox': '^SOX', 'tsm_adr': 'TSM', 'nvidia': 'NVDA', 'ewt': 'EWT'}
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; TWMarketEvidence/0.2; research-only)',
           'Accept': 'application/json,text/csv,text/plain;q=0.9,*/*;q=0.6'}


def now_tw() -> dt.datetime:
    return dt.datetime.now(TZ)


def parse_date(raw) -> str | None:
    if raw is None:
        return None
    v = str(raw).strip().replace('年', '/').replace('月', '/').replace('日', '')
    if re.fullmatch(r'\d{7}', v):
        year = int(v[:3]) + 1911
        month, day = int(v[3:5]), int(v[5:])
    elif re.fullmatch(r'\d{8}', v):
        year, month, day = int(v[:4]), int(v[4:6]), int(v[6:])
    else:
        m = re.fullmatch(r'(\d{2,4})[/-](\d{1,2})[/-](\d{1,2})(?:\s.*)?', v)
        if not m:
            return None
        year, month, day = (int(x) for x in m.groups())
        if year < 1911:
            year += 1911
    try:
        return dt.date(year, month, day).isoformat()
    except ValueError:
        return None


def number(value):
    if isinstance(value, (int, float)):
        return float(value)
    s = str(value or '').strip().replace(',', '').replace('−', '-').replace('＋', '+')
    s = s.replace('△', '').replace('▲', '').replace('▼', '-')
    if s in ('', '-', '--', '—', 'N/A', 'NULL', '未結出', '－', '---'):
        return None
    try:
        return float(s)
    except (ValueError, OverflowError):
        return None


def date_from_row(row: dict) -> str | None:
    for k in ('Date', 'date', '日期', '交易日期', '資料日期', 'DateTime', '交易日'):
        if k in row:
            d = parse_date(row[k])
            if d:
                return d
    return None


def getval(row, keys):
    for key in keys:
        if key in row and row[key] not in ('', None):
            return row[key]
    return None


def is_recent(date_str: str | None, ref_date: dt.date, max_age: int = 7) -> bool:
    if not date_str:
        return False
    date = dt.date.fromisoformat(date_str)
    return 0 <= (ref_date - date).days <= max_age


def decode_records(body: bytes, content_type: str = '') -> list[dict]:
    if len(body) > 18_000_000:
        raise ValueError('response_too_large')
    for enc in ('utf-8-sig', 'cp950'):
        try:
            text = body.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError('unrecognized_text_encoding')
    stripped = text.lstrip('\ufeff\n\r\t ')
    if stripped.lower().startswith(('<!doctype html', '<html', '<head', '<body')) or '<html' in stripped[:250].lower():
        raise ValueError('html_instead_of_api_data')
    if stripped.startswith(('{', '[')):
        try:
            data = json.loads(stripped)
        except json.JSONDecodeError as exc:
            raise ValueError('invalid_json') from exc
        if isinstance(data, list):
            records = data
        elif isinstance(data, dict):
            # Official RWD reports commonly contain a root-level report date,
            # field names and row arrays. Map these without inferring date from URL.
            if data.get('stat') and str(data['stat']).upper() not in ('OK', 'SUCCESS'):
                raise ValueError('official_report_status_' + str(data['stat'])[:80])
            date_hint = parse_date(data.get('date') or data.get('Date'))
            records = None
            for key in ('data', 'Data', 'records', 'results'):
                candidate = data.get(key)
                if isinstance(candidate, list):
                    fields = data.get('fields') or data.get('Fields') or data.get('columns')
                    if all(isinstance(v, dict) for v in candidate):
                        records = [dict(v) for v in candidate]
                    elif isinstance(fields, list):
                        records = [dict(zip(fields, row)) for row in candidate
                                   if isinstance(row, list) and len(row) == len(fields)]
                    break
            if records is None:
                tables = data.get('tables') or data.get('Tables')
                if isinstance(tables, list):
                    records = []
                    for tab in tables:
                        cols, rows = tab.get('fields') or tab.get('columns'), tab.get('data')
                        if isinstance(cols, list) and isinstance(rows, list):
                            records.extend(dict(zip(cols, row)) for row in rows
                                           if isinstance(row, list) and len(cols) == len(row))
                else:
                    raise ValueError('unknown_json_schema')
            # Only an explicit date in the actual server response is valid.
            if date_hint:
                for row in records:
                    if not date_from_row(row):
                        row['Date'] = date_hint
        else:
            raise ValueError('unknown_json_schema')
    else:
        # TAIFEX 偶爾以 CSV 取代 JSON 回傳，即使 HTTP 200 也必須偵測。
        sample = stripped[:4096]
        try:
            delim = csv.Sniffer().sniff(sample, delimiters=',\t;').delimiter
        except csv.Error:
            delim = ','
        records = list(csv.DictReader(io.StringIO(text), delimiter=delim))
    if not isinstance(records, list) or not records or not all(isinstance(r, dict) for r in records):
        raise ValueError('empty_or_invalid_records')
    return records


def http_get(url: str, retries: int = 2, timeout: int = 14):
    last = None
    for attempt in range(retries):
        try:
            req = Request(url, headers=HEADERS)
            with urlopen(req, timeout=timeout) as resp:
                data = resp.read(18_000_001)
                return data, resp.headers.get('Content-Type', ''), resp.status
        except (HTTPError, URLError, TimeoutError, ConnectionError, OSError) as exc:
            last = exc
            if attempt + 1 < retries:
                time.sleep(min(5, 2 ** attempt))
    raise RuntimeError(f'{type(last).__name__}: {last}')


def source_result(name: str, url: str, ref_date: dt.date, loader=http_get):
    result = {'url': url, 'retrieved_at': now_tw().isoformat(), 'status': 'error'}
    try:
        body, mime, status = loader(url)
        result['http_status'] = status
        result['content_type'] = mime
        result['bytes'] = len(body)
        result['sha256'] = hashlib.sha256(body).hexdigest()
        rows = decode_records(body, mime)
        dates = sorted({d for r in rows if (d := date_from_row(r))})
        result['row_count'] = len(rows)
        result['source_date'] = dates[-1] if dates else None
        result['status'] = 'ok' if (dates and is_recent(dates[-1], ref_date)) else 'unverified_date'
        # 無法從內容查得日期，也不能把 HTTP 200 當資料核實完成。
        if not dates:
            result['issue'] = 'date_not_proven_in_response'
        elif result['status'] != 'ok':
            result['issue'] = 'stale_or_future_date'
        return result, rows
    except Exception as exc:
        result['issue'] = str(exc)[:320]
        return result, []


def extract_twse_stocks(rows: list[dict], ref_date: dt.date) -> dict:
    found = {}
    for row in rows:
        code = str(getval(row, ('Code', '證券代號', 'SecuritiesCode', 'Symbol')) or '').strip()
        if code not in TARGETS:
            continue
        date = date_from_row(row)
        close = number(getval(row, ('ClosingPrice', '收盤價', 'Close')))
        if not date or not is_recent(date, ref_date) or close is None or close <= 0:
            continue
        found[code] = {'date': date, 'close': close, 'volume_shares': number(getval(row, ('TradeVolume', '成交股數'))),
                       'price_unit': 'TWD/share', 'volume_unit': 'shares', 'source': 'twse_stocks', 'verified': True}
    return found


def extract_twse_index(rows: list[dict], ref_date: dt.date):
    values = []
    for row in rows:
        date = date_from_row(row)
        close = number(getval(row, ('TAIEX', 'ClosePrice', '收盤指數', '指數')))
        if date and is_recent(date, ref_date) and close and close > 0:
            values.append({'date': date, 'taiex': close, 'change_points': number(getval(row, ('Change', '漲跌點數'))),
                           'trade_value_twd': number(getval(row, ('TradeValue', '成交金額'))),
                           'source': 'twse_index', 'verified': True})
    return max(values, key=lambda d: d['date']) if values else None


def extract_futures(rows: list[dict], ref_date: dt.date):
    items = []
    for row in rows:
        date = date_from_row(row)
        code = str(getval(row, ('Contract', '契約', '契約名稱', 'ContractCode')) or '').strip()
        if code not in ('TX', '臺股期貨', '台股期貨') or not date or not is_recent(date, ref_date):
            continue
        session = str(getval(row, ('TradingSession', '交易時段', 'Session')) or '')
        month = str(getval(row, ('ContractMonth(Week)', 'ContractMonth', '到期月份(週別)')) or '')
        ohlc = {k: number(getval(row, keys)) for k, keys in {
            'open': ('Open', '開盤價'), 'high': ('High', '最高價'),
            'low': ('Low', '最低價'), 'close': ('Last', 'Close', '收盤價', '最後成交價')}.items()}
        if any(x is None for x in ohlc.values()) or not (ohlc['low'] <= ohlc['open'] <= ohlc['high'] and ohlc['low'] <= ohlc['close'] <= ohlc['high']):
            continue
        items.append({'date': date, 'contract': code, 'contract_month': month, 'session': session,
                      'session_class': ('night' if ('盤後' in session or 'night' in session.lower() or 'after' in session.lower())
                                        else 'day' if ('一般' in session or 'day' in session.lower()) else 'unknown'),
                      **ohlc, 'unit': 'index_points', 'source': 'taifex_futures', 'verified': True,
                      'session_end_verified': False})
    if not items:
        return []
    latest = max(x['date'] for x in items)
    # 僅列最新交易日、可辨識契約月的資料；最近月不盲選跨期較遠的契約。
    result = [x for x in items if x['date'] == latest]
    months = [x['contract_month'] for x in result if re.fullmatch(r'\d{6}', x['contract_month'])]
    if months:
        nearest = min(months)
        result = [x for x in result if x['contract_month'] == nearest]
    return result


def summarize_pcr(rows, ref_date):
    latest = sorted(((date_from_row(r), r) for r in rows if date_from_row(r)), reverse=True)
    if not latest or not is_recent(latest[0][0], ref_date):
        return None
    date, row = latest[0]
    # 交易所源格式可能修改；只提取確定的欄位，原始其他欄位留在 schema_keys。
    return {'date': date, 'source': 'taifex_put_call',
            'schema_keys': list(row.keys()),
            'volume_ratio_raw': getval(row, ('VolumeRatio', 'PutCallRatioOfTradingVolume', '買賣權成交量比率%')),
            'open_interest_ratio_raw': getval(row, ('OpenInterestRatio', 'PutCallRatioOfOpenInterest', '買賣權未平倉量比率%')),
            'verified_date_only': True}


def fetch_stooq(symbol, ref_date, loader=http_get):
    # Stooq 為免費次級行情，不冒充官方。指定有限日期區間，並防止讀到過時行情。
    from urllib.parse import quote
    d1 = (ref_date - dt.timedelta(days=9)).strftime('%Y%m%d')
    d2 = ref_date.strftime('%Y%m%d')
    url = f'https://stooq.com/q/d/l/?s={quote(symbol)}&d1={d1}&d2={d2}&i=d'
    src, rows = source_result('stooq', url, ref_date, loader)
    if src['status'] != 'ok':
        return src, None
    values = []
    for row in rows:
        date = date_from_row(row)
        close = number(row.get('Close'))
        if date and close and is_recent(date, ref_date, 5):
            values.append({'date': date, 'close': close, 'currency': 'USD_or_index_points',
                           'source': 'Stooq secondary', 'verified_date_and_value': True})
    return src, max(values, key=lambda x:x['date']) if values else None



def fetch_yahoo_chart(symbol, ref_date, loader=http_get):
    """Optional nonofficial Yahoo chart fallback; does not bypass 403/429."""
    from urllib.parse import quote
    from zoneinfo import ZoneInfo
    url = ('https://query1.finance.yahoo.com/v8/finance/chart/' + quote(symbol, safe='')
           + '?interval=1d&range=7d')
    src = {'url':url, 'retrieved_at':now_tw().isoformat(), 'status':'error',
           'trust_level':'secondary_unofficial'}
    try:
        body, mime, http_status = loader(url)
        src['http_status'] = http_status
        src['content_type'] = mime
        src['sha256'] = hashlib.sha256(body).hexdigest()
        if len(body) > 2_500_000 or body.lstrip().lower().startswith((b'<html',b'<!doctype html')):
            raise ValueError('not_json_market_data')
        data = json.loads(body)
        chart = data.get('chart', {})
        if chart.get('error'):
            raise ValueError('upstream_chart_error')
        results = chart.get('result') or []
        if not results:
            raise ValueError('missing_chart_result')
        result = results[0]
        timestamps = result.get('timestamp') or []
        indicators = result.get('indicators') or {}
        prices = (indicators.get('quote') or [{}])[0].get('close') or []
        if not timestamps or len(timestamps)!=len(prices):
            raise ValueError('missing_or_mismatched_chart_data')
        ny = ZoneInfo('America/New_York')
        valid=[]
        for ts,px in zip(timestamps,prices):
            date=dt.datetime.fromtimestamp(int(ts),ny).date().isoformat()
            price=number(px)
            if price is not None and price>0 and is_recent(date,ref_date,5):
                valid.append((date,price))
        if not valid:
            src['status']='unverified_date'
            src['issue']='no_recent_daily_close'
            return src,None
        date,close=max(valid)
        src.update(status='ok',source_date=date,row_count=len(valid))
        return src,{'date':date,'close':close,'currency':'USD_or_index_points',
                    'source':'Yahoo Finance secondary, undocumented API',
                    'verified_date_and_value':True}
    except Exception as exc:
        src['issue'] = str(exc)[:250]
        return src,None

def validate_etf_premium(market_date, price, nav_date, nav, nav_type='formal'):
    # 僅在同一日期、正式淨值的情況下才計算「正式折溢價」。
    if market_date != nav_date or nav_type != 'formal' or number(price) is None or number(nav) is None or float(nav) <= 0:
        return None
    return round((float(price) / float(nav) - 1) * 100, 5)


def _text_markdown(snapshot: dict) -> str:
    s = snapshot
    lines = ['# 台股公開行情查證快照（機器生成，非交易建議）', '',
             f'產生時間（台北）：{s["generated_at_taipei"]}',
             f'資料完整性：**{s["readiness"]}**；資料來源成功 {s["metrics"]["sources_ok"]}/{s["metrics"]["sources_total"]}',
             '> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。', '',
             '## 正式已核實的欄位（以實際資料日期為準）', '']
    ix = s['market'].get('taiex')
    if ix:
        lines.append(f'- 加權指數：{ix["taiex"]:,.2f}，資料日 {ix["date"]}；來源：{ENDPOINTS["twse_index"]}')
    for code, x in sorted(s['market']['taiwan_prices'].items()):
        lines.append(f'- {code}：收盤 {x["close"]:,.2f} TWD，資料日 {x["date"]}；來源：{ENDPOINTS["twse_stocks"]}')
    for x in s['market']['futures_tx']:
        lines.append(f'- 台指期 {x["session"]} {x["contract_month"]}：開{x["open"]}／高{x["high"]}／低{x["low"]}／收{x["close"]}，資料歸屬日 {x["date"]}（夜盤結束時刻未獨立證實）；來源：{ENDPOINTS["taifex_futures"]}')
    for code, x in sorted(s['market']['us_secondary_quotes'].items()):
        lines.append(f'- {code}：{x["close"]}，資料日 {x["date"]}，{x["source"]}（非官方，需交叉驗證）')
    if s.get('historical_fallback_not_current'):
        lines += ['', '## 前次已驗證資料（歷史備援，不得當最新）', '',
                  f'前次時間：{s["historical_fallback_not_current"]["previous_snapshot_generated_at"]}',
                  '前次欄位保留於latest.json的historical_fallback_not_current；**不計入當次覆蓋率**。', '']
    lines += ['', '## ETF正式NAV及折溢價', '', '目前版本尚未建立經過實測驗證的五家投信正式NAV機器解析器，因此**不自動產生正式NAV數值或折溢價**。可使用下方官方查詢入口人工覆核，或在驗證新版解析器後接入。', '']
    for code, link in s['etf_reference_urls'].items():
        lines.append(f'- {code}: {link}')
    lines += ['', '## 未完成及來源錯誤（保留錯誤證據）', '']
    for k, v in s['sources'].items():
        if v['status'] != 'ok':
            lines.append(f'- {k}: {v["status"]}，{v.get("issue","未能證明有效資料日")}；{v["url"]}')
    lines += ['', '## 來源驗收清單', '', '| 來源 | 狀態 | 原始資料日期 | 筆數 | 網址 |', '|---|---|---|---:|---|']
    for k, v in s['sources'].items():
        lines.append(f'| {k} | {v["status"]} | {v.get("source_date") or "未證實"} | {v.get("row_count",0)} | {v["url"]} |')
    lines += ['', '## 使用限制', '',
              '- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。',
              '- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。',
              '- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。',
              '- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。', '']
    return '\n'.join(lines)


def report_date_candidates(ref_date):
    """Prioritize the last likely completed Taiwan trading day, then older
    weekday reports. Holidays are resolved by actual dated official responses.
    """
    d = ref_date
    tw = now_tw()
    if d == tw.date() and tw.time() < dt.time(16, 0):
        d -= dt.timedelta(days=1)
    choices = []
    while len(choices) < 4:
        if d.weekday() < 5:
            choices.append(d)
        d -= dt.timedelta(days=1)
    return choices


def collect(ref_date=None, loader=http_get):
    ref_date = ref_date or now_tw().date()
    data = {
        'schema_version': '0.2', 'generated_at_taipei': now_tw().isoformat(),
        'reference_date_taipei': ref_date.isoformat(), 'readiness': 'partial',
        'privacy': 'public_market_data_only_no_personal_portfolio',
        'sources': {},
        'market': {'taiex': None, 'taiwan_prices': {}, 'futures_tx': [],
                   'put_call': None, 'us_secondary_quotes': {}},
        'etf_reference_urls': {
            '00922': 'https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=',
            '00878': 'https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=',
            '00918': 'https://www.uobam.com.tw/fund/etf/estimate',
            '0056': 'https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime',
            '00929': 'https://www.fhtrust.com.tw/ETF/etf_data_value',
        },
        'data_gaps': ['ETF正式NAV：未建立可靠的日期型自動解析器，不填假值'],
    }
    rows_by_source = {}
    for name, url in ENDPOINTS.items():
        selected_url = url.format(date=ref_date.strftime('%Y%m%d'))
        if name in ('twse_institutional', 'twse_margin'):
            # Do not request today's official after-market report at 06:30.
            # Check recent trading dates until the content *itself* proves date.
            attempts = []
            for trading_date in report_date_candidates(ref_date):
                candidate = url.format(date=trading_date.strftime('%Y%m%d'))
                src, rows = source_result(name, candidate, ref_date, loader)
                if src['status']=='ok' and src.get('source_date')==trading_date.isoformat():
                    break
                if src['status']=='ok':
                    src['status']='unverified_date'
                    src['issue']='date_not_matching_requested_report_date'
                attempts.append({'date':trading_date.isoformat(), 'issue':src.get('issue','unverified')})
            if attempts:
                src['prior_attempts']=attempts
        else:
            src, rows = source_result(name, selected_url, ref_date, loader)
        data['sources'][name] = src
        rows_by_source[name] = rows
        time.sleep(0.25)
    data['market']['taiwan_prices'] = extract_twse_stocks(rows_by_source.get('twse_stocks', []), ref_date)
    data['market']['taiex'] = extract_twse_index(rows_by_source.get('twse_index', []), ref_date)
    data['market']['futures_tx'] = extract_futures(rows_by_source.get('taifex_futures', []), ref_date)
    data['market']['put_call'] = summarize_pcr(rows_by_source.get('taifex_put_call', []), ref_date)
    for name, ticker in US_SYMBOLS.items():
        src, quote = fetch_yahoo_chart(ticker, ref_date, loader)
        if not quote:
            # Stooq was returning HTML at deployment; retry with a separate source,
            # recording the reason. Do not hide unsuccessful requests.
            fallback_sym = {'sp500':'^spx','nasdaq':'^ndq','dow':'^dji',
                'nasdaq100':'^ndx','sox':'^sox','tsm_adr':'tsm.us',
                'nvidia':'nvda.us','ewt':'ewt.us'}[name]
            secondary, alternate_quote = fetch_stooq(fallback_sym, ref_date, loader)
            src['fallback'] = {'url':secondary['url'], 'status':secondary['status'],
                                'issue':secondary.get('issue')}
            if alternate_quote:
                src,quote = secondary,alternate_quote
        data['sources']['us_' + name] = src
        if quote:
            data['market']['us_secondary_quotes'][name] = quote
        time.sleep(0.2)
    required = ['twse_index','twse_stocks','twse_institutional','twse_margin',
                'taifex_futures','taifex_put_call','taifex_institutional']
    for item in required:
        if data['sources'][item]['status'] != 'ok':
            data['data_gaps'].append(f'{item}: {data["sources"][item].get("issue") or "not verified"}')
    for code in TARGETS:
        if code not in data['market']['taiwan_prices']:
            data['data_gaps'].append(f'{code}: 尚未核實最近正式台股收盤')
    if not data['market']['futures_tx']:
        data['data_gaps'].append('台指近月OHLC: 無足夠可核實資料行')
    data['metrics'] = {
        'sources_ok': sum(1 for x in data['sources'].values() if x['status']=='ok'),
        'sources_total': len(data['sources']),
        'taiwan_prices_ok': len(data['market']['taiwan_prices']),
        'taiwan_prices_target': len(TARGETS),
        'etf_formal_nav_ok': 0, 'etf_formal_nav_target': len(ETF_CODES),
    }
    # 只有資料完整時才可稱ready；目前正式NAV尚未驗證，故固定partial。
    return data


def attach_prior_verified(snapshot, previous):
    """保留前一份已驗證資料作歷史備援，不冒充本次最新數據。"""
    if not isinstance(previous, dict):
        return snapshot
    old = previous.get('market') or {}
    now = snapshot.get('market') or {}
    fallback = {}
    for key in ('taiex', 'futures_tx', 'put_call'):
        if not now.get(key) and old.get(key):
            fallback[key] = old[key]
    if not now.get('taiwan_prices'):
        if old.get('taiwan_prices'):
            fallback['taiwan_prices'] = old['taiwan_prices']
    else:
        missing = {k:v for k,v in (old.get('taiwan_prices') or {}).items()
                   if k not in now['taiwan_prices']}
        if missing:
            fallback['taiwan_prices_only_missing'] = missing
    if fallback:
        snapshot['historical_fallback_not_current'] = {
            'previous_snapshot_generated_at': previous.get('generated_at_taipei'),
            'values': fallback,
            'warning': '以下是以前成功取得的歷史值，不是本次最新資料，不可冒充最新行情',
        }
    return snapshot


def save(snapshot, directory):
    out = Path(directory)
    out.mkdir(parents=True, exist_ok=True)
    json_text = json.dumps(snapshot, indent=2, ensure_ascii=False, sort_keys=True) + '\n'
    (out / 'latest.json').write_text(json_text, encoding='utf-8')
    (out / 'latest.md').write_text(_text_markdown(snapshot), encoding='utf-8')
    # 保存歷史：每次執行留證據，避免被後續過時資料覆蓋。若已存在依序加秒數。
    history = out / 'history'
    history.mkdir(parents=True, exist_ok=True)
    stamp = now_tw().strftime('%Y-%m-%d_%H%M%S')
    (history / (stamp + '.json')).write_text(json_text, encoding='utf-8')
    return out


def main():
    parser=argparse.ArgumentParser(description='台股官方行情自動蒐集與資料品質稽核')
    parser.add_argument('--out', default='data', help='資料輸出資料夾')
    parser.add_argument('--date', default=None, help='驗收參考台灣日期 YYYY-MM-DD')
    args=parser.parse_args()
    ref=dt.date.fromisoformat(args.date) if args.date else now_tw().date()
    result=collect(ref)
    prior_path=Path(args.out)/'latest.json'
    if prior_path.is_file():
        try:
            old=json.loads(prior_path.read_text(encoding='utf-8'))
            attach_prior_verified(result,old)
        except (ValueError,OSError):
            pass
    save(result,args.out)
    print(json.dumps({'status':result['readiness'], 'metrics':result['metrics'],
                      'gaps':result['data_gaps'][:8], 'output':str(args.out)},ensure_ascii=False))
    # 即使API失敗，也應保存錯誤快照供排查；若主要台灣正式資訊全失敗則CI以非0狀態警告。
    if not result['market']['taiwan_prices'] and not result['market']['taiex']:
        return 2
    return 0

if __name__=='__main__':
    sys.exit(main())
