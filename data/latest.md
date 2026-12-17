# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-17T11:11:03.258688+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：36,866.52，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 44.17 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.27 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 27.23 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 28.33 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 31.50 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 22.42 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,020.00 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 31.60 TWD，資料日 2026-12-16；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開35590.0／高36899.0／低34815.0／收36826.0，資料歸屬日 2026-12-16（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F16&commodity_id=TX&MarketCode=0
- dow：47916.421875，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：75.3499984741211，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：23448.498046875，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：26252.681640625，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：123.27999877929688，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9369.9296875，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：6974.080078125，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：333.3999938964844，資料日 2026-12-16，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：93.18%；計算值 93.18%；日期2026-12-16；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：33.66%；計算值 33.66%；日期2026-12-16；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-16 外資台股期貨淨未平倉：-99,571口（多 6,211，空 105,782），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-16 | -1,027,747 | 1,538,000 | -21,204,948 | -140,000 | -21,064,948 | 通過 |
| 00701 | 2026-12-16 | 28,329 | 0 | -266,238 | 0 | -266,238 | 通過 |
| 00878 | 2026-12-16 | -1,530,627 | 0 | -15,430,512 | -928,000 | -14,502,512 | 通過 |
| 00918 | 2026-12-16 | 2,012,258 | 0 | -40,411,373 | 44,000 | -40,455,373 | 通過 |
| 00922 | 2026-12-16 | -1,616,320 | 0 | 1,693,730 | -42 | 1,693,772 | 通過 |
| 00929 | 2026-12-16 | -1,352,274 | 0 | -20,114,009 | -417,000 | -19,697,009 | 通過 |
| 2330 | 2026-12-16 | -3,229,661 | 493,112 | 2,623,353 | 346,042 | 2,277,311 | 通過 |
| 3481 | 2026-12-16 | 19,993,111 | 29,274 | 1,461,268 | 750,686 | 710,582 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-16 | 44.170 | 43.9200 | +0.569% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-16 | 27.230 | 27.1400 | +0.332% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-16 | 28.330 | 28.2200 | +0.390% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-16 | 31.500 | 31.4600 | +0.127% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-16 | 22.420 | 22.3100 | +0.493% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.098（2026-12-16）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-17 11:11:15 | 45.040 | 45.030 | 0.022% | 43.920 | **仍缺** |
| 00878 | 2026-12-17 11:11:12 | 27.680 | 27.620 | 0.217% | 27.140 | **仍缺** |
| 00918 | 2026-12-17 11:11:09 | 28.880 | 28.810 | 0.243% | 28.220 | **仍缺** |
| 00922 | 2026-12-17 11:11:12 | 32.630 | 32.610 | 0.061% | 31.460 | **仍缺** |
| 00929 | 2026-12-17 11:11:18 | 22.520 | 22.550 | -0.133% | 22.310 | **仍缺** |
來源：https://mis.twse.com.tw/stock/data/all_etf.txt。欄位 f 是**估計淨值**；h 是**上一營業日淨值**，並非該顯示日期的正式NAV。

## ETF原始參考入口

正式NAV以本次實際查核結果為準；下列僅供人工核對，不是當日淨值證據。

- 00922: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00878: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00918: https://www.uobam.com.tw/fund/etf/estimate
- 0056: https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime
- 00929: https://www.fhtrust.com.tw/ETF/etf_data_value

## 未完成及來源錯誤（保留錯誤證據）


## 來源驗收清單

| 來源 | 狀態 | 原始資料日期 | 筆數 | 網址 |
|---|---|---|---:|---|
| twse_stocks | ok | 2026-12-16 | 1400 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-16 | 12 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-16 | 1356 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261216&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-16 | 1324 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261216&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-16 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F16&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-16 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-16 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | ok | 2026-12-16 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 376 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-16 | 4507 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-16 | 4710 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-16 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
