# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-22T11:50:23.703309+08:00
資料完整性：**partial**；來源基本日期/連線檢查 18/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：39,520.69，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 45.92 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.28 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.27 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 28.10 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.83 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.25 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,195.00 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 32.45 TWD，資料日 2026-12-21；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202701：開39575.0／高39965.0／低39056.0／收39873.0，資料歸屬日 2026-12-21（夜盤結束時刻未獨立證實）；來源：https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F21&commodity_id=TX&MarketCode=0
- dow：49799.828125，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：79.13999938964844，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：25017.283203125，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27897.916015625，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：141.44000244140625，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：10125.6162109375，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7349.16015625，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：358.0400085449219，資料日 2026-12-21，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：90.04%；計算值 90.04%；日期2026-12-21；來源 https://www.taifex.com.tw/cht/3/pcRatio
- 未平倉量P/C：56.04%；計算值 56.04%；日期2026-12-21；來源 https://www.taifex.com.tw/cht/3/pcRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-21 外資台股期貨淨未平倉：-107,488口（多 3,546，空 111,034），來源 https://www.taifex.com.tw/cht/3/futContractsDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-21 | 2,137,332 | 175,000 | -7,927,329 | 978,000 | -8,905,329 | 通過 |
| 00701 | 2026-12-21 | -34,748 | 0 | -188,732 | 0 | -188,732 | 通過 |
| 00878 | 2026-12-21 | 2,871,288 | -300,000 | -8,694,380 | 322,000 | -9,016,380 | 通過 |
| 00918 | 2026-12-21 | 4,331,004 | 0 | -1,375,996 | 16,000 | -1,391,996 | 通過 |
| 00922 | 2026-12-21 | -289,000 | 0 | 1,481,305 | 0 | 1,481,305 | 通過 |
| 00929 | 2026-12-21 | 4,284,721 | 0 | 2,074,403 | -38,000 | 2,112,403 | 通過 |
| 2330 | 2026-12-21 | 6,388,746 | 583,365 | 1,972,371 | 1,086,500 | 885,871 | 通過 |
| 3481 | 2026-12-21 | 17,734,597 | 56,984 | 3,288,226 | 2,573,668 | 714,558 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-21 | 45.920 | 45.6700 | +0.547% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-21 | 28.270 | 28.1800 | +0.319% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-21 | 28.100 | 28.0200 | +0.286% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-21 | 33.830 | 33.7800 | +0.148% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-21 | 23.250 | 23.2500 | +0.000% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：33.032（2026-12-21）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-22 11:50:15 | 45.720 | 45.620 | 0.219% | 45.670 | **仍缺** |
| 00878 | 2026-12-22 11:50:30 | 28.220 | 28.150 | 0.249% | 28.180 | **仍缺** |
| 00918 | 2026-12-22 11:50:15 | 28.100 | 28.050 | 0.178% | 28.020 | **仍缺** |
| 00922 | 2026-12-22 11:50:30 | 33.350 | 33.260 | 0.271% | 33.780 | **仍缺** |
| 00929 | 2026-12-22 11:50:33 | 23.520 | 23.520 | 0.000% | 23.250 | **仍缺** |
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
| twse_stocks | ok | 2026-12-21 | 1405 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-21 | 15 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-21 | 1360 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261221&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-21 | 1323 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261221&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-21 | 6 | https://www.taifex.com.tw/cht/3/futDailyMarketReport?queryDate=2026%2F12%2F21&commodity_id=TX&MarketCode=0 |
| taifex_put_call | ok | 2026-12-21 | 1 | https://www.taifex.com.tw/cht/3/pcRatio |
| taifex_institutional | ok | 2026-12-21 | 1 | https://www.taifex.com.tw/cht/3/futContractsDate |
| tpex_stocks | error | 未證實 | 0 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 375 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-21 | 4499 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-21 | 4713 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-21 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
