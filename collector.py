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
ETF_MIS_URL = 'https://mis.twse.com.tw/stock/data/all_etf.txt'
# 金管會證期局政府開放資料集11109，每日基金正式淨值，投信投顧公會CSV。
SITCA_NAV_URLS = ('https://www.sitca.org.tw/MemberK0000/F/03/nav.csv',
                  'https://members.sitca.org.tw/OPF/K0000/files/F/03/nav.csv')
# 中央銀行政府開放資料集7232，銀行間美元兌新台幣日收盤。
CBC_USD_TWD_URL = 'https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day'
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
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; TWMarketEvidence/0.4; research-only)',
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
            for key in ('data', 'Data', 'records', 'results', 'DataSet'):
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
    """The official TAIFEX ratios are percentages, not decimal fractions.
    Recompute from the underlying Put/Call volume and OI when present.
    """
    latest = sorted(((date_from_row(r), r) for r in rows if date_from_row(r)), reverse=True)
    if not latest or not is_recent(latest[0][0], ref_date):
        return None
    date, row = latest[0]
    specs = (
        ('volume', 'PutVolume', 'CallVolume', ('PutCallVolumeRatio%', 'VolumeRatio', 'PutCallRatioOfTradingVolume')),
        ('open_interest', 'PutOI', 'CallOI', ('PutCallOIRatio%', 'OpenInterestRatio', 'PutCallRatioOfOpenInterest')),
    )
    result = {'date': date, 'source': 'taifex_put_call', 'schema_keys': list(row.keys()),
              'unit': 'percent', 'verified_date_only': True}
    fully_checked = True
    for key, putkey, callkey, ratio_keys in specs:
        put = number(row.get(putkey))
        call = number(row.get(callkey))
        published = number(getval(row, ratio_keys))
        if put is None or call is None or put < 0 or call <= 0:
            result[key + '_issue'] = 'missing_or_invalid_put_call_count'
            fully_checked = False
            continue
        calculated = round(100.0 * put / call, 4)
        result[key + '_put'] = put
        result[key + '_call'] = call
        result[key + '_computed_ratio_pct'] = calculated
        result[key + '_published_ratio_pct'] = published
        if published is None or abs(calculated - published) > 0.11:
            result[key + '_issue'] = 'missing_or_inconsistent_published_ratio'
            fully_checked = False
        else:
            result[key + '_verified_ratio_pct'] = published
    result['fully_verified'] = fully_checked
    result['verified_date_only'] = not fully_checked
    return result


def extract_twse_institutional(rows, ref_date):
    """Official T86 is net SHARES per individual listed security, not TWD.
    Foreign excludes foreign brokers for the dedicated field; do not add dealers
    unless the explicit source field and a documented desired definition permit it.
    """
    spec = {
        'foreign_excluding_foreign_dealers': '外陸資買賣超股數(不含外資自營商)',
        'foreign_dealers': '外資自營商買賣超股數',
        'trust': '投信買賣超股數',
        'dealer_total': '自營商買賣超股數',
        'dealer_proprietary': '自營商買賣超股數(自行買賣)',
        'dealer_hedging': '自營商買賣超股數(避險)',
        'all_three_total': '三大法人買賣超股數',
    }
    out = {}
    for row in rows:
        date = date_from_row(row)
        if not date or not is_recent(date, ref_date):
            continue
        code = str(getval(row, ('證券代號','Code','SecuritiesCode','Symbol')) or '').strip()
        if code not in TARGETS:
            continue
        nrow={str(k).replace(' ', '').replace('（','(').replace('）',')'):v for k,v in row.items()}
        vals={name: number(nrow.get(k)) for name,k in spec.items()}
        # A missing individual column must remain null, never silently 0.
        required=('foreign_excluding_foreign_dealers','trust','dealer_total','all_three_total')
        issues=[]
        if any(vals.get(k) is None for k in required):
            issues.append('missing_core_t86_column')
        elif all(vals[k] is not None for k in ('foreign_dealers','trust','dealer_total')):
            total=vals['foreign_excluding_foreign_dealers']+vals['foreign_dealers']+vals['trust']+vals['dealer_total']
            if abs(total-vals['all_three_total'])>1:
                issues.append('three_investor_net_shares_not_balanced')
        if vals['dealer_total'] is not None and vals['dealer_proprietary'] is not None and vals['dealer_hedging'] is not None:
            if abs(vals['dealer_total']-vals['dealer_proprietary']-vals['dealer_hedging'])>1:
                issues.append('dealer_total_not_balanced')
        out[code]={'date':date, 'unit':'shares', 'source':'twse_institutional',
                   'values':vals, 'verified':not issues, 'issues':issues}
    return out


def extract_taifex_tx_oi(rows, ref_date):
    """OpenInterest(Net), not gross long, indicates foreign futures direction."""
    selected=[]
    for row in rows:
        date=date_from_row(row)
        if not date or not is_recent(date,ref_date):
            continue
        if str(row.get('ContractCode','')).strip() not in ('臺股期貨','台股期貨'):
            continue
        if str(row.get('Item','')).strip() != '外資及陸資':
            continue
        long=number(row.get('OpenInterest(Long)'))
        short=number(row.get('OpenInterest(Short)'))
        net=number(row.get('OpenInterest(Net)'))
        if None in (long,short,net) or abs(long-short-net)>1:
            continue
        selected.append({'date':date,'contract':'臺股期貨', 'investor':'外資及陸資',
                         'oi_long_contracts':long,'oi_short_contracts':short,
                         'oi_net_contracts':net,'unit':'contracts',
                         'source':'taifex_institutional','verified':True})
    return max(selected,key=lambda r:r['date']) if selected else None


def fetch_mis_etf_indicative(ref_date, loader=http_get):
    """MIS all_etf.txt is NOT a same-day formally settled NAV feed.
    f = estimated/iNAV, h = previous trading day formal NAV without an exact
    dated NAV-day field. Under no circumstances expose f as formal NAV.
    """
    result={'url':ETF_MIS_URL,'retrieved_at':now_tw().isoformat(),
            'status':'error','trust_level':'TWSE_MIS_issuer_supplied_indicative'}
    try:
        body,mime,http_status=loader(ETF_MIS_URL)
        result.update(http_status=http_status,content_type=mime,sha256=hashlib.sha256(body).hexdigest())
        if len(body)>6_000_000 or body.lstrip().lower().startswith((b'<html',b'<!doctype html')):
            raise ValueError('html_or_excessive_body_instead_of_mis_json')
        data=json.loads(body.decode('utf-8-sig'))
        if not isinstance(data,dict):
            raise ValueError('invalid_mis_root')
        groups=data.get('a1')
        if not isinstance(groups,list):
            raise ValueError('missing_a1_groups')
        entries=[]
        for group in groups:
            if isinstance(group,dict):
                records=group.get('msgArray',[])
                if isinstance(records,list):
                    entries.extend(x for x in records if isinstance(x,dict))
        found={}
        for row in entries:
            code=str(row.get('a') or '').strip()
            if code not in ETF_CODES:
                continue
            date=parse_date(row.get('i'))
            if not date or not is_recent(date,ref_date):
                continue
            price=number(row.get('e'))
            indicative=number(row.get('f'))
            previous_formal=number(row.get('h'))
            premium_reported=number(row.get('g'))
            if indicative is None or indicative<=0:
                continue
            issues=[]
            calc=None
            if price is not None and price>0:
                calc=round((price/indicative-1)*100,4)
                if premium_reported is not None and abs(calc-premium_reported)>0.11:
                    issues.append('indicative_premium_inconsistent')
            found[code]={
                'market_display_date':date,'price_reference_time':str(row.get('j') or '').strip(),
                'display_price_twd':price,'indicative_nav_twd':indicative,
                'indicative_premium_computed_pct':calc,
                'indicative_premium_published_pct':premium_reported,
                'previous_trading_day_formal_nav_twd':previous_formal,
                'previous_formal_nav_date_proven':False,
                'same_day_formal_nav_twd':None,
                'same_day_formal_nav_verified':False,
                'source':'twse_mis_etf','issues':issues,
            }
        result.update(row_count=len(entries),matched_codes=len(found),
                      latest_display_date=max((x['market_display_date'] for x in found.values()),default=None),
                      status='ok' if len(found)==len(ETF_CODES) else 'incomplete')
        if not found:
            result['issue']='no_fresh_etf_rows'
        elif len(found)!=len(ETF_CODES):
            result['issue']='not_all_five_etfs_present'
        return result,found
    except Exception as exc:
        result['issue']=str(exc)[:300]
        return result,{}


def fetch_formal_nav(ref_date, tw_close_prices, loader=http_get):
    """Official SITCA-hosted daily NAV CSV (FSC open dataset 11109).

    Only match exact ETF certificate code, actual data date, TWD currency and
    same-date verified TWSE closing price. Do NOT substitute MIS iNAV or
    previous-day NAV. Unknown schema/duplicate conflicts stay unverified.
    """
    last_src = {'status':'error','issue':'no_formal_nav_endpoint_checked'}
    rows = []
    for url in SITCA_NAV_URLS:
        src, records = source_result('sitca_formal_nav', url, ref_date, loader)
        if src['status'] == 'ok':
            last_src, rows = src, records
            break
        last_src = src
    found = {}
    problems = []
    for row in rows:
        code = str(getval(row, ('受益憑證代號', '受益憑證證券代號', '證券代號')) or '').strip()
        if code not in ETF_CODES:
            continue
        day = date_from_row(row)
        curr = str(getval(row, ('幣別', '基金幣別', 'Currency')) or '').strip().upper()
        nav = number(getval(row, ('基金淨值', '每單位淨值', '每受益權單位淨值', 'NAV')))
        if curr not in ('TWD','NTD','新台幣','新臺幣'):
            problems.append(code + ': currency_not_proven_twd')
            continue
        if nav is None or nav <= 0 or day is None:
            problems.append(code + ': invalid_nav_or_missing_date')
            continue
        stock = tw_close_prices.get(code)
        if not stock or stock.get('date') != day:
            problems.append(code + ': formal_nav_not_same_day_as_close')
            continue
        val = {'date': day, 'close_price_twd': stock['close'],
               'formal_nav_twd': nav, 'premium_discount_pct': validate_etf_premium(
                   day, stock['close'], day, nav, 'formal'),
               'currency': 'TWD', 'source': 'sitca_formal_nav',
               'url':last_src['url'], 'verified':True}
        if code in found and found[code]['formal_nav_twd'] != nav:
            problems.append(code + ': duplicate_conflicting_formal_nav')
            found.pop(code, None)
        elif code not in found:
            found[code] = val
    last_src['matched_formal_nav_count'] = len(found)
    last_src['parse_issues'] = problems[:20]
    return last_src, found


def fetch_cbc_rate(ref_date, loader=http_get):
    """Central Bank of Taiwan bank-interbank USD/TWD historical rate.

    The endpoint may be nested JSON rather than root-row JSON; classify that as
    schema-not-verified instead of guessing its values.
    """
    src, rows = source_result('cbc_usd_twd', CBC_USD_TWD_URL, ref_date, loader)
    if src.get('status') != 'ok':
        return src, None
    values = []
    for row in rows:
        day = date_from_row(row)
        val = number(getval(row, ('NTD/USD','新臺幣/美元','新台幣/美元','匯率','匯價')))
        if day and is_recent(day,ref_date) and val and 15 < val < 80:
            values.append({'date':day,'usd_twd_close':val,'unit':'TWD/USD',
                           'source':'cbc_usd_twd','verified':True})
    if not values:
        src['status']='unverified_schema'
        src['issue']='cbc_data_fields_not_validated'
        return src, None
    return src, max(values,key=lambda x:x['date'])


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
            instant=dt.datetime.fromtimestamp(int(ts),dt.timezone.utc)
            ny_time=instant.astimezone(ny)
            # Some unofficial daily chart APIs label US equity daily candles
            # at 00:00 UTC, which renders as PREVIOUS DAY in New York. Use
            # the UTC calendar date only for such midnight-stamped candles;
            # otherwise use local exchange date. Preserve the method.
            if instant.hour==0 and instant.minute==0 and instant.second==0:
                date=instant.date().isoformat()
                date_basis='utc_midnight_daily_candle_label'
            else:
                date=ny_time.date().isoformat()
                date_basis='america_new_york_exchange_date'
            price=number(px)
            if price is not None and price>0 and is_recent(date,ref_date,5):
                valid.append((date,price,date_basis,int(ts)))
        if not valid:
            src['status']='unverified_date'
            src['issue']='no_recent_daily_close'
            return src,None
        date,close,date_basis,raw_ts=max(valid)
        src.update(status='ok',source_date=date,row_count=len(valid))
        return src,{'date':date,'close':close,'currency':'USD_or_index_points',
                    'source':'Yahoo Finance secondary, undocumented API',
                    'verified_date_and_value':True, 'daily_bar_date_basis':date_basis, 'raw_timestamp':raw_ts}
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
             f'資料完整性：**{s["readiness"]}**；來源基本日期/連線檢查 {s["metrics"]["sources_ok"]}/{s["metrics"]["sources_total"]}（不等於P0驗收）',
             '> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。', '',
             '## 正式已核實的欄位（以實際資料日期為準）', '']
    ix = s['market'].get('taiex')
    if ix:
        lines.append(f'- 加權指數：{ix["taiex"]:,.2f}，資料日 {ix["date"]}；來源：{s["sources"]["twse_index"]["url"]}')
    for code, x in sorted(s['market']['taiwan_prices'].items()):
        lines.append(f'- {code}：收盤 {x["close"]:,.2f} TWD，資料日 {x["date"]}；來源：{s["sources"]["twse_stocks"]["url"]}')
    for x in s['market']['futures_tx']:
        lines.append(f'- 台指期 {x["session"]} {x["contract_month"]}：開{x["open"]}／高{x["high"]}／低{x["low"]}／收{x["close"]}，資料歸屬日 {x["date"]}（夜盤結束時刻未獨立證實）；來源：{s["sources"]["taifex_futures"]["url"]}')
    for code, x in sorted(s['market']['us_secondary_quotes'].items()):
        lines.append(f'- {code}：{x.get("intraday_price", x.get("close"))}，資料日 {x["date"]}，{x.get("quote_status", "daily_close_candidate_secondary")}，{x["source"]}（非官方，需交叉驗證）')
    pcr=s['market'].get('put_call')
    if pcr:
        lines += ['', '## 期交所Put/Call比率（成交量與未平倉量分開）', '']
        for k,label in [('volume','成交量'),('open_interest','未平倉量')]:
            if k+'_verified_ratio_pct' in pcr:
                lines.append(f'- {label}P/C：{pcr[k+"_verified_ratio_pct"]:.2f}%；計算值 {pcr[k+"_computed_ratio_pct"]:.2f}%；日期{pcr["date"]}；來源 {s["sources"]["taifex_put_call"]["url"]}')
            else:
                lines.append(f'- {label}P/C尚未核實：{pcr.get(k+"_issue", "未提供") }')
    foreign=s['market'].get('taifex_foreign_tx_oi')
    if foreign:
        lines += ['', '## 台指期外資及陸資未平倉（口數）', '',
            f'- {foreign["date"]} 外資台股期貨淨未平倉：{foreign["oi_net_contracts"]:,.0f}口（多 {foreign["oi_long_contracts"]:,.0f}，空 {foreign["oi_short_contracts"]:,.0f}），來源 {s["sources"]["taifex_institutional"]["url"]}；不能等同單月口數或現貨買賣超。']
    inst=s['market'].get('twse_institutional_by_ticker') or {}
    if inst:
        lines += ['', '## 關注股票與ETF T86 法人逐檔買賣超', '',
            '| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |',
            '|---|---|---:|---:|---:|---:|---:|---|']
        for code,x in sorted(inst.items()):
            v=x['values']
            fmt=lambda a: ('未核實' if v.get(a) is None else f'{v[a]:,.0f}')
            lines.append(f'| {code} | {x["date"]} | {fmt("foreign_excluding_foreign_dealers")} | {fmt("trust")} | {fmt("dealer_total")} | {fmt("dealer_proprietary")} | {fmt("dealer_hedging")} | {"通過" if x["verified"] else ",".join(x["issues"])} |')
        lines.append('單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。')
    formal=s['market'].get('etf_formal_nav') or {}
    lines += ['', '## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）', '']
    if formal:
        lines += ['| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |',
                  '|---|---|---:|---:|---:|---|']
        for code,x in sorted(formal.items()):
            lines.append(f'| {code} | {x["date"]} | {x["close_price_twd"]:.3f} | {x["formal_nav_twd"]:.4f} | {x["premium_discount_pct"]:+.3f}% | {x["url"]} |')
    else:
        lines.append('目前沒有任何與收盤價同日、幣別及基金代碼經核對的正式NAV；不可用iNAV替代。')
    rate=s['market'].get('usd_twd_cbc')
    if rate:
        lines += ['', f'央行銀行間USD/TWD收盤：{rate["usd_twd_close"]:.3f}（{rate["date"]}）']
    mis=s['market'].get('etf_mis_indicative') or {}
    lines += ['', '## 五ETF證交所MIS估計淨值（與正式NAV不同）','']
    if mis:
        lines += ['| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |',
                  '|---|---|---:|---:|---:|---:|---|']
        for code,x in sorted(mis.items()):
            fmt=lambda v:'未核實' if v is None else f'{v:.3f}'
            lines.append(f'| {code} | {x["market_display_date"]} {x["price_reference_time"]} | {fmt(x["display_price_twd"])} | {fmt(x["indicative_nav_twd"])} | {fmt(x["indicative_premium_computed_pct"])}% | {fmt(x["previous_trading_day_formal_nav_twd"])} | **仍缺** |')
        lines.append(f'來源：{ETF_MIS_URL}。欄位 f 是**估計淨值**；h 是**上一營業日淨值**，並非該顯示日期的正式NAV。')
    else:
        lines.append('MIS估計淨值來源本次未取得；正式NAV仍缺。')
    if s.get('historical_fallback_not_current'):
        lines += ['', '## 前次已驗證資料（歷史備援，不得當最新）', '',
                  f'前次時間：{s["historical_fallback_not_current"]["previous_snapshot_generated_at"]}',
                  '前次欄位保留於latest.json的historical_fallback_not_current；**不計入當次覆蓋率**。', '']
    lines += ['', '## ETF原始參考入口', '', '正式NAV以本次實際查核結果為準；下列僅供人工核對，不是當日淨值證據。', '']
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
        'schema_version': '0.4', 'generated_at_taipei': now_tw().isoformat(),
        'reference_date_taipei': ref_date.isoformat(), 'readiness': 'partial',
        'privacy': 'public_market_data_only_no_personal_portfolio',
        'sources': {},
        'market': {'taiex': None, 'taiwan_prices': {}, 'futures_tx': [],
                   'put_call': None, 'us_secondary_quotes': {},
                   'twse_institutional_by_ticker': {}, 'taifex_foreign_tx_oi': None,
                   'etf_mis_indicative': {}, 'etf_formal_nav': {}, 'usd_twd_cbc': None},
        'etf_reference_urls': {
            '00922': 'https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=',
            '00878': 'https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=',
            '00918': 'https://www.uobam.com.tw/fund/etf/estimate',
            '0056': 'https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime',
            '00929': 'https://www.fhtrust.com.tw/ETF/etf_data_value',
        },
        'data_gaps': [],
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
    data['market']['twse_institutional_by_ticker'] = extract_twse_institutional(
        rows_by_source.get('twse_institutional', []), ref_date)
    data['market']['taifex_foreign_tx_oi'] = extract_taifex_tx_oi(
        rows_by_source.get('taifex_institutional', []), ref_date)
    etf_src,etf_rows=fetch_mis_etf_indicative(ref_date,loader)
    data['sources']['twse_mis_etf'] = etf_src
    data['market']['etf_mis_indicative'] = etf_rows
    formal_src,formal_rows=fetch_formal_nav(ref_date, data['market']['taiwan_prices'], loader)
    data['sources']['sitca_formal_nav'] = formal_src
    data['market']['etf_formal_nav'] = formal_rows
    if len(formal_rows)<len(ETF_CODES):
        missing=[code for code in ETF_CODES if code not in formal_rows]
        data['data_gaps'].append('正式ETF NAV僅 ' + str(len(formal_rows)) + '/5：缺 ' + ', '.join(missing) +
                                 '；SITCA來源 ' + formal_src.get('status','unknown'))
    cbc_src,cbc_rate=fetch_cbc_rate(ref_date,loader)
    data['sources']['cbc_usd_twd']=cbc_src
    data['market']['usd_twd_cbc']=cbc_rate
    if not cbc_rate:
        data['data_gaps'].append('央行USD/TWD正式收盤未核實：' + cbc_src.get('issue','invalid_schema'))
    if etf_src['status']!='ok':
        data['data_gaps'].append('ETF盤中估計淨值資料：MIS '+etf_src.get('issue','incomplete'))
    if data['market']['put_call'] is None or not data['market']['put_call']['fully_verified']:
        data['data_gaps'].append('期交所Put/Call比率仍需數值核算或發布比率欄位不一致')
    if not data['market']['taifex_foreign_tx_oi']:
        data['data_gaps'].append('台指期外資未平倉淨口數尚未完成欄位核算')
    if len(data['market']['twse_institutional_by_ticker'])<len(TARGETS):
        data['data_gaps'].append('T86關注標的法人逐股資料不完整')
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
    us_prices=data['market']['us_secondary_quotes']
    market_indices=[us_prices[k]['date'] for k in ('dow','sp500','nasdaq','nasdaq100','sox') if k in us_prices]
    if market_indices:
        benchmark_date=max(market_indices)
        for k in ('tsm_adr','nvidia','ewt'):
            if k in us_prices and us_prices[k]['date']!=benchmark_date:
                us_prices[k]['latest_index_date']=benchmark_date
                us_prices[k]['not_synchronized_with_index_close']=True
                data['data_gaps'].append(f'US {k}次級收盤日落後最近美股指數交易日，不能冒稱最新：{us_prices[k]["date"]} vs {benchmark_date}')
    required = ['twse_index','twse_stocks','twse_institutional','twse_margin',
                'taifex_futures','taifex_put_call','taifex_institutional']
    for item in required:
        if data['sources'][item]['status'] != 'ok':
            data['data_gaps'].append(f'{item}: {data["sources"][item].get("issue") or "not verified"}')
    # A 7-day source recency check is only 'not impossibly old', NOT proof
    # that the latest COMPLETED trading day was obtained. Explicitly surface
    # an expected-weekday mismatch, while allowing for official market holidays
    # (which must be investigated independently).
    expected_day=report_date_candidates(ref_date)[0].isoformat()
    for name in ('twse_index', 'twse_stocks', 'twse_institutional', 'twse_margin', 'tpex_stocks'):
        row=data['sources'].get(name, {})
        if row.get('status')=='ok' and row.get('source_date')!=expected_day:
            data['data_gaps'].append(name + ': data date ' + str(row.get('source_date')) +
                                     ', expected weekday ' + expected_day +
                                     ' (market holiday must be checked before deciding stale)')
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
        'etf_formal_nav_ok': len(data['market']['etf_formal_nav']), 'etf_formal_nav_target': len(ETF_CODES),
        'etf_indicative_rows_ok': len(data['market']['etf_mis_indicative']),
        'twse_institutional_tickers_verified': sum(1 for x in data['market']['twse_institutional_by_ticker'].values() if x['verified']),
        'put_call_ratios_verified': bool(data['market']['put_call'] and data['market']['put_call']['fully_verified']),
        'taifex_foreign_oi_verified': bool(data['market']['taifex_foreign_tx_oi']),
        'cbc_usd_twd_verified': bool(data['market'].get('usd_twd_cbc')),
        'us_quotes_stale_or_unsynchronized': sum(1 for x in data['market']['us_secondary_quotes'].values() if x.get('not_synchronized_with_index_close')),
    }
    # P0仍需廣度、櫃買指數、夜盤結束證據、總法人金額等；不可僅因17/17來源通過就稱fully ready。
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

# === v0.5 dated fallback and session QA ===
# This block augments v0.4 without replacing its established parsers.
_v04_source_result = source_result
_v04_cbc_rate = fetch_cbc_rate
_v04_collect = collect


def _html_rows(body):
    from html.parser import HTMLParser
    class TableRows(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.rows = []; self.row = None; self.cell = None
        def handle_starttag(self, tag, attrs):
            if tag == 'tr': self.row = []
            elif tag in ('td', 'th') and self.row is not None: self.cell = []
        def handle_data(self, data):
            if self.cell is not None: self.cell.append(data)
        def handle_endtag(self, tag):
            if tag in ('td', 'th') and self.cell is not None and self.row is not None:
                self.row.append(''.join(self.cell).strip()); self.cell = None
            elif tag == 'tr' and self.row is not None:
                self.rows.append(self.row); self.row = None; self.cell = None
    parser = TableRows()
    parser.feed(body.decode('utf-8-sig'))
    return parser.rows


def source_result(name, url, ref_date, loader=http_get):
    src, rows = _v04_source_result(name, url, ref_date, loader)
    # CBC schema aliases must have explicitly identified currency direction.
    if name == 'cbc_usd_twd':
        aliases = {'NTD/USD','TWD/USD','USD/TWD','USD/NTD','NTDUSD','TWDUSD','USDTWD','USDNTD',
                   '新臺幣/美元','新台幣/美元','新臺幣對美元','新台幣對美元','新臺幣兌美元','新台幣兌美元'}
        for row in rows:
            for k,v in list(row.items()):
                normalized = re.sub(r'[\s_\ufeff]+','',str(k)).upper()
                if normalized in aliases and number(v) and 15 < number(v) < 80:
                    row.setdefault('NTD/USD',v)
    routes = {
        'twse_stocks': ('https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date={date}&type=ALLBUT0999&response=json', extract_twse_stocks),
        'twse_index': ('https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date={date}&response=json', extract_twse_index),
    }
    if name not in routes: return src, rows
    expected = report_date_candidates(ref_date)[0]
    day = expected.isoformat()
    endpoint, extract = routes[name]
    def matches(candidate):
        parsed = extract(candidate,ref_date)
        if name == 'twse_stocks':
            return len(parsed)==len(TARGETS) and all(x['date']==day for x in parsed.values())
        return bool(parsed and parsed['date']==day)
    if matches(rows): return src, rows
    attempts = []
    for endpoint_url in (endpoint,endpoint.replace('/rwd/zh/afterTrading/','/exchangeReport/')):
        target=endpoint_url.format(date=expected.strftime('%Y%m%d'))
        alt, candidate=_v04_source_result(name,target,ref_date,loader)
        if matches(candidate):
            alt['prior_openapi']=src; alt['prior_attempts']=attempts
            alt['source_date']=day; alt['status']='ok'
            return alt,candidate
        attempts.append({'url':target,'status':alt.get('status'),'source_date':alt.get('source_date'),
                         'issue':alt.get('issue','expected_date_or_target_rows_not_found')})
    src['fallback_attempts']=attempts
    return src,rows


def fetch_cbc_rate(ref_date, loader=http_get):
    src, value=_v04_cbc_rate(ref_date,loader)
    expected=report_date_candidates(ref_date)[0].isoformat()
    if value and value.get('date')==expected: return src,value
    url='https://www.cbc.gov.tw/tw/lp-645-1-1-60.html'
    backup={'url':url,'retrieved_at':now_tw().isoformat(),'status':'error'}
    try:
        body,mime,http_status=loader(url)
        backup.update(http_status=http_status,sha256=hashlib.sha256(body).hexdigest())
        confirmed=False; found=[]
        for row in _html_rows(body):
            if len(row)>=2 and 'NTD/USD' in row[1].replace(' ',''):
                confirmed=True
            if not confirmed or len(row)!=2: continue
            day=parse_date(row[0]); rate=number(row[1])
            if day and is_recent(day,ref_date) and rate and 15<rate<80:
                found.append({'date':day,'usd_twd_close':rate,'unit':'TWD/USD','source':'cbc_usd_twd','url':url,'verified':True})
        if found:
            candidate=max(found,key=lambda x:x['date'])
            backup.update(status='ok',source_date=candidate['date'],prior_api=src)
            if not value or candidate['date']>=value['date']: return backup,candidate
        backup['issue']='official_html_current_rate_not_found'
    except Exception as exc:
        backup['issue']=str(exc)[:250]
    src['fallback']=backup
    return src,value


def collect(ref_date=None,loader=http_get):
    result=_v04_collect(ref_date,loader)
    ref_date=ref_date or now_tw().date()
    expected=report_date_candidates(ref_date)[0].isoformat()
    market=result['market']; metrics=result['metrics']; gaps=result['data_gaps']
    result['schema_version']='0.5'
    result['expected_taiwan_weekday']=expected
    metrics['taiwan_prices_ok']=sum(x.get('date')==expected for x in market['taiwan_prices'].values())
    metrics['etf_formal_nav_ok']=sum(x.get('date')==expected for x in market['etf_formal_nav'].values())
    for source in ('taifex_futures','taifex_put_call','taifex_institutional','cbc_usd_twd'):
        d=result['sources'].get(source,{}).get('source_date')
        if d!=expected: gaps.append(f'{source}: date {d}, expected weekday {expected}; verify actual exchange holiday/session')
    for field,metric in [('put_call','put_call_ratios_verified'),('taifex_foreign_tx_oi','taifex_foreign_oi_verified'),('usd_twd_cbc','cbc_usd_twd_verified')]:
        if (market.get(field) or {}).get('date')!=expected: metrics[metric]=False
    for code in TARGETS:
        if market['taiwan_prices'].get(code,{}).get('date')!=expected:
            gaps.append(f'{code}: expected date {expected} close not verified')
    if metrics['etf_formal_nav_ok']!=len(ETF_CODES):
        gaps.append(f'Expected-date formal NAV matched {metrics["etf_formal_nav_ok"]}/{len(ETF_CODES)}')
    ny=now_tw().astimezone(ZoneInfo('America/New_York'))
    for name,q in market.get('us_secondary_quotes',{}).items():
        q['retrieved_at_taipei']=result['sources'].get('us_'+name,{}).get('retrieved_at')
        # Daily bar timestamps often indicate session opening, not the quote time.
        if q['date']==ny.date().isoformat() and ny.time()<dt.time(16):
            if 'close' in q: q['intraday_price']=q.pop('close')
            q['quote_status']='intraday_not_final'; q['verified_final_close']=False
        else:
            q['quote_status']='daily_close_candidate_secondary'; q['verified_final_close']=False
    return result
# === end v0.5 dated fallback and session QA ===


# === v0.6 verified-page fallbacks and public evidence ===
_v05_extract_index = extract_twse_index
_v05_source = source_result
_v05_collect = collect


def extract_twse_index(rows, ref_date):
    # Official FMTQIK historical table uses this full Chinese header.
    fixed=[]
    for row in rows:
        r=dict(row)
        if '發行量加權股價指數' in r:
            r.setdefault('TAIEX',r['發行量加權股價指數'])
        fixed.append(r)
    return _v05_extract_index(fixed,ref_date)


def _v06_taifex_rows(name, body, expected):
    # Parse actual page dates; never infer the date from requested parameters.
    from html import unescape
    raw=body.decode('utf-8-sig')
    plain=unescape(re.sub(r'<[^>]*>', ' ',raw))
    plain=re.sub(r'\s+',' ',plain)
    rows=_html_rows(body)
    header_text=re.sub(r'\s+','',plain)
    if name=='taifex_put_call':
        if not all(x in header_text for x in ('賣權成交量','買權成交量','賣權未平倉量','買權未平倉量')): return []
        return [dict(zip(('Date','PutVolume','CallVolume','PutCallVolumeRatio%','PutOI','CallOI','PutCallOIRatio%'),r)) for r in rows if len(r)==7 and parse_date(r[0])==expected]
    if name=='taifex_futures':
        # This route is day session only. Retain separate original night evidence.
        labels=re.findall(r'(\d{4}/\d{1,2}/\d{1,2})\s+08:45\s*[~～]\s*13:45\s*一般交易時段行情表',plain)
        if expected not in [parse_date(x) for x in labels]: return []
        if not all(x in header_text for x in ('開盤價','最高價','最低價','最後成交價','結算價')): return []
        result=[]
        for r in rows:
            if len(r)!=17 or r[0]!='TX' or not re.fullmatch(r'\d{6}',r[1]): continue
            result.append({'Date':expected,'Contract':'TX','ContractMonth':r[1],'Open':r[2],'High':r[3],'Low':r[4],'Last':r[5],'TradingSession':'一般','SettlementPrice':r[11],'TotalVolume':r[10],'OpenInterest':r[12]})
        return result
    if name=='taifex_institutional':
        labels=re.findall(r'日期\s*[:：]?\s*(\d{4}/\d{1,2}/\d{1,2})',plain)
        if expected not in [parse_date(x) for x in labels] or '未平倉餘額' not in plain or '多空淨額' not in plain: return []
        active=False; result=[]
        for r in rows:
            if len(r)==15 and r[0].isdigit():
                active=r[1] in ('臺股期貨','台股期貨'); r=r[2:]
            if active and len(r)==13 and r[0] in ('外資','外資及陸資'):
                result.append({'Date':expected,'ContractCode':'臺股期貨','Item':'外資及陸資','OpenInterest(Long)':r[7],'OpenInterest(Short)':r[9],'OpenInterest(Net)':r[11]})
                break
        return result
    return []


def source_result(name,url,ref_date,loader=http_get):
    src,rows=_v05_source(name,url,ref_date,loader)
    routes={'taifex_futures':('futDailyMarketReport',extract_futures),
            'taifex_put_call':('pcRatio',summarize_pcr),
            'taifex_institutional':('futContractsDate',extract_taifex_tx_oi)}
    if name not in routes: return src,rows
    expected=report_date_candidates(ref_date)[0].isoformat()
    route,extract=routes[name]
    def valid(candidate):
        v=extract(candidate,ref_date)
        if name=='taifex_futures': return any(x['date']==expected and x['session_class']=='day' for x in v)
        return bool(v and v['date']==expected and (name!='taifex_put_call' or v['fully_verified']))
    if valid(rows): return src,rows
    from urllib.parse import urlencode
    d=expected.replace('-','/')
    params={'queryStartDate':d,'queryEndDate':d} if name=='taifex_put_call' else {'queryDate':d}
    if name=='taifex_futures': params.update(commodity_id='TX',MarketCode='0')
    base='https://www.taifex.com.tw/cht/3/'+route
    attempts=[]
    for link in (base,base+'?'+urlencode(params)):
        meta={'url':link,'retrieved_at':now_tw().isoformat(),'status':'error'}
        try:
            body,mime,status=loader(link)
            meta.update(http_status=status,sha256=hashlib.sha256(body).hexdigest())
            candidate=_v06_taifex_rows(name,body,expected)
            if valid(candidate):
                meta.update(status='ok',source_date=expected,row_count=len(candidate),prior_openapi=src,prior_attempts=attempts)
                if name=='taifex_futures':
                    # Preserve only night rows with the same official trading date.
                    nights=[r for r in rows if date_from_row(r)==expected and '盤後' in str(getval(r,('TradingSession','交易時段','Session')) or '')]
                    candidate+=nights
                return meta,candidate
            meta['issue']='actual_date_or_validated_schema_not_found'
        except Exception as exc: meta['issue']=str(exc)[:250]
        attempts.append(meta)
    src['v06_fallback_attempts']=attempts
    return src,rows


# Public ALL-MARKET feeds, deliberately no user's 103 codes, holdings or balances.
_PUBLIC_FEEDS={
 'listed_mops':'https://mopsfin.twse.com.tw/opendata/t187ap04_L.csv',
 'otc_mops':'https://mopsfin.twse.com.tw/opendata/t187ap04_O.csv',
 'emerging_mops_candidate':'https://mopsfin.twse.com.tw/opendata/t187ap04_R.csv',
 'listed_altered':'https://openapi.twse.com.tw/v1/exchangeReport/TWT85U',
 'listed_suspended':'https://openapi.twse.com.tw/v1/exchangeReport/TWTAWU',
 'otc_altered':'https://www.tpex.org.tw/web/stock/aftertrading/cmode/chtm_result.php?l=zh-tw&o=data',
 'emerging_quotes':'https://www.tpex.org.tw/web/emergingstock/lateststats/new_dl.php',
 'listed_roster':'https://mopsfin.twse.com.tw/opendata/t187ap03_L.csv',
 'otc_roster':'https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_O',
 'emerging_roster':'https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_R',
 'otc_quotes':'https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes',
 'listed_quotes':'https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date={date}&type=ALLBUT0999&response=json',
}


def _public_feed(name,url,ref_date,loader):
    # Keep all rows as evidence, including announcements with older event dates;
    # a successful fetch does not establish complete coverage or absence of risk.
    meta,rows=_v04_source_result(name,url,ref_date,loader)
    if rows:
        meta['rows_received']=len(rows)
        meta['status']='received_not_coverage_verified'
        meta['rows']=rows
    return meta


def collect(ref_date=None,loader=http_get):
    result=_v05_collect(ref_date,loader)
    ref_date=ref_date or now_tw().date()
    result['schema_version']='0.6'
    if now_tw().time()>=dt.time(16):
        day=result['expected_taiwan_weekday']
        # Full market evidence only; actual private-list intersection stays in ChatGPT.
        from concurrent.futures import ThreadPoolExecutor
        def one(item):
            key,url=item
            return key,_public_feed(key,url.format(date=day.replace('-','')),ref_date,loader)
        with ThreadPoolExecutor(max_workers=4) as ex:
            feeds=dict(ex.map(one,_PUBLIC_FEEDS.items()))
        result['public_risk_feeds']=feeds
        result['public_risk_note']='Raw public feeds; no private holding data. No 103-stock coverage or absence of risk is claimed. Verify announcement dates and missing market-specific feeds in report.'
        result['metrics']['public_risk_feeds_received']=sum('rows' in x for x in feeds.values())
        result['metrics']['public_risk_feeds_target']=len(feeds)
    return result
# === end v0.6 ===

_v05_save=save

def save(snapshot,directory):
    # Avoid bloating latest.json with all-market rows. Keep independent dated files.
    feeds=snapshot.get('public_risk_feeds')
    if feeds:
        root=Path(directory)/'public_risk'; root.mkdir(parents=True,exist_ok=True)
        day=snapshot['reference_date_taipei']
        history=root/'history'/day; history.mkdir(parents=True,exist_ok=True)
        for name,item in feeds.items():
            if 'rows' not in item: continue
            payload={'generated_at_taipei':snapshot['generated_at_taipei'],'feed':name,**item}
            text=json.dumps(payload,ensure_ascii=False,indent=2)+'\n'
            target=root/(name+'.json'); target.write_text(text,encoding='utf-8')
            (history/(name+'.json')).write_text(text,encoding='utf-8')
            item.pop('rows')
            item['repository_path']='data/public_risk/'+name+'.json'
            item['dated_repository_path']='data/public_risk/history/'+day+'/'+name+'.json'
    return _v05_save(snapshot,directory)


if __name__=='__main__':
    sys.exit(main())
