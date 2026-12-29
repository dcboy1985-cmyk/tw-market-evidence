# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-30T05:28:49.138597+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,774.44，資料日 2026-12-29；來源：https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date=20261229&response=json
- 0056：收盤 45.62 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 37.24 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.27 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 27.90 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.07 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.45 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,140.00 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 31.05 TWD，資料日 2026-12-29；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202701：開38720.0／高39279.0／低38301.0／收39062.0，資料歸屬日 2026-12-29（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F29&commodity_id=TX&MarketCode=0
- dow：50455.94140625，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：76.58999633789062，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24936.33203125，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27755.76953125，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：140.11000061035156，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9634.796875，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7393.39990234375，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：342.5899963378906，資料日 2026-12-29，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：130.06%；計算值 130.06%；日期2026-12-29；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：63.76%；計算值 63.76%；日期2026-12-29；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-29 外資台股期貨淨未平倉：-101,994口（多 5,134，空 107,128），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-29 | 2,332,557 | 220,000 | -168,649 | 132,000 | -300,649 | 通過 |
| 00701 | 2026-12-29 | 1,030 | 0 | -168,809 | 0 | -168,809 | 通過 |
| 00878 | 2026-12-29 | 6,484,021 | 0 | -4,523,441 | 455,000 | -4,978,441 | 通過 |
| 00918 | 2026-12-29 | 321,140 | 0 | 2,111,755 | 10,000 | 2,101,755 | 通過 |
| 00922 | 2026-12-29 | 134,000 | 0 | 1,075,890 | 1,000 | 1,074,890 | 通過 |
| 00929 | 2026-12-29 | 3,845,479 | 0 | -503,287 | 75,000 | -578,287 | 通過 |
| 2330 | 2026-12-29 | -654,543 | 689,906 | 952,984 | 673,890 | 279,094 | 通過 |
| 3481 | 2026-12-29 | 11,685,251 | 4,000 | 3,708,979 | 2,269,000 | 1,439,979 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-29 | 45.620 | 45.6900 | -0.153% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-29 | 28.270 | 28.2500 | +0.071% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-29 | 27.900 | 27.9800 | -0.286% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-29 | 33.070 | 33.0600 | +0.030% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-29 | 23.450 | 23.4100 | +0.171% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.025（2026-12-29）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-29 13:30:30 | 45.620 | 45.690 | -0.153% | 44.560 | **仍缺** |
| 00878 | 2026-12-29 16:59:53 | 28.270 | 28.250 | 0.071% | 27.600 | **仍缺** |
| 00918 | 2026-12-29 16:59:56 | 27.900 | 27.980 | -0.286% | 27.620 | **仍缺** |
| 00922 | 2026-12-29 16:59:53 | 33.070 | 33.060 | 0.030% | 32.220 | **仍缺** |
| 00929 | 2026-12-29 16:59:57 | 23.450 | 23.450 | 0.000% | 22.940 | **仍缺** |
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
| twse_stocks | ok | 2026-12-29 | 1406 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-29 | 20 | https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date=20261229&response=json |
| twse_institutional | ok | 2026-12-29 | 1333 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261229&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-29 | 1324 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261229&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-29 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F29&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-29 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-29 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | ok | 2026-12-29 | 1028 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 367 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-29 | 4075 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-29 | 4718 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-29 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
