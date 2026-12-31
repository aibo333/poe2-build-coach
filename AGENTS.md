# Workspace Agent Rules

Keep this file minimal. Load the matching domain skill below before executing domain-specific tasks.

## Always-On Invariants

1. **Absolute Paths in User-Facing CLI Commands**: Every command line given to the user in chat or docs must use absolute paths (never `.\...` or `./...`). On Windows PowerShell, quote absolute script paths with `&`, e.g. `& "C:\Users\User\Documents\projects\poe2-build-coach\runs\...\script.ps1"`.
2. **Bilingual PoE2 Terminology (`中文（English）`)**: Never write Path of Exile 2 in-game terms (skills, supports, items, passives, currencies, runes, mechanics, modifiers) in bare English. Always include the official Traditional Chinese translation verified against `https://poe2db.tw/tw/`. Keep exact English only where technical syntax requires it (e.g. Trade API / `.build` IDs) while translating in surrounding text/tables.
3. **Tool-First Data Acquisition**: Prefer programmatic APIs, CLI scripts, and Build Planner / PoB2 build-code workflows over brute-force browser clicks or visual scraping. Stop and ask the user before attempting repetitive manual UI automation.

## Skill Routing (Load On Demand)

| Task / Trigger | Skill to Load |
| :--- | :--- |
| Build planning, character audit, **Solved Exile simulation & live-game 1:1 calibration**, gear/tree upgrade ranking, **budget sweet-spot enumeration** | `poe2-build-coach` |
| **PoE2 Trade (`securable`) live price-checking**, rate-limit discipline, **progressive budget-bucketed sweep**, verified Trade URLs | `poe2-trade` |
| Crafting probability/cost simulation, step-by-step crafting guides, reverse-engineering Trade crafts | `poe2-craft-guide` |
| Craft of Exile 2 JSON database queries or automated Monte Carlo simulation | `poe2-craft-of-exile` |
| Dissecting Bilibili / YouTube PoE2 build or crafting guide videos & Opus articles | `poe2-video-extractor` |
