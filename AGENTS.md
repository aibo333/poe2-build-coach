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

## 3. Only Use Instant Buyout (`securable`) & Verify Sockets / Corruption / Identification for All PoE2 Trade Queries & Links

- Every PoE2 Trade API query and generated PoE2 Trade search link **must** set `status: { option: "securable" }` (`Instant Buyout` / 僅限即時直購).
- **Never** use `"available"` (`Instant Buyout and In Person`), `"online"`, `"onlineleague"`, or `"any"`.
- **Mandatory Sockets, Corruption & Identification Disclosure（查價必核對並揭露插槽數、是否已汙染與是否已鑑定）**：
  - 裝備的**插槽數量（`equipment_filters.filters.rune_sockets` / `sockets`）**、**是否已汙染（`misc_filters.filters.corrupted`）**與**是否已鑑定（`misc_filters.filters.identified`）**會劇烈影響真實成交價（例如：已汙染少孔殘次品 vs 未汙染可打孔塗油品 vs 瓦出額外插槽的滿孔品，價差可達數倍至數十倍）。
  - 凡進行裝備詢價、預算估算或列出市集價格時，**必須依實際需求分別篩選並明確標示每一件商品的「插槽數」、「未汙染／已汙染」與「已鑑定狀態」**；嚴禁拿低價已汙染少孔品或未鑑定商品充當正常可用／目標孔數裝備的價格來誤導預算。
- **Mandatory Live `total > 0` & Price-Floor Verification for Every Delivered Trade Link（所有給出的 PoE2 Trade 連結必先實測 `total > 0` 與前排價位，禁止盲發未驗證連結）**：
  - 嚴禁憑空手刻或壓縮 `H4sI...` PoE2 Trade 搜尋連結後未經測試就直接交付使用者（極易因門檻過高、前/後綴衝突或條件過多導致查到 `0` 筆，或因門檻過鬆導致前排全被 1–10D 雜裝洗版）。
  - 凡交付給使用者的每一條 PoE2 Trade（`securable`）連結，**事前皆須透過 `POST /api/trade2/search` 循序實測確認 `total > 0`**（嚴格遵守第 4 條限速規範），並抽查前排實際掛單價位與詞綴（依預算設定合理的 `equipment_filters`／`price` 區間），確保使用者點開即見真實可用現貨；若任一連結回傳 `0` 筆或 `400`，必須先調整條件並重測通過後才可交付。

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

## 7. Mandatory `poe2db.tw` & PoE2 Trade Cross-Check Before Any Gear Simulation or Feasibility Claim（配裝試運行必查詞綴庫與市集；前期規劃禁隨意宣稱可行）

- **嚴禁虛構不存在的裝備、珠寶或詞綴（Zero Fabricated Gear / Affixes）**：
  - Solved Exile 的物品貼上介面**不會驗證 PoE2 詞綴池合法性**（例如手寫帶火／冰／電抗性的 `綠寶石（Emerald）` 珠寶，Solved Exile 仍會照算並亮綠燈，實則該詞綴在 PoE2 根本不存在）。
  - 凡是放入 Solved Exile 進行配裝試運行（dry-run）或寫入配裝方案的裝備、珠寶、符文、觸媒與詞綴組合，**必須優先貼入真實 PoE2 Trade（`securable`）掛單**；若必須使用模擬配裝詞綴，**事前必須強制完成雙重複查**：
    1. **`poe2db.tw` 詞綴庫核實**：至 `https://poe2db.tw/tw/` 對應底材／物品分類頁確認每一條詞綴確實存在於該底材詞綴池、符合前／後綴上限、物品等級與數值區間。
    2. **PoE2 Trade（`securable`）實品與市價核實**：確認市場上確實存在可即時直購的同級貨源，且總價落在使用者預算內。
- **前期規劃階段嚴禁隨意宣稱 Build 可行（No Premature Feasibility Claims）**：
  - 在前期規劃、`/grill-me` 對齊、方向發想或尚未完成實品查價的試運行階段，**一律禁止宣稱**「此 Build 可行」「已驗證成型」「抗性／三圍已補滿」「預算內可達成」等結論性斷言。
  - 在所有關鍵槽位同時通過 **(1) `poe2db.tw` 詞綴池複查**、**(2) PoE2 Trade（`securable`）實品貨源與預算複查**、**(3) Solved Exile 實品零紅字驗算（三圍／抗性／精魂／DPS／EHP）** 之前，任何方案都**必須明確標註為 `【假設性草案／尚未通過詞綴庫與市集複查】`**，並逐項揭露尚未驗證的假設與缺口，防止失控誤導。
- **裝備與天賦盤必一體共構（Holistic Tree + Gear Co-Optimization — Never Split）**：
  - 天賦盤與裝備同為 Build 成立的核心支柱。進行 Build 轉型、可行性驗證或參考他人天賦盤時，**必須直接將天賦樹路線／核心天賦／過路點與裝備／符文／珠寶一體連動重構與驗算**，嚴禁「只換裝備不動天賦盤」或把天賦重構推給「以後升等再點」；亦不得再詢問使用者「要不要把天賦盤一起考慮」，直接聯動實測並給出同基準對照結果。

## 8. Default Ban on Catalysts for Budget / Low-Value Rings & Amulets（項鍊與戒指預設禁用催化劑）

- **項鍊與戒指預設禁用催化劑（Catalyst）**：催化劑（如 `適性催化劑 Adaptive Catalyst`、`血肉催化劑 Flesh Catalyst`、元素／混沌催化劑等）在 PoE2 單價偏高，**禁止在低價或過渡期項鍊／戒指上建議使用催化劑**（例如在 50C 的 `均衡之符（Astramentis）` 上花 20C+ 打 20 個催化劑極不划算）。
- 所有配裝模擬（Solved Exile）與採購規劃，**項鍊與戒指一律以「無催化劑（`CatalystQuality: 0`）」原始素質為基準計算**；除非該飾品已屬高價畢業裝且經使用者明確同意，否則絕不把催化劑納入規劃或成本中。

## 9. Ban Unsolicited Lateral ("Left-Hand-to-Right-Hand") Trades & Enforce Coupled-Slot Enumeration（禁未授權左手倒右手改動；強耦合槽位必聯動遍歷）

- **預設禁止「花錢卻只是左手倒右手」的改動**：除非使用者明確表示願意犧牲特定維度（例如明確接受降 EHP、降混抗、縮短存在範圍或降攻速手感來換取單體 DPS），否則**嚴禁將「拿核心生存／存在範圍／攻速手感去換微薄紙面增益」的裝備列為必買推薦**（例如：花 `10D` 換 `+3%` DPS 卻掉 `1.0m` 存在範圍與 `-6%` 攻速；或花 `4–25D` 換 `+10%` DPS 卻直接犧牲 `-9% ~ -19%` EHP）。
- **全維度損益強制揭露**：所有比較表與單件建議必須同時列明 `成本`、`Solved Exile 實測 ΔDPS`、`ΔEHP`、`抗性變化`、`攻速／手感`、`存在範圍（Presence AoE）`等 Build 關鍵機制指標與 `CP 值`；凡涉及維度交換的方案必須明確歸類為「**權衡取捨（Trade-off）**」，不可與「**零代價純增傷（Pure Upgrade）**」混為一談。
- **強耦合槽位禁止單槽臆斷（Coupled-Slot Cartesian Search）**：當多個槽位共同決定點傷／暴擊／爆傷／攻速等核心乘區（如僕從細杖 × 僕從手套 × 本人權杖）時，禁止單獨只看單一槽位數據就下結論；必須直接以真實 `securable` 市集實品在 Solved Exile 進行多槽全組合聯動遍歷，以帕累托前緣（Pareto Frontier）找出真正最優組合。

## 10. Mandatory Budget + Full-Spend CP Breakpoint Spectrum（給定預算必並陳精省方案與全額花完方案，顯露 CP 斷點）

- **禁止擅自停在低預算點結案**：當使用者提供明確預算上限（例如 `100D`）時，**嚴禁自行決定停在低花費區間（如 `20D`）並只以「留餘裕」帶過**，導致使用者無法判斷繼續花錢是否值得。
- **必須交付完整「精省（Budget）→ 全額用完（Full-Spend）」階梯曲線**：每次預算規劃都必須同時涵蓋：
  1. **零代價純升級／精省方案（Budget Tier）**：只納入不犧牲生存與核心機制的高 CP 純升級；
  2. **中段與全額花完方案（Mid → ~100% Budget Full-Spend Tiers）**：把預算一路配置到逼近上限，逐階列出 `總花費`、`累積 ΔDPS`、`邊際 ΔDPS`、`ΔEHP` 與 **`邊際 CP（邊際 Δ% ÷ 增量通貨）`**。
- **明確標出 CP 斷點與徒勞區間**：透過完整階梯直接證明在該預算範圍內「哪一階是真正 CP 斷點」、「再往上加碼究竟是質變還是邊際崩盤／左手倒右手」，讓使用者掌握全局再決定要停在哪一階或留錢轉型。

## 11. Solved Exile Data Hygiene, 1:1 Calibration, Tooltip Multipliers & Weapon Socket Potential（計算機資料衛生、1:1 校準、截圖倍率核對與武器孔洞潛力紀律）

- **嚴禁手算硬補混充 Solved Exile 實測（Strict Source Labeling — No Hand-Fill Masquerading as Calcs）**：
  - 凡引用任何數值（DPS、暴擊率、半徑、攻速、秒回、精魂等），**必須明確標示來源**：`Solved Exile 直接讀值`、`遊戲實機面板／畫面` 或 `未驗證理論推估`。
  - 若 Solved Exile 並未直接輸出該欄位（例如 `傳承堅決（Enduring Legacy · Reservation）` 常駐戰旗光環半徑、精魂保留數、侍從生命回復速率等計算機已知盲區），**必須明確告知「計算機未顯示此欄，以遊戲實機為準」**，嚴禁用乘算公式手算硬填後包裝成 Solved Exile 驗證結論。
- **匯入／比較前必檢資料衛生與 1:1 實機校準（Data Hygiene & Ground-Truth Calibration Gate）**：
  - 讀取或修改任何 Solved Exile 連結（如 XML 內的 `<SquireSlot>`、武器組 I／II 切換與未裝備倉庫清單）前，**必先檢查侍從與本人的裝備槽位 ID 是否指向正確實品**，嚴禁拿空手、錯武器組或遺失 ID 導致的 `0 DPS`／`1% 命中` 誤判為計算機 Bug。
  - 當計算機結果與使用者遊戲實機體感出現落差時，**必須先以藏身處 `Unbuffed`（無臨時增益）模式做 1:1 實機校準**，確認核心數值吻合、釐清差異來源後才可繼續推論。
- **Alt 詳細截圖必核對品質與後綴放大倍率（Mandatory Quality / Suffix-Effect Multiplier Check）**：
  - 檢視遊戲內按住 Alt 的詳細詞綴截圖時，看到 `品質（召喚詞綴）（Quality (Minion Modifiers)）`（如 `+40%` → 實裝倍率 `×1.4`）或珠寶 `後綴效果增加（increased Effect of Suffixes）`（如 `+58%` → 實裝倍率 `×1.58`），**必須核對截圖內括號區間是否為未乘算原始值**，並明確列出「原始值 → 乘算後實裝值」，嚴禁漏乘導致低估裝備素質。
- **武器比較必計入插槽符文潛力並拆穿高面板陷阱（Weapon Socket Potential & Tooltip-Trap Check）**：
  - 評估 1 孔與 2 孔武器（如 `新月匕首（Crescent Dagger）`、`儀式匕首（Ritual Dagger）`、權杖）時，**必須同時評估可用插槽鑲嵌實戰符文的增傷潛力**（例如 `奉承魔偶（Idol of the Sycophant）` 額外 `20%` 隨機元素傷害、武器鑲嵌 `5%` 額外全元素傷害等不會直接反映在武器基礎面板 DPS 的乘區）。
  - 必須主動揭露「1 孔已被 `+1 後綴詞綴上限` 或混傷／點傷符文佔死、看似高面板卻無鑲嵌空間」的陷阱裝，禁止只看武器表面 eDPS 推薦。
- **PoE2 Trade 連結必由 API 原字輸出（Verbatim Verified Links Only）**：
  - 交付給使用者的每一條 PoE2 Trade 連結都必須直接原字取自當次 `POST /api/trade2/search` 實測回傳之 `id`，**嚴禁憑記憶手貼、沿用舊雜湊或跨部位誤貼重複連結**。



