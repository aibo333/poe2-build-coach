# Solved Exile (`app.solvedexile.com/poe2`) Automation & Upgrade-Ranking Workflow

Solved Exile is a web-native PoE2 build planner and optimizer with a built-in **145-mod stat-weight measurer**, **per-slot upgrade impact calculator**, **node power scorer**, and **PoE2 Trade weighted search generator**.

## Operating via `chrome-devtools` MCP

1. **Open Solved Exile:** Call `new_page` (with `background: true` if you want to avoid stealing focus) on `https://app.solvedexile.com/poe2`. Dismiss any release-notes modal (`繼續` / `Continue` / `關閉`).
2. **Import the User's Character:**
   - Open `配置庫` / `新增` → Import via PoE account name (`account#discriminator`), character name, or PoB/build code.
   - Verify the imported Level, Ascendancy, active main skill (`技能`), and combat conditions (`條件設定`, e.g., Poisoned, Shocked, Armour Broken, Boss tier).
3. **Rank Gear Upgrades High → Low (`交易` / Trade Tab):**
   - Click the **`交易`** tab in the top navigation.
   - Inspect the left-hand **欄位（Slot）** table: Solved Exile shows the exact DPS & EHP impact when removing/replacing each slot (`主手`, `副手`, `頭盔`, `胸甲`, `手套`, `鞋子`, `項鍊`, `左戒指`, `右戒指`, `腰帶`).
   - Select the optimization metric:
     - **`傷害`（Damage）**: `完整 DPS` / `合併 DPS` / `命中 DPS` / `中毒 DPS`
     - **`存活`（Survivability）**: `EHP` / `最大生命` / `閃避` / `最大物理擊中`
     - **`均衡`（Balanced）**: combined DPS + EHP weighting
   - Wait for `正在測量第 X 項，共 145 項` to complete for each candidate slot; extract the top-weighted mods and relative % gains.
   - Configure `搜尋選項` (League, 一口價 / Instant Buyout, 價格上限, 需求等級) and click **`搜尋交易`** (or pass the top weighted mods into the `poe2-trade` skill for batched live queries + direct URLs).
   - Use **`檢查掛賣物品` / `貼上要比較的物品`** to paste any candidate item text from PoE2 Trade and read Solved Exile's exact **`% DPS`** and **`% EHP`** change (never hand-calculate formulas).
   - Compute **`CP Score = Δ% (DPS / EHP / Balanced) ÷ Live Chaos Cost`** for each candidate slot and sort recommendations strictly from **highest CP value to lowest** so the user always buys the biggest gain per Chaos first.
4. **Rank Passive Tree Respecs (`天賦樹 → 節點評分`):**
   - Switch to **`天賦樹`** and toggle **`節點評分`（Node Power）** to identify which unallocated notables give the highest DPS/EHP per point and which allocated points can be refunded first.
5. **Clean Up:** Close the temporary Solved Exile tab (`close_page`) when finished unless the user wants to keep it open for manual browsing.
