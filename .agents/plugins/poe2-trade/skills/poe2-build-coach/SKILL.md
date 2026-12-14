---
name: poe2-build-coach
description: Turn any poe.ninja character URL into a stage-by-stage PoE2 build planner from Time Machine snapshots, audit the user's character, rank gear/tree upgrades from highest to lowest impact via Solved Exile (app.solvedexile.com/poe2), and verify live PoE2 Trade prices within budget.
---

# PoE2 Build Coach (poe.ninja + Solved Exile + PoE2 Trade)

End-to-end pipeline that turns a reference `poe.ninja` character into a milestone build guide, ranks upgrades from highest to lowest DPS/EHP gain using Solved Exile, and verifies real buyout prices and resistance caps.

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

### 4. Price-Check & Verify 75% Res / EHP within Budget
Invoke the sibling `poe2-trade` skill to verify live buyouts for the top-ranked slots on `pathofexile.com/trade2` (plus `poe.ninja` Economy for currency rates and uniques):
- Build a per-slot Resistance & Life delta table (accounting for `Artificer's Orb` sockets and `Greater` resistance runes `+18%`).
- Confirm the final recommended shopping list stays within the user's exact budget, keeps Fire/Cold/Lightning capped at 75%, raises Chaos resistance, and improves EHP.
- **Done when:** every recommended purchase has a verified live price, direct PoE2 Trade search link, and passing Resistance/EHP math.

### 5. Persist & Sync
Write/update the stage-by-stage guide and personalized upgrade roadmap (with Changelog) in the repository, then commit and push to the remote GitHub repo when configured.
