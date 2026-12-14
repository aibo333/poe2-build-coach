# PoE2 Build Coach Roadmap

本文件追蹤 `poe2-build-coach` 核心框架與 `poe2-trade` 查價流程的架構演進與待解決設計問題。

---

## 1. 多幣別即時匯率校準與分幣查價（Currency Normalization & Multi-Currency Query）

### 問題背景
目前 CP 值公式 `CP Score = Solved Exile Δ% ÷ PoE2 Trade 即時成本（Chaos）` 假設單次查價排序即為真實最低價，但實務上有兩個落差：
1. **官方 Trade 排序匯率脫鉤**：PoE2 Trade 內建 `sort: { price: "asc" }` 使用的內部通貨換算比例經常落後於即時市場匯率（例如實際 `1D = 124EX`、`1C = 5.8EX`，但 Trade 排序可能仍用舊比例），導致以 `Exalted` 標價的便宜物件被排在較貴的 `Chaos` 物件後面，甚至漏掉最佳買點。
2. **多幣別混標**：同一部位裝備可能同時有 `Exalted`、`Chaos`、`Divine` 三種主流標價。

### 規劃方案
- [ ] **獨立匯率快照層（Live FX Snapshot）**：
  - 每次啟動查價（或超過 TTL 如 1–6 小時）先從 `poe.ninja` Economy（或遊戲內通貨交易所數據）抓取最新 `Divine / Chaos / Exalted / Alchemy` 交叉匯率，落地為帶時間戳的 `fx_rates.json`。
  - 所有裝備價格統一換算為標準基準單位 **`chaos_eq`（真實等值混沌石）** 後再計算 CP 值。
- [ ] **智慧分幣別查詢（Adaptive Multi-Currency Split）**：
  - 先做一次不限幣別的探測查詢，觀察前 20 筆掛單的幣別分布：
    - 若單一幣別占比 **≥ 80%**（標價明顯一邊倒）：直接沿用單次查詢結果，節省請求配額。
    - 若呈現多幣別混標：分別帶入 `trade_filters.filters.price.option`（`exalted`、`chaos`、`divine`）各自查前 N 筆，統一以 `fx_rates.json` 換算成 `chaos_eq` 後合併重排，取真正的全市場最低價。
- [ ] **整合進 `poe2-trade` Skill 與 `query_template.js`**：輸出結果同時標註「原始標價（如 `30 ex`）」與「真實換算價（如 `≈ 5.2 C`）」。

---

## 2. 客觀化「生存健康度」判定標準（Replacing Vague "Healthy EHP"）

### 問題背景
原本的「三抗 75% ＋ 健康 EHP」中，三抗 75% 是明確的二元門檻，但「健康 EHP」過於模糊，且純看 **EHP（有效生命值）** 容易落入「假坦度陷阱」——例如狂撐高閃避會讓 EHP 帳面翻 3–4 倍，但只要漏閃一次物理重擊就會直接被秒殺。

### 建議改採「三層客觀生存防線（3-Layer Survivability Gate）」
所有指標皆直接取自 **Solved Exile 左側面板**（不需手算公式）：

1. **第一層：抗性與單次最大承傷下限（Max Hit Floor — 防一擊必殺）**
   - 直接看 Solved Exile 的 `最大承受傷害`（`最大物理擊中 / 最大元素擊中 / 最大混沌擊中`），確保即使閃避／格擋沒觸發也不會被秒：
     - **剛進輿圖（T1–T6）**：火／冰／電 `75%`｜混抗 `≥ 25–30%`｜物理 Max Hit `≥ 2,000`｜元素 Max Hit `≥ 5,500`｜混沌 Max Hit `≥ 2,000`
     - **中階輿圖（T7–T12）**：火／冰／電 `75%`｜混抗 `≥ 45%`｜物理 Max Hit `≥ 3,000`｜元素 Max Hit `≥ 8,000`｜混沌 Max Hit `≥ 3,500`
     - **T15 畢業**：火／冰／電 `75%`｜混抗 `≥ 50–75%`｜物理 Max Hit `≥ 4,000`｜元素 Max Hit `≥ 10,000`｜混沌 Max Hit `≥ 5,000`
2. **第二層：同階段參考快照對標（Reference Snapshot Parity — 適配不同流派原型）**
   - 不同昇華防禦結構差異大（純閃避刺客 vs. 純護甲泰坦 vs. 高 ES 法師），單一靜態數值不足以涵蓋全部流派。
   - 以參考 `poe.ninja` 角色在**同一進度階段快照**的數值為基準線，設定判定規則：
     - **達標線**：改裝後的 `Max Hit（物/元/混）` 與 `EHP` 需達參考快照同階段的 **`≥ 90%`**。
     - **防退化線（Non-Regression）**：單件升級不得導致任何一項 `Max Hit` 跌破階段下限，也不得讓 `EHP` 下降超過 `5%`（除非明確標註為「犧牲生存換極限輸出」交由使用者決策）。
3. **第三層：回復與異常狀態防線（Recovery & Ailment Sanity Check）**
   - 確認至少具備 1 條穩定續航來源（物理吸血／生命回復／ES 充能／傷害轉回）以及必備解控護符（防冰凍、防緩速、混抗）。
   - 所有改裝比較表強制把 **`Max Hit（防秒殺）`** 與 **`EHP（綜合期望承傷）`** 分開列示，避免被高閃避灌水的假 EHP 誤導。

### 後續實作項目
- [ ] 將三層生存防線正式寫入 `poe2-build-coach/SKILL.md` 的硬性驗收門檻。
- [ ] 在 `solvedexile_workflow.md` 補上自動抓取 `最大物理/元素/混沌擊中`、`EHP` 與 `抗性` 面板的標準腳本。
- [ ] 在每次 Run 的角色健檢報告中，將生存驗收改為明確的 `PASS / WARN / FAIL` 檢核表。
