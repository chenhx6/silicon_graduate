---
type: system-workflow
graph-excluded: true
updated: 2026-12-01
---

# 报告生产与质量核验

适用于整份科研报告、论文或 PDF 交付。常规文档修订沿 documents_QA 的增量检查，不要求制造报告项目。可复用方法保存在 [[report-production-and-verifiable-qa]]。

1. **定义与登记**：使用 `.agents/skills/documents-qa/references/report-contracts.md` 的版本化契约。报告章节树与执行依赖分别声明，七字段规格加 inputs/outputs，建立单一真源及生成视图；登记到 `system/report-contracts/registry.json`。
2. **输入准备**：明确原件身份、数据、代码、口径、缺失规则、单位和核验范围。所有原始材料只读，工作写作文件按当前授权维护。
3. **逐节点生产**：Agent 按依赖和节点验收规则执行，保留真实命令、结果及未决项。角色交接提供产物、输入身份、结论和未决事项，审查者可直接读取原件，不依赖聊天摘要。
4. **内容核验**：执行语法、章节、数量、指标、图表引用和主张核验。科学与视觉核验记录实际执行身份；self-audit 与 independent 明确区分，审核历史不参与准入。
5. **装配与最终渲染**：沿已有模板实际编译；保存日志、源/PDF身份，核对页数、字体、文字边界及实际渲染页图。Agent 逐页核验后登记与实际 PDF/PNG 绑定的视觉记录。
6. **交付检查**：运行 `report_qa.py check --receipt ...` 和 `verify`。必需项目 failed/not_checked/tool_error 均不表示报告已通过；发布 preflight 核对所有 active 注册报告的完整回执，归档/Git门继续独立执行。
7. **返工、恢复与复盘**：以 `--previous` 比较身份，按 rerun_plan 重做受影响节点并重新验收；每次运行保留历史，summary 统计实际观察到的缺陷/返工/耗时。确认缺陷加入回归测试后再发布规则变更。

规则修改、权限或不可逆操作按 AGENTS.md；不把业务签字制度迁入科学知识使用资格。缺少原始观测时保留限制，由 Agent 继续核验或有理由停止。

检查器不执行契约里的任意脚本、安装器或调度命令；机器只运行内置检查。数字定位、章节覆盖和图表登记的完整性由 Agent 对实际交付物核对。
