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
