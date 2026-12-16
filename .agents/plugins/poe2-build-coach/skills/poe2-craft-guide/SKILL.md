---
name: poe2-craft-guide
description: Simulate PoE2 item crafting, design step-by-step crafting guides with per-stage target panels, reverse-engineer high-priced finished items from PoE2 Trade, and budget crafting under a confidence-level cost cap using double-verified poe2db.tw, Craft of Exile 2, and poe.ninja data.
---

# PoE2 Craft Guide

Produce concise, statistically verified Path of Exile 2 crafting guides that reverse-engineer live market benchmarks, double-verify every currency and modifier pool against `poe2db.tw` and `Craft of Exile 2`, and stay strictly under the user's confidence-level budget cap.

---

## Core Principles

1. **Four Authoritative Data Sources**:
   - **`poe2db.tw/tw/` & `poe2db.tw/tw/Modifiers`**: Traditional Chinese translations, modifier tiers, minimum modifier levels, and current 1.0 league currencies.
   - **`Craft of Exile 2` (`https://www.craftofexile.com/?game=poe2`)**: Authoritative modifier weights (`poec_data.json`) and simulator-verified crafting rules.
   - **PoE2 Trade (via `poe2-trade` skill)**: Live `Instant Buyout (securable)` listings for high-priced / top-DPS finished items on the same base, used to reverse-engineer real crafting fingerprints and compare craft-vs-buy value.
   - **`poe.ninja` Currency Exchange (`/poe2/api/economy/exchange/current/overview`)**: Live league prices in `神聖石（Divine Orb）` across `Currency`, `Essences`, `Ritual`, `Abyss`, `Expedition`, `Runes`, and `SoulCores`.

2. **Local Currency Patch Registry & Pre-Flight `poe2db.tw` Check（通貨版號紀錄與行前求證・每日最多一次）**:
   - Maintain [`references/currency_registry.md`](references/currency_registry.md) as the local currency version registry (`League`, `Last Verified Date`, verified currencies, and 1.0 additions).
   - **Pre-Flight Check (Max Once Per Day / 每日最多一次)**: Before running any craft simulation, check `Last Verified Date` in `references/currency_registry.md`. If it is **already today's date**, skip querying `poe2db.tw` for the rest of the day and proceed directly. Otherwise, query `poe2db.tw` to verify how many crafting currencies are currently available in the active patch, diff against `references/currency_registry.md`, and update `Last Verified Date` (and any new/changed/deprecated entries) before starting the simulation.

3. **Double-Verification Gate & New-League Exemption（雙重驗證與新賽季豁免規則）**:
   - Every currency, `預兆（Omen）`, and `深淵顎骨／骸骨（Abyss Jawbone / Bone）` supported by both platforms **must be verified on both `poe2db.tw` and `Craft of Exile 2`** for exact effect, minimum modifier level, guaranteed modifier values, target item class, and active drop status.
   - **New-League Exemption（新賽季通貨豁免條款）**: If `Craft of Exile 2` does not yet support a new-league / 1.0 currency (e.g., `科馬凱的血瓶（Bloodvial of Komaki）`, `瓦爾鐵匠的灌注器（Vaal Blacksmith's Infuser）`, `君主合金（Sovereign Alloy）`, `超凡合金（Transcendent Alloy）`, `星界合金（Celestial Alloy）`, `聖化之兆（Omen of Sanctification）`), **do not force `Craft of Exile 2` verification** (it is meaningless when unsupported). Instead, **read the exact `poe2db.tw` item tooltip text directly** (never infer rarity restrictions or targeting behavior solely from video clips) + cross-check live PoE2 Trade finished items, allow it directly in the crafting path when optimal, and mark it `poe2db.tw ✅ / CoE2 未支援豁免`.

4. **Direct `poe2db.tw` Weight Extraction & Pre-Calculation Target Synthesis（詞綴庫權重直取與目標詞綴組雙邊綜合）**:
   - **No Mental Estimation**: Always extract exact modifier weights (`權重`) directly from `poe2db.tw` modifier tables (cross-checked with `Craft of Exile 2` where supported) and compute target-stage hit probabilities by script.
   - **Synthesize Before Calculating**: Before running any crafting probability or cost calculation, synthesize the exact **目標詞綴組（Target Affix Set）** by combining **`poe2db.tw` modifier database** (valid families, ilvl caps, weights, mutual exclusions — **and explicitly check non-sheet-DPS functional/league pools such as `鮮血標記（Bloodmark）` suffixes**) and **PoE2 Trade finished items** (not just `pDPS`-sorted top listings, so high-value utility/archetype affixes that do not show up on weapon sheet DPS are never missed).

5. **Mandatory Reference Target Cost & Directional Compass（必備參考目標成本與方向引導）**:
   - **Mandatory Target Cost**: Every craft guide **must have at least one reference target cost** — derived from live PoE2 Trade equivalent finished-item buyouts (`securable`) and/or explicitly provided by the user. Never simulate without a cost anchor, and **never impose an arbitrary hardcoded cap** (such as `100 D`) without a market or user basis.
   - **120% Market Reference Cap（市場成品參考 120% 紅線）**: Whenever a PoE2 Trade equivalent finished-item reference exists, the craft's confidence-cap cost (default 95% confidence) **must not exceed `120%` of that market finished-item price** (`confidence-cap cost <= market_reference_price × 1.20`). If it exceeds `120%`, warn explicitly and recommend either buying the finished item directly or tuning the target affix tiers down until `≤ 120%`. If the user also specifies a hard budget, apply the stricter constraint (or follow the user's explicit override).
   - **Directional Guide (Not Rigid Copy)**: A reference target cost or Trade finished item is **not necessarily the exact final item to replicate** — it serves as a **directional crafting compass**. Inspect where `精髓（Essence）`, `破裂（Fractured）`, and `褻瀆（Desecrated）` modifiers appear on top Trade items to deduce whether the optimal path should start **Prefixes first（前綴起手）** or **Suffixes first（後綴起手）**, then tune the target tier/path to fit the budget.

6. **Confidence-Level Budget Gate（統計預算硬上限）**:
   - Compute single-attempt hit probability `p` from extracted `poe2db.tw` / `Craft of Exile 2` weights, expected attempts `E[N] = 1 / p`, and confidence-level attempt cap (default 95% unless specified otherwise: `N_95 = ceil(ln(0.05) / ln(1 - p))`).
   - Report both **expected cost** and **confidence-cap cost** per step and in total; enforce `total confidence-cap cost <= 120% × market_reference_price` (and `<= user_budget` if explicitly given) with explicit retry/stop-loss limits.

7. **Concise Output + Per-Stage Target Panel（精簡輸出與階段面板）**:
   - Present a tight, scannable guide (TL;DR table or compact stage cards), avoiding prose walls.
   - **Every stage must include 4 elements**:
     1. Exact currencies used (including `預兆（Omens）` and reset currencies).
     2. Expected / gambled outcomes and stop/retry conditions.
     3. Expected cost and confidence-cap cost.
     4. **In-Game Tooltip-Style Target Item Panel（遊戲面板風階段目標詞綴對照）**: Every stage must render a compact tooltip-style affix block (see [`references/formulaic_guide_template.md`](references/formulaic_guide_template.md)) showing:
        - Base name + core stats (`物理傷害`, `APS`, `暴擊率`, `pDPS` / `品質`).
        - **Upper section — 前綴（Prefixes 1–3）**: each slot explicitly listed with its source/status tag (`[既有]`, `[目標/新出]`, `[褻瀆]`, `[隨機]`, `[空前綴]`).
        - **Divider line** (`────────────────────`).
        - **Lower section — 後綴（Suffixes 1–3）**: each slot explicitly listed with its source/status tag (`[既有]`, `[精髓]`, `[破裂]`, `[隨機]`, `[空後綴]`).
     5. **HTML Currency Hover Popup & Inline Box Units（HTML 通貨懸停彈窗與行內圖文方塊）**: When publishing a visual crafting HTML page, every currency, `預兆（Omen）`, `符文（Rune）`, or `顎骨（Jawbone）` icon badge **must provide a `poe2db.tw`-style hover tooltip popup** displaying its official Traditional Chinese & English name, item category (`可堆疊通貨` / `預兆` / `符文`), stack size, minimum modifier level (if any), exact `poe2db.tw` effect description, usage instruction, and live `poe.ninja` price. Inside step descriptions (`⬛ 操作步驟` / `🟧 可挽救` / `🟦 賭狗步驟` / `🟥 變廢件`), render mentioned currencies inline as compact **`[poe2db 圖示 + 中文名]` box units** wired to the same hover popup instead of plain text.
     6. **Full Crafting Rationale & Mid-Craft Pivot Rubric（完整做裝思路與中途變盤依據）**: Always preserve *why* the chosen stage order was picked, *why* alternative paths/currencies were rejected, and the decision rubric for mid-craft surprises (e.g., via a collapsible `<details>` block in HTML or a dedicated section in Markdown), so mid-craft consultations have full context without cluttering the stage cards.

8. **Mandatory Miss & Reroll Decision Tree（出歪重骰與五色結果分支決策樹）**:
   - Every random or risky crafting stage **must** explicitly output **color-coded outcome branches** following [`references/formulaic_guide_template.md`](references/formulaic_guide_template.md) (never present blind 1-shot slams without recovery or brick warnings):
     - **⬛ 操作步驟（Action Step）**: exact currencies, omens, and unit costs.
     - **🟩 中獎（Hit / Good Outcome）**: exact affix/tier hit condition → advance to next stage (with Tooltip-Style Target Panel).
     - **🟧 可挽救／過渡（Salvageable / Reroll）**: exact miss condition that can still be saved or accepted as transitional → exact recovery currencies, retry cap, and stop-loss trigger.
     - **🟦 賭狗步驟（Gamble Step）**: optional/risky high-variance step with explicit win probability and failure recovery line.
     - **🟥 變廢件／致命陷阱（Fatal / Brick）**: exact outcome or misplay that bricks the item, destroys a core mod permanently, or blows past the `120%` market cost cap → explicit hard stop warning.
   - **Preserve Cheap Reroll Channels（保留低價重骰通道）**: Check `詞綴等級（Modifier Level）` stratification before locking in low-level essences (e.g., `lvl 48` `高階迅捷精髓（Greater Essence of Haste）`) so `削切之兆（Omen of Whittling）` + `完美混沌石（Perfect Chaos Orb）` remains available to surgically reroll `lvl 50–74` misses without touching `lvl 75+` core mods.
   - **Reserve Desecration for the Final Open Slot（預留深淵褻瀆作為最後兜底）**: Fill the opposite affix side first (e.g., fill 3 suffixes before desecrating the final prefix, saving `左旋／右旋死靈術之兆（Omen of Sinistral / Dextral Necromancy）`) so `深淵褻瀆（Desecrate）` + `光明之兆（Omen of Light）` serves as a 0%-brick recovery loop.
   - **6-Mod Full Perfect Essence Same-Side Targeting（滿 6 詞完美精髓必定只頂同側）**: When all 6 affix slots are full, applying a `完美精髓（Perfect Essence）` only replaces a modifier on the **same side** (prefix or suffix) as the essence mod, saving `左旋／右旋結晶之兆（Omen of Sinistral / Dextral Crystallisation）`. Always document the recovery branch if a core mod on that side is replaced (e.g., `右旋無效之兆（Omen of Dextral Annulment）` + `無效石（Orb of Annulment）` vs. `阿斯垂德的創造（Astrid's Creativity）` slot-lock trade-off).
   - **Rune-Upgrade Arbitrage（符文升階價差檢查）**: Compare direct `完美鍛鐵符文（Perfect Iron Rune）` cost against `匠鍛符文（Masterwork Rune）` + `高階鍛鐵符文（Greater Iron Rune）` upgrade cost on `poe.ninja` and recommend the cheaper option.

9. **Bilingual & Trade Discipline**:
   - Follow `AGENTS.md` Rule 2: always write PoE2 in-game terms with Traditional Chinese and English (`中文（English）`).
   - Follow `AGENTS.md` Rules 3–4: all PoE2 Trade queries use `status: { option: "securable" }` with sequential rate-limit spacing.

---

## Workflow

1. **Pre-Flight `poe2db.tw` Currency Count & Registry Sync (Max Once Per Day)**:
   - Check `Last Verified Date` in [`references/currency_registry.md`](references/currency_registry.md). If it already matches today's date, skip the `poe2db.tw` currency count query for the rest of the day. Otherwise, query `poe2db.tw` to confirm how many crafting currencies are currently active in the patch, diff against [`references/currency_registry.md`](references/currency_registry.md), and update the registry + `Last Verified Date`.
   - **Done when**: local registry is verified for today (at most once per day).

2. **Establish Target Cost Anchor & Audit Starting Base**:
   - Lock in at least one reference target cost (user-specified budget cap or Trade-derived finished benchmark).
   - Record base stats, `固定詞綴（Implicit）`, `物品等級（Item Level）` (remind user to hold `Alt` to verify ilvl, which caps available modifier tiers), current occupied prefixes/suffixes, and starting panel DPS/defences.
   - **Done when**: target cost anchor, starting state, open affix slots, and ilvl constraints are explicit.

3. **Reverse-Engineer PoE2 Trade Top Finished Items (Directional Deduction)**:
   - Use `poe2-trade` (`securable` only) to fetch top-priced / top-DPS finished items on the same base.
   - Decode each item's `破裂（Fractured）`, `褻瀆（Desecrated）`, `精髓／合金（Essence / Alloy）`, quality infuser, and `符文（Rune）` positions to deduce **Prefixes-first（前綴起手）vs. Suffixes-first（後綴起手）** direction and identify market price gaps (treating Trade listings as directional guidance, not a rigid copy).
   - **Done when**: craft-vs-buy benchmark, starting direction (prefix vs. suffix), and target affix blueprint are established.

4. **Fetch Live `poe.ninja` Exchange Rates**:
   - Query current league prices for all relevant categories (`Currency`, `Essences`, `Ritual`, `Abyss`, `Expedition`, `Runes`, `SoulCores`).
   - Flag expensive reset bottlenecks (e.g., `光明之兆（Omen of Light）` + `無效石（Orb of Annulment）`) that dominate retry cost.
   - **Done when**: every planned currency, omen, and base consumable has a live `Divine Orb` unit price.

5. **Verify Currencies, Extract `poe2db.tw` Weights & Synthesize Target Affix Set**:
   - Cross-check supported currencies across `poe2db.tw` and `Craft of Exile 2`; for unsupported new-league currencies, apply the **Exemption Rule** and verify via `poe2db.tw` + PoE2 Trade finished items.
   - Extract exact modifier weights (`權重`), ilvl caps, and mutual exclusions directly from `poe2db.tw` (cross-checked with `Craft of Exile 2` where supported).
   - **Synthesize the Target Affix Set（雙邊綜合目標詞綴組）** from `poe2db.tw` modifier tables + PoE2 Trade finished items **before** running any probability/cost calculation.
   - **Done when**: currency verification (with any 1.0 exemptions), extracted weight tables, and the synthesized target affix set are locked in.

6. **Run Cost, Reroll Decision Tree & Stage-Panel Math**:
   - Use a calculation script (never mental math) on the extracted `poe2db.tw` / `Craft of Exile 2` weights and synthesized target affix set to compute exact `p`, `E[N]`, `N_conf`, expected cost, confidence-cap cost (including Miss/Reroll retry branches and stop-loss caps), and exact post-stage item panel numbers for every step, confirming total `confidence-cap cost <= budget`.
   - **Done when**: all probabilities, Hit/Miss/Reroll branches, costs, and stage panels are script-verified within budget.

7. **Deliver Concise Crafting Guide**:
   - Output in standard order: Starting Panel + Synthesized Target Affix Set -> Stage-by-Stage Table/Cards (Currencies, **🟩 中獎 / 🟧 可挽救 / 🟥 變廢件** Outcome Branches, Cost, **Tooltip-Style Target Panel**) -> Total Budget vs. Trade Benchmark -> **Full Crafting Rationale & Mid-Craft Pivot Rubric** -> Currency Verification Summary (noting any `poe2db.tw ✅ / CoE2 未支援豁免` items used).
   - **Done when**: all per-stage elements (including 5-color outcome branches and tooltip-style prefix/suffix target panels), full crafting rationale, verification/exemption tags, and budget compliance are present.

---

## Pitfalls Checklist

- **Guaranteed Add vs. Permanent Lock**: `高階精髓（Greater Essence）` guarantees adding a modifier on magic-to-rare upgrade, **not** locking it; only `破裂石（Fracturing Orb）` permanently locks a modifier. Never use "鎖定" for essences.
- **Modifier Level vs. `削切之兆（Omen of Whittling）`**: Check the `詞綴等級（Modifier Level）` of essence/mid-tier mods before recommending `削切之兆（Omen of Whittling）` + `混沌石（Chaos Orb）` (e.g., `高階迅捷精髓（Greater Essence of Haste）` grants level-48 Attack Speed, which is lower than level-50+ `完美崇高石（Perfect Exalted Orb）` mods and would be removed first).
- **Deprecated / Changed Mechanics**:
  - `均勻加冕之兆（Omen of Homogenising Coronation）` and `均勻喜悅之兆（Omen of Homogenising Exaltation）` no longer drop since 0.4.0.
  - `褻瀆詞綴（Desecrated Modifiers）` cannot be fractured by `破裂石（Fracturing Orb）`.
  - Verify current-patch essence effects on `poe2db.tw` before assuming legacy values (e.g., `高階探尋精髓（Greater Essence of Seeking）` grants `% increased Critical Hit Chance` at level 35 rather than flat base crit).
- **Never Infer New-League Currency Rules From Video Clips**: Always read the exact `poe2db.tw` tooltip wording for 1.0 league currencies (e.g., `科馬凱的血瓶（Bloodvial of Komaki）` works on Rare weapons and lets you manually choose which suffix to replace into a `鮮血標記（Bloodmark）` suffix, rather than being Magic-only).
