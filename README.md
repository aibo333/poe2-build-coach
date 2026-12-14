# PoE 2 毒蛇噬咬（Viper's Bite）毒刺客攻略與角色追蹤

本儲存庫用於保存 **Path of Exile 2（瓦爾克拉斯征服者）** 惡魔貓「毒蛇噬咬毒刺客」的開荒與拓荒總體指南，以及角色 `SIgismund_OWO` 的階段性健檢與修改建議。

## 文件索引

- [毒蛇噬咬毒刺客總體指南（剛進輿圖 ～ 打完 T15）](./poe2_viper_bite_assassin_guide.md)
  - 影片重點摘錄與核心機制解析
  - poe.ninja 各時段快照（`hour-3` ～ `latest`）對照表
  - T1–T6 / T7–T12 / T13–T15 分階段天賦、裝備、技能寶石、戰鬥手法與採購清單
- [SIgismund_OWO 角色健檢與專屬調整建議](./SIgismund_OWO_advice.md)
  - 當前角色面板、裝備、昇華與天賦診斷
  - P0 → P2 優先修改清單、PoE2 Trade 實測物價、三抗 75%＋EHP 精算表與直達搜尋連結
  - 歷次進度更新紀錄（Changelog）
- [PoE2 Build Coach & Trade 封裝（Skill + MCP Plugin）](./.agents/plugins/poe2-trade/README.md)
  - `plugin.json` + `mcp_config.json`（透過 `chrome-devtools-mcp --autoConnect` 連線本機已登入 Chrome）
  - `skills/poe2-build-coach/SKILL.md`（指定 `poe.ninja` 快照產出階段性 Build Planner → 健檢角色 → 串接 **Solved Exile** 排出提升由高到低的裝備／天賦改動順序）
  - `skills/poe2-build-coach/references/solvedexile_workflow.md`（Solved Exile 匯入、145 項詞綴測量、交易加權搜尋與節點評分操作流程）
  - `skills/poe2-trade/SKILL.md`（PoE2 Trade 同源查價流程、Rate Limit 節奏、EHP／三抗 75% 驗算規範）
  - `skills/poe2-trade/references/stat_ids.md` & `query_template.js`（已驗證詞綴 ID 與可重用批次查價腳本）
