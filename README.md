# 台股公開行情自動蒐集與查證（部署版 v0.1）

**這是一份能執行、能保存失敗紀錄、能自動重試的公開行情資料底稿專案，不是已經接好全部資料的交易系統。**

核心原則：**不能從來源證實日期與數值，就不能寫成已核實。**

## 目前做到哪裡

| 模組 | 已實作 | 品質界線 |
|---|---|---|
| TWSE 上市股票與 ETF 收盤 | 是 | 對應正式資料交易日、代號、收盤價逐欄查證 |
| TWSE 加權、總成交額 | 是 | 以 FMTQIK 正式日期資料驗證 |
| TWSE 法人與融資 | 原始資料抓取與留證 | 部分統計口徑仍需依實際回傳結構補寫驗算，不會假裝已完成 |
| TAIFEX 台指期日夜盤 | 是 | 交易日期、合約月、時段、開高低收；**夜盤實際結束時刻仍需官方行事曆證明** |
| TAIFEX P/C、三大法人 | 原始資料抓取與留證 | 部分欄位只記原始值或 schema，數值未驗證不會寫已完整 |
| TPEx | 先行串接候選端點 | 需要在實際可連線環境核驗欄位/正式端點 |
| 美股/TSM/NVDA/EWT | Stooq 次級來源 | 不假冒官方，須再用獨立來源交叉驗證才能決策 |
| 5 檔 ETF 正式 NAV | **尚未完成自動解析** | 正式與估計 NAV 嚴格分離；不自動編造淨值或折溢價 |
| 紀念品 103 檔風險公告 | **不在此版** | 既有 ChatGPT 23:00 盤後排程負責，不混入盤前 |

### 核心輸出

- `data/latest.json`：機器讀取的數據、日期、來源、錯誤、缺口及驗收狀態。
- `data/latest.md`：人與 AI 可以直接閱讀的、每項具出處的公開行情資料底稿。
- `data/history/YYYY-MM-DD_HHMMSS.json`：每次執行保留紀錄，不把上一筆成功資料偷偷當成最新。
- GitHub Actions 執行紀錄（`Actions`）：連線、測試、錯誤及下載的快照檔案。

**注意**：程式遇到 HTML 偽裝為 JSON、HTTP 200 但沒有日期、資料過期、開高低收矛盾，都會留下問題紀錄；抓取完成不等於每個 P0 市場指標已經完成核實。`readiness=partial` 是刻意保留的安全標示。

## 一、一次性 GitHub 部署操作（不需證券帳密）

1. 開啟 [GitHub](https://github.com/)，登入或申請免費帳號。
2. 建立一個 **Public**（公開）的新儲存庫，建議名稱 `tw-market-evidence`。這個專案只存公開行情；**不要在這個儲存庫放自己的持股、帳戶資料、身分證、現金或密碼**。
3. 將本 ZIP 解壓縮。在儲存庫選擇 `Add file` → `Upload files`，把解壓後的專案檔案與資料夾上傳並 Commit。請確認 GitHub 網頁上真的存在 `collector.py`、`tests/test_collector.py` 及 **`.github/workflows/update-market.yml`**。若隱藏資料夾 `.github` 沒有上傳，請在 `Add file` → `Create new file` 建立名為 `.github/workflows/update-market.yml` 的檔案，貼入 ZIP 中同名檔案內容。
4. 到儲存庫 `Settings` → `Actions` → `General`，確認 Actions 可執行；`Workflow permissions` 選擇 **Read and write permissions**（因程式要將公開行情結果 commit 回 repo）。GitHub 可能要求啟用 workflows。
5. 開啟 `Actions` → `Taiwan public market evidence collector` → `Run workflow`，手動觸發第一次收集。完成後開啟儲存庫中的 `data/latest.md`，確認各來源狀態；若紅字或錯誤，這就是環境/來源需要修復的實際證據，不要把它當成行情已取得。
6. 複製以下網址，把 `GITHUB帳號` 與 repo 名稱換成你的值，再把完整網址傳給 ChatGPT：

   - 人可讀：`https://raw.githubusercontent.com/GITHUB帳號/tw-market-evidence/main/data/latest.md`
   - 機器讀取：`https://raw.githubusercontent.com/GITHUB帳號/tw-market-evidence/main/data/latest.json`

收到你的**實際網址**後，才可將它寫進既有 07:30 盤前與 23:00 盤後排程的來源優先級；絕不能猜你的 GitHub 使用者名稱或宣稱已串接。保留官方來源當次覆核，不能只看資料倉庫而不查最新公告。

## 二、排程時刻（GitHub Actions，UTC）

| 台北時間 | 用途 | GitHub 排程（UTC） |
|---|---|---|
| 週一至週五 06:30 | 盤前資料底稿（夜盤已結束） | UTC 前一天 22:30（週日至週四） |
| 週一至週五 16:00 | 當日現貨/法人初步核實 | UTC 08:00 |
| 週一至週五 22:30 | 盤後正式資料再驗與次日交接 | UTC 14:30 |

GitHub 的排程**可能延遲、被停用或因配額中斷**；不是精確即時服務。原 ChatGPT 07:30/23:00 研究排程仍然各自獨立運作，資料程式不會自行修改 ChatGPT 排程。

## 三、目前資料來源

- [證交所 OpenAPI](https://openapi.twse.com.tw/)：`STOCK_DAY_ALL`、`FMTQIK`、`T86`、`MI_MARGN`。
- [期交所 OpenAPI](https://openapi.taifex.com.tw/)：`DailyMarketReportFut`、`PutCallRatio`、期貨法人明細。
- [櫃買 OpenAPI](https://www.tpex.org.tw/openapi/)：暫時保留候選資料入口，首次實跑確認欄位。
- [公開資訊觀測站的每日基金淨值](https://mops.twse.com.tw/mops/web/t78sb35)、[國泰投信](https://www.cathaysite.com.tw/)、[大華銀投信](https://www.uobam.com.tw/)、[元大投信](https://www.yuantaetfs.com/)、[復華投信](https://www.fhtrust.com.tw/)：本版先提供**官方覆核網址**，正式 NAV 取得的可靠自動化介面仍需驗證後擴充。
- [Stooq](https://stooq.com/)：美股/ADR/ETF次級歷史行情，不是官方權威數據。

**境外 GitHub 執行主機可能受到台灣金融網站 IP/內容型態限制**，特別是期交所；首次 GitHub 執行須以`data/latest.md`和 `Actions` 訊息決定是否轉向台灣本機排程或可合法使用的受信任台灣主機。不要以繞過網站存取控制的方式取得資料。

## 四、本機測試（Windows / macOS）

安裝 Python 3.11+，在專案根目錄執行：

```bash
python -m unittest discover -s tests -v
python collector.py --out data
```

Windows 可雙擊 `run_windows.cmd`。這將實際連接公開網站並在 `data/` 下建立報表；此容器環境無外網 DNS，因此目前只完成 **離線資料格式與驗算測試**，還沒完成真實官方網站線上端到端測試。第一次 GitHub Actions 成功下載實際資料前，不能說「全部資料取得已解決」。

## 五、下一階段必須補齊

1. **五 ETF 正式 NAV 解析及同日精確配對**（逐家投信/MOPS，含日期、淨值類別）；未完成前禁止稱完整驗收。
2. **T86/MI_MARGN/TPEx/期交所 P/C 的實際官方欄位映射與單位驗證**；GitHub 首次產出的回應結構會決定正確的解析方法。
3. **官方資料取數的跨來源備援與美股獨立來源**；部分資料若需付費授權則明確辨識。
4. **固定可用的公開資料 URL 供 ChatGPT 報告引用**，不得暴露個人資產。

不建議在上述正式 NAV 與法人期權缺口補齊前，宣稱已建成完整 P0 盤前研究資料平台。
