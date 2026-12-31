---
name: poe2-build-coach
description: Turn any poe.ninja character URL into a stage-by-stage PoE2 build planner from Time Machine snapshots, audit the user's character, rank gear/tree upgrades from highest to lowest impact via Solved Exile (app.solvedexile.com/poe2), and verify live PoE2 Trade prices within budget.
---

# PoE2 Build Coach (poe.ninja + Solved Exile + PoE2 Trade)

End-to-end pipeline that turns a reference `poe.ninja` character into a milestone build guide, delegates all DPS/EHP math to Solved Exile, and ranks every recommended upgrade strictly by **CP Value (Gain per Chaos)** within budget.

## Core Design Invariant: Oracle-Driven CP Ranking & Tool-First Acquisition

- **Delegate all damage & EHP math to Solved Exile — and keep it calibrated to live in-game reality.** Never hand-derive PoE2 damage or EHP formulas. Treat `app.solvedexile.com/poe2` as the calculation oracle, and follow [`references/solvedexile_calibration.md`](references/solvedexile_calibration.md) whenever importing, calibrating, reading Alt-tooltips, or comparing socketed weapons so simulation never drifts from the live game client.
- **Stage Passive Trees Use Solved Exile Links Only:** Every stage passive tree in guides/planners must link directly to a Build-Planner-ready Solved Exile URL (`https://app.solvedexile.com/b/...`); keep prose minimal, do not generate duplicate local `.build` files unless explicitly requested, and place raw external references (`poe.ninja`, videos, docs) in an Appendix.
- **Default Ban on Catalysts for Budget / Transitional Jewelry:** Simulate and price budget/transitional rings and amulets at `CatalystQuality: 0`; only include catalysts on agreed endgame jewelry.
- **Rank every upgrade by CP Value (High → Low):**
  $$\text{CP Score} = \frac{\text{Solved Exile } \Delta\% \text{ (DPS / EHP / Balanced)}}{\text{Live PoE2 Trade Cost in Chaos / Divine}}$$
- **Hard Guardrails (Zero-Red-Warning Pre-Delivery Gate — read directly from Solved Exile's computed sidebar BEFORE sharing any build link or recommendation; never hand-calculate):**
  1. **Attributes (`三圍全達標`)**: Verify directly from Solved Exile's `能力值` panel that `力量 >= 需求`, `敏捷 >= 需求`, `智慧 >= 需求` (**ZERO deficits**). If any attribute is short, fix it inside Solved Exile (travel nodes or gear) and re-check the sidebar.
  2. **Resistances (`抗性實測達標`)**: Verify directly from Solved Exile's `抗性` panel that Fire / Cold / Lightning are **each `>= 75%`** and Chaos resistance meets the agreed target.
  3. **Spirit (`精魂無赤字`)**: Verify directly from Solved Exile's sidebar that unreserved Spirit is `>= 0`.
  4. **Real Rune / Soul Core Socketing (`真實插槽鑲嵌`)**: Never fake runes by pasting `(rune)` text lines into Solved Exile's item-checker (which leaves socket icons `◇` empty and risks double-counting or dropping conditional mods). Strip `(rune)` lines on paste and socket actual Runes / Soul Cores via Solved Exile's Items socket UI so rune effects (and `Bonded:` for Shaman builds) and visuals are 100% authentic.
  5. **Mandatory `poe2db.tw` + PoE2 Trade Anti-Fabrication Cross-Check (`詞綴庫＋市集雙重複查，嚴禁虛構裝備`)**: Solved Exile does **not** reject illegal mod pools on custom pasted items (e.g., it will happily accept non-existent elemental resistances on a `綠寶石（Emerald）` jewel). Therefore, every simulated/proposed gear piece, jewel, rune, or catalyst MUST either come from a live PoE2 Trade (`securable`) listing OR pass a mandatory double-check against **`https://poe2db.tw/tw/`** (exact base mod pool, prefix/suffix slots, tier range) AND **PoE2 Trade (`securable`)** (confirming real listings exist within budget) before its Solved Exile numbers can be cited.
  6. **No Premature Feasibility Claims in Early Planning (`前期規劃禁宣稱 Build 可行`)**: NEVER declare a build "feasible", "viable", "res-capped", or "executable within budget" during early planning, `/grill-me`, or unverified dry-runs. A build plan may ONLY be declared feasible after ALL key slots pass **(a) `poe2db.tw` mod-pool check + (b) live PoE2 Trade (`securable`) availability & budget check + (c) Solved Exile zero-red-warning verification on real/verified items**. Anything earlier MUST be labeled **`【假設性草案／待詞綴庫與市集複查】`** with explicit unverified assumptions listed.
  7. **Holistic Tree + Gear Co-Optimization (`裝備與天賦盤一體共構，禁拆開評估`)**: Passive tree pathing, keystones, notables, and attribute travel nodes are inseparable from gear in determining build feasibility. Always refactor and test the passive tree AND gear together in Solved Exile as one coupled system (especially when a reference passive tree is provided); never split tree rework into "future levels" or ask whether to include the tree.
  8. **Ban Unsolicited Lateral Trades & Enumerate Coupled Slots (`禁未授權左手倒右手改動；強耦合槽位必聯動遍歷`)**: Unless the user explicitly approves sacrificing EHP, Chaos Res, Presence AoE, or Attack Speed feel for paper DPS, NEVER recommend lateral "left-hand-to-right-hand" swaps as mandatory upgrades (always separate **Pure Upgrades (`ΔEHP ≥ 0%`, zero mechanic loss)** from **Trade-offs**, disclosing exact `Cost`, `ΔDPS`, `ΔEHP`, `Resistances`, `Attack Speed`, and `Presence AoE`). When multiple slots jointly form damage/crit/speed scaling (e.g., Minion Staff/Daggers × Minion Gloves × Player Sceptre), enumerate their combinations together in Solved Exile using real `securable` listings rather than evaluating one slot in isolation.
  9. **Progressive Budget-Bucketed Sweep → Exhaustive Solved Exile Enumeration (`漸進區間遍歷搜尋取代目測甜蜜點`)**: Never eyeball a "sweet spot" or "best CP tier" from a single price-sorted query. Given a budget `[0, B]` and step width `Δ` (e.g., `20D` buckets: `0–20D`, `20–40D`, `40–60D`, …, up to `B`), sweep every price bucket via `poe2-trade`, standardize runes/sockets (respecting `僅限: 1` / `Limited to 1` caps and live `poe.ninja` Economy rune prices) and Catalyst quality across all surviving candidates, run **every bucket's top candidates (and coupled combinations)** through Solved Exile, and derive the full ladder from **Budget / Pure Upgrade** up through **~100% Full-Spend** (`Total Cost`, `Cumulative ΔDPS`, `Marginal ΔDPS`, `ΔEHP`, `Marginal CP = Marginal Δ% ÷ Incremental Cost`). For `≥ 20D–40D+` **uncorrupted** gear, evaluate **Affix Structure, Base Utility, and Tier (`T1` low-roll Divinable ceiling > `T2` high-roll)** rather than ranking solely by current un-Divined rolls. Let the computed Pareto frontier prove where the true CP breakpoint sits.
  10. **Zero-Guess CN → TW / EN Terminology Resolution (`嚴禁目測簡轉繁，一律調用 poe2db.tw 查表`)**: Whenever ingesting Simplified Chinese (`cn`) sources (Bilibili videos/Opus, WeGame links, QQ Trade) or referencing any unfamiliar PoE2 skill, support, unique, currency, or modifier, **NEVER guess Traditional Chinese or English translations**. Run `scripts/resolve_poe2db_terms.py <term1> <term2> ...` (which indexes `poe2db.tw/cn`, `/tw`, `/us` by canonical slug and falls back to live `poe2db.tw/cn/search`) and output the exact verified `官方繁中（Official English）` pair. If a term returns `NOT_FOUND`, investigate via `poe2db.tw` before citing it.
  11. **Full Untruncated Baseline Diff Gate (`嚴禁依截斷摘要推斷現況，改動清單必做全量原始資料逐筆比對`)**: Before telling the user to "add", "remove", or "replace" ANY skill gem, support gem, item, rune, or passive node, **ALWAYS dump and diff the COMPLETE, UNTRUNCATED `<Skills>`, `<Items>`, and `<Tree>` XML** of the user's actual build against the target build. Never infer that a skill or item is "missing" from a truncated UI/sidebar preview (`slice(...)`). Every transition checklist MUST explicitly separate **`【你原本就有／不動】`** from **`【實際新增／移除／替換】`**.

## Inputs

- **Reference build:** a `poe.ninja` PoE2 character URL (and optional YouTube guide URL).
- **User progress (optional):** the user's `poe.ninja` profile URL (or PoE account/character name) and currency budget (e.g., `1D + 80C + 20EX`).

## Pipeline

### 1. Ingest Any `poe.ninja` Character via the Solidified 5-Step Pipeline
Follow [`references/poe_ninja_ingestion.md`](references/poe_ninja_ingestion.md) and [`scripts/decode_pob2.py`](scripts/decode_pob2.py) for every `poe.ninja` character extraction (reference or user):
- Extract only the PoB2 Base64 code (`eN...`), decode passive tree/gear/skills losslessly via `decode_pob2.py` (with `tree_1_0.json` + `poe2db.tw/tw/` cache), and inject the same PoB2 code into Solved Exile once to obtain the share URL (`https://app.solvedexile.com/b/...`) and computed stat panel.
- Inspect the reference `poe.ninja` character across its Time Machine dropdown (`hour-3`, `hour-6`, `hour-12`, `hour-18`, `day-1`, `day-2`, `latest`) and group snapshots into progression stages (Campaign → Entering Maps T1–T6 → Mid Maps T7–T12 → T15 Endgame → Post-T15) when building a full guide.
- **Done when:** every required character snapshot or progression milestone has verified Ascendancy, Passive Tree (Solved Exile URL), Gear, Gem, and computed panel metrics.

### 2. Refine the Build Goal via `/grill-me` (Pre-Execution Gate)
Whenever the user supplies a build goal (a text requirement or a reference `poe.ninja` character), **do NOT assume universal one-size-fits-all rules or jump straight into recommendations**:
- Ground yourself in the decoded snapshots from Step 1 (user's live character + optional reference character) and inspect the real structural differences (Ascendancy, Passive Tree / Weapon Sets, Core Uniques/Mechanics, Skills, Spirit, Attributes, Resistances, DPS/EHP).
- Run a focused **`grilling` (`/grill-me`)** interview (one concrete, build-specific question at a time with a recommended option) to align on the exact build goal, which mechanics/slots to keep or pivot, acceptable trade-offs, and currency budget.
- **Strict Early-Planning Restraint:** Do **NOT** claim that a proposed pivot or build direction is feasible during Step 2. Treat all Step 2 proposals strictly as **`【假設性草案／待詞綴庫與市集複查】`** until Steps 3 & 4 verify real mod pools, live market supply, and Solved Exile numbers.
- **Done when:** the user confirms a concrete, executable build target (so no off-target or paper-math waste proposals are generated).

### 3. Verify & Rank Concrete Candidates in Solved Exile (Zero Paper Math & Zero Fabricated Gear)
Use `chrome-devtools` MCP (or browser workflow) on `https://app.solvedexile.com/poe2` following [`references/solvedexile_workflow.md`](references/solvedexile_workflow.md):
- Never recommend an upgrade or respec based on unverified paper math, and **never paste unverified hand-typed mock gear/jewels into Solved Exile**. Before simulating any custom/target item in Solved Exile, cross-check every modifier against **`https://poe2db.tw/tw/`** (legal mod pool, prefix/suffix count, tier bounds) and prefer pasting real PoE2 Trade (`securable`) listings directly.
- Every proposed change—whether a single slot or an atomic coupled swap (items/passives that depend on each other)—must be verified in Solved Exile against the agreed goal.
- Measure mod weights in **`交易（Trade）`** (`傷害` / `存活` / `均衡`) and check **`天賦樹 → 節點評分`** for high-value passive respecs, recording exact `% DPS`, `% EHP`, Resistances, Attributes, and Spirit deltas.
- **Done when:** every surviving candidate is backed by `poe2db.tw`-legal mods (or real Trade listings) and Solved Exile's actual computed delta, satisfying the user's agreed build target without breaking resistances, attributes, or spirit.

### 4. Price-Check, Compute CP Score & Verify 75% Res / EHP (Mandatory Feasibility Gate)
Invoke the sibling `poe2-trade` skill to verify live buyouts for candidate slots on `pathofexile.com/trade2` (plus `poe.ninja` Economy for currency rates and uniques):
- **Mandatory before declaring feasibility:** Cross-check every proposed rare/unique/jewel slot on PoE2 Trade (`securable`) to prove that items with the required `poe2db.tw`-legal affixes actually exist on the market within budget. Only after Steps 3 & 4 both pass may a plan graduate from `【假設性草案】` to `【已驗證可行方案】`.
- Always inspect `properties` (Catalyst quality type & `%`), `corrupted`, `sockets`, and `runeMods` on every Trade candidate, and filter `corrupted: false` on slots needing anoints, Rune swaps, or Catalysts so pre-catalyzed or corrupted rolls never mislead comparisons.
- Paste top candidate listings back into Solved Exile (`交易 → 檢查掛賣物品 / 貼上要比較的物品`) to read exact `% DPS` and `% EHP` changes without guessing formulas.
- Score each upgrade by **Gain per Chaos** (`Δ% ÷ Chaos Cost`), putting `0C` fixes (missing campaign points, respecs) at `#1`, then sorting strictly from highest CP value to lowest; defer low-CP marginal upgrades (e.g., 3–4D weapons or 6-link orbs) until budget allows.
- Build a per-slot Resistance & Life delta table (including `Artificer's Orb` sockets and `Greater` resistance runes `+18%`) confirming 75% ele-res cap and healthy EHP within budget.
- **Done when:** the output contains a CP-ranked shopping list (High → Low) with verified live prices, quality/corrupted state, direct PoE2 Trade links, and passing Resistance/EHP math.

### 5. Persist & Sync
Save each coaching run into its own folder under `runs/<YYYY-MM>-<league>-<build>/`:
- `guide.md` — stage-by-stage build planner derived from the reference `poe.ninja` snapshots.
- `<character>.md` — personalized character audit, CP-ranked upgrade list, 75% resistance & EHP delta table, direct PoE2 Trade links, and Changelog.
Update the `Runs` index table in root `README.md`, then commit and push to the remote GitHub repo.
