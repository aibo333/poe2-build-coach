---
name: poe2-build-coach
description: Turn any poe.ninja character URL into a stage-by-stage PoE2 build planner from Time Machine snapshots, audit the user's character, rank gear/tree upgrades from highest to lowest impact via Solved Exile (app.solvedexile.com/poe2), and verify live PoE2 Trade prices within budget.
---

# PoE2 Build Coach (poe.ninja + Solved Exile + PoE2 Trade)

End-to-end pipeline that turns a reference `poe.ninja` character into a milestone build guide, delegates all DPS/EHP math to Solved Exile, and ranks every recommended upgrade strictly by **CP Value (Gain per Chaos)** within budget.

## Core Design Invariant: Oracle-Driven CP Ranking & Tool-First Acquisition

- **Delegate all damage & EHP math to Solved Exile.** Never hand-derive PoE2 damage or EHP formulas. Treat `app.solvedexile.com/poe2` as the authoritative Rust/PoB calculation oracle for exact `% DPS` and `% EHP` deltas.
- **Prefer Build Planner / PoB2 Code → Solved Exile Export/Analysis over Brute-Force Scraping.** Fetch character data via programmatic APIs (`poe.ninja` API / PoB2 Base64 code) and inject the build code into Solved Exile for structured export or analysis, rather than brute-forcing DOM/vision scraping.
- **Tool-First, Never Default to Computer Use / Vision / Chrome Remote Control.** Do not reach for visual recognition or repetitive browser remote control when an API, script, or build-code export exists. Whenever a task appears to require repetitive browser/UI operations, **stop and ask the user whether a better workflow or data source exists** before proceeding.
- **Rank every upgrade by CP Value (High → Low):**
  $$\text{CP Score} = \frac{\text{Solved Exile } \Delta\% \text{ (DPS / EHP / Balanced)}}{\text{Live PoE2 Trade Cost in Chaos}}$$
- **Hard Guardrails (Zero-Red-Warning Pre-Delivery Gate — read directly from Solved Exile's computed sidebar BEFORE sharing any build link or recommendation; never hand-calculate):**
  1. **Attributes (`三圍全達標`)**: Verify directly from Solved Exile's `能力值` panel that `力量 >= 需求`, `敏捷 >= 需求`, `智慧 >= 需求` (**ZERO deficits**). If any attribute is short, fix it inside Solved Exile (travel nodes or gear) and re-check the sidebar.
  2. **Resistances (`抗性實測達標`)**: Verify directly from Solved Exile's `抗性` panel that Fire / Cold / Lightning are **each `>= 75%`** and Chaos resistance meets the agreed target.
  3. **Spirit (`精魂無赤字`)**: Verify directly from Solved Exile's sidebar that unreserved Spirit is `>= 0`.
  4. **Real Rune / Soul Core Socketing (`真實插槽鑲嵌`)**: Never fake runes by pasting `(rune)` text lines into Solved Exile's item-checker (which leaves socket icons `◇` empty and risks double-counting or dropping conditional mods). Strip `(rune)` lines on paste and socket actual Runes / Soul Cores via Solved Exile's Items socket UI so rune effects (and `Bonded:` for Shaman builds) and visuals are 100% authentic.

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
- **Done when:** the user confirms a concrete, executable build target (so no off-target or paper-math waste proposals are generated).

### 3. Verify & Rank Concrete Candidates in Solved Exile (Zero Paper Math)
Use `chrome-devtools` MCP (or browser workflow) on `https://app.solvedexile.com/poe2` following [`references/solvedexile_workflow.md`](references/solvedexile_workflow.md):
- Never recommend an upgrade or respec based on unverified paper math. Every proposed change—whether a single slot or an atomic coupled swap (items/passives that depend on each other)—must be verified in Solved Exile against the agreed goal.
- Measure mod weights in **`交易（Trade）`** (`傷害` / `存活` / `均衡`) and check **`天賦樹 → 節點評分`** for high-value passive respecs, recording exact `% DPS`, `% EHP`, Resistances, Attributes, and Spirit deltas.
- **Done when:** every surviving candidate is backed by Solved Exile's actual computed delta and satisfies the user's agreed build target without breaking resistances, attributes, or spirit.

### 4. Price-Check, Compute CP Score & Verify 75% Res / EHP
Invoke the sibling `poe2-trade` skill to verify live buyouts for candidate slots on `pathofexile.com/trade2` (plus `poe.ninja` Economy for currency rates and uniques):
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
