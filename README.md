# PoE2 Build Coach

以 **Antigravity Plugin（Skill + MCP）** 為核心的 **Path of Exile 2** 自動化拓荒與改裝教練框架。  
給定任意參考 `poe.ninja` 角色連結與你當前的角色進度，自動完成「**快照分階段攻略 → 角色健檢 → Solved Exile 傷害/生存試算 → PoE2 Trade 即時查價與 CP 值排序 → 三抗 75% 與 EHP 驗算**」閉環。

## 核心設計原則

1. **計算外包（Oracle-Driven）**：不手寫或記憶複雜的 PoE2 傷害／EHP 公式，所有 `% DPS` 與 `% EHP` 增幅統一委派給 **Solved Exile（`app.solvedexile.com/poe2`）** 計算。
2. **CP 值優先排序**：依 `CP Score = Solved Exile Δ% ÷ PoE2 Trade 即時成本（Chaos）` 由高到低排序，讓每一顆 Chaos 都花在最高邊際效益的部位。
3. **生存硬性防線**：每次換裝（含 `Artificer's Orb` 打洞＋高階符文 `+18%`）皆須精算驗證**火／冰／電 75% 滿抗**與健康 EHP，且嚴格壓在使用者預算內。
4. **同源免繞過查價**：透過 `chrome-devtools-mcp --autoConnect` 借用本機已登入 Chrome 分頁查詢 PoE2 Trade，不搶焦點、不繞過驗證，並回傳可點擊的直達搜尋連結。

---

## 儲存庫架構

```text
.
├── README.md
├── ROADMAP.md                                 # 演進路線圖（多幣別匯率校準、三層客觀生存防線等）
├── .github/
│   └── workflows/
│       └── deploy-pages.yml                   # GitHub Actions：僅發佈 ./dist 到 GitHub Pages
├── dist/                                      # 公開發佈區（只放決議對外釋出的靜態 HTML；其餘目錄不發佈）
│   ├── .nojekyll
│   ├── index.html                             # 公開入口頁
│   └── sigismund-omo-duelist.html             # 已發佈：決鬥者萬兵之主四線等級甘特圖
├── .agents/
│   └── plugins/
│       └── poe2-build-coach/              # 核心產品：Antigravity Plugin（Skill + MCP）
│           ├── plugin.json                # Plugin 描述檔
│           ├── mcp_config.json            # chrome-devtools-mcp (--autoConnect) 設定
│           ├── README.md                  # 環境啟用與 Chrome 遠端偵錯指南
│           └── skills/
│               ├── poe2-build-coach/      # 主流程 Skill（poe.ninja + Solved Exile + CP 排序）
│               │   ├── SKILL.md
│               │   └── references/solvedexile_workflow.md
│               └── poe2-trade/            # 底層查價 Skill（PoE2 Trade API + 詞綴 ID + 腳本）
│                   ├── SKILL.md
│                   └── references/{stat_ids.md, query_template.js}
└── runs/                                  # 實際執行的流派與角色案例紀錄（每次開季／換流派獨立一資料夾）
    └── 2026-12-conquerors-viper-bite-assassin/
        ├── guide.md                       # 參考 poe.ninja 快照生成的階段性 Build Planner
        └── SIgismund_OWO.md               # 角色健檢、CP 值採購排序、三抗 75% 與 EHP 精算
```

---

## 快速開始

1. **設定環境**：依照 [.agents/plugins/poe2-build-coach/README.md](./.agents/plugins/poe2-build-coach/README.md) 開啟 Chrome `chrome://inspect/#remote-debugging` 並啟用 `chrome-devtools` MCP。
2. **啟動一次 Build Coach Run**：直接對 Agent 提供：
   - 參考 `poe.ninja` 角色連結（＋選填 YouTube 攻略連結）
   - 你自己的 `poe.ninja` 角色連結
   - 當前通貨預算（例：`1D + 80C + 20EX`）
3. **產出與同步**：每次執行的指南與健檢報告會獨立存放在 `runs/<YYYY-MM>-<league>-<build>/` 並同步推送至本 Repo。

---

## 執行案例（Runs）

| 賽季／流派 | 階段性指南 | 角色健檢與 CP 值採購清單 |
| :--- | :--- | :--- |
| **2026-12 Conquerors of Wraeclast — 毒蛇噬咬毒刺客** | [guide.md](./runs/2026-12-conquerors-viper-bite-assassin/guide.md) | [SIgismund_OWO.md](./runs/2026-12-conquerors-viper-bite-assassin/SIgismund_OWO.md) |
| **2026-12 Conquerors of Wraeclast — 決鬥者斷罪驍騎（治倫・有資金加速重練）** | [guide.md](./runs/2026-12-conquerors-duelist-convict-knight-twink/guide.md) | *(待建立角色後補充)* |
| **2026-12 Conquerors of Wraeclast — 決鬥者萬兵之主（DS 低欸死・兩鍵過劇情＋首日系統整理）** | [guide.md](./runs/2026-12-conquerors-duelist-master-of-arms-ds/guide.md) | [twink-10c-planner.md](./runs/2026-12-conquerors-duelist-master-of-arms-ds/twink-10c-planner.md)（≤10C 拓荒配裝＋天賦／技能 Planner） |
| **2026-12 Conquerors of Wraeclast — 決鬥者萬兵之主（雙手錘形態・大地震擊＋鍛造之錘開荒至 T15）** | [guide.md](./runs/2026-12-conquerors-duelist-master-of-arms-mace/guide.md) | *(騰訊文檔摘錄指南，待建立角色後補充健檢)* |
| **2026-12 Conquerors of Wraeclast — 決鬥者萬兵之主（Master at Arms）・剔骨（Eviscerate）全螢幕清圖（CyclonDefinitiv）** | [guide.md](./runs/2026-12-conquerors-duelist-eviscerate-master-at-arms/guide.md) | [Sigismund_OmO.md](./runs/2026-12-conquerors-duelist-eviscerate-master-at-arms/Sigismund_OmO.md)（Lv 38 大錘穩推過渡 → Lv 66+ 標準時機無縫轉型剔骨一條龍手冊） |
