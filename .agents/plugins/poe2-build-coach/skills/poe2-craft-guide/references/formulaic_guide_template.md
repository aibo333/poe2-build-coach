# PoE2 公式化做裝範本與參考案例（Formulaic Crafting Reference & Template）

本文件收錄來自社群實戰影片與思維導圖的公式化做裝方法論、五色結果分支圖例與標準輸出範本，供 `poe2-craft-guide` 於每次產出做裝指南時直接套用。

---

## 1. 參考來源（Reference Sources）

- **B 站影片**：[如何打造，物理大伤巨剑。偏公式化制作方案，流放之路2装备制作](https://www.bilibili.com/video/BV1GemUzcEdz/)
- **配套思維導圖文檔**：[【流放之路2-POE魔法学院】`1.0⚔️平民双手大剑`](https://docs.qq.com/mind/DT214QkFCRVFUR2ZE)

---

## 2. 五色結果分支圖例（5-Color Outcome Branching Legend）

所有做裝指南的每一個隨機或風險階段，皆必須採用以下五色標記拆解結果分支：

| 標記 | 分類名稱 | 定義與必備內容 |
| :---: | :--- | :--- |
| ⬛ | **操作步驟（Action Step）** | 明確指出本階段使用的通貨、預兆與單位成本。 |
| 🟩 | **中獎（Hit / Good Outcome）** | 達成目標詞綴／階級 → 附上遊戲面板風目標詞綴對照並進下一階段。 |
| 🟧 | **可挽救／過渡（Salvageable / Reroll）** | 詞綴出歪但可精準重骰（須標明重骰通貨、次數上限、停損點）或可接受為過渡詞。 |
| 🟦 | **賭狗步驟（Gamble Step）** | 具明確成功／失敗機率的風險步驟（如滿 6 詞丟 `完美精髓（Perfect Essence）` 賭不頂核心詞，或 `瓦爾鐵匠的灌注器（Vaal Blacksmith's Infuser）` 衝品質），必標勝率與失敗補救線。 |
| 🟥 | **變廢件／致命陷阱（Fatal / Brick）** | 會永久摧毀底材、不可逆降級、或突破市場成品 `120%` 紅線的操作／結果，必須以紅牌警示硬停損。 |

---

## 3. 從參考影片與文檔提煉的 1.0 公式化做裝核心技巧

1. **底材起手保底與 `科馬凱的血瓶（Bloodvial of Komaki）` 雙用時機**：
   - 使用 `完美蛻變石（Perfect Orb of Transmutation）`／`完美增幅石（Perfect Orb of Augmentation）` 可鎖定最小詞綴等級 70 起手（雙手劍保底 `T2` 物理百分比）。
   - `科馬凱的血瓶（Bloodvial of Komaki）` 的實際機制為 **「在一件武器上，將你選擇的一條後綴詞綴替換為鮮血標記（lvl 65）」**（稀有武器亦可使用，且可手動指定要替換哪一條後綴）：
     - 若起手為空後綴或垃圾後綴，可於初期或 **階段 3（滿詞收尾）** 直接指定替換 1 條垃圾後綴為 `鮮血標記（Bloodmark）`（雙手劍共 4 種各權重 1：流血 BD 目標 `沙盤吸血強化／血池` 或 `打擊造成擴散傷害` 合計 `50%` 命中），**0% 風險傷到 `+5 全部近戰技能等級`**。
2. **富豪分支樹與即時面板對照**：
   - 丟 `完美富豪石（Perfect Regal Orb）` 藍轉黃後，嚴格依「出前綴 / 出垃圾後綴 / 出有效後綴 / 出技能等級」拆分支，並在每個節點附上「此時裝備面板（前綴 3 格 / 分隔線 / 後綴 3 格）」。
3. **保留 `削切之兆（Omen of Whittling）` 重骰通道**：
   - 當底材核心詞為 `lvl 75+`（例如 `T1 附加物理傷害` `lvl 75`、`+5 全部近戰技能等級` `lvl 81`）時，**切勿一開始就上 `lvl 48` 的 `高階迅捷精髓（Greater Essence of Haste）`**，以免把最低等級拉到 48 而廢掉 `削切之兆（Omen of Whittling）`＋`完美混沌石（Perfect Chaos Orb）` 安全洗掉 `lvl 50–74` 歪詞的能力。
4. **先填滿對側再做 `深淵褻瀆（Desecrate）` 兜底**：
   - 若目標在最後 1 條前綴，先以 `右旋提升之兆（Omen of Dextral Exaltation）` ＋ `大幅提升之兆（Omen of Greater Exaltation）` ＋ `高階崇高石（Greater Exalted Orb）` 一次補滿 3 後綴，再對最後 1 個空前綴丟 `保存良好的顎骨（Preserved Jawbone）` 或 `古老的顎骨（Ancient Jawbone）`。
   - 此舉可同時**省下 `左旋死靈術之兆（Omen of Sinistral Necromancy）`**，並保留 `光明之兆（Omen of Light）` ＋ `無效石（Orb of Annulment）` 的 0% 炸裝重骰保險。
5. **滿 6 詞丟 `完美精髓（Perfect Essence）` 必定只頂同側**：
   - 當裝備 **6 條詞綴全滿** 時，施加後綴精髓（如 `完美戰鬥精髓（Perfect Essence of Battle）`、`完美迅捷精髓（Perfect Essence of Haste）`）只會隨機頂掉 **後綴**（反之亦然），可省下 `右旋結晶之兆（Omen of Dextral Crystallisation）`；但若空 1 格則會前後綴隨機頂，切勿貪省預兆。
6. **頂掉核心詞後的補救取捨**：
   - 若在 6 詞滿賭精髓時不小心頂掉核心後綴（例如 `+4 / +5 全部近戰技能等級`）：
     - **推薦方案 1（止血重上）**：使用 `右旋無效之兆（Omen of Dextral Annulment）` ＋ `無效石（Orb of Annulment）` 移除精髓詞，補滿 6 詞後丟 `完美戰鬥精髓（Perfect Essence of Battle）` 拿回 `+3 全部攻擊技能等級（+3 to Level of all Attack Skills）`。
     - **不推薦方案 2**：鑲嵌 `阿斯垂德的創造（Astrid's Creativity）` 硬上雙精髓會永久綁死 1 個符文槽，且雙精髓來回互頂極度燒錢，通常會直接突破 `120%` 市場成本紅線。
7. **收尾必做與符文升階價差**：
   - 武器基礎品質每 `+1%` 即為物理基礎點傷 `+1%` 總增（multiplicative），務必先以 `磨刀石（Blacksmith's Whetstone）× 20` 打滿 20% 品質，再以 `工匠石（Artificer's Orb）× 2` 打滿 2 洞。
   - 比對 `匠鍛符文（Masterwork Rune）` ＋ `高階鍛鐵符文（Greater Iron Rune）` 自合升階與直購 `完美鍛鐵符文（Perfect Iron Rune）` 的 `poe.ninja` 價差，擇低使用。

---

## 4. 標準階段輸出範本（可直接套用格式）

```markdown
### 階段 N：⬛ 動作標題（使用通貨與單價）
- **⬛ 操作**：具體通貨組合、預兆開關與條件。
- **🟩 中獎（進下一階段）**：明確詞綴／階級門檻＋期望／95% 上限成本。
  ```text
  物品名稱（Base Name）｜稀有度｜品質 +X%
  核心面板：物理傷害 X–Y｜APS｜暴擊率｜pDPS
  [既有] 前綴 1
  [中獎] 前綴 2
  [空前綴]
  ────────────────────
  [既有] 後綴 1
  [精髓/崇高] 後綴 2
  [空後綴]
  ```
- **🟧 可挽救／過渡**：出歪條件 → 精準重骰通貨（附重骰上限）或過渡切換條件。
- **🟦 賭狗步驟**（若適用）：明確勝率與失敗補救線。
- **🟥 變廢件／致命陷阱**：會炸裝、永久鎖死或突破 `120%` 市場成品紅線的錯誤操作／結果。
```

> **HTML 可視化頁面補充規範（`poe2db.tw` 風格通貨懸停彈窗）**：產出互動式 HTML 做裝指南時，每一個通貨／預兆／符文／顎骨圖示徽章皆須支援滑鼠 `hover`（及鍵盤 `focus`）彈出模仿 `poe2db.tw` 的詳細訊息框（含官方繁中／英文名稱、分類、堆疊上限、最小詞綴等級、完整效果說明、使用方式與 `poe.ninja` 即時單價）。
