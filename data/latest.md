# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-09T08:55:49.039824+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：38,976.81，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 46.50 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.51 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 28.50 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 29.51 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 33.28 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.07 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,130.00 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 34.05 TWD，資料日 2026-12-08；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開38800.0／高39267.0／低38337.0／收39069.0，資料歸屬日 2026-12-08（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- 台指期 盤後 202612：開39041.0／高39391.0／低38326.0／收38534.0，資料歸屬日 2026-12-08（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- dow：50738.80078125，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：86.04000091552734，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24026.10546875，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：26691.376953125，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：129.86000061035156，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：8933.8232421875，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7257.080078125，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：337.6400146484375，資料日 2026-12-08，daily_close_candidate_secondary，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：95.05%；計算值 95.05%；日期2026-12-08；來源 https://openapi.taifex.com.tw/v1/PutCallRatio
- 未平倉量P/C：50.57%；計算值 50.57%；日期2026-12-08；來源 https://openapi.taifex.com.tw/v1/PutCallRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-08 外資台股期貨淨未平倉：-97,085口（多 10,551，空 107,636），來源 https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-08 | 7,800,003 | -11,850,000 | -11,999,175 | -1,070,000 | -10,929,175 | 通過 |
| 00701 | 2026-12-08 | -7,886 | 0 | -325,271 | 0 | -325,271 | 通過 |
| 00878 | 2026-12-08 | 2,421,754 | 0 | -17,694,231 | 10,000 | -17,704,231 | 通過 |
| 00918 | 2026-12-08 | -793,514 | 0 | -13,528,480 | 1,000 | -13,529,480 | 通過 |
| 00922 | 2026-12-08 | -877,780 | 0 | -2,146,539 | -23,000 | -2,123,539 | 通過 |
| 00929 | 2026-12-08 | 2,000,158 | 0 | -5,630,151 | -262,000 | -5,368,151 | 通過 |
| 2330 | 2026-12-08 | -11,325,997 | -184,421 | 911,035 | 169,941 | 741,094 | 通過 |
| 3481 | 2026-12-08 | 12,267,736 | 13,000 | 1,495,697 | 1,273,000 | 222,697 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-08 | 46.500 | 46.4700 | +0.065% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-08 | 28.500 | 28.4500 | +0.176% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-08 | 29.510 | 29.5000 | +0.034% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-08 | 33.280 | 33.2200 | +0.181% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-08 | 23.070 | 23.0200 | +0.217% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：32.979（2026-12-08）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-09 08:55:15 | 46.500 | 46.470 | 0.065% | 46.470 | **仍缺** |
| 00878 | 2026-12-09 08:55:22 | 28.500 | 28.440 | 0.211% | 28.450 | **仍缺** |
| 00918 | 2026-12-09 08:55:22 | 29.510 | 29.500 | 0.034% | 29.500 | **仍缺** |
| 00922 | 2026-12-09 08:55:23 | 33.280 | 33.220 | 0.181% | 33.220 | **仍缺** |
| 00929 | 2026-12-09 08:55:11 | 23.070 | 23.010 | 0.261% | 23.020 | **仍缺** |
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
| twse_stocks | ok | 2026-12-08 | 1396 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-08 | 6 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-08 | 1342 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261208&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-08 | 1320 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261208&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-08 | 2268 | https://openapi.taifex.com.tw/v1/DailyMarketReportFut |
| taifex_put_call | ok | 2026-12-08 | 22 | https://openapi.taifex.com.tw/v1/PutCallRatio |
| taifex_institutional | ok | 2026-12-08 | 66 | https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate |
| tpex_stocks | ok | 2026-12-08 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 374 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-08 | 4503 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-08 | 4704 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-08 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
