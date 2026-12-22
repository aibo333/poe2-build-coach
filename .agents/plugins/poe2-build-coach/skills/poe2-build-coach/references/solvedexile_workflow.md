# Solved Exile (`app.solvedexile.com/poe2`) Automation & Injection Workflow

Solved Exile is a web-native PoE2 build planner and optimizer with a built-in **145-mod stat-weight measurer**, **per-slot upgrade impact calculator**, **node power scorer**, and **PoE2 Trade weighted search generator**.

## Zero-OAuth Character Injection (`poe.ninja` → Solved Exile)

You do **not** need PoE OAuth login to inject a character into Solved Exile. Every `poe.ninja` character page embeds the character's live PoB2 Base64 code in a plain `<input>` element, which Solved Exile imports directly.

### Verified Steps (via `chrome-devtools` MCP)

1. **Extract the PoB2 Code from `poe.ninja`:**
   - Locate or open the character's `poe.ninja` page (`https://poe.ninja/poe2/profile/<account>/<league>/character/<name>` or `/builds/...`).
   - Run `evaluate_script` (`waitForStableDom: false`) on the `poe.ninja` tab to grab the Base64 PoB2 string (starts with `eN`):
     ```js
     () => [...document.querySelectorAll('input')]
       .map(i => i.value)
       .find(v => v && v.startsWith('eN') && v.length > 200)
     ```
2. **Open Solved Exile & Open the Paste Dialog:**
   - Call `new_page` on `https://app.solvedexile.com/poe2` (use `background: false` if the user wants to inspect the imported build immediately).
   - Dismiss any release-notes modal (`繼續` / `Continue` / `關閉`).
   - Click the **`Paste a build code`** button (or `Builds / 配置庫` → `Import / 匯入` → `Paste a build`).
3. **Inject the PoB2 Code & Submit (Verified Selectors & Gotchas):**
   - Target `textarea[aria-label="PoB import code"]`.
   - Set its value through the native prototype setter so React/SPA state updates cleanly:
     ```js
     const setter = Object.getOwnPropertyDescriptor(
       window.HTMLTextAreaElement.prototype, 'value'
     ).set;
     setter.call(ta, pobCode);
     ta.dispatchEvent(new Event('input', { bubbles: true }));
     ta.dispatchEvent(new Event('change', { bubbles: true }));
     ```
   - Wait `~500ms` for Solved Exile to parse the preview line (e.g., `PoB build code · Assassin · Level 68`).
   - **Gotcha — Button Matching:** Click the exact submit button whose text equals **`Import as new build`** (or localized equivalent). Do **not** match `/Import/i`, because the dialog tab header is also named `Import` and will do nothing!
   - Wait `2500ms–3000ms` for the Rust engine to finish computing stats.
4. **Post-Import Verification & Gotchas:**
   - **Active Skill Reset:** After importing a PoB2 code, Solved Exile often selects a non-DPS utility/mark skill (e.g., `Sniper's Mark`, showing `0 DPS`). Switch the active main skill in the **`Skills / 技能`** tab (or sidebar skill selector) and set combat conditions in **`Config / 條件設定`** (e.g., Poisoned, Shocked, Armour Broken) before measuring DPS weights.
   - **Spirit Reservation Check:** Read the sidebar for red warnings such as `Your unreserved Spirit is negative` (`Spirit -29 / 1`), which catches aura/reservation misconfigurations immediately.
   - **Capture Baseline Metrics:** Read directly from the left sidebar: `Life`, `Energy shield`, `Effective HP`, `Max hit taken` (`Physical / Fire / Cold / Lightning / Chaos`), `Evasion rating`, `Armour`, and `Resistances`.

---

## Ranking Gear Upgrades High → Low (`交易` / Trade Tab)

1. Click **`Trade` / `交易`** in the top navigation.
2. Inspect the left-hand **Slot (`欄位`)** list to see each slot's baseline impact on DPS & EHP.
3. Choose the optimization target:
   - **`Damage / 傷害`**: `Full DPS` / `Combined DPS` / `Hit DPS` / `Poison DPS`
   - **`Survivability / 存活`**: `EHP` / `Max Life` / `Evasion` / `Max Phys Hit`
   - **`Balanced / 均衡`**: combined DPS + EHP weighting
4. Wait for the 145-mod measurement (`正在測量第 X 項，共 145 項`) to finish and record the top-weighted mods.
5. Use **`檢查掛賣物品` / `貼上要比較的物品`** to paste any candidate item from PoE2 Trade and read Solved Exile's exact **`% DPS`** and **`% EHP`** change (never hand-calculate formulas).
   - **Gotcha — Zero Fabricated Items (`poe2db.tw` + PoE2 Trade Mandatory Cross-Check, CRITICAL):** Solved Exile's custom item parser accepts arbitrary hand-typed mod lines **without validating PoE2 mod pools** (e.g., it will happily compute fake Fire/Cold/Lightning resistances on a `綠寶石（Emerald）` jewel even though PoE2 `綠寶石（Emerald）` jewels cannot roll elemental resistances). Always paste **real PoE2 Trade (`securable`) listings** whenever possible. If you must dry-run a custom/target item, you **must** first verify every single modifier against **`https://poe2db.tw/tw/`** (base mod pool, prefix/suffix limit, valid range) AND confirm real supply exists on **PoE2 Trade (`securable`)** before treating Solved Exile's numbers as valid or declaring a build feasible. Never declare a build feasible during early planning before this double-check passes.
   - **Gotcha — Rune / Soul Core Socketing (CRITICAL):** Never rely on `(rune)` lines pasted into item text—Solved Exile parses them as raw text while leaving the socket icon (`◇`) empty and dropping `Bonded:` effects. Always strip `(rune)` lines before pasting, then open the **`Items / 物品`** tab and insert the actual Rune / Soul Core into each socket (`◇`) so both the socket UI and `Bonded:` Ascendancy bonuses compute accurately.
   - **Gotcha — Pre-Share Zero-Red-Warning Gate:** Before clicking `分享` to deliver any Solved Exile link, rely directly on Solved Exile's computed left sidebar (do not waste effort hand-calculating) to confirm **zero** attribute deficits (`能力值`: `力量 / 敏捷 / 智慧 >= 需求`), **all three elemental resistances `>= 75%`**, **Chaos Res on target**, and **Spirit `>= 0`**. If any item is red, fix it inside Solved Exile and re-check the sidebar before sharing.
6. Compute **`CP Score = Δ% (DPS / EHP / Balanced) ÷ Live Chaos Cost`** and sort upgrades from **highest CP value to lowest**.

## Ranking Passive Tree Respecs (`Tree / 天賦樹` → `Node power / 節點評分`)

Switch to **`Tree / 天賦樹`** and toggle **`Node power / 節點評分`** to highlight the highest DPS/EHP-per-point notables to allocate next and lowest-value nodes to refund.
