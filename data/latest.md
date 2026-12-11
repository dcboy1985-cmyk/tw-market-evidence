# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-11T15:15:53.401898+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,880.12，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 46.84 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 39.07 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.45 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 29.48 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.25 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.19 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,110.00 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 33.75 TWD，資料日 2026-12-10；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開39638.0／高39736.0／低38668.0／收38930.0，資料歸屬日 2026-12-10（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F10&commodity_id=TX&MarketCode=0
- dow：49148.58984375，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：83.19999694824219，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：23334.33984375，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：25980.119140625，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：125.56999969482422，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：8794.9501953125，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7046.56982421875，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：324.260009765625，資料日 2026-12-10，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：87.72%；計算值 87.72%；日期2026-12-10；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：54.83%；計算值 54.83%；日期2026-12-10；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-10 外資台股期貨淨未平倉：-100,001口（多 9,739，空 109,740），來源 https://www.taifex.com.tw/cht/3/futContractsDate?queryDate=2026%2F12%2F10；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-10 | -3,340,910 | 0 | -2,886,425 | -529,779 | -2,356,646 | 通過 |
| 00701 | 2026-12-10 | 6,045 | 0 | -105,966 | 0 | -105,966 | 通過 |
| 00878 | 2026-12-10 | 541,173 | 0 | -11,532,833 | -362,000 | -11,170,833 | 通過 |
| 00918 | 2026-12-10 | -1,573,059 | 0 | -14,697,348 | -100,000 | -14,597,348 | 通過 |
| 00922 | 2026-12-10 | -644,975 | 0 | 545,433 | -12,000 | 557,433 | 通過 |
| 00929 | 2026-12-10 | -1,325,600 | 0 | -8,723,838 | 6,000 | -8,729,838 | 通過 |
| 2330 | 2026-12-10 | -4,966,684 | -391,115 | 245,063 | 50,664 | 194,399 | 通過 |
| 3481 | 2026-12-10 | 13,812,751 | -2,327 | 954,845 | 784,000 | 170,845 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-10 | 46.840 | 46.6600 | +0.386% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-10 | 28.450 | 28.3800 | +0.247% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-10 | 29.480 | 29.4000 | +0.272% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-10 | 33.250 | 33.1400 | +0.332% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-10 | 23.190 | 23.1300 | +0.259% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.008（2026-12-10）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-11 13:30:45 | 45.000 | 44.810 | 0.424% | 46.660 | **仍缺** |
| 00878 | 2026-12-11 15:16:22 | 27.500 | 27.380 | 0.438% | 28.380 | **仍缺** |
| 00918 | 2026-12-11 15:16:37 | 28.600 | 28.490 | 0.386% | 29.400 | **仍缺** |
| 00922 | 2026-12-11 15:16:22 | 31.250 | 31.290 | -0.128% | 33.140 | **仍缺** |
| 00929 | 2026-12-11 15:16:39 | 22.130 | 22.110 | 0.090% | 23.130 | **仍缺** |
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
| twse_stocks | ok | 2026-12-10 | 1399 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-10 | 8 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-10 | 1342 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261210&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-10 | 1323 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261210&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-10 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F10&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-10 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-10 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate?queryDate=2026%2F12%2F10 |
| tpex_stocks | ok | 2026-12-10 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 375 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-10 | 4504 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-10 | 4706 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-10 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
