---
name: poe2-craft-of-exile
description: Programmatically query Craft of Exile 2 (Beta) JSON databases, inject items and simulation flows via URL or JS API, and run automated Monte Carlo verification via chrome-devtools MCP without manual UI clicking. Use whenever verifying PoE2 crafting probabilities, modifier weights, or multi-step crafting loops.
---

# PoE2 Craft of Exile 2 — Agent Automation & Verification Skill

Use **`https://beta.craftofexile.com/?game=poe2`** (never legacy `www.craftofexile.com/?game=poe2`) for all Path of Exile 2 `1.0+` crafting data extraction and Monte Carlo verification.

---

## 1. Beta vs. Legacy Main Site (Critical Differences)

| Capability | Legacy (`www.craftofexile.com/?game=poe2`) | Beta (`beta.craftofexile.com/?game=poe2`) |
| :--- | :--- | :--- |
| **1.0 Base Weights (`Two Hand Swords`, etc.)** | **Broken** — all tiers have placeholder `weighting: "1"` in `poec_data.json` | **Real extrapolated weights** in `json/poe2/<patch>/data.json` (e.g., T1 `% Phys` = `25`, T8 = `1000`) |
| **1.0 Currencies (`Sanguine Iron`, `Bloodvial`, etc.)** | Absent | Present under `Marking` category (UI + `data.json`), though Simulator engine may still reject some |
| **Live Currency Prices** | Often stale | `json/poe2/<patch>/prices.json` (still cross-check against `poe.ninja`) |
| **Programmatic Simulation Import/Export** | Legacy UI only | `Simulator.serializeSimulator()` / `Simulator.loadSimulation()` + URL `?details=<base64>` |

---

## 2. Direct HTTP Data Extraction (Zero Browser Needed)

Prefer direct HTTP fetches for modifier pools, tier ilvl gates, exact weights, and baseline prices before opening a browser.

### 2.1 Discover Current Patch Version & Fetch Beta JSONs
1. Inspect `performance.getEntriesByType('resource')` on `beta.craftofexile.com/?game=poe2` (or fetch the landing HTML/JS bundle) to read the active `<patch>` string (e.g., `1.0.0.5.2`).
2. Fetch the three authoritative Beta JSON endpoints:
   - **Modifier pools & weights**: `https://beta.craftofexile.com/json/poe2/<patch>/data.json`
   - **Currency prices**: `https://beta.craftofexile.com/json/poe2/<patch>/prices.json`
   - **Localization**: `https://beta.craftofexile.com/json/poe2/<patch>/localization/english.json`

### 2.2 Cross-Check Live Prices Against `poe.ninja`
Always cross-check currency prices against live `poe.ninja` Exchange API (URL-encode the current league name, e.g. `Conquerors%20of%20Wraeclast`):
- Standard orbs: `https://poe.ninja/poe2/api/economy/exchange/current/overview?league=<LEAGUE>&type=Currency`
- 1.0 Forgemarks / Bloodvials (`Sanguine Iron`, `Sovereign Iron`, `Bloodvial of Komaki`, etc.): `https://poe.ninja/poe2/api/economy/exchange/current/overview?league=<LEAGUE>&type=Forgemarks`
- Other categories: `Essences`, `Ritual`, `Abyss`, `Expedition`, `Runes`, `SoulCores`, `Fragments`.

---

## 3. Programmatic Item Injection (URL `?details=` Base64 Schema)

To load any starting item directly into `beta.craftofexile.com/?game=poe2` without clicking the UI, Base64-encode this JSON object into the `details` query parameter:

```json
{
  "i": "Metadata/Items/Weapons/TwoHandWeapons/TwoHandSwords/FourTwoHandSwordUnique3",
  "l": 82,
  "r": "magic",
  "m": [
    { "k": "LocalIncreasedPhysicalDamagePercentAndAccuracyRating4", "v": [36, 97], "f": [], "p": null },
    { "k": "LocalIncreasedAttackSpeed8", "v": [28], "f": ["f"], "p": null }
  ],
  "ns": 0, "s": [], "q": null, "qt": null,
  "if": [], "ip": [[1]], "e": [], "p": {},
  "di": [], "ig": 0, "ms": 0, "f": ["a"], "pt": null, "id": null
}
```

- **`i`**: Internal base metadata path.
- **`l`**: Item Level (`ilvl`).
- **`r`**: Rarity (`"normal"` | `"magic"` | `"rare"`).
- **`m[].k`**: Exact modifier tier key; **`m[].f`**: `["f"]` marks a modifier as **Fractured (`破裂`)**.
- Alternatively, inside Simulator, click `Change Item` -> `Import an item` and paste standard PoE2 `Alt+Ctrl+C` item text (append `(fractured)` to any fractured line).

---

## 4. Programmatic Simulator Injection & Execution (`chrome-devtools` MCP)

When cross-checking multi-step crafting loops (e.g. `Orb of Annulment` ⇄ `Perfect Orb of Augmentation`) with Beta's Monte Carlo engine:

### 4.1 Internal JS API (`window.Simulator`)
Inspect or drive the Simulator directly via `evaluate_script`:
- `Simulator.serializeSimulator()` — dumps the current simulation graph as JSON (ideal for inspecting action IDs and requirement structures).
- `Simulator.loadSimulation(obj)` / `Import a Simulation` — loads a complete multi-step flow without manual drag-and-drop.
- Key fields in a serialized simulation (`current.poe2`):
  - `startItem`: Same schema as `?details=` above.
  - `generationType`: `"fixed"` | `"realtime"` | `"debug"`.
  - `fixedType`: `"items"` (recommended: set `targetQuantity: 100` for stable averages) or `"actions"`.
  - `startingStep`: Step UUID (overrides `[ AUTO-DETECT ]` — essential when bypassing an unsupported earlier step).
  - `steps[]`: Each step has `{ id, index, position: {x, y}, title, action, failure: "restart"|"loop"|"end", links: [{ requirements, target, priority }], start, end }`.
  - **Common verified PoE2 `action` tuples**:
    - `Orb of Annulment`: `["legacy", 2, 24]`
    - `Perfect Orb of Augmentation`: `["legacy", 2, 7, 10]`
    - `Sanguine Iron`: `["legacy", 109, 111]` *(currently throws unsupported in Simulator)*
    - `Reforge`: `["legacy", 109, 127]`

### 4.2 DOM Interaction Quirks (If Driving UI via `evaluate_script`)
1. **Canvas Drop**: Steps created in the left pane are NOT active until dragged from `.dragHandle` (`⠿`) onto `#simulatorCanvas` using `PointerEvent` (`pointerdown` -> `pointermove` -> `pointerup`).
2. **Linking & Conditions**: Each `.simulatorStep` on `#simulatorCanvas` exposes `.start` (Restart), `.link` (New link -> click `.target` on destination), and `.end` (End condition). Route conditions live on `.linkNodeHandler` (`onclick="Simulator.editLink(this)"`) in the middle of each arrow.
3. **Committing Dropdown Requirements**: Use real `click` tool calls on snapshot `uid`s for `Requirement` dropdown items (synthetic JS `.click()` on wrapper nodes may fail to bind the internal requirement ID, silently leaving the condition as Passthrough).
4. **Extracting Results**: After clicking `Run simulation`, poll `document.body.innerText.includes('Costs per success')`, then parse `Results per step` (Actions / Passed / Percentage) and `Costs per success` (Used / To Chaos / To Exalted / To Divine / Cheapest Craft / Costliest Craft).

---

## 5. Known Limitations & Hybrid Verification Protocol

1. **Unsupported New-League Currencies in Simulator**: If `Run simulation` opens a modal with `"Current unsupported in the simulator!"` (verified for `Marking` currencies such as `Sanguine Iron`), **do not abort verification**:
   - Compute the unsupported stage analytically via Python using exact weights from `beta.craftofexile.com/json/poe2/<patch>/data.json` + `poe2db.tw` tooltip rules.
   - Inject the post-stage item state (e.g., Fractured target mod `f: ["f"]`) into `startItem`, set `startingStep` to the first supported step, and run Beta's Simulator (`Fixed` -> `Items: 100`) to independently verify the remaining loop.
2. **Always Cross-Check Simulator Currency Counts With `poe.ninja`**: Treat Simulator's **average currency count (`Used`)** and **pass rate (`Percentage`)** as the primary verification outputs; re-multiply `Used` by live `poe.ninja` prices whenever Beta's `prices.json` lags the live league economy.
