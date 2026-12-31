---
name: poe2-trade
description: Query live Path of Exile 2 Trade listings, check rare/unique/rune prices, and generate direct PoE2 Trade URLs via chrome-devtools MCP inside the user's logged-in Chrome tab. Use when price-checking PoE2 gear, planning upgrade budgets, or verifying live buyouts.
---

# PoE2 Trade Live Price-Checking

Query `pathofexile.com/api/trade2` same-origin inside the user's already-logged-in Chrome tab via `chrome-devtools` MCP (`--autoConnect`). This preserves the user's session without stealing window focus or triggering Cloudflare challenges.

## Workflow

1. **Locate the PoE2 Trade tab.** Call `list_pages` on the `chrome-devtools` MCP server and find a tab whose URL starts with `https://www.pathofexile.com/trade2/`.
   - If no PoE2 Trade tab is open, ask the user to open and log in to `https://www.pathofexile.com/trade2/search/poe2/<League>` in Chrome (never bypass login or Cloudflare challenges).
   - **Done when:** you have the target `pageId` and exact URL-encoded `<League>` segment (e.g., `Conquerors%20of%20Wraeclast`).

2. **Resolve exact stat & category IDs & enforce Prose-to-Query Fidelity.** Consult [`references/stat_ids.md`](references/stat_ids.md) for common IDs. For any unlisted mod or category, query `/api/trade2/data/stats` or `/api/trade2/data/filters` via `evaluate_script` (`waitForStableDom: false`) on `pageId`.
   - **Prose-to-Query Fidelity (`推薦條件必須完整寫進連結，善用 weight2 加權總和`):** Never mention a required mod in prose (e.g., "plus flat damage", "plus resistances") while leaving it out of the PoE2 Trade query. Whenever a slot accepts any combination of interchangeable mods (e.g., Gloves/Rings flat Physical/Fire/Cold/Lightning attack damage, or Sceptre `Allies in your Presence deal # to # added Attack Phys/Fire/Cold/Lightning Damage`), add a **`type: "weight2"` (Weighted Sum V2)** stat group with an explicit `value: { min: <threshold> }` (e.g., `40`) alongside the mandatory `type: "and"` group so the delivered link is immediately actionable without manual filter edits.
   - **Done when:** every filter in your planned queries uses an exact verified `stat` or `category` ID and matches every requirement stated in your recommendation text.

3. **Run batched searches with strict anti-ban rate-limit spacing.** Use the reusable helper in [`references/query_template.js`](references/query_template.js) inside `evaluate_script` (`waitForStableDom: false`) to:
   - Strictly **Concurrency = 1** (sequential `await` only; NEVER `Promise.all` on search/fetch endpoints).
   - `POST /api/trade2/search/poe2/<League>` with `status: { option: "securable" }` (Instant Buyout only) and `sort: { price: "asc" }`.
   - Set `misc_filters.filters.identified: { option: "true" }` on uniques/rares where unidentified rolls hide critical stats (e.g., `Pragmatism` charm slots), set `misc_filters.filters.corrupted: { option: "false" }` whenever the target slot still needs anointing, socketing, rune swaps, or re-catalyzing, and explicitly filter `equipment_filters.filters.rune_sockets: { min: <N> }` when pricing target socket counts (e.g., 2-socket helmets/gloves/boots or 3-socket body armours).
   - **Never quote corrupted low-socket bricks or unidentified items as the baseline price for usable/target-socket gear, and NEVER claim an `Artificer's Orb（巧匠石）` can add beyond PoE2's normal socket cap:**
     - **PoE2 `Artificer's Orb（巧匠石）` Normal Max Sockets**: **1 socket** for 1H Weapons, Sceptres, Shields, Helmets, Gloves, Boots; **2 sockets** for 2H Weapons (Quarterstaves/Bows/2H Maces) and Body Armours.
     - Getting **2 sockets on a Sceptre / 1H Weapon / Helmet / Gloves / Boots** (or **3 sockets on a 2H Weapon / Body Armour**) requires either an **Exceptional base** (uncorrupted extra socket) or **Vaal Corruption**—you CANNOT buy a 0/1-socket Sceptre and Artificer it to 2 sockets! Always explicitly filter `equipment_filters.filters.rune_sockets: { min: 2 }` when pricing 2-socket Sceptres/Helmets/Gloves/Boots.
     - Always disclose exact **socket count (`sockets`)**, **corruption state (`corrupted`)**, and **identification state** side-by-side in every price quote (separating Uncorrupted baseline vs. Corrupted extra-socket ceiling when relevant).
   - Always extract and inspect `properties` (Catalyst quality type & `%`), `corrupted`, `sockets`, `runeMods`, `enchantMods`, `implicitMods`, and `explicitMods` from `/fetch`. **Never compare Jewelry/Armour rolls at face value without checking Catalyst Quality (`Quality (Life/Resistance/Attribute Modifiers)`) and `runeMods`** — e.g., `+20%` Life Quality on a `+226` Life amulet hides a `~189` base roll, whereas a `0%` quality `+221` Life amulet reaches `+265` after Flesh Catalysts; conversely, on an **uncorrupted** ring/amulet, an unwanted Catalyst quality can be overwritten by applying a different Catalyst.
   - Wait **`≥ 1000ms`**, then `GET /api/trade2/fetch/<first-4-ids>?query=<searchId>&realm=poe2`.
   - Wait **`≥ 3000ms`** between consecutive searches (safely under official `3:5:60` account limit).
   - Cap each batch to **at most 4 searches**, keep total searches **`≤ 10 / 60s`** (safely under `15:60:120` IP limit), and wait **≥ 15s** between batches.
   - **Immediate abort on `429`**: if any call returns HTTP `429`, stop the batch immediately (`break`), read `Retry-After`, and wait `Retry-After + 5s` before resuming.
   - **Mandatory Live `total > 0` & Verbatim Link Gate**: NEVER hand-encode, recycle old hashes, or deliver an untested PoE2 Trade URL. Every delivered link MUST come verbatim from that session's `POST /api/trade2/search` `id` (respecting rate limits; public `/api/trade2/search` works directly via Python when Chrome DevTools isn't attached, subject to anonymous filter-count limits), confirming `total > 0` and realistic page-1 buyouts calibrated to the target price bucket.
   - **Done when:** every requested item returns its live lowest buyout prices, verified `total > 0`, verified base rolls (with Quality/Corrupted/Rune state), and verbatim `https://www.pathofexile.com/trade2/search/poe2/<League>/<searchId>` link.

4. **Progressive Budget-Bucketed Sweep Protocol (`漸進區間遍歷搜尋協議` — Never Eyeball Sweet Spots).**
   - Whenever the user asks to find the "sweet spot" or best-CP listing(s) within a budget `[0, B]`, **never** rely on a single `price: asc` query from `1D` (which gets flooded by low-tier items) and **never** guess a price range by intuition.
   - Partition `[0, B]` into fixed-width price buckets of size `Δ` (e.g., `Δ = 20D`: `1–20D`, `20–40D`, `40–60D`, `60–80D`, `80–100D`) using `trade_filters.filters.price: { min, max, option: "divine" }`.
   - Query each bucket sequentially in batches of `≤ 4` searches (with `≥ 15s` cooldown between batches), fetching top candidates per bucket, stripping flat-damage rune inflation and Catalyst quality inflation to expose true naked DPS/stats, raw Tier, and socket potential.
   - **High-Budget Uncorrupted Gear (`≥ 20D–40D+`): Affix Structure & Tier Over Current Roll (`高價未汙染裝：詞綴階級 Tier 與結構優先於當前 Roll 值`)**:
     - When shopping for `corrupted: false` gear in the `20D–40D+` range, `1× 神聖石（Divine Orb）= 1D` is negligible relative to `10D–40D` price tiers. **Never filter out T1 low-roll / 0%-quality bargains by setting overly tight roll `min` floors.** Set `min` floors to the **bottom of the target Tier** (verified from `poe2db.tw` / Trade tier table) and prioritize **un-Divinable properties**: **Base Type utility** (e.g., `紫晶戒指（Amethyst Ring）` Chaos Res, `潛能之戒（Unset Ring）` +1 Skill Slot), **exact Tier (`T1 > T2`, since T1 low-roll Divines cleanly above T2 max-roll)**, **effective affix count (zero dead mods)**, and **`+20% 最大品質上限` (`40%` Catalyst cap)**.
     - Always extract `item.extended.mods.explicit` (`tier`, `magnitudes`) from `/api/trade2/fetch` alongside `properties` (Catalyst quality) so every candidate's exact **Tier (`T1/T2/T3`)** and **Divinable ceiling** are reported side-by-side with its current roll.
   - Present all viable candidates across every bucket and pass them to `poe2-build-coach` (Solved Exile) for exhaustive computation before naming any sweet spot.

5. **Verify EHP & resistance math (when planning upgrades).** Before recommending gear swaps, diff every replaced slot's Life, Fire/Cold/Lightning/Chaos resistances, and available Rune sockets (`Greater` resistance rune = `+18%`, `Artificer's Orb` adds sockets) against the character's current panel so the final setup remains 75% ele-res capped with healthy EHP.

## API Gotchas (Verified Live)

- **`explicitMods` / `implicitMods` are objects in PoE2 Trade API**, not plain strings. Extract text via `typeof m === 'string' ? m : (m?.description || '')` and strip `[Tag|Label]` markup before displaying.
- **Instant Buyout only filter:** Always use `status: { option: "securable" }` (`Instant Buyout` only; never `"available"` or `"online"`) so results reflect direct instant-buyout listings without in-person whispering.
- **Currency, Runes & Catalysts:** PoE2 Trade single-item buyouts for runes/orbs often start at `1 chance`–`1 chaos`; cross-check bulk rates on `poe.ninja` Economy (in-game Currency Exchange is usually cheaper and faster for consumables like `Artificer's Orb` and `Whetstone`). **PoE2 has NO all-elemental-resistance ("Prismatic") Catalyst** — elemental catalysts are single-element only (`Xoph's` Fire / `Tul's` Cold / `Esh's` Lightning) and cost `1–2+ Divine` for 20x. Never plan a ring budget around catalyzing all elemental resistances; buy rings whose **raw un-catalyzed resistances** already cap Fire/Cold/Lightning, and reserve cheap `Flesh Catalyst` (Life) for high-base Life jewelry like `Reins of the Lord`.
