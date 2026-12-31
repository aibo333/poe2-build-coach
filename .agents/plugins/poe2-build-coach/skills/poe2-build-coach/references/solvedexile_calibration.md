# Solved Exile ⇄ Live-Game 1:1 Calibration & Data Hygiene

All build conclusions rest on Solved Exile calculations. Continuously verify simulation fidelity against live in-game reality so the analytical foundation never drifts.

## 1. Strict Source Labeling (No Hand-Fill Masquerading as Calcs)

- Label every cited metric (DPS, Crit Chance, Radius, APS, Life Regen, Spirit, EHP) with its exact source:
  - **`Solved Exile 直接讀值`**
  - **`遊戲實機面板／畫面`**
  - **`未驗證理論推估`**
- **Known Solved Exile Blind Spots**: When Solved Exile does not output a field or diverges structurally from the live client (e.g., `傳承堅決（Enduring Legacy · Reservation）` permanent banner aura radius, Spirit reservation edge cases, Squire life regeneration rate), explicitly state **「計算機未顯示／與實機有落差，以遊戲實機為準」**. Never hand-multiply a formula and present it as a Solved Exile result.

## 2. Data Hygiene & Live-Game 1:1 Calibration Gate

- **Pre-Read / Pre-Edit Hygiene & Zero-Truncation Diff**: Before reading, modifying, or writing any upgrade/transition checklist from a Solved Exile build (XML `<SquireSlot>`, `<Skills>`, `<Items>`, `<Tree>`, Weapon Set I/II switching, unequipped item stash), **dump the COMPLETE, UNTRUNCATED raw XML** and verify every slot/skill/gem/node ID directly. Never misdiagnose empty hands, wrong weapon sets, or dangling item IDs (`0 DPS` / `1% Hit Chance`) as calculator bugs, and **NEVER tell the user to "add" or "remove" a skill/gem/item based on a truncated sidebar snippet** without first inspecting all `<Skill>` entries in the user's build XML.
- **Hideout `Unbuffed` 1:1 Calibration**: Whenever calculated numbers diverge from live in-game feel or tooltips—or before running major upgrade sweeps on a character—calibrate 1:1 against the live character in Hideout (`Unbuffed`, no temporary buffs): compare Life/ES, Spirit, Resistances, Squire attributes/HP, Skill Crit/Hit/Radius, and base hit damage. Document the exact delta and any known blind spots before making upgrade decisions.

## 3. Alt-Tooltip Quality & Suffix-Effect Multipliers

- When inspecting in-game Alt-detailed screenshots, always check whether displayed bracketed ranges are **un-multiplied raw values** when `品質（召喚詞綴）（Quality (Minion Modifiers)）` (e.g., `+40%` → `×1.4`) or jewel `後綴效果增加（increased Effect of Suffixes）` (e.g., `+58%` → `×1.58`) is present.
- Explicitly report **`原始值 → 乘算後實裝值`** so item quality is never underestimated.

## 4. Weapon Socket Potential, `Limited to 1` Runes & Divinable Tier Ceiling

- When evaluating 1-socket vs. 2-socket/3-socket weapons (e.g., `新月匕首（Crescent Dagger）`, `儀式匕首（Ritual Dagger）`, Sceptres):
  - **Strip flat-damage rune inflation** to see true naked weapon DPS before comparing items.
  - **Evaluate full combat rune potential** in all available/overwritable sockets, strictly respecting **`僅限: 1` (`Limited to 1`)** caps (e.g., `奉承魔偶（Idol of the Sycophant）`, `斯卡沃的天空符文（Saqawal's Rune of the Sky）`, `菲恩絲的苦痛符文（Fenumus' Rune of Agony）`, `吉卡尼的斷切靈魂核心（Jiquani's Soul Core of Severing）`) and checking live `poe.ninja` Economy prices before socketing expensive cores into budget weapons.
  - **Expose surface-DPS traps**: Flag 1-socket weapons whose lone socket is locked by `+1 Suffix` or filled with flat/chaos runes that inflate surface DPS while blocking high-multiplier combat runes, and remember that **global mods** (`% increased Elemental Damage with Attacks`, `Gain % as Extra`, `+Melee Level`) scale **both hands + gloves + sceptre flat damage** without inflating weapon tooltip DPS.
- **High-Budget Uncorrupted Gear (`≥ 20D–40D+`) — Tier & Structure Over Current Roll**:
  - For uncorrupted gear at `≥ 20D–40D+`, always inspect exact **Affix Tiers (`T1/T2/T3` from `extended.mods`)**, **Base Utility**, **Dead-Mod Count**, and **`+20% 最大品質上限` (`40%` Catalyst cap)**. Compare **Divinable Tier Ceiling (`T1` low-roll + 1–3D `神聖石（Divine Orb）` > `T2` max-roll)** in Solved Exile rather than penalizing a T1/zero-dead-mod item for a low current roll.
