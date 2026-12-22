# `Sigismund_OmO` 高閃避＋95% 偏斜轉型方案總覽（2026-12-22）

- **角色**：`Sigismund_OmO`（Lv 94 **決鬥者 Duelist** ／ **萬兵之主 Master at Arms**）
- **參考人物**：`TanxianjiaQS`（Lv 97 萬兵之主，[poe.ninja](https://poe.ninja/zh-tw/poe2/builds/conquerorsofwraeclast/character/Tanxianjia-6337/TanxianjiaQS)，Solved Exile 實測：`228,131` DPS、`2,442` 生命、`16,699` 閃避 / `39%`、`21,882` 偏斜 / `97%`、`27,565` EHP）
- **鎖定條件**：
  - 預算：`32` **神聖石（Divine Orb）** ＋ `300` **混沌石（Chaos Orb）**
  - 目標：`2,000+` 生命、`95%+` 偏斜、`75%` 三元素抗性、`>0%` 混沌抗性、`80` 智慧開光環、零紅字
  - 保留部位：武器組不動、沿用現有 **敏銳敕令 遠古護面盔（Decree of Acuity）**、繼承舊閃避手套 `Torment Vise`（**宏偉護腕 Grand Bracers**）、沿用現有雙戒 `Chimeric Band` 與 `Loath Coil`、沿用 **水井之心 鑽石（Heart of the Well，`47%` 胸甲閃避＋擊中 1 盛怒）**、忽略武器組 III

---

## 一、四套機體同基準實測對照（Solved Exile，`30` 狂怒＋戰吼）

| 指標 | **原機體（純血量流）**<br>限制之令＋君主之韁 | **方案 A（點 側身之擊）**<br>[`6zysece`](https://app.solvedexile.com/b/6zysece) | **方案 B（不點 側身之擊）**<br>[`enraktc`](https://app.solvedexile.com/b/enraktc) | **方案 C（懦夫腰帶＋反抗）**<br>[`vp2k3y7`](https://app.solvedexile.com/b/vp2k3y7) |
| :--- | :--- | :--- | :--- | :--- |
| **剔骨（Eviscerate）DPS** | `254,487`（命中 `94%`） | `142,789`（命中 `100%`） | `~121,370`（命中 `100%`） | **`167,836`**（命中 `100%`） |
| **最大生命（Life）** | `3,728` | `2,578` | `2,463` | **`2,336`** |
| **有效生命值（EHP）** | `11,909` | `16,156`（`+35.7%`） | `27,500`（`+130.9%`） | **`30,483`（`+156.0%`，`2.56x`！）** |
| **閃避值／閃避率** | `798` / `8%` | `20,088` / `44%` | `23,256` / `70%` | **`28,942` / `74%`** |
| **偏斜值／偏斜機率** | 幾乎無 | `19,219` / `95%`（Lucky） | `36,334` / `95%`（站樁） | **`34,811` / `95%`（站樁）** |
| **護甲／物理減免** | `1,663` / `15%` | `4,756` / `33%` | `4,949` / `34%` | **`8,213` / `46%`** |
| **四抗（火／冰／電／混）** | `70% / 75% / 70% / 20%` | `75% / 75% / 75% / 17%` | `75% / 75% / 75% / 17%` | **`75% / 75% / 75% / 5%`** |
| **三圍（力／敏／智）** | `247 / 166 / 80` | `229 / 163 / 80` | `228 / 163 / 80` | **`232 / 178 / 81`** |
| **精魂（Spirit）** | `4 / 154` | `14 / 134` | `14 / 134` | **`15 / 135`**（風魔＋裂碎＋狂戰＋充能調節） |
| **關鍵特徵** | 血厚但幾乎無閃避偏斜 | 最省天賦點、需點側身之擊 | 無側身之擊、無移動條件 | **最強平衡：最高 EHP＋高閃避＋95% 偏斜＋高 DPS＋零移動條件** |

> 每個 Solved Exile 連結皆支援右上 **「分享 → 下載 `.build` / 複製檔案內容」**，可直接匯入遊戲內建構規劃器（Lv 94 `118 / 118` 點）。

> [!WARNING]
> **舊草案（`6zysece` / `enraktc` / `vp2k3y7`）虛構產物審計與勘誤（經 `https://poe2db.tw/tw/` 詞綴庫核實）**：
> 1. **`綠寶石（Emerald）` 珠寶非法詞綴**：PoE2 的 `綠寶石（Emerald）` 合法顯式詞綴包含 `增加 (12—18)% 閃避值`，但**完全沒有一般顯式元素抗性（火／冰／電抗）**，僅能透過**瓦爾腐化附魔基底（Corrupted Enchant）**取得單條 `+(5—10)%` 單元素抗性。舊版 `6zysece`、`enraktc`、`vp2k3y7` 中的兩顆模擬綠寶石為虛構產物，已全數作廢。
> 2. **`Solar Medallion`（日耀項鍊）5 後綴非法結構**：舊版 `vp2k3y7` 的模擬項鍊同時塞入了 `+3 近戰技能`、`+10 全能力`、`+25 力量`、`+30% 火抗`、`+20% 冰抗` 共 **5 條後綴**（PoE2 稀有項鍊上限為 3 前 3 後），亦為虛構產物，已全數作廢。

---

## 一之二、【已驗證可行方案】天賦盤＋實品一體共構零紅字版（首選 [`hh974rr`](https://app.solvedexile.com/b/hh974rr) vs 舊盤對照 [`c3hgqnp`](https://app.solvedexile.com/b/c3hgqnp)）

已嚴格依循 Repo 工作流三道閘門（**`poe2db.tw` 詞綴池複查 → PoE2 Trade `securable` 即時直購實品核實 → Solved Exile 天賦盤＋實品＋真實符文插槽零紅字驗算**）完成重建，**並將 [`8n9su54`](https://app.solvedexile.com/preview#b=8n9su54) 偏斜天賦盤一體重構至 Lv 94 `118/118` 點**（移除流血／夥伴限定點，就近直點 **野獸之皮 Beastial Skin** 解放項鍊塗油給 **持久偏斜 Enduring Deflection**，並納入 **反抗 Defiance**、**訓練偏斜 Trained Deflection**、**傳導擁抱 Conductive Embrace**、**無痛之軀 Feel no Pain**）：

| 指標 | **原機體（純血量流）** | **舊盤實品版**<br>[`c3hgqnp`](https://app.solvedexile.com/b/c3hgqnp) | **首選：`8n9su54` 偏斜盤共構版**<br>[`hh974rr`](https://app.solvedexile.com/b/hh974rr) | 達標判定 |
| :--- | :--- | :--- | :--- | :--- |
| **剔骨（Eviscerate）DPS** | `254,487`（命中 `94%`） | `162,369`（命中 `100%`） | **`152,123`**（命中 `100%`，另含稀傳傷／猛攻／擊殺攻速） | ✅ |
| **最大生命（Life）** | `3,728` | `2,152` | **`2,252`（`+100`）** | ✅（`>= 2,000`） |
| **有效生命值（EHP）** | `11,909` | `26,030` | **`27,134`（`+127.8%`，`2.28x`！）** | ✅ |
| **元素單擊承受（火/冰/電）** | — | `7,686 / 7,686 / 7,686` | **`8,043 / 8,043 / 8,662`** | ✅ |
| **閃避值／閃避率** | `798` / `8%` | `28,032` / `73%` | **`25,168` / `71%`** | ✅ |
| **偏斜值／偏斜機率** | 幾乎無 | `34,411` / `95%`（扣 `-5%` 偏斜減傷） | **`30,956` / `95%`（站樁）＋ `+9%` 偏斜減傷補償** | ✅（`>= 95%`） |
| **護甲／物理減免** | `1,663` / `15%` | `8,047` / `44%` | **`5,379` / `36%`** | ✅ |
| **四抗（火／冰／電／混）** | `70% / 75% / 70% / 20%` | `75(+6)/75(+0)/75(+3)/2%` | **`75%(+2%) / 75%(+0%) / 77%(+22%) / 2%`** | ✅（電抗上限 `77%`） |
| **移動速度** | — | `+31.0%` | **`+40.6%`（`+9.6%`！）** | ✅ |
| **三圍（力／敏／智）** | `247 / 166 / 80` | `229/228` · `161/160` · `81/80` | **`230/228` · `161/160` · `83/80`** | ✅（全綠零紅字） |
| **精魂（Spirit）** | `4 / 154` | `18 / 138` | **`18 / 138`**（風魔＋裂碎＋狂戰＋充能調節） | ✅（無赤字） |
| **珠寶配置** | 3 顆 | 3 顆 | **2 顆（`水井之心` ＋ 1 顆 `2C` 腐化綠寶石）** | ✅ |
| **總實品採購成本** | — | `21D + 5C + 5EX` | **`21` 神聖石 ＋ `5` 混沌石**（另加符文與塗油耗材約 `1–2D`） | ✅（預算 `32D + 300C`，尚餘 `~10D`） |

### 實品採購與鑲嵌清單（[`hh974rr`](https://app.solvedexile.com/b/hh974rr) 全數通過 `poe2db.tw` 與 PoE2 Trade `securable` 雙複查）

1. **胸甲（`10` 神聖石）**：`Plague Coat`（`Slipstrike Vest`，未汙染，`2,333` EV 含原符文、`23%` 偏斜、`+39%` 冰冷抗性、`+20%` 混沌抗性，`2` 槽）→ 改插 **1× 完美鍛鐵符文（Perfect Iron Rune，`20%` 閃避）＋ 1× 奎爾珊的守護符文（Craiceann's Rune of Warding，`-50%` 詛咒效果）**。
   - [高閃避＋偏斜＋混抗＋元素抗胸甲直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32Q0WrDMAxF_0XPIyT1w0J_ZQzjOberwIk9Wy4rJf8-uR0sZbQYbAnrnivpQkWc1EL7C8UkHBfaU4Gv2X0E0PpCBw6CfC2Qc4Ld5JvQO8FnzOc7jstzrLnzRxShdVUYviqnGYs8wODU7plVvRv6_qqZufhHrjHnmgTTne3BhYLmp-I2nZa-3ZpvPS0TbYbSD1Y14TsF9ixdE1jTG2Neh3EctPbkQsVfWzvF_opSQZ1id3usRHHB-qOLxWYUVtLi8Q8wjM8BCGgL0ugJxOhq3vX8AK4iANa_AQAA)
2. **項鍊（`11` 神聖石）**：`Carrion Braid`（**緋紅項鍊 Crimson Amulet**，未汙染，3 前 3 後合法：`+3` 全部近戰技能、`+38` 精魂、`+25` 力量、`+32%` 閃電抗性）→ 因天賦盤已就近直點 **野獸之皮（Beastial Skin）**，項鍊塗油改塗 **持久偏斜（Enduring Deflection，`+20%` 閃避＋`+3%` 偏斜抵禦傷害量）**！
   - [`+3` 近戰＋精魂 `>=30`＋元素抗性未汙染項鍊直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WO0Y7CIBBF_2WeTaNVt9Zf2Wwall4NCS2EGTZrDP_usD5YoxseGOCew70Si5HMdLxSiOLCTEdi2JzMtweVFZ2cF6S_gFwihsV5MVojOId0efIYa8Gst42ZsodQKSqcHNv_LCGlHAXjk-ZkPKOyCte2Gv28l6l_zCMtSuqDU5rwG72zTpoKDP3m0O36VoM_xmdU--RUvVXlW2DbHzbtbt11H6_M-gFFRh5Dc98GCWL8AI8Jc50S2KlttniRtPtSvnTdAN4Taht_AQAA)
3. **鞋子（`1` 混沌石）**：**阿茲里的金履（Atziri's Step，2 槽已汙染）**（`30%` 移動速度、`+79` 生命、`55%` 偏斜、`-12%` 偏斜抵禦傷害量，`+127` 閃避值；若挑選 `-6%`～`-8%` 低懲罰數值，搭配天賦 `+9%` 偏斜減傷補償可讓偏斜抵禦傷害量直接轉正！）→ 實插 **2× 高階沙漠符文（Greater Desert Rune，`+36%` 火焰抗性）**。
   - [2 槽阿茲里的金履直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA02NwQrCMAyGX0Vy8TLEWcGym8_gUWTULUKw67o2FXX03c16kCWX5Ev-_58hsuEUoZlh9EyjgwYidimYu0XIFTgzoLAzfynQNm4ujB4qeJBlDEWHUyI_oON2BVdjSA7bOHZP5LIPJCGHLFWVdIHXGfjjlxzj-rW7HKgXjG9vqSPeLYJW7ZVSp1rrWn5fxib8-x51zjfpH2URvV_ZAAAA)
4. **腰帶（`2` 混沌石）**：**懦夫的遺產（Coward's Legacy，腐化附魔 `+11~14` 力量）**（附魔 `+14` 力量抵銷 `-18` 力量 → 淨 `-4` 力量、`+23` 敏捷）。
   - [附魔力量懦夫的遺產直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAAyWNwQrCMBBEf0X24qUKvfbq1T8QKWuz1kCaDdlNpYT8u1vLHAbezDAVRFGLwFCBk3qOMIDQVDK-AkHrIOJCxm78xezOcrrTjNMG3X9ou0cF3dJewegMv31QykfgneEkVBxfDxuVFcMominO-rH-iqHQfr94-770fWtP0w_9e2ysmQAAAA)
5. **珠寶 2（`2` 混沌石）**：合法腐化附魔基底 **綠寶石（Emerald）**（`Damnation Joy` `2C`：`+10%` 冰冷抗性腐化附魔＋`18%` 閃避值）；珠寶 1 沿用既有 **水井之心（Heart of the Well）**。
   - [`15%+` 閃避＋`10%+` 冰抗腐化綠寶石直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA2WNwQrCMBBE_2XPRVpLi_TuV4iEmKywsG1CshGl5N_dWj3JHgZm5u2skMVKyTCtEKJQWGCCjK4ke2OE2oC8Iqp3njFZ9tB8AO1f1l9kl82-EwumPSCvNj4jkyM5bIA5du3Yj8PQn7T7sFxwm5xJ97qh1uYLxYzFh8MuRoJYNi6wNwkz6aPF4T_f1nrVewMt9jA_zAAAAA)
6. **天賦樹（直接照抄 [`hh974rr`](https://app.solvedexile.com/b/hh974rr)）**：
   - 以 [`8n9su54`](https://app.solvedexile.com/preview#b=8n9su54) 為骨幹完成 Lv 94 `118/118` 共構：直點 **野獸之皮（Beastial Skin）**、**反抗（Defiance）**、**訓練偏斜（Trained Deflection，`+6%` 偏斜減傷）**、**強化反射（Enhanced Reflexes）**、**傳導擁抱（Conductive Embrace，`+10%` 電抗＋`+2%` 最大電抗）**、**無痛之軀（Feel no Pain）**、**寶石愛好者（Gem Enthusiast）** 與 `+5%` 火焰抗性小點，三圍與四抗全數零紅字。

---

## 二、核心實測結論紀錄

1. **稀有偏斜鞋（`23%` 偏斜）vs 阿茲里的金履（Atziri's Step，`50%–54%` 偏斜，`1` 混沌石）**：
   - Solved Exile 實測稀有偏斜鞋即使搭 `15D` 頂胸甲 `Victory Coat`（`2,755` 閃避、`26%` 偏斜）也僅達 `86%` 偏斜機率；改穿 **阿茲里的金履（Atziri's Step，`1` 混沌石）** 即可輕鬆達標 `95%`。
2. **不點 側身之擊（Glancing Blows）的 `95%` 偏斜門檻**：
   - Solved Exile 計算機實測門檻為 **`~32,155` 偏斜值**（非口算的 `100,000+`），完全可透過天賦＋塗油 **野獸之皮（Beastial Skin）**＋**反抗（Defiance）** 站樁達標，無須任何「移動時」限定條件。
3. **`18` 神聖石長劍 `EMPYREAN SCRATCH`（已汙染、`703.13 pDPS`、`+3` 攻擊）實測**：
   - Solved Exile 實測僅比現有主手 `Vengeance Gutter` 高 **`+11.2%` 單體 DPS**，且倒扣 `-21` 敏捷（導致紅字穿不上），CP 值極低，已確認不買。
4. **方案 C（懦夫的遺產 Coward's Legacy ＋ 反抗 Defiance）核心解法**：
   - 胸甲選高閃避＋偏斜＋`20%+` 混抗基底（如 `Grim Ward` `8D`，`2,394` EV / `24%` 偏斜 / `+23%` 混抗），雙孔插 **1× 完美鍛鐵符文（Perfect Iron Rune）＋ 1× 奎爾珊的守護符文（Craiceann's Rune of Warding，`50%` 減少詛咒效果）**，將絕望詛咒扣混抗砍半（`-35% → -17.5%`）讓混抗轉正至 `+5%`。
   - 精魂光環改開 **風魔舞者（Wind Dancer，`30`）＋ 裂碎刺刃（Jagged Edge，`30`）＋ 狂戰（Berserk，`30`）＋ 充能調節（Charge Regulation，`30`，不串食人）＝ `120 / 135`**，攻速與 DPS 同步拉回 `167,836`。

---

## 三、已驗證 PoE2 Trade 即時直購連結（全數為 `securable`）

- **阿茲里的金履（Atziri's Step，`>=50%` 偏斜，`1` 混沌石起）**：[直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAAyWNwQrCMBBEf0X24qVISxBLb36DRymybVdYSNOQbEQb8u9ulLm9mcdkiIKSIgwZNi-8ORgg0pwCTpagNOBwJWVX2TnwMR5uQh6an6bWPYN8fB2gWxQ_2QqFf8GLYnp7yzPLqQoP0xpjLl3fd7p9oU1Uj1fW13Nbyqj5Alc0_cOSAAAA)
- **高閃避＋偏斜＋混抗胸甲（`EV >= 2,350`、`>=24%` 偏斜、`>=15%` 混抗，未汙染，`7–8` 神聖石起）**：[直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WP_WoCMRDE32X_lsMzlYqvIiWkuVUXcpc0uzkqknfvRgueiATyQeY3M3sFFieFYX-FmITiBHtg9CW774BQV3CkIJhvArkktIv34uqd4Cnmy5OPy2MsufNnZIFa1Qx_CqURJ3ljg3PbR1J6Y7brGzMS-3epMeeSBIen2KMLjC1P4TadSg_38q3TNMBiKP0gpQF_UyBP0jXAmrUx5rPf7XrVzi4UfNT6UNt_KDGWIXb3w0oUF6w_u8g2I5M6TR5fDPptrV-6_gAyvzKcegEAAA)
- **`+3` 近戰＋生命＋精魂項鍊（未汙染，`15` 神聖石起）**：[直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WP0QrCMAxF_yXPMrY5nPNXREbsMgl0trSpKOK_m6rghkgf2iT33JveIQpKirC7g_PC7gw7iGRSwKMleKxgZCsUXgK5eepn9expUOjkwm3hg8ZQjNotcEqWJNsFDCxLmbY06aHDiaP5F-BCSF5oWKAj2vhiFc4fUen-vWeOPw8w218HrDTQ1Vs2LEUG-q7atk1Xq_CCNlF2n1it12r5AXykNLjiffXiBG1veaQfpirLL7WMWXfbqm7Ktt38ULVCBz1Pk6znYYsBAAA)
- **`+2` 近戰＋生命＋閃避項鍊（未汙染過渡，`10` 混沌石起）**：[直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WP6wrCMAyF3yW_Zezi_VVERuwyCXS2tKk4xHc3VcENkf5ok5zvnPQOUVBShP0dnBd2F9hDJJMCnizBYwE9W6HwEsjoqZ3Uk6dBobML48wHjaEYtVvgkCxJtgsYWOYybWnSQ4cDR_MvwIWQvFA3Q3u08cUqnD-i0sN7zxx_6WCyvw5YaaCbt2xYigy0u2q7We5qFV7RJsruA6t1rZYfwEdKnSveVytO0LaWe_phqrL8UvOYuirXzXq1arY_VKPQUc8TVnhVfYsBAAA)
- **稀有高血＋力量＋火冰腰帶（方案 A / B 用，`5` 混沌石起）**：[直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA6WPwQqDMAyG3yXnMeZ281XGkFqjC1QrSToQ8d0X9aLItsPooU3yf_-fjiDqNAnkI8ReKXaQg6BP7MqAMJ2gpqDIi0CHHotNvXl6p9hEHnY-znsUse65xKCzGTsm3YusZTmTDVsS_8k-MqdesdqhtQuysAbP3zDpfd1yDu8q2GxvAzIaesFUxfN6FRrVhSJQjaZ9uZBwDmjJ3LPsYr5fqJoYC0Yhi-780eD2g_cxVP_wooxdo88DeDXwYecN1Ru1GNwBAAA)

---

## 四、項鍊與鞋子深度調查（2026-12-22 追加實測）

### 1. 項鍊價格階梯（`+2` vs `+3` 近戰 × 精魂 × 力敏總和，皆未汙染、`securable`）

- **Solved Exile 實測**：在 [`hh974rr`](https://app.solvedexile.com/b/hh974rr) 上，`+3` 近戰（`152,123` DPS）比 `+2` 近戰（`139,101` DPS）高 **`+9.36%` 總 DPS**。
- **搜尋重點**：因天賦樹過路屬性點可自由在力量／敏捷／智慧間切換，採購項鍊時改用 **`(力量 + 敏捷) 總和` 權重搜尋**（刻意排除智慧，避免未來不需高智慧時浪費詞綴），並需手動核對**真實顯式生命**（因 `pseudo_total_life` 會把力量當 `×2` 生命計算，但 **巨人之血 Giant's Blood** 實際減半）。

| 檔位組合（未汙染、`securable`） | 起跳實價 | 代表實品與直購連結 |
| :--- | :--- | :--- |
| **`+2` 近戰 ＋ 精魂 `>=30` ＋ 生命 `>=80`** | `3–5D` | `Horror Clasp`（`3D`）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WOyw6DIBBF_2XWjVFr6uNXmsZQHBsSFAJDU2P89w51UY1tWMDAPYc7gydBwUMzg7GkzAgNeJTBibtGWE7QK03oPgGaLLabeXOUgvBh3LTzCCnRe75NxBA0EiwLCwfl5T-LcS5Ywm6n6YX2GFmGY1uOXtcy8Y-xg01JflBMA76sVlJREoG2zqqyqHMOPoUOGO2DYvWZlT-Bc11leZGW5eXIpF_IegydSdatJUNCt1r1eIAqhm683tecr3NvAQAA) |
| **`+3` 近戰 ＋ 無精魂 ＋ 生命 `>=80` ＋ 抗性 `>=25%`** | `5–6D` | `Victory Medallion`（`6D`，`+122` 生命）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32O0U7DMAxF_8XPqIIBYtuvIFSF9BZZcpsodhDTlH_HYTx0mkB5iJ34HN8zqQWrSsczpWycVjqSItYS3gXU7mhmMZSfATtljJt-U8Zg-EjldOUJMULVX4ewVIFRay5cWONfllRKzYbpSjMHUXTW4Z7WR18vYfqOdaJNSP9gpwlfWTiyDR0YDw_7l6fDzgc_g1R0-8KufnTlL5AVdUrD5RotWZBReMYNs7__H4JgwdqrAmVfv8Zbye65tTc_386pUvh_AQAA) |
| **`+3` 近戰 ＋ 精魂 `>=30`（無生命）** | `10–12D` | `Carrion Braid`（`11D`，`+25` 力量、`+32%` 電抗）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WO0Y7CIBBF_2WeTaNVt9Zf2Wwall4NCS2EGTZrDP_usD5YoxseGOCew70Si5HMdLxSiOLCTEdi2JzMtweVFZ2cF6S_gFwihsV5MVojOId0efIYa8Gst42ZsodQKSqcHNv_LCGlHAXjk-ZkPKOyCte2Gv28l6l_zCMtSuqDU5rwG72zTpoKDP3m0O36VoM_xmdU--RUvVXlW2DbHzbtbt11H6_M-gFFRh5Dc98GCWL8AI8Jc50S2KlttniRtPtSvnTdAN4Taht_AQAA) |
| **`+3` 近戰 ＋ 精魂 `>=30` ＋ 生命 `>=80`** | `15–20D` | `Dusk Locket`（`17D`，`+102` 生命、`44%` 閃避、`5%` 技能速度，無力敏）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WOyw6DIBBF_2XWjVFr6uNXmsZQHBsSFAJDU2P89w51UY1tWMDAPYc7gydBwUMzg7GkzAgNeJTBibtGWE7QK03oPgGaLLabeXOUgvBh3LTzCCnRe75NxBA0EiwLCwfl5T-LcS5Ywm6n6YX2GFmGY1uOXtcy8Y-xg01JflBMA76sVlJREoG2zqqyqHMOPoUOGO2DYvWZlT-Bc11leZGW5eXIpF_IegydSdatJUNCt1r1eIAqhm683tecr3NvAQAA) |
| **準畢業：`+3` 近戰 ＋ 精魂 `>=30` ＋ 生命 `>=60` ＋ 力敏和 `>=25`** | `19–25D` | `Armageddon Torc`（`20D`，`+62` 力敏和、`0` 顯式血）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32PW26DMBBF9zLfFQokDYGtVBFyzUBGMtiyx21QxN47biKVCFL5w697jq9vEFhxDFDfwDomO0INAXX06tMgzG_QkWH0vwGeHDaL_WKpFWNv_fTkUVpjCHKaqSEaZJhnEQ4U9CuL9T46xvZJ0ykTMLECp7YS_biXSW-MLSxKygUJDXh1hjRxloCmyk_loSok-KVMxGQfSNR7UW4C--qUF4ddWR7XzO4PcgFja7P71LBlZRpDHa6go0DnhD1afyP1F17Fivd54y9brwT2OPZ8WSoe0jr_v2CLV_ETTy_Ys4wfRttrmRcCAAA) |
| **🏆 準畢業首選：`+3` 近戰 ＋ 精魂 `>=30` ＋ 生命 `>=80` ＋ 力敏和 `>=20`** | **`25–27D`** | **`Skull Torc`（`25D`：`+118` 顯式生命、`+39` 精魂、`+31` 敏捷、零智慧）**、`Victory Collar`（`27D`：`+48` 力敏、`43%` 閃避）— [直購連結](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32PW26DMBBF9zLfFQIShcdWqgg5ZiAjGYzscRsUsfeOm0glglT-8Oue4-s7eFYcPNR3sBOTHaEGjzo4dTEIywd0ZBjdb4DnCZvVfrXUirG3bn7xKK3RezlN1BAMMiyLCAfy-p3FOhcmxvZF0ynjMbICx7YS_XyUiW-MLaxKygUJDXibDGniJAJNlZXFscol-KVMwGgfSNQHUe4Ch6rM8mNaFKctk_5Bk8fQ2uQxNWxZmcZQhxuoFOgcsWfrb6T-yptYni47f9l7xbPDsefrWvGU1tn_BVu8iZ94fsOeZfwAcH1I4RcCAAA) |

### 2. 鞋子實測比較（`poe2db.tw` 詞綴上限 ＋ Solved Exile EHP ＋ `1C` 實價）

- **`poe2db.tw` 核實**：稀有純閃避鞋（`Boots_dex`）T1 偏斜上限僅 **`21–23%`**；**阿茲里的金履（Atziri's Step）** 高達 **`40–60%`**（`2.5x`）且防偏斜輕微暈眩，但帶 **`(-12—-6)%` 偏斜抵禦傷害量懲罰**。
- **Solved Exile（`hh974rr` 基準）實測**：
  - 2 槽 **阿茲里的金履（`-12%` 懲罰）**：偏斜 `95%`、EHP `27,134`
  - 2 槽 **阿茲里的金履（`-6%` 低懲罰，`1C` 起）**：偏斜 **`95%`**、EHP **`29,786`（`+9.8%`！）** — [2 槽 30% 跑速阿茲里直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA2WOwYrCQAyGX0Vy8VKKOixbvPkMHpdlmG1_IdjOjDMZUYvvvml3kYLJIckf_nwZKYuTkmk_UojCwdOeMtqS3E8Pelbk3QDVDvLgxOu8OgoiVXTiXpBmHy6F4wAvdiEu2lQ8bA7tGTLPAytk99SoZrqKXyPJPU4c57vldV1wp3LMKF2o_4pl3ya4jM4O4YoZnSMwOa-uL3hRzEYh_ydwiz23LPXEtGZjjPncNs32zfShv31r_gIRb4UQHAEAAA)
  - **T1 稀有閃避偏斜鞋（`21–23%` 偏斜、`400+` EV、`30%` 跑速、`+70+` 生命、`30%+` 抗，`1C` 起）**：偏斜掉至 `88%`（`-7%`），但因無偏斜減傷懲罰且閃避率 `+2%`，**總 EHP 反而高達 `33,516`（`+23.5%`）** — [T1 稀有偏斜鞋直購連結（`securable`）](https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32O4YrDIBCE38XfJSRnoaWvchxizbQsGPV0DS0l715Ny11KaBHWdddvZm4iseacxOEmfGDyThxEgslRHy3EtBEnsow4f-BrgFq8F63RjLOP1xcdHQefY3P0npOYpiKG30xhgOM3MhhrHajQ27adZqYGLMvvh3-Vdb1Y5CoL6ss4JOTeN49LkTMROqFXgx8xW6YAVHLUNuPPRxabzVMCl2DJEDfVU8lWSrnr9vtuBX11_9CrL3vWVlk6YQXt2s8Q7JyzdBGJSgRn1iI17k85d8q3jFu5AQAA)
- **結論**：兩雙皆僅 `1–20` 混沌石（不佔神聖石預算），可一次兩雙都買：刷圖穿稀有偏斜鞋吃最高 EHP，打高壓王換穿 `-6%～-7%` 2 槽 **阿茲里的金履** 鎖死 `95%` 偏斜＋防輕微暈眩。

### 3. 後續終局升級路線（依 CP 與階段預算）

1. **現在（預算 `32D + 300C` 內）**：低懲罰 2 槽 **阿茲里的金履**（`1–20C`）＋ 準畢業項鍊（`Skull Torc` `25D` 搭 `3–6D` 胸甲，或 `10D` `Plague Coat` ＋ `11D` `Carrion Braid` 留 `~10D` 現金）。
2. **中期（數十神聖石級距）**：優先存錢直上 **`850–950+ pDPS ＋ +3~+4 技能` 終局大劍**（對照 `8n9su54` 的 `965 pDPS` **暴君重劍 Tyrant's Greatsword**；切勿買 `15–20D` `700 pDPS` 過渡劍），或刷圖向 **獵首（Headhunter）**。
3. **超大後期（`370D+` 級距）**：**魔血 實用腰帶（Mageblood Utility Belt）**（經 [`poe2db.tw/tw/Mageblood`](https://poe2db.tw/tw/Mageblood) 與 PoE2 Trade 核實，PoE2 1.0 實價約 `370D` 起，含 4 條魔遺與重複魔遺增幅）。
