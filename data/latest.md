# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-10T13:12:38.944699+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,633.29，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 46.25 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.51 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.20 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 29.26 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 32.82 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 22.93 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,120.00 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 32.90 TWD，資料日 2026-12-09；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開38880.0／高38981.0／低38281.0／收38633.0，資料歸屬日 2026-12-09（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F09&commodity_id=TX&MarketCode=0
- dow：50735.171875，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：87.87000274658203，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24063.380859375，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：26852.439453125，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：132.82000732421875，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9228.1396484375，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7258.06982421875，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：341.42999267578125，資料日 2026-12-09，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：90.92%；計算值 90.92%；日期2026-12-09；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：52.61%；計算值 52.61%；日期2026-12-09；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-09 外資台股期貨淨未平倉：-97,463口（多 10,842，空 108,305），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-09 | -5,851,867 | 2,163,000 | -7,387,095 | 54,000 | -7,441,095 | 通過 |
| 00701 | 2026-12-09 | 11,141 | 0 | -251,210 | 0 | -251,210 | 通過 |
| 00878 | 2026-12-09 | -563,765 | 0 | -21,731,883 | 1,000 | -21,732,883 | 通過 |
| 00918 | 2026-12-09 | -2,972,838 | 0 | -26,793,188 | 12,000 | -26,805,188 | 通過 |
| 00922 | 2026-12-09 | 1,151,000 | 0 | -472,097 | 2,000 | -474,097 | 通過 |
| 00929 | 2026-12-09 | -1,590,847 | 0 | -9,888,731 | -82,000 | -9,806,731 | 通過 |
| 2330 | 2026-12-09 | -3,792,683 | 151,149 | 110,371 | -69,900 | 180,271 | 通過 |
| 3481 | 2026-12-09 | -15,037,460 | -8,934 | -1,821,714 | -1,386,000 | -435,714 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-09 | 46.250 | 46.2600 | -0.022% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-09 | 28.200 | 28.1700 | +0.106% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-09 | 29.260 | 29.2000 | +0.205% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-09 | 32.820 | 32.9000 | -0.243% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-09 | 22.930 | 22.8900 | +0.175% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.016（2026-12-09）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-10 13:12:30 | 46.770 | 46.740 | 0.064% | 46.260 | **仍缺** |
| 00878 | 2026-12-10 13:12:30 | 28.520 | 28.480 | 0.140% | 28.170 | **仍缺** |
| 00918 | 2026-12-10 13:12:30 | 29.520 | 29.470 | 0.170% | 29.200 | **仍缺** |
| 00922 | 2026-12-10 13:12:30 | 33.240 | 33.320 | -0.240% | 32.900 | **仍缺** |
| 00929 | 2026-12-10 13:12:23 | 23.200 | 23.160 | 0.173% | 22.890 | **仍缺** |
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
| twse_stocks | ok | 2026-12-09 | 1398 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-09 | 7 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-09 | 1342 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261209&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-09 | 1323 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261209&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-09 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F09&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-09 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-09 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | ok | 2026-12-09 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 375 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-09 | 4504 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-09 | 4705 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-09 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
