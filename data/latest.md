# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-31T11:38:29.968319+08:00
資料完整性：**partial**；來源基本日期/連線檢查 18/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：39,075.91，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 45.76 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 37.51 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.42 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 28.12 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.24 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.35 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,175.00 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 30.90 TWD，資料日 2026-12-30；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202701：開38856.0／高39329.0／低38580.0／收39205.0，資料歸屬日 2026-12-30（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F30&commodity_id=TX&MarketCode=0
- dow：49962.51171875，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：75.6500015258789，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24729.818359375，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27555.18359375，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：136.6699981689453，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9491.3505859375，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7331.43994140625，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：341.3800048828125，資料日 2026-12-30，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：73.16%；計算值 73.16%；日期2026-12-30；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：45.84%；計算值 45.84%；日期2026-12-30；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-30 外資台股期貨淨未平倉：-104,552口（多 4,192，空 108,744），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-30 | -2,171,693 | 238,000 | -5,364,578 | -6,000 | -5,358,578 | 通過 |
| 00701 | 2026-12-30 | 5,000 | 0 | 59,105 | 0 | 59,105 | 通過 |
| 00878 | 2026-12-30 | -3,578,969 | 0 | -7,772,209 | -82,738 | -7,689,471 | 通過 |
| 00918 | 2026-12-30 | -533,474 | 0 | 709,601 | 43,000 | 666,601 | 通過 |
| 00922 | 2026-12-30 | -774,789 | 0 | -327,117 | 0 | -327,117 | 通過 |
| 00929 | 2026-12-30 | -3,303,530 | 0 | -6,392,544 | -429,000 | -5,963,544 | 通過 |
| 2330 | 2026-12-30 | 127,116 | 275,617 | 1,219,472 | 1,094,100 | 125,372 | 通過 |
| 3481 | 2026-12-30 | -2,044,619 | 9,000 | 996,540 | 663,000 | 333,540 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-30 | 45.760 | 45.7500 | +0.022% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-30 | 28.420 | 28.3400 | +0.282% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-30 | 28.120 | 28.1500 | -0.107% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-30 | 33.240 | 33.2900 | -0.150% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-30 | 23.350 | 23.2400 | +0.473% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.050（2026-12-30）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-31 11:39:00 | 45.440 | 45.330 | 0.243% | 45.750 | **仍缺** |
| 00878 | 2026-12-31 11:39:01 | 28.310 | 28.240 | 0.248% | 28.340 | **仍缺** |
| 00918 | 2026-12-31 11:38:51 | 28.050 | 27.960 | 0.322% | 28.150 | **仍缺** |
| 00922 | 2026-12-31 11:39:01 | 33.160 | 33.200 | -0.120% | 33.290 | **仍缺** |
| 00929 | 2026-12-31 11:39:11 | 23.500 | 23.500 | 0.000% | 23.240 | **仍缺** |
來源：https://mis.twse.com.tw/stock/data/all_etf.txt。欄位 f 是**估計淨值**；h 是**上一營業日淨值**，並非該顯示日期的正式NAV。

## ETF原始參考入口

正式NAV以本次實際查核結果為準；下列僅供人工核對，不是當日淨值證據。

- 00922: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00878: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00918: https://www.uobam.com.tw/fund/etf/estimate
- 0056: https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime
- 00929: https://www.fhtrust.com.tw/ETF/etf_data_value

## 未完成及來源錯誤（保留錯誤證據）

- tpex_stocks: error，TimeoutError: The read operation timed out；https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes

## 來源驗收清單

| 來源 | 狀態 | 原始資料日期 | 筆數 | 網址 |
|---|---|---|---:|---|
| twse_stocks | ok | 2026-12-30 | 1406 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-30 | 21 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-30 | 1306 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261230&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-30 | 1324 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261230&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-30 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F30&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-30 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-30 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | error | 未證實 | 0 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 376 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-30 | 4503 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-30 | 4719 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-30 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
