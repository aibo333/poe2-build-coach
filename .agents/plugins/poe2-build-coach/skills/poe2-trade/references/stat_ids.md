# Verified PoE2 Trade Stat & Category IDs

Reference IDs verified against `/api/trade2/data/stats` and `/api/trade2/data/filters`.

## Item Categories (`filters.type_filters.filters.category.option`)

| Category | ID |
| :--- | :--- |
| Dagger | `weapon.dagger` |
| Quarterstaff | `weapon.warstaff` |
| Sceptre | `weapon.sceptre` |
| Trap | `weapon.trap` |
| Helmet | `armour.helmet` |
| Body Armour | `armour.chest` |
| Gloves | `armour.gloves` |
| Boots | `armour.boots` |
| Amulet | `accessory.amulet` |
| Ring | `accessory.ring` |

## Equipment Filters (`filters.equipment_filters.filters`)

- Physical DPS: `pdps: { min: <num> }`
- Evasion Rating: `ev: { min: <num> }`

## Common Stat IDs (`query.stats[0].filters`)

| Stat | ID |
| :--- | :--- |
| `+# total maximum Life` (Pseudo) | `pseudo.pseudo_total_life` |
| `+#% total Elemental Resistance` (Pseudo) | `pseudo.pseudo_total_elemental_resistance` |
| `+#% total to Fire / Cold / Lightning Resistance` (Pseudo) | `pseudo.pseudo_total_fire_resistance` / `pseudo_total_cold_resistance` / `pseudo_total_lightning_resistance` |
| `+#% total to Chaos Resistance` (Pseudo) | `pseudo.pseudo_total_chaos_resistance` |
| `#% increased Movement Speed` (Pseudo) | `pseudo.pseudo_increased_movement_speed` |
| `# to Level of all Melee Skills` (Explicit) | `explicit.stat_9187492` |
| `Gain Deflection Rating equal to #% of Evasion Rating` (Explicit) | `explicit.stat_3033371881` |
| `# to Spirit` (Explicit) | `explicit.stat_3981240776` |
| `Leeches #% of Physical Damage as Mana` (Explicit, Weapons) | `explicit.stat_669069897` |
| `Leech #% of Physical Attack Damage as Mana` (Explicit, Gloves/Rings) | `explicit.stat_707457662` |
| `Adds # to # Physical Damage to Attacks` (Explicit) | `explicit.stat_3032590688` |
| `Adds # to # Fire / Cold / Lightning damage to Attacks` (Explicit) | `explicit.stat_1573130764` / `explicit.stat_4067062424` / `explicit.stat_1754445556` |
| `#% increased Attack Speed` (Explicit) | `explicit.stat_681332047` |
| `# to Level of all Attack Skills` (Explicit, Weapons) | `explicit.stat_3035140377` |
| `Allies in your Presence deal # to # added Attack Physical / Fire / Cold / Lightning Damage` (Explicit, Sceptres) | `explicit.stat_1574590649` / `explicit.stat_849987426` / `explicit.stat_2347036682` / `explicit.stat_2854751904` |
| `Allies in your Presence have #% increased Critical Hit Chance / Critical Damage Bonus` (Explicit, Sceptres) | `explicit.stat_1250712710` / `explicit.stat_3057012405` |
| `Aura Skills have #% increased Magnitudes` (Explicit, Sceptres) | `explicit.stat_315791320` |
| `Minions have #% increased Critical Hit Chance / Critical Damage Bonus` (Explicit, Rings) | `explicit.stat_491450213` / `explicit.stat_1854213750` |
| `Notable Passive Skills in Radius also grant Minions have #% increased Critical Hit Chance / Critical Damage Bonus` (Time-Lost Jewels) | `explicit.stat_3628935286` / `explicit.stat_593241812` |

## Weighted Sum V2 (`type: "weight2"`) Pattern for Interchangeable Mods

Use a second `stats` group with `type: "weight2"` and `value: { min: <threshold> }` whenever a slot accepts any combination of interchangeable mods (e.g., Sceptre ally flat damage or Gloves flat attack damage):

```json
{
  "type": "weight2",
  "value": { "min": 40 },
  "filters": [
    { "id": "explicit.stat_2854751904" },
    { "id": "explicit.stat_849987426" },
    { "id": "explicit.stat_2347036682" },
    { "id": "explicit.stat_1574590649" }
  ]
}
```

## Searching Uniques or Base Types

- Unique by exact name: `{ status: { option: "securable" }, name: "Icefang Orbit" }`
- Base type / Rune / Currency by exact type: `{ status: { option: "securable" }, type: "Greater Desert Rune" }`
