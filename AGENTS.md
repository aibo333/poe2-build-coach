# Workspace Agent Rules

## 1. Always Use Absolute Paths in User-Facing Command Lines

- Every command line given to the user in chat responses or documentation **must use absolute paths** (never relative paths such as `.\runs\...` or `./...`) so the user can run the command from any working directory without needing to `cd` first.
- On Windows PowerShell, quote absolute script paths and invoke them with the call operator `&`, for example:
  ```powershell
  & "C:\Users\User\Documents\projects\poe2-build-coach\runs\2026-12-conquerors-duelist-master-of-arms-ds\inject-build-planner.ps1"
  ```

## 2. Never Use Bare English In-Game Terms Without Traditional Chinese Translation

- In all chat responses, guides, planners, and documentation, **never** mention Path of Exile 2 in-game terms (skills, support gems, unique/base items, passive/ascendancy nodes, currency, runes, mechanics, modifiers, etc.) in English alone.
- Every in-game term **must** include its official Traditional Chinese translation (e.g., `中文名稱（English Name）` or `English Name（中文名稱）`).
- Use **`https://poe2db.tw/tw/`** (流亡2編年史繁中站) as the authoritative source for Traditional Chinese translations; verify any unfamiliar term against `poe2db.tw/tw/` instead of guessing or machine-translating.
- When exact English strings are required by technical syntax (e.g., PoE2 Trade API queries or `.build` JSON `id` fields), keep the technical field exact while still providing the Traditional Chinese translation in the surrounding prose, table, or labels.

## 3. Only Use Instant Buyout (`securable`) for All PoE2 Trade Queries & Links

- Every PoE2 Trade API query and generated PoE2 Trade search link **must** set `status: { option: "securable" }` (`Instant Buyout` / 僅限即時直購).
- **Never** use `"available"` (`Instant Buyout and In Person`), `"online"`, `"onlineleague"`, or `"any"`.
