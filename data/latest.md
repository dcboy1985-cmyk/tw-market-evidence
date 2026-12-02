# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-02T10:07:16.773544+08:00
資料完整性：**partial**；來源基本日期/連線檢查 17/17（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：41,540.04，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 48.96 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00701：收盤 38.86 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00878：收盤 29.97 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00918：收盤 30.64 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00922：收盤 35.58 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 00929：收盤 23.72 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 2330：收盤 2,280.00 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 3481：收盤 36.00 TWD，資料日 2026-12-01；來源：https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL
- 台指期 一般 202612：開41297.0／高42343.0／低40965.0／收41542.0，資料歸屬日 2026-12-01（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- 台指期 盤後 202612：開41305.0／高41489.0／低40906.0／收41130.0，資料歸屬日 2026-12-01（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- dow：50935.328125，資料日 2026-12-01，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：90.91000366210938，資料日 2026-11-30，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24800.046875，資料日 2026-12-01，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27523.767578125，資料日 2026-12-01，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：152.5500030517578，資料日 2026-11-30，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9883.185546875，資料日 2026-12-01，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7404.2001953125，資料日 2026-12-01，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：365.3699951171875，資料日 2026-11-30，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：115.84%；計算值 115.84%；日期2026-12-01；來源 https://openapi.taifex.com.tw/v1/PutCallRatio
- 未平倉量P/C：72.42%；計算值 72.42%；日期2026-12-01；來源 https://openapi.taifex.com.tw/v1/PutCallRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-01 外資台股期貨淨未平倉：-110,584口（多 8,143，空 118,727），來源 https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-01 | -2,326,882 | 3,323,000 | -4,949,322 | 359,000 | -5,308,322 | 通過 |
| 00701 | 2026-12-01 | 62,152 | 0 | -502,289 | 0 | -502,289 | 通過 |
| 00878 | 2026-12-01 | -3,577,387 | 0 | -9,568,355 | 368,000 | -9,936,355 | 通過 |
| 00918 | 2026-12-01 | -1,348,990 | 0 | -36,289,006 | -105,976 | -36,183,030 | 通過 |
| 00922 | 2026-12-01 | -1,652,000 | 0 | 1,744,888 | 0 | 1,744,888 | 通過 |
| 00929 | 2026-12-01 | -1,032,458 | 0 | -1,422,095 | 20,000 | -1,442,095 | 通過 |
| 2330 | 2026-12-01 | -1,149,375 | -490,787 | 186,658 | 150,754 | 35,904 | 通過 |
| 3481 | 2026-12-01 | -13,097,845 | 4,893,924 | 1,723,062 | 46,000 | 1,677,062 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-02 10:07:00 | 48.960 | 48.880 | 0.164% | 48.740 | **仍缺** |
| 00878 | 2026-12-02 10:07:00 | 29.980 | 29.920 | 0.201% | 29.900 | **仍缺** |
| 00918 | 2026-12-02 10:07:01 | 30.720 | 30.580 | 0.458% | 30.620 | **仍缺** |
| 00922 | 2026-12-02 10:07:00 | 35.740 | 35.900 | -0.446% | 35.550 | **仍缺** |
| 00929 | 2026-12-02 10:07:01 | 23.720 | 23.700 | 0.084% | 23.650 | **仍缺** |
來源：https://mis.twse.com.tw/stock/data/all_etf.txt。欄位 f 是**估計淨值**；h 是**上一營業日淨值**，並非該顯示日期的正式NAV。

## ETF正式NAV及折溢價

本版已加入交易所MIS的**盤中估計淨值與上一營業日NAV**辨識；**同日正式NAV解析器仍待完成，正式NAV為0/5，不計算正式收盤折溢價**。以下僅為官網人工覆核入口。

- 00922: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00878: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00918: https://www.uobam.com.tw/fund/etf/estimate
- 0056: https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime
- 00929: https://www.fhtrust.com.tw/ETF/etf_data_value

## 未完成及來源錯誤（保留錯誤證據）


## 來源驗收清單

| 來源 | 狀態 | 原始資料日期 | 筆數 | 網址 |
|---|---|---|---:|---|
| twse_stocks | ok | 2026-12-01 | 1397 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-01 | 1 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-01 | 1357 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261201&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-01 | 1317 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261201&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-01 | 2235 | https://openapi.taifex.com.tw/v1/DailyMarketReportFut |
| taifex_put_call | ok | 2026-12-01 | 22 | https://openapi.taifex.com.tw/v1/PutCallRatio |
| taifex_institutional | ok | 2026-12-01 | 66 | https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate |
| tpex_stocks | ok | 2026-12-01 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 372 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| us_sp500 | ok | 2026-12-01 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-01 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-01 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-01 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-01 | 3 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-11-30 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-11-30 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-11-30 | 2 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
