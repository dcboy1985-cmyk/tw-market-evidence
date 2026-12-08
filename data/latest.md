# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-08T15:45:24.866694+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,886.28，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 46.57 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.48 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.38 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 29.29 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.15 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 22.53 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,140.00 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 32.90 TWD，資料日 2026-12-07；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開40223.0／高40508.0／低38847.0／收38887.0，資料歸屬日 2026-12-07（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- 台指期 盤後 202612：開40734.0／高41176.0／低40368.0／收40698.0，資料歸屬日 2026-12-07（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- dow：50420.609375，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：84.87000274658203，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：23826.0390625，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：26454.1796875，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：130.8699951171875，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：8991.849609375，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7222.5400390625，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：340.79998779296875，資料日 2026-12-07，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：79.43%；計算值 79.43%；日期2026-12-07；來源 https://openapi.taifex.com.tw/v1/PutCallRatio
- 未平倉量P/C：54.86%；計算值 54.86%；日期2026-12-07；來源 https://openapi.taifex.com.tw/v1/PutCallRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-07 外資台股期貨淨未平倉：-96,978口（多 9,745，空 106,723），來源 https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-07 | -1,759,381 | 1,180,000 | -34,276,057 | -198,000 | -34,078,057 | 通過 |
| 00701 | 2026-12-07 | 6,040 | 0 | -283,966 | 0 | -283,966 | 通過 |
| 00878 | 2026-12-07 | 522,578 | 0 | -39,526,110 | -314,000 | -39,212,110 | 通過 |
| 00918 | 2026-12-07 | -19,733,931 | 0 | -21,993,766 | -676,000 | -21,317,766 | 通過 |
| 00922 | 2026-12-07 | -3,021,382 | 0 | 784,349 | 25,000 | 759,349 | 通過 |
| 00929 | 2026-12-07 | 237,017 | 0 | -18,712,238 | -512,000 | -18,200,238 | 通過 |
| 2330 | 2026-12-07 | -3,972,145 | -3,044,172 | 910,810 | 204,422 | 706,388 | 通過 |
| 3481 | 2026-12-07 | 1,292,163 | -175,000 | -1,021,078 | 131,000 | -1,152,078 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-07 | 46.570 | 46.2700 | +0.648% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-07 | 28.380 | 28.3000 | +0.283% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-07 | 29.290 | 29.2000 | +0.308% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-07 | 33.150 | 33.1300 | +0.060% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-07 | 22.530 | 22.4700 | +0.267% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：32.955（2026-12-07）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-08 13:30:45 | 46.500 | 46.480 | 0.043% | 46.270 | **仍缺** |
| 00878 | 2026-12-08 15:44:49 | 28.500 | 28.450 | 0.176% | 28.300 | **仍缺** |
| 00918 | 2026-12-08 15:44:43 | 29.510 | 29.500 | 0.034% | 29.200 | **仍缺** |
| 00922 | 2026-12-08 15:45:04 | 33.280 | 33.220 | 0.181% | 33.130 | **仍缺** |
| 00929 | 2026-12-08 15:41:04 | 23.070 | 23.020 | 0.217% | 22.470 | **仍缺** |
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
| twse_stocks | ok | 2026-12-07 | 1395 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-07 | 5 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-07 | 1346 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261207&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-07 | 1318 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261207&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-07 | 2269 | https://openapi.taifex.com.tw/v1/DailyMarketReportFut |
| taifex_put_call | ok | 2026-12-07 | 21 | https://openapi.taifex.com.tw/v1/PutCallRatio |
| taifex_institutional | ok | 2026-12-07 | 66 | https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate |
| tpex_stocks | ok | 2026-12-07 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 374 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-07 | 4504 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-07 | 4703 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-07 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
