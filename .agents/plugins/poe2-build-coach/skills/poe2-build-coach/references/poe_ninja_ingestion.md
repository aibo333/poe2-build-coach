# `poe.ninja` 角色資訊固化提取管線（5 步標準 SOP）

本文件固化從任意 `poe.ninja` PoE2 角色頁提取完整人物資訊（天賦盤點法、全身裝備、技能串法、Solved Exile 面板與分享連結）的標準流程。

## 設計原則
- **只從網頁抓 1 樣東西**：`poe.ninja` 角色頁的 PoB2 Base64 字串（`eN...`）。絕不用 `curl` 硬撞 `poe.ninja` HTML（會吃 Cloudflare `403` 且無公開角色 API），也絕不在網頁上逐一展開或截圖辨識天賦與裝備。
- **雙軌分流**：
  - **機械式結構資料**（昇華、關鍵天賦、主盤與武器組 I–III 核心天賦、章節獎勵、珠寶、全 19 部位裝備與詞綴、全部技能與輔助寶石）→ 一律由 `scripts/decode_pob2.py` 本地解碼 XML + `tree_1_0.json` 100% 無損產出。
  - **計算面板與分享連結**（DPS、Life、ES、EHP、Max Hit、四抗、三圍、`https://app.solvedexile.com/b/...`）→ 透過將同一份 PoB2 Code 單次注入 **Solved Exile** 取得。
- **遇驗證立即停損**：若遇到 Cloudflare 人類驗證 / CAPTCHA，立即停下回報並請使用者貼上 PoB2 Code，絕不反覆重試或嘗試繞過。

---

## 5 步標準流程

### Step 1｜取得 PoB2 Base64 Code（`eN...`）
依以下優先序執行：
1. **優先**：若本機個人 Chrome 已透過 `chrome-devtools` MCP 連線且目標分頁已開啟，直接在該分頁執行單行 JS：
   ```js
   () => [...document.querySelectorAll('input')]
     .map(i => i.value)
     .find(v => v && v.startsWith('eN') && v.length > 200)
   ```
2. **備援**：若 `chrome-devtools` 未連線，派發內建 `browser` subagent 開啟目標 `poe.ninja` URL 並執行同一行 JS 取出 `eN...`（同時接續執行 Step 2B 注入 Solved Exile）。
3. **停損**：若遇到 Cloudflare 驗證或頁面無法載入，立刻停手回報使用者，請使用者直接複製 `poe.ninja` 頁面上的 PoB Code 貼回。

### Step 2｜雙軌並行處理
- **Step 2A（本地程式無損解碼）**：將取出的 `eN...` 存成暫存檔，執行固化腳本：
  ```bash
  python3 "/Users/freddie/projects/personal/poe2-build-coach/.agents/plugins/poe2-build-coach/skills/poe2-build-coach/scripts/decode_pob2.py" \
    --code-file "<pob_code.txt>" \
    --title "<角色名稱>" \
    --ninja-url "<poe.ninja URL>" \
    --solvedexile-url "<Solved Exile 分享連結>" \
    --se-stats-json "<se_stats.json>" \
    --md-out "<輸出快照路徑.md>"
  ```
- **Step 2B（Solved Exile 單次注入）**：將同一份 `eN...` 注入 `https://app.solvedexile.com/poe2`（`Paste a build code` → `textarea[aria-label="PoB import code"]` → `Import as new build`），取得：
  1. **Solved Exile 分享連結**（`https://app.solvedexile.com/b/...`，內建 `.build` 匯出）
  2. **側邊欄實測面板摘要**（主技能 DPS、天賦點數、生命／ES／魔力／精魂、EHP、護甲／閃避、四抗、Max Hit、三圍）

### Step 3｜繁中官方譯名自動核對
- `decode_pob2.py` 自動讀取 `scripts/tw_terms_cache.json`；若遇到新詞條（裝備基底、傳奇、技能、輔助寶石、天賦核心節點、符文），自動批次查詢 `https://poe2db.tw/tw/` 並回寫快取，確保輸出 100% 符合「不出現裸英文遊戲專有名詞」規則。

### Step 4｜輸出標準化本地機械式快照
- 寫入 `runs/<run-dir>/snapshot-<YYYY-MM-DD>-<slug>.md`（純客觀數據＋Solved Exile 連結，預設**不做改動推理**）。
- 若使用者要求於本機個人 Chrome 檢視，直接以 `open -a "Google Chrome" "<https://app.solvedexile.com/b/...>"` 在個人 Chrome 開啟該 Solved Exile 分享頁。

### Step 5｜（選用）進入目標釐清與方案搭建
- 僅在使用者明確給出改動目標（一段文字或參考人物）後，才進入下游方案搭建：
  1. 先依已解碼的真實角色快照，使用 **`grilling`（`/grill-me`）** 逐題釐清本次 Build 的具體目標、保留／轉型範圍、可接受取捨與預算，精煉到可執行程度。
  2. 目標鎖定後，才基於已產出的 Solved Exile 分享頁實測候選改動（單部位或成套換裝）、執行 `交易（Trade）` 145 項權重測量、`天賦樹 → 節點評分` 與 `poe2-trade` 即時直購查價，杜絕未經驗算的紙上談兵廢案。
