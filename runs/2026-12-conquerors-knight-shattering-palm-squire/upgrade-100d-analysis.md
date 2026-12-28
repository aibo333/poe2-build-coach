# 斷罪驍騎（Knight）侍從粉碎之掌（Shattering Palm Squire）— 100D 三槽位聯動遍歷實測與 CP 排行

- **聯盟**：`Conquerors of Wraeclast`（2026-12-28 實測與查價）
- **預算上限**：**`100 神聖石（Divine Orb，100D）`**
- **驗證基準（Solved Exile Rust 引擎，武器組 II `Sigismund_OmO` Lv.96）**：
  - 僕從 `粉碎之掌（Shattering Palm）`（20/20%）：**命中 DPS `54,988.1`**（含點燃合併 DPS `55,474.5`）、攻速 `2.79/s`、暴擊率 `12%`、暴擊倍率 `200%`、力量 `835`。
  - 本人：`生命 2,989`、`能量護盾 499`、`魔力 945`、`精魂 0/260`、**`EHP 22,392`**、抗性 `78 / 78 / 78 / 40%`（火 `+0%`、冰 `+10%`、電 `+50%`）。
- **方法論升級（204 組全組合聯動遍歷，杜絕單槽誤判）**：
  - 全部候選裝皆為 PoE2 Trade `securable`（僅限即時直購、已鑑定）實品，並於 Solved Exile 內以**真實插槽鑲嵌同基準符文／魔偶**（2 洞細杖：`奉承魔偶＋菲恩絲的苦痛符文`；3 洞細杖加插 `斯卡沃的天空符文`；2 洞手套：`席里斯魔偶＋野豬魔偶`；2 洞權杖：`翔鷹魔偶＋奉承魔偶`）。
  - **階段 A（現行天賦盤／飾品，0 暴擊基建）**：`6 權杖 × 6 細杖 × 4 手套 = 144 組`全遍歷。
  - **階段 B（加上 `7D` 召喚雙爆戒 `Damnation Band`＋`3C` 小圈 `+12%` 爆傷 `時迭藍寶石（Time-Lost Sapphire）`）**：`5 權杖 × 4 細杖 × 3 手套 = 60 組`全遍歷。

---

## 一、204 組遍歷推翻舊結論的 3 個硬核事實

1. **在「不重構暴擊天賦盤」的前提下，100D 內所有稀有細杖（含 `69D 18.2% 基礎暴擊 +3 攻擊等級`）全部落敗於 3 洞 `囚神杵（Pillar of the Caged God）`的帕累托前緣！**
   - **階段 A（無暴擊飾品）**：就算花 `94D` 同時換上 `10D Sol Star 權杖`＋`69D Grim Spire 邪惡細杖（18.2% 暴擊、+3 攻擊等級）`＋`15D Brood Knuckle 手套（2 洞 +2 近戰、11% 攻速）`，命中 DPS 仍僅 **`54,110.7`（`-1.60%`）**，打不贏 `0D` 原裝 `54,988.1`。
   - **階段 B（有 `7D` 雙爆戒＋`3C` 爆傷珠寶）**：
     - 保留 `0D` `囚神杵`＋`10D Sol Star`＋`15D Brood Knuckle`（總花費 **`32.1D`**）：命中 DPS **`65,237.4`（`+18.64%`）**，`CP = +0.58%/D`。
     - 砸 `69D` 換 `Grim Spire`（總花費 **`101.1D`**）：命中 DPS **`66,007.6`（`+20.04%`）**，`CP = +0.20%/D`——多花 `69D` 只換來 **`+770 DPS`（`+1.18%` 邊際增幅，`+0.017%/D`）**。
   - **原因**：舊對話把低點傷雙爆權杖裝在 `囚神杵` 上把 `囚神杵` 砍殘到 `50,077`，才製造出稀有細杖反超的假象；當權杖改選「**高點傷＋雙爆**」時，`囚神杵` 憑 835 力量（`+835%` 武器傷）＋3 洞額外傷害符文同步吃到雙爆紅利，100D 內無稀有細杖能形成正 CP 反超。

2. **本人權杖的真正王者是「2 洞高點傷＋雙爆（`Sol Star 10D`）」，不是「低點傷＋光環」權杖！**
   - 舊清單推薦的 `Cataclysm Bane (4D)`、`Damnation Breaker (10D)`、`Havoc Crack (20D)`、`Apocalypse Grinder (30D)` 全部因友軍點傷過低，在 `囚神杵` 下反扣 DPS（`-11% ~ -14%`），連搭配 `69D` 稀有細杖時也全面輸給 `10D Sol Star`。
   - **`10D Sol Star（日象之星，2 洞已汙染）`** 同時具備 **66 均點傷（25–44 火＋3–60 電）＋30% 暴擊＋29% 爆傷＋33 力量**：
     - 階段 A 單換：`54,988 → 56,725`（**`+3.16% DPS`、`+1.0% EHP`**，`CP = +0.32%/D`）。
     - 階段 B 搭 `7D戒＋3C珠寶`：`60,921 → 63,919`（**總計 `+16.24% DPS`**，EHP 比其他雙爆權杖高 `+2.0%`）。

3. **僕從手套的真實定位（視細杖與預算決定）**：
   - `1D Rift Hold（2 洞 +2 近戰、0% 攻速）`：全 36 種組合**全數負收益**（淘汰）。
   - `3D Viper Claw（2 洞未汙染，54.5 點傷＋14% 攻速）`：搭配 `囚神杵` 時勝過現有 `Wrath Palm`（`+1.0%` DPS，`CP = +0.34%/D`）；搭配稀有細杖時則不如 `Wrath Palm`。
   - `15D Brood Knuckle（2 洞已汙染，+2 近戰＋11% 攻速＋31.5 點傷＋27 敏）`：全場最高 DPS 手套，搭配 `囚神杵＋Sol Star` 時從 `63,919 → 65,237`（邊際 `+2.06%`，邊際 `CP = +0.14%/D`），預算充裕時可選。

---

## 二、0D → 100D 全預算階梯與 CP 斷點曲線（Solved Exile Rust 引擎實測）

> 所有數據均相對原始基準（`Hit DPS 54,988.1`、`Combined DPS 55,474.5`、`EHP 22,392`）；所有裝備皆為 live `securable` 實品（不含 `1C` 清圖必買 `踐踏之鞋 Trampletoe`）。

| 預算階層 | 全額配置內容（權杖 ＋ 細杖 ＋ 手套 ＋ 雙戒 ＋ 珠寶 ＋ 寶石） | 總花費 | 命中 DPS | 累積 ΔDPS | 邊際 ΔDPS（對上一階） | **邊際 CP (`邊際Δ%÷增量D`)** | 本人 EHP (ΔEHP) | 暴擊 / 爆傷 / 攻速 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0D 基準** | 原 `Brood Smasher`＋原 `囚神杵`＋原 `Wrath Palm`＋原 `命運 靈環`＋`Grip`＋Lv.20 冰掌 | `0D` | `54,988` | `+0.00%` | — | — | `22,392 (0%)` | `12.0% / 200% / 2.79/s` |
| **19D 黃金甜蜜點** | **`4D Gloom 紫晶雙爆戒`**＋**`10D Sol Star 權杖`**＋**`5D Lv.21/20 粉碎之掌`**＋**`3C 小圈爆傷珠寶`**（留 `囚神杵`＋`Wrath Palm`＋`Grip`） | **`19.1D`** | **`67,396`** | **`+22.57%`** | **`+22.57%`** (+19.1D) | **`+1.18% / D`（最高效率區）** | `20,564 (-8.2%)` | `19.8% / 302% / 2.53/s` |
| **22D 輕升級** | 19D 基礎 ＋ **`3D Viper Claw`（2洞未汙染高點傷+14%攻速手套）** | **`22.1D`** | **`67,958`** | **`+23.59%`** | `+1.02%` (+3D) | **`+0.34% / D`（第 1 斷點）** | `20,564 (-8.2%)` | `19.8% / 302% / 2.45/s` |
| **34D 中預算** | 19D 基礎 ＋ **`15D Brood Knuckle`（2洞已汙染 `+2近戰+11%攻速` 手套）** | **`34.1D`** | **`68,454`** | **`+24.49%`** | `+0.90%` (+12D) | `+0.08% / D` | `20,564 (-8.2%)` | `19.8% / 302% / 2.45/s` |
| **55D 中高預算** | 34D 基礎，左戒升級 **`25D Miracle Gyre`（+40%Q 稜光雙爆戒，取代 4D Gloom）** | **`55.1D`** | **`70,298`** | **`+27.84%`** | `+3.35%` (+21D) | `+0.16% / D` | `20,564 (-8.2%)` | `21.2% / 306% / 2.45/s` |
| **59D 雙雙爆戒** | 55D 基礎 ＋ 右戒將 `Grip` 換為 **`4D Gloom 雙爆戒`**（雙雙爆戒） | **`59.1D`** | **`71,627`** | **`+30.26%`** | `+2.42%` (+4D) | **`+0.60% / D`（中段反彈點）** | `18,473 (-17.5%)` | `25.4% / 331% / 2.33/s` |
| **95D 百D衝頂（勝出）** | **`69D Grim Spire`（2洞未汙染 `18.2%暴,+3` 細杖）**＋**雙雙爆戒（`4D Gloom + 7D Tempest`）**＋`10D Sol Star`＋`5D Lv.21 冰掌`＋`3C 小圈`（留原 `Wrath Palm`） | **`95.1D`** | **`73,908`** | **`+34.41%`** | `+4.15%` (+36D) | **`+0.12% / D`（第 2 斷點）** | `18,141 (-19.0%)` | **`44.6% / 340% / 2.29/s`** |
| **97D 對照（淘汰）** | `50D Honour Cut`（中圈雙爆）＋`25D Miracle`＋`4D Gloom`＋`10D Sol`＋`5D Lv.21`＋`3D Viper`（留 `囚神杵`） | `97.0D` | `71,970` | `+30.88%` | 輸 95D 方案 `-1,938` | 被 95D 方案嚴格支配 | `18,473 (-17.5%)` | `26.2% / 341% / 2.30/s` |

### CP 斷點判讀（一句話看懂該停在哪一階）
- **第一道主斷點在 `19.1D`（`+22.57% DPS`，邊際 CP `+1.18%/D`）**：`4D 紫晶雙爆戒`＋`10D Sol Star 權杖`＋`5D Lv.21/20 粉碎之掌`＋`3C 爆傷小圈` 吃掉全場 **66%** 的總增幅，且全元素抗 78% 零紅字、EHP 僅掉 `-8.2%`。
- **中段效率點在 `59.1D`（`+30.26% DPS`）**：把右戒 `骷髏馬克的掌握（Grip of Kulemak）` 也換成第二顆雙爆戒，邊際 CP 反彈到 `+0.60%/D`（但 EHP 因失去 `Grip` 的魔力承傷再掉 `-9.3%`）。
- **百 D 全部花完的唯一正當頂配在 `95.1D`（`+34.41% DPS`，`73,908` 命中 DPS）**：在雙雙爆戒＋`Sol Star`＋`Lv.21` 把暴擊撐上來後，`69D Grim Spire (18.2% 基礎暴擊, +3)` 正式超越 `50D` 中圈＋`囚神杵`（`97D` 僅 `71,970`），但最後這 `36D` 的邊際 CP 已降至 `+0.12%/D`。

---

## 二之附表、204 組三槽位聯動遍歷原始帕累托前緣（Lv.20 冰掌／單左戒基準）

> 所有數據均相對原始基準（`Hit DPS 54,988.1`、`EHP 22,392`）；成本不含 `1C` 清圖必買的 `踐踏之鞋（Trampletoe）`。

| 階層 | 組合（權杖 ＋ 細杖 ＋ 手套 ＋ 飾品/珠寶） | 總花費 | 命中 DPS | ΔDPS | 本人 EHP (ΔEHP) | 總 CP (`Δ% ÷ D`) | 暴擊 / 爆傷 / 攻速 | 備註與抗性狀態 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **基準** | 現有 `Brood Smasher`＋`囚神杵`＋`Wrath Palm` | `0D` | `54,988` | `+0.00%` | `22,392 (+0.0%)` | — | `12% / 200% / 2.79/s` | 抗性 `78/78/78/40%` 零紅字 |
| **極省純不掉抗** | **`10D Sol Star (2S已汙染)`**＋原 `囚神杵`＋原 `Wrath Palm` | **`10.0D`** | `56,725` | **`+3.16%`** | **`22,611 (+1.0%)`** | `+0.32%/D` | `15.6% / 229% / 2.62/s` | **抗性與 EHP 不降反升**（+33 力量） |
| **CP 王者** | 原 `Brood Smasher`＋原 `囚神杵`＋原 `Wrath Palm`＋**`7D 雙爆戒＋3C 小圈爆傷`** | **`7.1D`** | `60,921` | **`+10.79%`** | `18,491 (-17.4%)` | **`+1.52%/D`** | `16.0% / 276% / 2.70/s` | ⚠️ 換掉 `命運 靈環` 掉冰抗 `-12%`、混抗 `-27%`，**須挑帶冰／混抗戒或換 2 洞本人手套補齊** |
| **CP 甜蜜點（推薦）** | **`10D Sol Star`**＋原 `囚神杵`＋原 `Wrath Palm`＋**`7D 雙爆戒＋3C 小圈爆傷`** | **`17.1D`** | **`63,919`** | **`+16.24%`** | `18,847 (-15.8%)` | **`+0.95%/D`** | `19.6% / 305% / 2.53/s` | ⚠️ 同上須補冰／混抗；省下 **`82.9D`** 可投入高抗雙爆戒＋天賦盤暴擊重構 |
| **中階微調** | **`10D Sol Star`**＋原 `囚神杵`＋**`3D Viper Claw (2S未汙染)`**＋`7D 雙爆戒＋3C 珠寶` | **`20.1D`** | **`64,457`** | **`+17.22%`** | `18,847 (-15.8%)` | `+0.86%/D` | `19.6% / 305% / 2.45/s` | 比 `17.1D` 多花 `3D` 賺 `+0.98%`（邊際 `+0.33%/D`） |
| **囚神杵頂配** | **`10D Sol Star`**＋原 `囚神杵`＋**`15D Brood Knuckle (2S已汙染)`**＋`7D 雙爆戒＋3C 珠寶` | **`32.1D`** | **`65,237`** | **`+18.64%`** | `18,847 (-15.8%)` | `+0.58%/D` | `19.6% / 305% / 2.45/s` | 省下 **`67.9D`**；DPS 已貼近 `101D` 稀有細杖頂配 |
| **稀有細杖對照（不推薦）** | `10D Sol Star`＋**`69D Grim Spire (2S未汙染, 18.2%暴,+3)`**＋`15D Brood Knuckle`＋`7D戒＋3C珠寶` | `101.1D` | `66,008` | `+20.04%` | `18,847 (-15.8%)` | `0.20%/D` | `35.6% / 305% / 2.37/s` | 多砸 `69D` 僅贏 `32.1D` 囚神杵頂配 `+1.18%`，CP 極差 |

---

## 三、左戒指「零元素抗紅字」實品對照（Solved Exile 實測）

原本 `7D Damnation Band` 會讓冰抗跌破 78% 上限並損失 `-17.4% EHP`；重查 `securable` 市集後，以下 3 顆皆可**維持全元素抗 `78 / 78 / 78%` 零紅字**：

| 實品名稱與底材 | 實價 | 催化／汙染／鑑定 | 關鍵詞綴 | Solved Exile 實測（對原基準 `Brood Smasher + 3C`） | EHP 與抗性狀態 | 總 CP (`Δ% ÷ D`) | 推薦定位 |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: | :---: |
| **`Gloom Finger` 紫晶戒指（Amethyst Ring）** | **`4D`** | 0% 催化／未汙染／已鑑定 | `+13% 混抗`、`+34% 冰抗`、`+35% 召喚暴擊`、`+25% 召喚爆傷`、`+20% 品質上限`（無生命） | **`+9.8%` 單換**（相對原基準 **`+11.8% DPS`**） | **`-9.1% EHP`**（全元素 `78%` 滿溢，混抗 `40% → 26%`） | **`+2.88%/D`** | **極致 CP 首選（只花 4D，混抗掉最少）** |
| **`Tempest Finger` 藍玉戒指（Sapphire Ring）** | **`7D`** | 0% 催化／未汙染／已鑑定 | `+27% 冰抗`、`+76 生命`、`+35% 召喚暴擊`、`+28% 召喚爆傷`、`+18% 召喚全抗` | **`+10.3%` 單換**（相對原基準 **`+12.3% DPS`**） | **`-10.8% EHP`**（全元素 `78%` 滿溢，混抗 `40% → 13%`） | **`+1.73%/D`** | **高血均衡推薦（完勝舊 `Damnation Band`）** |
| **`Miracle Gyre` 稜光戒指（Prismatic Ring）** | **`25D`** | **已打 `+40%` 召喚催化**／未汙染／已鑑定 | `+10% 全元素抗`、`+13% 冰混抗`、`+47% 召喚暴擊`、`+29% 召喚爆傷`（無生命） | **`+12.8%` 單換**（相對原基準 **`+14.8% DPS`**） | **`-9.1% EHP`**（全元素 `78%` 滿溢，混抗 `40% → 26%`） | `+0.59%/D` | **高配直購（省催化費，混抗僅掉 `-14%`）** |

> 註：同時帶「雙爆＋冰抗＋混抗＋生命 `≥ 70`」的完美戒在市集起跳價為 **`100D`**（`Armageddon Spiral`），遠超本輪 CP 區間，直接略過。

---

## 四、已驗證 PoE2 Trade（`securable` 僅限即時直購）直達連結

- **本人左戒指（召喚雙爆＋冰抗 `≥ 18%`＋混抗 `≥ 13%`、未汙染，`4D` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA4WR227DIAyG38XXUZSj1vVVpgoxcDpLDCIw1aqId5_TXCxdd-DG4J_vxzYLJNacExwXCDNT8HCEhCZH_eoQSnXTRX5ZgK8ziqq9hQomcoxxE8hKGj9mR4a4XgE1PLfD2HRtL1cv2mVcH3gnce-bUqofmfYwDkI8jc0D1HVf0Jww21BvQXFg7ZQJzqqIicTIG3zg28M__JsO6U-DvpRTOe363uahdufd1mjGc4jXu7FqYzAlydaR_BmKlCTmyfzmEWLMM6O9M5m0S7d_IYueaaJvOkepuqzrE04mwkLbAQAA
- **本人左戒指（召喚雙爆＋冰抗 `≥ 18%`＋生命 `≥ 60`、未汙染，`7D` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA32R0W7DIAxF_8XPUZSkSdf1V6YKMXAqSwwiMNOqiH-f0zw0XbbxAvhyLhczQ2LNOcF5hjAxBQ9nSGhy1O8OoVR3XeS3Gfg2oajaW6hgJMcYV4GslPFrcmSI6wVQ_WvbD03XHuTop3YZlws-SNwPTSnVr0x7GnohXoZmB3XdA5oSZhvqdVIcWDtlgrMqYiIx8gZ3fHv6n3c07qGjJL2Uy-ataw_UZr9ZGs14DfH21EptDKYk1TqSv0KRGGKezF8eIcY8Mdonk1G7dP8LsuiZRvqhc5TUZRnfMc1qrM8BAAA

- **本人權杖（2 洞、友軍雙爆＋高點傷 `weight2 ≥ 40`）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA4WR626DMAyF38W_URVCQqCvMlUoA7ezxiXLZV2F8u4LdNKoOrR_Sc459hd7Bue1Dw6OM0zG0zTCERy2werXHiFmq57klxn8zWBS9dhBBmfqPdq7QF16xi_TU0v-sASanEumcq5ylryfug-4dBgolecyxuzPUMGkYjkXTD6HWIynJfYDcUW6vHn-5BMs_s8mlZA1K0UNOyCVqOtKCV7uGXghFCvKsuK7jkoKJfOaCUjgpw3U_Q_N5r45ttrjZbK3h31cUZtpPLgWjbdpKWl-gB-BzICj3ylkw4iNm9p39O53imt0INfupKhLFelM2D0AeBvWtjF-AwXDyPwwAgAA
- **僕從手套（2 洞、高點傷 `weight2 ≥ 50`＋攻速 `≥ 14%`，`1–3D` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA4VQWW6DMBC9y3yjyHiD5ipVhFyY0FEBUy9pI-S71yRSRNSi-sv222beAj6YED0cF7BzIDvBETy20Zm3ASEVNzzDrwuE64wZNVMHBZxpCOjuAHX5G7_ngVoKh1XQ6LoUgjNZZerFDBHXgJGyeylTOqXiYfeF1L8H_ounWPo3RTDB1QvTdQ2r4x-MUlWiFKzSco8hma6Y5pLvMspKSSmVUhry5KfNVPclms17c21NwN6661O1xo02ukM_2At6SCnviJ-R5hGnsOPj4oSNt-0HBv9oh9-kI_l2R0VddqQzYfeUH1yuOK3nB52h_I36AQAA
- **僕從手套（2 洞、`+2 近戰技能等級`＋攻速 `≥ 10%`，`7–15D` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WP3Q6CMAyF36XXhPBjRH0VQ8gcxTQOhltnJGTvbpEbjLqrrqff6ekMnhUHD6cZ7MhkBziBRx2cuhiEmLx1kc8z8DSiqGpoIYGODKNbBWqljc_RkCZOF6A55odqdyxk8KFMwMW-J_EuYkx-AvtDXpZFtqu-kDyLsY71ZuUapdn8N6VWjFfrpo-LlOttcOnV2Ad6iBIC8B5o7HHgPz4uDNh4q2_Ifhtf0J68_kNRK47UEbYf-9nJQXF5L8CAqRBxAQAA
- **僕從鞋子（`踐踏之鞋 Trampletoe`，`1C` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA1WMOw7AIAxD7-KZE3CO7hWFIEXiJxIm1LuXdqKe7Cf5TYg6HQI7UZtyLbAQ8qO7KxFug-IyLXZ0l1sirQSDyEmpf6fM4s9tb5UDFeXIFH527WOJ3zxOIJPJfQAAAA
- **本人戒指（生命 `≥ 80`、召喚暴擊 `≥ 32%`、召喚爆傷 `≥ 24%`、未汙染，`7D` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA3WQ2w6CMAyG36XXxHAYUXwVY8gcxTSZQLbOaEjf3aI3eLrb-u_72nWGyJZThP0M48Q0DrCHiC4Fe_IIkj1zjQ8z8H1CTe3QQQY9ecbwCqjTMt4mT454swBtVTZNZba5qfTt1fqES4cLqX6Xi2Q_IdMUps7L4pupyn9MsauNEts6_4JKI3KU42rW1x_a1X11dJbxPIb72yqscxijVjeBhjOIjqHy6P44qMOBqSfs3iwc0nOXbgwhTfyR9tZHXNQiDx4U5zmPAQAA
- **時迭藍寶石（單詞召喚暴擊／爆傷 `≥ 7%`，`2–3C` 起）**：
  https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAA22Q0QqCMBSGXyV2bYEzTX2G7uouRNY80gF1YzuLQvbubUVg5Lna_v3fNzgzsyTIWVbPTGlCNbGaWZDOiOsAzCeMnhpCdsYRtkdlaXMSWt_QAEvebEAv87cllZsoPNzF4CA6RwzCNGh6HAjMp4xdqMJDDyiRdlHSZgUvqyznZfFHH7xPVpm8yvg-LVO-hjS-WXwacyvbxX1xxA4mwh6h-9kCmWD0cV6PIWgYJQEAAA

---

## 四、待確認下一步（若要繼續用完剩餘 `68–83D` 預算）

1. **抗性補齊（零紅字必做）**：換掉 `命運 靈環` 會掉 `-12%` 冰抗與 `-27%` 混抗；需待 PoE2 Trade 分頁重新登入／刷新後，直接篩選「**帶冰抗＋混抗＋召喚雙爆**」的高配紫晶戒（或同步換 2 洞本人手套補抗）。
2. **天賦盤暴擊路線重構驗算**：現行天賦盤完全沒點召喚暴擊群與 8 核心點 `時迭藍寶石` 位；若你想知道「把天賦盤改成全暴擊路線後，稀有細杖是否終於能反超 `囚神杵`」，下一步可直接於 Solved Exile 一體重構天賦盤並重跑 Top 組合對比。
