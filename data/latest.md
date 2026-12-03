# 台股公開行情查證快照（機器生成，非交易建議）

產生時間（台北）：2026-12-03T23:36:17.165930+08:00
資料完整性：**partial**；來源基本日期/連線檢查 19/19（不等於P0驗收）
> 這是行情證據底稿，不是完整盤前研究。任何缺口都不能視為0或正常。

## 正式已核實的欄位（以實際資料日期為準）

- 加權指數：41,252.01，資料日 2026-12-02；來源：https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK
- 0056：收盤 48.99 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 00701：收盤 38.88 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 00878：收盤 29.77 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 00918：收盤 30.66 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 00922：收盤 35.90 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 00929：收盤 23.86 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 2330：收盤 2,315.00 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 3481：收盤 37.00 TWD，資料日 2026-12-03；來源：https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json
- 台指期 一般 202612：開42200.0／高42541.0／低41004.0／收41159.0，資料歸屬日 2026-12-02（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- 台指期 盤後 202612：開41538.0／高42281.0／低41373.0／收42279.0，資料歸屬日 2026-12-02（夜盤結束時刻未獨立證實）；來源：https://openapi.taifex.com.tw/v1/DailyMarketReportFut
- dow：51005.44921875，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- ewt：92.98999786376953，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq：24676.361328125，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nasdaq100：27500.650390625，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- nvidia：148.77999877929688，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sox：9869.2841796875，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- sp500：7378.259765625，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）
- tsm_adr：376.20001220703125，資料日 2026-12-03，intraday_not_final，Yahoo Finance secondary, undocumented API（非官方，需交叉驗證）

## 期交所Put/Call比率（成交量與未平倉量分開）

- 成交量P/C：97.32%；計算值 97.32%；日期2026-12-02；來源 https://openapi.taifex.com.tw/v1/PutCallRatio
- 未平倉量P/C：57.11%；計算值 57.11%；日期2026-12-02；來源 https://openapi.taifex.com.tw/v1/PutCallRatio

## 台指期外資及陸資未平倉（口數）

- 2026-12-02 外資台股期貨淨未平倉：-108,075口（多 7,260，空 115,335），來源 https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate；不能等同單月口數或現貨買賣超。

## 關注股票與ETF T86 法人逐檔買賣超

| 代碼 | 日期 | 外陸資(不含外資自營商)股 | 投信股 | 自營商股 | 自營自行股 | 自營避險股 | 核對 |
|---|---|---:|---:|---:|---:|---:|---|
| 0056 | 2026-12-03 | 2,368,600 | 0 | -2,014,240 | 324,000 | -2,338,240 | 通過 |
| 00701 | 2026-12-03 | -2,980 | 0 | -312,247 | 0 | -312,247 | 通過 |
| 00878 | 2026-12-03 | 4,166,991 | 0 | -13,151,166 | 344,000 | -13,495,166 | 通過 |
| 00918 | 2026-12-03 | -6,591,805 | 0 | -15,399,924 | 13,000 | -15,412,924 | 通過 |
| 00922 | 2026-12-03 | 509,000 | 0 | -13,258 | 4,462 | -17,720 | 通過 |
| 00929 | 2026-12-03 | 1,221,576 | 0 | -3,520,316 | -49,000 | -3,471,316 | 通過 |
| 2330 | 2026-12-03 | -655,827 | -444,234 | 58,750 | 41,000 | 17,750 | 通過 |
| 3481 | 2026-12-03 | 9,298,751 | -30,000 | 3,179,161 | 2,456,000 | 723,161 | 通過 |
單位為「股」，**不是億元**；不能用收盤價乘淨股數冒充三大法人當日買賣超金額。

## 五檔ETF正式NAV與同日收盤折溢價（政府公開資料）

| ETF | NAV日期 | 收盤價 | 正式淨值 | 正式折溢價 | 原始網址 |
|---|---|---:|---:|---:|---|
| 0056 | 2026-12-03 | 48.990 | 49.0400 | -0.102% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00878 | 2026-12-03 | 29.770 | 29.7400 | +0.101% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00918 | 2026-12-03 | 30.660 | 30.6600 | +0.000% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00922 | 2026-12-03 | 35.900 | 35.9500 | -0.139% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| 00929 | 2026-12-03 | 23.860 | 23.8700 | -0.042% | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |

央行銀行間USD/TWD收盤：32.946（2026-12-03）

## 五ETF證交所MIS估計淨值（與正式NAV不同）

| ETF | 顯示日期/時間 | 市價/揭露價 | 盤中估計淨值 | 估計折溢價 | 前一營業日NAV數值（日期未證明） | 同日正式NAV |
|---|---|---:|---:|---:|---:|---|
| 0056 | 2026-12-03 13:31:00 | 48.990 | 49.040 | -0.102% | 48.080 | **仍缺** |
| 00878 | 2026-12-03 16:59:58 | 29.770 | 29.740 | 0.101% | 29.530 | **仍缺** |
| 00918 | 2026-12-03 16:59:52 | 30.660 | 30.660 | 0.000% | 30.370 | **仍缺** |
| 00922 | 2026-12-03 16:59:58 | 35.900 | 35.940 | -0.111% | 35.260 | **仍缺** |
| 00929 | 2026-12-03 16:59:53 | 23.860 | 23.870 | -0.042% | 23.340 | **仍缺** |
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
| twse_stocks | ok | 2026-12-03 | 1683 | https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX?date=20261203&type=ALLBUT0999&response=json |
| twse_index | ok | 2026-12-02 | 2 | https://openapi.twse.com.tw/v1/exchangeReport/FMTQIK |
| twse_institutional | ok | 2026-12-03 | 1349 | https://www.twse.com.tw/rwd/zh/fund/T86?date=20261203&selectType=ALLBUT0999&response=json |
| twse_margin | ok | 2026-12-03 | 1318 | https://www.twse.com.tw/rwd/zh/marginTrading/MI_MARGN?date=20261203&selectType=ALL&response=json |
| taifex_futures | ok | 2026-12-02 | 2234 | https://openapi.taifex.com.tw/v1/DailyMarketReportFut |
| taifex_put_call | ok | 2026-12-02 | 23 | https://openapi.taifex.com.tw/v1/PutCallRatio |
| taifex_institutional | ok | 2026-12-02 | 66 | https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate |
| tpex_stocks | ok | 2026-12-03 | 1023 | https://www.tpex.org.tw/openapi/v1/tpex_mainboard_quotes |
| twse_mis_etf | ok | 未證實 | 363 | https://mis.twse.com.tw/stock/data/all_etf.txt |
| sitca_formal_nav | ok | 2026-12-03 | 4504 | https://www.sitca.org.tw/MemberK0000/F/03/nav.csv |
| cbc_usd_twd | ok | 2026-12-03 | 4701 | https://cpx.cbc.gov.tw/api/OpenData/FTDOpenData_Day |
| us_sp500 | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1d&range=7d |
| us_nasdaq | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EIXIC?interval=1d&range=7d |
| us_dow | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5EDJI?interval=1d&range=7d |
| us_nasdaq100 | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5ENDX?interval=1d&range=7d |
| us_sox | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?interval=1d&range=7d |
| us_tsm_adr | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/TSM?interval=1d&range=7d |
| us_nvidia | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=7d |
| us_ewt | ok | 2026-12-03 | 4 | https://query1.finance.yahoo.com/v8/finance/chart/EWT?interval=1d&range=7d |

## 使用限制

- 本資料為公開市場行情，不含任何個人持股、券商帳號、現金或密碼。
- **同一來源HTTP 200不代表成功**；日期不明、HTML、超過時效或缺欄皆會標記。
- 期貨資料的`Date`可能是交易歸屬日；夜盤結束時刻不可由歸屬日直接推斷。
- 完整盤前研究須另外查全球消息與政策並依使用者的投資天條判斷。
