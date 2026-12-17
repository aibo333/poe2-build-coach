# PoE2 Crafting Currency Patch Registry（通貨版號紀錄文件）

- **Current League / Patch**: `Conquerors of Wraeclast (1.0)`
- **Last Verified Date**: `2026-12-17`
- **Last Verified Currency Count (`poe2db.tw/tw/Stackable_Currency`)**: `278` total links (`167` crafting-related)
- **Verification Sources**: `poe2db.tw/tw/` × `Craft of Exile 2 (poec_data.json)`

> **更新協議（Update Protocol・每日最多一次）**：每次執行 `poe2-craft-guide` 做裝試算前，先檢查上方 `Last Verified Date`。**若已為今日日期，當日後續模擬直接跳過 `poe2db.tw` 通貨數量求證**；若非今日日期，才向 `poe2db.tw` 求證當前版本有多少做裝通貨可用，並與本表比對（數量、名稱、效果、最小詞綴等級、停掉狀態）後更新本文件與日期。每日最多檢查一次。

---

## 1. 基礎與進階通貨（Core & Tiered Orbs）

| 通貨名稱（繁中 / English） | 核心效果與最小詞綴等級 | `poe2db.tw` | `Craft of Exile 2` | 版本備註 |
| :--- | :--- | :---: | :---: | :--- |
| `富豪石（Regal Orb）` | 藍轉黃並新增 1 詞綴（無等級保底） | ✅ | ✅ | 基礎通貨 |
| `高階富豪石（Greater Regal Orb）` | 藍轉黃並新增 1 詞綴（最小詞綴等級 35） | ✅ | ✅ | — |
| `完美富豪石（Perfect Regal Orb）` | 藍轉黃並新增 1 詞綴（最小詞綴等級 50） | ✅ | ✅ | — |
| `崇高石（Exalted Orb）` | 為稀有物品新增 1 詞綴（無等級保底） | ✅ | ✅ | — |
| `高階崇高石（Greater Exalted Orb）` | 為稀有物品新增 1 詞綴（最小詞綴等級 35） | ✅ | ✅ | — |
| `完美崇高石（Perfect Exalted Orb）` | 為稀有物品新增 1 詞綴（`poe2db` 標 50 / `CoE2` 標 55） | ✅ | ✅ | 實務以 ≥ 50 試算 |
| `混沌石（Chaos Orb）` | 移除 1 隨機詞並重骰 1 新詞 | ✅ | ✅ | — |
| `高階混沌石（Greater Chaos Orb）` | 移除 1 隨機詞並重骰 1 新詞（最小詞綴等級 35） | ✅ | ✅ | — |
| `完美混沌石（Perfect Chaos Orb）` | 移除 1 隨機詞並重骰 1 新詞（最小詞綴等級 50） | ✅ | ✅ | — |
| `無效石（Orb of Annulment）` | 移除 1 隨機詞綴 | ✅ | ✅ | 常搭 `光明之兆` 使用 |
| `破裂石（Fracturing Orb）` | ≥ 4 詞稀有物品隨機永久鎖定 1 詞綴 | ✅ | ✅ | `褻瀆詞綴` 不可破裂 |
| `神聖石（Divine Orb）` | 重骰物品隨機詞綴數值 | ✅ | ✅ | — |
| `瓦爾寶珠（Vaal Orb）` | 汙染物品，不可預測改動 | ✅ | ✅ | 高風險收尾 |
| `科馬凱的血瓶（Bloodvial of Komaki）` | 在一件**武器**上，將你選擇的一條**後綴**替換為未揭露的 `鮮血標記（Bloodmark）`（可覆蓋已揭露的後綴 `褻瀆詞綴`，且未揭露狀態可再被深淵骸骨覆蓋，形成免 `光明之兆` 的後綴深淵詞無限重骰迴圈） | ✅ | 豁免（未支援） | 1.0 賽季機制道具（詳見第 4 節血瓶系列） |
| `匠鍛符文（Masterwork Rune）` | 將高階符文升階為完美符文（例如 `高階鍛鐵符文` → `完美鍛鐵符文`） | ✅ | ✅ | 常與直接買完美符文存在價差 |
| `阿斯垂德的創造（Astrid's Creativity）` | 鑲嵌於武器可允許同時存在 2 條精髓詞綴（但插槽綁定） | ✅ | ✅ | 雙精髓硬上成本高、慎用 |

---

## 2. 精髓（Essences）

| 通貨名稱（繁中 / English） | 核心效果與詞綴等級（以雙手近戰武器為例） | `poe2db.tw` | `Craft of Exile 2` | 版本備註 |
| :--- | :--- | :---: | :---: | :--- |
| `高階迅捷精髓（Greater Essence of Haste）` | 藍轉黃保證新增後綴 `增加 23–25% 攻擊速度`（詞綴等級 48） | ✅ | ✅ | **非鎖定**；48 等低於 50+ 完美崇高詞，慎用 `削切之兆` |
| `高階探尋精髓（Greater Essence of Seeking）` | 藍轉黃保證新增後綴 `增加 37–46% 暴擊率`（詞綴等級 35） | ✅ | ✅ | 0.5.0+ 已非點數暴率 |
| `高階磨礪精髓（Greater Essence of Abrasion）` | 藍轉黃保證新增前綴 `附加 (21–32) 至 (36–54) 物理傷害`（詞綴等級 48） | ✅ | ✅ | — |
| `完美磨礪精髓（Perfect Essence of Abrasion）` | 黃裝移 1 隨機詞，保證新增前綴 `獲得等同於傷害 25–33% 的額外物理傷害`（72 等） | ✅ | ✅ | — |
| `完美迅捷精髓（Perfect Essence of Haste）` | 黃裝移 1 隨機詞，保證新增後綴 `以此武器擊中且為最後一擊時 20–25% 機率獲得猛攻`（72 等） | ✅ | ✅ | — |
| `完美戰鬥精髓（Perfect Essence of Battle）` | 黃裝移 1 隨機詞，保證新增後綴 `+3 全部攻擊技能等級`（72 等） | ✅ | ✅ | 0.5.0+ 調整後為 +3 |

---

## 3. 深淵褻瀆與預兆（Desecration & Omens）

| 通貨名稱（繁中 / English） | 核心效果與最小詞綴等級 | `poe2db.tw` | `Craft of Exile 2` | 版本備註 |
| :--- | :--- | :---: | :---: | :--- |
| `保存良好的顎骨（Preserved Jawbone）` | 褻瀆稀有武器或箭袋（無高等保底） | ✅ | ✅ | — |
| `古老的顎骨（Ancient Jawbone）` | 褻瀆稀有武器或箭袋（**最小詞綴等級 40**） | ✅ | ✅ | 雙邊皆確認為 40 |
| `左旋／右旋死靈術之兆（Omen of Sinistral / Dextral Necromancy）` | 下次褻瀆只賦予前綴／後綴 | ✅ | ✅ | — |
| `深淵迴響之兆（Omen of Abyssal Echoes）` | 靈魂之井揭露可免費重骰 1 次（3 選 1 變 6 選 1） | ✅ | ✅ | — |
| `光明之兆（Omen of Light）` | 下次 `無效石` 只會移除 `褻瀆詞綴` | ✅ | ✅ | 安全重置褻瀆 |
| `左旋／右旋提升之兆（Omen of Sinistral / Dextral Exaltation）` | 下次 `崇高石` 只加前綴／後綴 | ✅ | ✅ | — |
| `大幅提升之兆（Omen of Greater Exaltation）` | 下次 `崇高石` 改為新增 2 個詞綴 | ✅ | ✅ | 常搭 `高階崇高石` 一次填滿雙空位 |
| `左旋／右旋加冕之兆（Omen of Sinistral / Dextral Coronation）` | 下次 `富豪石` 只加前綴／後綴 | ✅ | ✅ | — |
| `左旋／右旋結晶之兆（Omen of Sinistral / Dextral Crystallisation）` | 下次 `熔劑／完美／腐化精髓` 只移除前綴／後綴 | ✅ | ✅ | — |
| `左旋／右旋抹除之兆（Omen of Sinistral / Dextral Erasure）` | 下次 `混沌石` 只移除前綴／後綴 | ✅ | ✅ | — |
| `左旋／右旋無效之兆（Omen of Sinistral / Dextral Annulment）` | 下次 `無效石` 只移除前綴／後綴 | ✅ | ✅ | — |
| `削切之兆（Omen of Whittling）` | 下次 `混沌石` 移除物品上「詞綴等級最低」的詞綴 | ✅ | ✅ | 務必先用 `Alt` 核對最低等級詞 |
| `黑血者之兆（Omen of the Blackblooded）` | 下次武器或飾品褻瀆必定賦予隨機柯戈詞綴 | ✅ | ✅ | — |

---

## 4. 1.0 新增通貨（`Craft of Exile 2` 未支援・適用豁免規則）

> **豁免規則（Exemption Rule）**：若 `Craft of Exile 2` 尚未支援現行賽季新通貨，則**免除 `Craft of Exile 2` 驗證**（因無意義），改以 **`poe2db.tw` ＋ PoE2 Trade 成品實證** 作為驗證依據；確認效果與風險可控後，**可直接納入主流程**，並標註 `poe2db.tw ✅ / CoE2 未支援豁免`。

| 1.0 新通貨名稱（繁中 / English） | `poe2db.tw` 驗證效果 | `poe2db.tw` | `Craft of Exile 2` | 版本備註 |
| :--- | :--- | :---: | :---: | :--- |
| `瓦爾鐵匠的灌注器（Vaal Blacksmith's Infuser）` | 提高軍用武器品質，可超過上限 +10%（最高 30%），有機率汙染 | ✅ | 豁免（未支援） | 高價成品常見收尾 |
| `君主合金（Sovereign Alloy）` | 移 1 隨機詞，武器保證新增後綴 `增加 20–30% 鑲嵌的物品效果` | ✅ | 豁免（未支援） | 需注意破後綴風險 |
| `超凡合金（Transcendent Alloy）` | 移 1 隨機詞，軍用武器保證新增後綴 `增加 15–20% 物理傷害 + 7–10 全能力` | ✅ | 豁免（未支援） | 需注意破後綴風險 |
| `星界合金（Celestial Alloy）` | 移 1 隨機詞，武器保證新增前綴 `+(327–427) 命中值 + 5–8% 暴擊率` | ✅ | 豁免（未支援） | — |
| `聖化之兆（Omen of Sanctification）` | 下次對稀有物品使用的 `神聖石` 會使其聖化 | ✅ | 豁免（未支援） | 不可逆 |
| `完美熔劑（Perfect Flux）` | 將物品上的技能升級至 20 級 | ✅ | 豁免（未支援） | 非詞綴做裝通貨 |
| `策匠石（Architect's Orb）` | 不可預測地改造一件已汙染的裝備或飾品，或摧毀它 | ✅ | 豁免（未支援） | 高風險汙染改造 |
| `科馬凱的血瓶（Bloodvial of Komaki）` | 在一件**武器**上，將你選擇的一條**後綴**替換為 `鮮血標記（Bloodmark）` | ✅ | 豁免（未支援） | 可與深淵骸骨互蓋（後綴無限重骰深淵詞） |
| `艾爾德拉的血瓶（Bloodvial of Eldra）` | 在一件**護甲**上，將你選擇的一條**後綴**替換為 `鮮血標記（Bloodmark）` | ✅ | 豁免（未支援） | 可與深淵骸骨互蓋（後綴無限重骰深淵詞） |
| `瑞瑟瓦的血瓶（Bloodvial of Rithva）` | 在一件**項鍊或戒指**上，將你選擇的一條**後綴**替換為 `鮮血標記（Bloodmark）` | ✅ | 豁免（未支援） | 可與深淵骸骨互蓋（後綴無限重骰深淵詞） |
| `瑟薇拉的血瓶（Bloodvial of Sevira）` | 在一件**項鍊或腰帶**上，將你選擇的一條**後綴**替換為 `鮮血標記（Bloodmark）` | ✅ | 豁免（未支援） | 可與深淵骸骨互蓋（後綴無限重骰深淵詞） |

---

## 5. 已停掉／改版項目（Deprecated）

| 名稱（繁中 / English） | 狀態 | 備註 |
| :--- | :---: | :--- |
| `均勻加冕之兆（Omen of Homogenising Coronation）` | ❌ 0.4.0 起停止掉落 | 不可納入現行賽季流程 |
| `均勻喜悅之兆（Omen of Homogenising Exaltation）` | ❌ 0.4.0 起停止掉落 | 不可納入現行賽季流程 |
