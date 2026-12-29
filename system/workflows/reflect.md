---
type: system-workflow
graph-excluded: true
operation: reflect
updated: 2026-12-29
---

# REFLECT：综合与反向检验

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

本 workflow 在授权写入任务中默认承担 L2 研究学习闭环；活跃 L3/L4 的自主选题、假设循环和数据分析状态由 `autonomous-research.md` 负责，本文件只维护证据矩阵、反向检验、research-note 与 project/synthesis 晋升边界。

路径规则：遵守 [`system/path-contract.md`](../path-contract.md)。跨来源的可复用事实、证据矩阵、竞争解释、研究地图和开放问题写入 `knowledge/`；`outputs/` 只保存综合报告、审计或运行交代。若综合先写出报告，收尾前必须把可复用知识提炼到 canonical `knowledge/` 页面，并在报告中列出回链和 locator。

## Stage 0：反证优先

已选原件横跨多篇时，可使用[按证据缺口补读](literature-learning.md#按证据缺口补读)生成定向回读清单，再据正式原件对照反例、方法差异和证据依赖。

在形成结论前主动寻找：

- 与目标解释不一致的跃迁、寿命或强度行为；
- 支持替代模型的计算或实验；
- 不满足判据前提的情况；
- 同一实验数据的不同解释；
- 来源之间并非独立的证据链。

对每个高风险主张固定追问：

1. 主张成立时最小必要的 companion observable 是什么？
2. companion 是否被观测到？
3. 若未观测，是否有足够的统计、效率、gate、分辨率和 binning 灵敏度把它视为反证？
4. 是否存在更简单的背景、选择偏差或谱线混淆解释？
5. 哪个新结果会触发 belief revision？

“Expected-but-absent” 先写成 conditional contradiction，不直接写成已证伪。

导师 comment 或审稿意见可作为高价值 external counter-argument；在未读取其底层原始来源前，不得写成独立核验事实，但也不得隐藏它可能改变核心判断的价值。

未找到反证时，写明“未找到”而不是“没有反证”。

## Stage 1：证据矩阵

建议按下表组织：

| 主张 | 支持证据 | 反证/限制 | 替代解释 | 来源独立性 | 当前置信度 | 必要伴随预测（可选） | 当前观测/缺失状态（可选） | 缺失的灵敏度条件（可选） | Falsifier（可选） | Belief revision 触发条件（可选） |
|---|---|---|---|---|---|---|---|---|---|---|

对 wobbling、chiral doublet、γ-soft/γ-rigid 等主题，不能省略“替代解释”和“判据前提”。

## Stage 2：深度综合

- 完整读取关键来源页，必要时回到 raw 原文；
- 识别哪些是观测，哪些是解释；
- 说明模型依赖、参数依赖和约定；
- 使用 `system/templates/synthesis-template.md` 写入综合页。

## Stage 2.2：认识修正与晋升

Project 用于承载特定研究问题下的证据组织、候选解释和决策状态；synthesis 用于承载具有跨任务复用价值、证据边界清楚且经 Codex 回查原件的跨来源综合。只有新证据真实改变证据矩阵、解释强度、适用条件或开放问题时才更新这些页面，不因每篇新文献机械重写。

重用旧 project/synthesis 时，只对本轮实际使用且确有必要的部分做最小 on-touch migration；仅有格式差异不触发机械重写，不批量补历史字段或转换旧 Personal Notes。任何新的科学判断、竞争解释、结论或状态变化继续进入 Agent self-audit triage；使用具体 claim 时由 Agent 自主核验，不自动触发用户审核。

Codex 独立核实暂定推理、迁移假设和反向检验。发现冲突时对照原件、数据谱系、误差及适用条件，必要时复算或寻找独立约束。证据支持时可自主晋升，尚难区分时并列解释并指出所需检验。修正、晋升、拒绝或取代时记录原判断、触发证据与 locator、支持及冲突来源、理由、新判断与置信度、剩余不确定性和受影响页面。

### Research-note 创建与生命周期

在用户已授权的 ingest、reflect、project 或 synthesis 写入任务中，Agent 只有在暂定推理满足至少一项持久化门时才可创建 `knowledge/research-notes/` 页面：具有明确跨来源或跨任务复用价值；形成可检验预测/问题；可能改变 project/synthesis；存在真实竞争解释；值得长期追踪；或当次输出结束后丢失会造成明显研究损失。普通联想、关键词关系、重复摘要和低价值问题不持久化。

创建时必须有 grounded evidence、locator/证据入口、创建理由，以 `reasoning_status: provisional` 起步，按实际证据风险进入 Agent self-audit triage。普通 Q&A 不创建 research note。

生命周期：

1. `provisional`：证据与推理已分开，但尚未晋升；只有可能改变科学结论、project/synthesis 或 paper evidence 的项进入 P0，其余高价值判断进入 P1。
2. `promoted`：Codex 完成相称 self-audit 后，正式页面吸收结论并回链 note 和原始 source。
3. `rejected`：保留推翻原推理的反证或失效条件。
4. `superseded`：由更完整 note 或正式认识取代；链接后继页面。
5. `withdrawn`：创建者/用户主动撤回且不再作为活动候选；保留原因。

修订记录写入 history，状态回到适用稳定值。不得通过静默删除掩盖错误认识；用户明确要求删除尚未正式接纳的草稿时，按用户指令处理。Research note 不得成为所有文献的默认产物，也不得反向替代其 grounded sources。

## Stage 2.5：Project / synthesis active summary

大型 project 或 synthesis 页面应维护短的 `Agent active summary` / `Active summary for agents`，用于帮助后续任务定位相关 section 和减少启动开销。Active summary 不得替代 source locator、project/synthesis 主体或原文证据。

普通单篇摄入只需要读取 active summary 和相关 section；正式 project-level synthesis / cross-project synthesis 才默认完整读取相关 project/synthesis。若本轮实际修改 project/synthesis 主体、添加 evidence row/source relation/evidence gap/next action，必须同步最小更新 active summary；用户明确要求补充 project/synthesis 时，不得只改 active summary。给现有大型页面新增 active summary 时，只摘录已有页面结构和已有结论，不新增科学判断，并在 Agent self-audit triage 中列为 P1。
## Stage 3：Gap Analysis

寻找：

- 只有单一或非独立来源支持的重要主张；

高价值但当前无法解决的 gap，应以一个简短、可检验的问题写入 `knowledge/questions.md`；只有满足持久化门的复杂假设才创建 research note。活跃 L3/L4 继续自主选择下一步，不因发现 gap 自动停止等待用户逐项指示。不要把 gap、矩阵或研究地图只留在 `outputs/` 报告中。
- 缺少精确 locator 的关键数值；
- 缺少寿命、偏振、角关联等区分性观测；
- 多次出现但尚无独立页面的核素、能带或概念；
- 可能改变结论的新实验或计算。

## Stage 4：Codex 自主核验

涉及 `confidence: high`、概念合并或研究方向决策时，Codex 先完成证据矩阵、竞争解释、适用条件和反向检验的 self-audit，并记录判断依据。普通研究不等待用户确认；后续问答或论文写作需要具体措辞时，由 Agent 对相关 claim 自主进行定向证据核验。

若综合结果将用于论文级主张，还必须通过 `system/paper-evidence-gate.md`：回到原始 source/raw、检查 locator、claim kind、citation key、证据独立性、误差、适用条件、竞争解释和反证。综合页自身不能替代原始文献。

普通综合、研究讨论和早期写作不默认进入严格 paper evidence gate。综合可以提出任何单篇文献未逐字写出的 synthesis、inference、working hypothesis 或 possible interpretation，但必须标明其性质、主要支撑来源和证据限制；不得把综合结论写成某一来源直接报告的事实，不得因为直接证据尚不完整就无必要地拒绝合理综合。

## Stage 5：Agent self-audit triage

Project、synthesis 或跨来源 reflect 完成后，必须按 `system/workflows/ingest-strategies.md` 的统一格式输出 Agent self-audit triage。至少评估：

- synthesis 主结论和 “What is established vs what is not”；
- project evidence matrix 中 supporting/counter/alternative source 的归类；
- cross-source interpretation 和 “Current Wiki understanding”；
- 需要回 source/locator 核对的位置；
- 可能过度裁决、把模型解释写成事实，或把 synthesis 写成 paper conclusion 的段落；
- Motivation/why this matters 中可能过强的判断；
- innovation candidate notes、data-analysis bridge 和争议性解释总结。

主结论、evidence matrix 归类、数据解释、创新点候选和 paper evidence gate 候选通常属于 P0/P1 self-audit 项。Planning notes、follow-up sources 与低风险导航可归入 P2/P3。所有 P0 无总量硬上限，必须逐项展示实际判断、证据、Agent inference、locator、后续问答/写作核验目的和不核验风险；可分批但不得聚合隐藏。P1 可分组但不能退化为纯文件名列表。

综合主体完成后，Codex 自审并按发布门处理 final commit 和 push。科学 partial/stopped 状态本身不阻止发布。技术 hard P0、无法追溯且未隔离的关键证据、检查失败或远端异常时保留本地状态。遵守用户明确指定的“不要 push”“只 commit”“只修改”等限制。

反馈中的科学异议按原件和反证独立核验。真实审核事件按[摄入流程](ingest.md#72-用户反馈与历史记录)保留原意和范围。审核历史不触发 `WIP review:`、刷新或发布。已有 WIP 按任务归属、实际修改和 Git 安全要求处理，归属不明时禁止 amend。

Project、synthesis、cross-project synthesis 或 framework 任务正常结束后，必须自动刷新 `system/handoff.md` 的 Active handoff 并向 `system/log.md` 追加一条简短记录；用户不需要每次手动要求。Active handoff 写当前任务状态、commit/push 状态、未完成事项、P0/P1 核验重点、风险和下一步；若任务结束为 WIP、未 push、push 状态 uncertain 或用户明确要求暂停，同步更新 `system/wip-queue.md`。

若某一轮人工审核已明确结束，可按实际范围追加 `system/review-history.md`；`system/log.md` 只写短事件，不保存长复盘。

若综合任务执行余量不足、检查失败需要用户决策、project/synthesis 修改未完成，或无法可靠完成，应进入 safe suspend：停止新增科学 claim，记录已完成步骤、已修改文件、未完成项、未核查 locator / claim gaps、P0/P1 风险和 continuation prompt；必要时创建本地 WIP checkpoint，但不 push。

## 课题探索与失败约束

在 `$research-go` 会话中，将综合得到的共同输入、反例、适用条件及下一项区分检验交回[原研究记录](../../.agents/skills/research-go/rounds.md)。证据相同的多份回包只保留实际来源的独立性。

用户明确要求提出、比较或检验课题时接入 [wiki-research](../../.agents/skills/wiki-research/SKILL.md)，遵守 [每轮研究决策](autonomous-research.md#l3l4-每轮研究决策与恢复)。跨来源综合需保留共同实验谱系、竞争解释和灵敏度边界；失败或空结果应转化为 canonical 知识页的适用条件及下一项区分检验。一般综合无需新增状态库或每次填写结构化记录。
