# PoE2 Build Coach & Trade Plugin（Skill + MCP）

將完整的 PoE2 抄作業、健檢、優化與查價工作流封裝為標準 Antigravity Plugin：

- **`poe2-build-coach` Skill**：輸入任一 `poe.ninja` 參考角色連結 → 拆解各時段 Time Machine 快照產出階段性 Build Planner → 健檢使用者當前角色 → 透過 **Solved Exile（`app.solvedexile.com/poe2`）** 測量 145 項詞綴權重與天賦節點評分，排出**提升由高到低**的改裝順序 → 串接 `poe2-trade` 驗證實價、三抗 75% 與 EHP。
- **`poe2-trade` Skill**：透過本機已登入 Chrome 分頁同源呼叫 PoE2 Trade API，查詢稀有／傳奇／符文即時最低掛單並產生直達搜尋連結。
- **`mcp_config.json`**：整合 `chrome-devtools-mcp --autoConnect` 連線本機 Chrome。

## 為什麼透過 `chrome-devtools-mcp`（`--autoConnect`）？
直接從終端機或無頭爬蟲呼叫 `pathofexile.com/api/trade2/...` 會被 Cloudflare 403 與登入驗證阻擋。透過 `--autoConnect` 連線到使用者**本機已開啟且已登入 PoE2 Trade 的 Chrome 分頁**，即可在背景同源呼叫官方 Trade API，不搶焦點、不繞過驗證，並回傳可點擊的直達搜尋連結。

## 啟用步驟

1. **開啟 Chrome 遠端偵錯**：
   - 在本機 Chrome 網址列開啟 `chrome://inspect/#remote-debugging`，開啟 Remote Debugging 開關。
   - 在 Chrome 中開好一個已登入的 PoE2 Trade 分頁（例如 `https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast`）。
2. **啟用 MCP Server**：
   - 本 Plugin 的 `mcp_config.json` 預設使用 `npx -y chrome-devtools-mcp@latest --autoConnect`。
   - **macOS `nvm` 使用者注意**：若 GUI 應用程式抓不到 `nvm` 路徑，請將全域 `~/.gemini/config/mcp_config.json` 中的 `command` 改為 `which npx` 的絕對路徑，並在 `env.PATH` 補上 Node bin 目錄。
   - 若本機已全域安裝 `chrome-devtools` MCP，直接沿用即可（避免重複開啟兩個相同的 server）。
3. **全域安裝（選用）**：
   - 本目錄位於 `.agents/plugins/poe2-build-coach/`，在目前工作區會自動探索。若想跨專案使用，可將此資料夾複製到 `~/.gemini/config/plugins/poe2-build-coach`。
