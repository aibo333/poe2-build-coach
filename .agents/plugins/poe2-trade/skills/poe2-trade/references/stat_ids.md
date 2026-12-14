# Verified PoE2 Trade Stat & Category IDs

Reference IDs verified against `/api/trade2/data/stats` and `/api/trade2/data/filters`.

## Item Categories (`filters.type_filters.filters.category.option`)

| Category | ID |
| :--- | :--- |
| Dagger | `weapon.dagger` |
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

## Searching Uniques or Base Types

- Unique by exact name: `{ status: { option: "available" }, name: "Icefang Orbit" }`
- Base type / Rune / Currency by exact type: `{ status: { option: "available" }, type: "Greater Desert Rune" }`
