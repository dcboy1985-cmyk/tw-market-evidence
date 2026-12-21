# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-21T09:58:23.463246+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,437.38，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 44.97 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.15 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 27.66 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 27.36 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 32.77 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 22.61 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,125.00 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 31.15 TWD，資料日 2026-12-18；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202701：開39500.0／高39667.0／低38400.0／收38757.0，資料歸屬日 2026-12-18（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F18&commodity_id=TX&MarketCode=0
- dow：49574.62890625，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：78.58000183105469，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24888.1796875，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27826.759765625，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：141.22000122070312，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：10194.41015625，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7301.330078125，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：355.05999755859375，資料日 2026-12-18，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：89.17%；計算值 89.17%；日期2026-12-18；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：38.01%；計算值 38.01%；日期2026-12-18；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-18 外資台股期貨淨未平倉：-104,631口（多 3,820，空 108,451），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-18 | -7,864,114 | 0 | -7,313,600 | -154,355 | -7,159,245 | 通過 |
| 00701 | 2026-12-18 | 8,113 | 0 | 147,552 | 0 | 147,552 | 通過 |
| 00878 | 2026-12-18 | -3,402,196 | 0 | -10,495,168 | -2,000 | -10,493,168 | 通過 |
| 00918 | 2026-12-18 | 940,137 | 0 | -16,204,621 | 29,000 | -16,233,621 | 通過 |
| 00922 | 2026-12-18 | -273,815 | 0 | 730,313 | 0 | 730,313 | 通過 |
| 00929 | 2026-12-18 | -447,815 | 0 | 1,609,868 | 474,303 | 1,135,565 | 通過 |
| 2330 | 2026-12-18 | 6,480,117 | -2,788,631 | 881,056 | 498,013 | 383,043 | 通過 |
| 3481 | 2026-12-18 | 2,873,549 | -85,065 | 1,415,293 | 1,266,000 | 149,293 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-18 | 44.970 | 44.7300 | +0.537% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-18 | 27.660 | 27.6300 | +0.109% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-18 | 27.360 | 27.2800 | +0.293% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-18 | 32.770 | 32.8200 | -0.152% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-18 | 22.610 | 22.6400 | -0.133% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.105（2026-12-18）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-21 09:58:00 | 45.750 | 45.650 | 0.219% | 44.730 | **仍缺** |
| 00878 | 2026-12-21 09:58:01 | 28.300 | 28.230 | 0.248% | 27.630 | **仍缺** |
| 00918 | 2026-12-21 09:57:49 | 28.170 | 28.120 | 0.178% | 27.280 | **仍缺** |
| 00922 | 2026-12-21 09:58:01 | 33.550 | 33.520 | 0.089% | 32.820 | **仍缺** |
| 00929 | 2026-12-21 09:57:46 | 23.110 | 23.120 | -0.043% | 22.640 | **仍缺** |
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
| twse_stocks | ok | 2026-12-18 | 1405 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-18 | 14 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-18 | 1355 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261218&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-18 | 1324 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261218&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-18 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F18&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-18 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-18 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | ok | 2026-12-18 | 1024 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 375 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-18 | 4507 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-18 | 4712 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-18 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
