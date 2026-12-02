# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-02T09:51:06.924406+08:00
資料完整性：**partial**；資料來源成功 16/16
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

## ETF正式NAV及折溢價

目前版本尚未建立經過實測驗證的五家投信正式NAV機器解析器，因此**不自動產生正式NAV數值或折溢價**。可使用下方官方查詢入口人工覆核，或在驗證新版解析器後接入。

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
