# Workspace Agent Rules

## 1. Always Use Absolute Paths in User-Facing Command Lines

- Every command line given to the user in chat responses or documentation **must use absolute paths** (never relative paths such as `.\runs\...` or `./...`) so the user can run the command from any working directory without needing to `cd` first.
- On Windows PowerShell, quote absolute script paths and invoke them with the call operator `&`, for example:
  ```powershell
  & "C:\Users\User\Documents\projects\poe2-build-coach\runs\2026-12-conquerors-duelist-master-of-arms-ds\inject-build-planner.ps1"
  ```

## 2. Never Use Bare English In-Game Terms Without Traditional Chinese Translation

- In all chat responses, guides, planners, and documentation, **never** mention Path of Exile 2 in-game terms (skills, support gems, unique/base items, passive/ascendancy nodes, currency, runes, mechanics, modifiers, etc.) in English alone.
- Every in-game term **must** include its official Traditional Chinese translation (e.g., `中文名稱（English Name）` or `English Name（中文名稱）`).
- Use **`https://poe2db.tw/tw/`** (流亡2編年史繁中站) as the authoritative source for Traditional Chinese translations; verify any unfamiliar term against `poe2db.tw/tw/` instead of guessing or machine-translating.
- When exact English strings are required by technical syntax (e.g., PoE2 Trade API queries or `.build` JSON `id` fields), keep the technical field exact while still providing the Traditional Chinese translation in the surrounding prose, table, or labels.

## 3. Only Use Instant Buyout (`securable`) for All PoE2 Trade Queries & Links

- Every PoE2 Trade API query and generated PoE2 Trade search link **must** set `status: { option: "securable" }` (`Instant Buyout` / 僅限即時直購).
- **Never** use `"available"` (`Instant Buyout and In Person`), `"online"`, `"onlineleague"`, or `"any"`.

## 4. Strict PoE2 Trade Rate-Limit & Anti-Ban Discipline

- **Concurrency = 1（嚴禁並發）**：所有 `POST /api/trade2/search` 與 `GET /api/trade2/fetch` 請求**必須嚴格循序執行（Sequential `await`）**，絕不使用 `Promise.all` 並發送出。
- **強制請求間隔**：
  - 每次 `POST /search` 與對應 `GET /fetch` 之間至少間隔 **`1,000ms`**。
  - 相鄰兩次 `POST /search` 之間至少間隔 **`3,000ms`**（壓在官方帳號限額 `3:5:60` 的安全線以下）。
- **單批上限與冷卻**：單次腳本批次最多 **`4` 次搜尋**，且每分鐘總搜尋數不超過 **`10` 次**（遠低於 IP 限額 `15:60:120`）；連續兩批之間至少冷卻 **`15` 秒**。
- **遇 `429` 立即中止（Zero-Retry）**：只要任何一次回應為 `HTTP 429`，**必須立刻 `break` 中止整批後續請求**，讀取 `Retry-After` 並至少多等 `5` 秒後才可恢復，絕不連續撞牆。

## 5. Stage Passive Trees Use Solved Exile Links (Build Planner Ready) — Never Prose Walls or Duplicate Local `.build` Files

- **Solved Exile 連結即為單一真實來源（Build Planner Ready）**：Solved Exile 每個分享連結（`https://app.solvedexile.com/b/...`）皆內建「**分享 → 下載 `.build` / 複製檔案內容**」，隨時可一鍵匯出官方相容的遊戲內 Build Planner 檔案（含武器組分流、昇華、裝備與技能 ID）。
- **禁止用大段敘述取代天賦盤**：指南與網頁的「天賦樹」區塊應直接按各階段／小節提供對應的 **Solved Exile 連結**讓使用者照抄，只保留極簡關鍵動作，不要寫成冗長文字說明。
- **不另行生成或維護本機 `.build` 靜態檔**：除非使用者明確要求，否則不額外產出或堆積本機 `.build` 檔案；所有核准產出直接同步提交並推送至 remote repo（及 `dist/` 公開發佈區）。
- **原始參考文件集中收納於附錄**：原始外部連結（如 `poe.ninja` 熱力圖、B 站影片、騰訊文檔原稿）一律收進「附錄／參考文件」區，不混入提煉後的實戰指引頁面。

## 6. Tool-First Data Acquisition & Solved Exile Build-Code Workflow (No Brute-Force Browser / Vision)

- **優先透過 Build Planner / PoB2 Code 注入 Solved Exile 再匯出或分析**：抓取角色資訊（天賦盤、裝備、技能、數值面板）時，優先透過程式化 API 取得 PoB2 / Build Planner Code，或將其注入 **Solved Exile** 後進行結構化匯出（分享連結 / `.build` / 數值面板）與資料分析，不要手刻解析或硬幹。
- **善用結構化工具與 API，禁止預設依賴 Computer Use / 視覺辨識 / Chrome Remote Control**：能用 HTTP API、CLI 腳本或結構化編解碼（如 `poe.ninja` API、PoB2 Base64/zlib 解碼、Solved Exile 匯入/匯出介面）完成的作業，一律優先走程式化工具；切勿動輒開啟瀏覽器截圖、視覺辨識或用 Chrome Remote Control 逐一硬點。
- **遇大量重複 UI 操作時先停下詢問使用者**：若遇到沒有現成 API、可能需要大量重複操作瀏覽器／視覺辨識／遙控點擊的場景，**必須先停下來詢問使用者是否有更好的做法或替代來源**，不可自行硬幹。
