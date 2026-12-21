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
> **勘誤（經 `https://poe2db.tw/tw/Emerald` 詞綴庫核實）**：PoE2 的 **綠寶石珠寶（Emerald）** 合法詞綴包含 `增加 (12—18)% 閃避值`，但**完全沒有一般元素抗性（火／冰／電抗）詞綴**！上述 `6zysece`、`enraktc`、`vp2k3y7` 三份快照中，我誤在兩顆模擬綠寶石上填入了不存在的抗性詞綴。扣除假珠寶抗性後的**真實抗性缺口**如下：
> - **方案 A（`6zysece`）／方案 B（`enraktc`）**：火抗 `73%`（缺 `2%`）、冰抗 `75%(+1%)`、電抗 `71%`（缺 `4%`）、混抗 `17%` → 只需將腰帶換成火抗 `>=39%` 或項鍊電抗 `>=29%` 即可真實補滿。
> - **方案 C（`vp2k3y7`，懦夫腰帶版）**：火抗 `66%`（缺 `9%`）、冰抗 `64%`（缺 `11%`）、電抗 `46%`（缺 `29%`）、混抗 `5%` → 實際採購時需改由 **胸甲／項鍊／換戒指／符文** 補足這 `49%` 總元素抗性（絕不可指望珠寶補抗），並於買前重新在 Solved Exile 實品驗證。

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
