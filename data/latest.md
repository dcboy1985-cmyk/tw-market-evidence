# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-02T09:25:14.969670+08:00
資料完整性：**partial**；資料來源成功 3/16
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

## ETF正式NAV及折溢價

目前版本尚未建立經過實測驗證的五家投信正式NAV機器解析器，因此**不自動產生正式NAV數值或折溢價**。可使用下方官方查詢入口人工覆核，或在驗證新版解析器後接入。

- 00922: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00878: https://www.cathaysite.com.tw/ETF/estimate?ETFTypeId=01&keyword=
- 00918: https://www.uobam.com.tw/fund/etf/estimate
- 0056: https://www.yuantaetfs.com/tradeInfo/comparison/0056/realtime
- 00929: https://www.fhtrust.com.tw/ETF/etf_data_value

## 未完成及來源錯誤（保留錯誤證據）

- twse_institutional: error，html_instead_of_api_data；https://openapi.twse.com.tw/v1/exchangeReport/T86
- twse_margin: unverified_date，date_not_proven_in_response；https://openapi.twse.com.tw/v1/exchangeReport/MI_MARGN
- taifex_futures: error，HTTPError: HTTP Error 403: Forbidden；https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- taifex_put_call: error，HTTPError: HTTP Error 403: Forbidden；https://openapi.taifex.com.tw/v1/PutCallRatio
- taifex_institutional: error，HTTPError: HTTP Error 403: Forbidden；https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate
- stooq_sp500: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=%5Espx&d1=20261123&d2=20261202&i=d
- stooq_nasdaq: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=%5Endq&d1=20261123&d2=20261202&i=d
- stooq_dow: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=%5Edji&d1=20261123&d2=20261202&i=d
- stooq_nasdaq100: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=%5Endx&d1=20261123&d2=20261202&i=d
- stooq_sox: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=%5Esox&d1=20261123&d2=20261202&i=d
- stooq_tsm_adr: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=tsm.us&d1=20261123&d2=20261202&i=d
- stooq_nvidia: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=nvda.us&d1=20261123&d2=20261202&i=d
- stooq_ewt: error，html_instead_of_api_data；https://stooq.com/q/d/l/?s=ewt.us&d1=20261123&d2=20261202&i=d

## 來源驗收清單

| 來源 | 狀態 | 原始資料日期 | 筆數 | 網址 |
|---|---|---|---:|---|
| twse_stocks | ok | 2026-12-01 | 1397 | https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL |
| twse_index | ok | 2026-12-01 | 1 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | error | 未證實 | 0 | https://openapi.twse.com.tw/v1/exchangeReport/T86 |
| twse_margin | unverified_date | 未證實 | 1314 | https://openapi.twse.com.tw/v1/exchangeReport/MI_MARGN |
| taifex_futures | error | 未證實 | 0 | https://openapi.taifex.com.tw/v1/DailyMarketReportFut |
| taifex_put_call | error | 未證實 | 0 | https://openapi.taifex.com.tw/v1/PutCallRatio |
| taifex_institutional | error | 未證實 | 0 | https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate |
| tpex_stocks | ok | 2026-12-01 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| stooq_sp500 | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=%5Espx&d1=20261123&d2=20261202&i=d |
| stooq_nasdaq | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=%5Endq&d1=20261123&d2=20261202&i=d |
| stooq_dow | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=%5Edji&d1=20261123&d2=20261202&i=d |
| stooq_nasdaq100 | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=%5Endx&d1=20261123&d2=20261202&i=d |
| stooq_sox | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=%5Esox&d1=20261123&d2=20261202&i=d |
| stooq_tsm_adr | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=tsm.us&d1=20261123&d2=20261202&i=d |
| stooq_nvidia | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=nvda.us&d1=20261123&d2=20261202&i=d |
| stooq_ewt | error | 未證實 | 0 | https://stooq.com/q/d/l/?s=ewt.us&d1=20261123&d2=20261202&i=d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
