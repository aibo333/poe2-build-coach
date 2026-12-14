---
name: poe2-build-coach
description: Turn any poe.ninja character URL into a stage-by-stage PoE2 build planner from Time Machine snapshots, audit the user's character, rank gear/tree upgrades from highest to lowest impact via Solved Exile (app.solvedexile.com/poe2), and verify live PoE2 Trade prices within budget.
---

# PoE2 Build Coach (poe.ninja + Solved Exile + PoE2 Trade)

End-to-end pipeline that turns a reference `poe.ninja` character into a milestone build guide, delegates all DPS/EHP math to Solved Exile, and ranks every recommended upgrade strictly by **CP Value (Gain per Chaos)** within budget.

## Core Design Invariant: Oracle-Driven CP Ranking

- **Delegate all damage & EHP math to Solved Exile.** Never hand-derive PoE2 damage or EHP formulas. Treat `app.solvedexile.com/poe2` as the authoritative Rust/PoB calculation oracle for exact `% DPS` and `% EHP` deltas.
- **Rank every upgrade by CP Value (High → Low):**
  $$\text{CP Score} = \frac{\text{Solved Exile } \Delta\% \text{ (DPS / EHP / Balanced)}}{\text{Live PoE2 Trade Cost in Chaos}}$$
- **Hard Guardrails (must hold after each swap):** Fire / Cold / Lightning resistances stay `≥ 75%` (accounting for `Artificer's Orb` sockets + `Greater` `+18%` runes), Chaos resistance trends upward, and total EHP stays healthy.

## Inputs

- **Reference build:** a `poe.ninja` PoE2 character URL (and optional YouTube guide URL).
- **User progress (optional):** the user's `poe.ninja` profile URL (or PoE account/character name) and currency budget (e.g., `1D + 80C + 20EX`).

## Pipeline

### 1. Build Stage-by-Stage Planner from `poe.ninja` Snapshots
Inspect the reference `poe.ninja` character across its Time Machine dropdown (`hour-3`, `hour-6`, `hour-12`, `hour-18`, `day-1`, `day-2`, `latest`) and group snapshots into progression stages (Campaign → Entering Maps T1–T6 → Mid Maps T7–T12 → T15 Endgame → Post-T15).
- Record per stage: Character Level, Ascendancy nodes, Passive Tree pivots & WS1/WS2 split, key Uniques/Rares, Skill Gem link upgrades, and Combat Rotation (cross-referencing any linked YouTube transcript for mechanics).
- **Done when:** every progression milestone has concrete Ascendancy, Passive Tree, Gear, Gem, and Rotation targets.

### 2. Audit the User's Current Character
Inspect the user's `poe.ninja` character page and diff it against the matching progression stage:
- Flag missing campaign passive points (`allocated / expected`), Ascendancy mismatches, weapon DPS/damage-type conflicts (e.g., elemental weapon with `Brutality`), uncapped resistances, low Chaos res, missing key skill gems, and empty Weapon Set II.
- **Done when:** every P0/P1/P2 gap is quantified against the user's exact Life, ES, Evasion, Deflection, and Resistance totals.

### 3. Rank Upgrades High → Low via Solved Exile
Use `chrome-devtools` MCP on `https://app.solvedexile.com/poe2` following [`references/solvedexile_workflow.md`](references/solvedexile_workflow.md):
- Import the user's character, verify the active skill and combat conditions (`條件設定`), and open the **`交易（Trade）`** tab.
- Measure all 145 mod weights under `傷害` / `存活` / `均衡` to rank every gear slot (Main Hand, Offhand, Helm, Body, Gloves, Boots, Amulet, Rings, Belt) from **highest % DPS/EHP improvement to lowest**, and check **`天賦樹 → 節點評分`** for highest-value passive respecs.
- **Done when:** you have an ordered upgrade priority list backed by Solved Exile's DPS/EHP delta and top weighted mods per slot.

### 4. Price-Check, Compute CP Score & Verify 75% Res / EHP
Invoke the sibling `poe2-trade` skill to verify live buyouts for candidate slots on `pathofexile.com/trade2` (plus `poe.ninja` Economy for currency rates and uniques):
- Paste top candidate listings back into Solved Exile (`交易 → 檢查掛賣物品 / 貼上要比較的物品`) to read exact `% DPS` and `% EHP` changes without guessing formulas.
- Score each upgrade by **Gain per Chaos** (`Δ% ÷ Chaos Cost`), putting `0C` fixes (missing campaign points, respecs) at `#1`, then sorting strictly from highest CP value to lowest; defer low-CP marginal upgrades (e.g., 3–4D weapons or 6-link orbs) until budget allows.
- Build a per-slot Resistance & Life delta table (including `Artificer's Orb` sockets and `Greater` resistance runes `+18%`) confirming 75% ele-res cap and healthy EHP within budget.
- **Done when:** the output contains a CP-ranked shopping list (High → Low) with verified live prices, direct PoE2 Trade links, and passing Resistance/EHP math.

### 5. Persist & Sync
Save each coaching run into its own folder under `runs/<YYYY-MM>-<league>-<build>/`:
- `guide.md` — stage-by-stage build planner derived from the reference `poe.ninja` snapshots.
- `<character>.md` — personalized character audit, CP-ranked upgrade list, 75% resistance & EHP delta table, direct PoE2 Trade links, and Changelog.
Update the `Runs` index table in root `README.md`, then commit and push to the remote GitHub repo.
