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
原本的「三抗 75% ＋ 健康 EHP」中，三抗 75% 是明確門檻，但「健康 EHP」過於模糊；且純看 EHP 容易被高閃避灌水誤導（帳面 EHP 很高，但漏閃一次仍會被秒殺）。同時不同流派原型（純閃避刺客 vs. 純護甲戰士 vs. 高 ES 法師）的防禦結構差異極大，不適合過早寫死跨流派靜態數字。

### 階段目標（Case-by-Case 累積 → 濃縮為原則）
- **目前先不預設寫死的靜態門檻**，每次 Run 一律從 Solved Exile 完整紀錄 `抗性`、`Max Hit（物／元／混）`、`EHP` 與回復手段，並對照參考 `poe.ninja` 同階段快照做 **case-by-case 討論**。
- **長期目標**：
  - [ ] 每次 Run 固定把 Solved Exile 的 **`Max Hit（防秒殺）`** 與 **`EHP（期望承傷）`** 分開並列紀錄，並標註參考快照同階段數值。
  - [ ] 累積足夠多不同流派與圖階的實戰案例後，再從中歸納濃縮出可重用的原則性生存檢核指南（寫回 `poe2-build-coach/SKILL.md`）。
