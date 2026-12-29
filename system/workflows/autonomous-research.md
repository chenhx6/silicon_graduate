---
type: system-workflow
graph-excluded: true
operation: autonomous-research
updated: 2026-12-29
---

# Autonomous Research：L0-L4 科研自治

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

本文件是 Wiki 科研自治等级、升级条件、问题状态、每周自测和用户数据关口的唯一 canonical owner。其它治理文件只做路由。Docker 的运行权限不表示科学自治等级；L0–L4 仍按本文件和用户授权推进。

## 能力等级

| 等级 | 定位 | 默认产物 |
|---|---|---|
| L0 | 精读指定来源，核验元数据、locator 与原始证据，准确摄入 | source 与必要基础页 |
| L1 | 建立证据关联、适用边界和初步竞争解释 | 反链、关系与轻量知识固化 |
| L2 | 在授权摄入/综合中自动运行 L1，质疑、低成本验证并记录高价值问题 | 知识页与 `knowledge/questions.md` |
| L3 | 调查研究领域，梳理已有工作，发现不足，提出并检验课题或假设 | project、evidence map、research prospectus |
| L4 | 使用真实、公开或可靠模拟数据开展可复现研究，形成并验证新认识 | manifest、analysis run、failure、decision、provisional finding |

普通问答仍只读。用户要求摄入、固化、reflect、project 或 synthesis，即授权与任务直接相关的 L0-L2 写入；不得因 ordinary Q&A 静默写回。

所有 L0–L4 研究单元遵守 [`system/path-contract.md`](../path-contract.md)：source、project、evidence map、research prospectus、问题修订和可复用研究结论写入 `knowledge/`；`outputs/` 只保存研究报告、审计、readiness、run receipt、调度状态和 `outputs/plans/` 计划书。报告里的 durable knowledge delta 必须能回链到 canonical `knowledge/` 页面；报告不能成为唯一知识副本。

## Codex 自主判断与纠错

Codex 默认自主完成普通摄入、locator 复核、低风险纠错、关联固化、L3/L4 研究和候选问题记录。Codex self-audit 必须检查直接来源、locator、claim kind、证据层级、竞争解释、source lineage、适用条件和失败条件，并把判断写入对应报告或 source/project 页面。

- 用户审核仅在真实发生时作历史记录，不自动触发，也不参与 claim 准入；
- `human-reviewed` 只记录真实用户审核事件，Codex self-audit 不伪装成该事件；
- 权限、ACL、项目配置、用户 raw、不可逆操作和外部状态变化仍按各自安全边界处理。

Codex 自主阅读原件，检查独立约束、统计与系统误差、适用范围和反证。与旧结论冲突时核对版本、约定与共享数据，必要时复算。按结果更新置信度及问答或论文措辞，记录旧判断、触发证据与 locator、理由、新判断和未决问题。历史标注不随自审改写。

## L2 默认研究学习闭环

摄入任务完成精确 source 后，默认执行：

1. 判断新证据对既有认识是 supports、limits、revises、conflicts 还是 no material change；
2. 固化可复用事实、方法和适用边界；
3. 检查反例、替代解释、证据独立性和迁移条件；
4. 回查影响主要结论的 locator、数值、公式或外部元数据；
5. 将高价值且尚不能解决的问题去重写入 `knowledge/questions.md`；
6. 输出摄入、自校验、知识变化和遗留问题摘要。

### L2 bounded verification

L2 内可以围绕一个直接相邻问题继续求证，不新增 L2.5：

- 若直接来源或小计算可能解决重要冲突，Codex 自主验证；
- 若需要系统背景调查、多个竞争解释或可能形成研究课题，自然升级为 L3；
- 不按固定文献数量或检索次数决定深度，而按重要性、信息增益、证据充分度、资源成本和权限边界决定；
- 当继续搜索不能改变主要判断、开始重复证据或成本明显高于收益时停止并记录理由。

## 开放探索入口

[硅基研究生 V3.2](../architecture-updates/2026-12-29-open-ended-research.md) 沿用本文件的科研等级。进入开放探索与研究结果达到 L4 要求分别判断。

用户显式执行 `$research-go` 即手动发起本次 L4，授权在任务范围内自主选题、检索、获取材料、写入研究知识、编程、分析数据和验证。无参数时以 PLAN 和活跃研究为范围，指定课题时仅发展相关分支。用户附加的只读、数据、时间与资源限制优先。普通问答、引用示例、维护技能和单独调用其他技能沿原路由。已授权的续研继承原范围。

从 [research-go](../../.agents/skills/research-go/SKILL.md) 启动一次科研循环。总控按[轮次手册](../../.agents/skills/research-go/rounds.md)执行，使用 V1 研究卡及其可选扩展。只有总控更新原记录，worker 提交定位与意见。按问题穿行 L0–L4，数据就绪时直接执行下文 L4 检查与研究，缺输入时标记 `candidate-L4` 并转向可执行步骤。项目指定的独立数据仍须核对用户给出的路径和权限。启动授权本身不能作为完成 L4 的证据。

- **继续**。每轮比较前后判断。新增反例、边界、失败约束、区分性预测、验证或可检验的新问题都可以构成进展。选择下一项能改变判断且成本相称的行动。科研总控无默认百分比收益阈值、无默认固定轮数；工程子任务通过测试只完成该动作。
- **转向**。无实质变化时先检查同源证据、重复检验和共同前提，再尝试不同观测、方法、反例或相邻领域。原分支记录失败原因与复活条件。其他可行路线继续，超出用户题目的想法仅保留为候选。避免用改名或重复取样维持循环。
- **停止**。用户停止或暂停、约定时限或资源用尽时立即收束并如实记录未完成项。限时持续探索在窗口内主动寻找替代路线。具体目标完成且已核验，或范围内可行路线已耗尽、继续成本失衡、所有行动均受阻时，分别记录完成、探索耗尽或阻塞及恢复条件。阻塞和暂停保留未完成状态。
- **恢复**。沿用项目页、研究卡与 handoff。用 `wiki_research_go.py plan` 回读轮次，`recover` 状态先确认在途作业，`recheck` 状态先查变化的输入或产物。记录原启动指令的范围和限制、当前问题、分支 ID、截止时刻与时区、最近核验的输入及产物、待检验动作、失败条件和停止原因。恢复先检查最新用户指令、剩余预算与执行状态。已过期任务只收尾，暂停任务等待用户续研；输入或评测器变化时重新建立基线。

## L3/L4 每轮研究决策与恢复

显式课题探索使用 [wiki-research](../../.agents/skills/wiki-research/SKILL.md)，可调用共享 brainstorm 的科研分流；研究方法保存在 [[evidence-driven-research-cycle]]，研究卡起点见 [模板](../templates/research-card.md)。这套循环沿用本文件等级和问题状态。

每轮从既有问题、证据和未完成动作恢复，保留竞争解释，再选择能改变判断且成本合理的最小行动。先用前提反转、替代机制或从目标观测倒推的办法发散，再用证据、可区分预测、反驳条件、可行性和空结果价值收敛。查新记录检索词、日期、最接近工作和覆盖边界；“未搜到”只能说明本次检索范围。

执行后记录：为何选择该动作、输入身份和直接 locator、实际产物、支持/限制/反驳/无实质变化、认识如何改变、下一动作或停止原因。失败分支提炼为适用条件，记录拒绝理由及可重新打开的证据条件。没有新信息的重复运行应停止；必要时以 verified no-op 结束。

数据或计算迭代固定输入、单位、相位、几何、响应、代码及评测规则；评测器改变需重建基线。区分开发材料与确认材料，参与选择后不再称未见确认。同源注入恢复说明内部自洽，独立实现仍须说明共享假设；不同模型或审查角色的意见不构成独立实验证据。“缺少伴随信号”作为反驳前须核对灵敏度、效率、背景、gate 和分辨率。

审查者直接检查原件/代码/数据和遗留疑点；仅由本 Agent 自审时照实记录。先前授权继续有效，证据不确定性由 Agent 自主追踪。科学晋升和发布依据实际证据，不依据评分、投票、完成标记或审核历史。

需要机器核对时在现有 canonical 页或任务回执嵌入可选 `research-cycle` 记录，执行 `python3 system/scripts/wiki_research_cycle.py --root . <path>`。检查器只检查声明的结构和自洽，不执行任务、不验证填入哈希的实际字节、不判断科学真假。中断后核对输入身份、未完成动作、已有产物和最后一次核验；保留旧记录，避免重跑已完成实验。

## 问题严重度与状态

P0/P1 按实际证据缺口、科学风险和影响范围安排 Codex 核验。每个重要问题记录受影响 claim、状态、验证依据、隔离措施和下一步。

允许状态：

- `self-checking`
- `resolved`
- `downgraded`
- `remains-open`
- `active-L3`
- `candidate-L4`
- `blocked-needs-source`
- `blocked-needs-user-data`
- `safe-suspended`
- `formal-review-required`（历史值，仅保留记录；不产生人工审核门槛）

来源身份/哈希无法确认、关键数值或 locator 无法追溯、数据安全/权限/Git/raw 异常、用户数据可能被破坏属于技术 hard P0，必须阻止 finalization/push。Codex 纠正超出证据的措辞，记录争议、适用边界和 partial/stopped 的原因。已隔离的科学缺口可随成果发布。

## L3：课题调查与假设研究

触发方式：

- `开始 L3 研究：<问题>`；
- `自动选择一个 L3 pilot`；
- 授权摄入或每周自测发现高价值问题，并满足下述升级条件。

当前状态为 `active-L3`、`safe-suspended`、`completed` 或 `abandoned`，绑定具体研究问题。旧值 `awaiting-milestone-review` 仅供追溯。恢复时按实际证据、未完成动作与授权继续，完成自审后即可进入 `completed`。

### L3 升级条件

问题满足一项或多项即可进入 L3：

- 影响核心知识或重要研究判断；
- 存在多个可证伪竞争解释；
- 需要梳理领域背景和已有工作才能判断；
- 有现实可能形成研究课题、实验建议或数据分析方向；
- 下一步取证预期能改变假设排序或解决关键矛盾。

### L3 自主循环

1. 固定问题、范围、排除项、milestone 与终止条件；
2. 梳理研究背景、历史演化、已有工作及证据依赖；
3. 建立竞争解释，记录支持、反证、隐含假设和可区分预测；
4. 按信息增益选择 Wiki、Zotero、外部来源、反证搜索或小计算；
5. 更新假设排序和 belief revision，不静默删除失败路线；
6. 提出候选研究问题或可证伪假设，并按重要性、创新潜力、可检验性、数据可得性和信息增益排序；
7. 自主选择下一项文献、计算或建议测量；
8. 形成已有工作图景、证据缺口、研究 prospectus 和下一阶段文献/数据需求。

L3 不设机械检索或文献数量上限。继续条件是下一步仍可能产生实质信息增益且成本与问题价值相称。边际收益显著下降、证据开始重复、关键来源缺失、资源不足、WIP/权限冲突时，停止或 safe suspend。下一步属于 L4 时核对下文授权与输入，满足条件即转入 L4。

## L4：获授权的可复现数据研究

L4 可使用用户真实数据、可追溯公开数值或具有代码/参数/随机种子/验证条件的可靠模拟数据。结论强度必须随数据类型校准，模拟结果不得冒充实验事实。

L4 必须同时包含：

1. 从 L3 缺口或潜在创新点提出数据可检验问题；
2. 建立数据身份、来源、版本、哈希、单位、不确定度、映射和保密边界；
3. 执行可复现分析；
4. 比较数据、预测与竞争假设；
5. 执行敏感性、负例或失败检查；
6. 根据结果改变假设排序或下一步；
7. 形成新的 provisional research insight。

重画图、机械复现、只建立 manifest、只做文献综合或只写论文不能单独算 L4。

### L4 长期授权与数据边界

2026-10-28，用户明确将自主研学与 L4 自动研究授权延续到后续核结构研究：按核结构博士研究生标准主动调查理论争议、实验盲区和高价值问题，使用配置的 API、联网检索和合法可访问的资源；必要正文、SI、附件、数据与代码由 Agent 自主选择、获取和核验，不重复询问既有授权覆盖的普通资源选择。此长期授权独立于已完成的课程周期，允许在当前授权研究范围内从 L1/L2 推进到 L3/L4。

L4 执行前核对数据真实存在、身份、路径、单位、误差与使用权限，并明确问题、分析步骤、敏感性/负例和失败检查。输入齐全且处于现有授权范围时可直接执行；输入不足时记录 `candidate-L4`/readiness boundary 并继续可解析部分，不生成代理实验结果。缺少必要的数据使用授权时，只就实际缺口请求确认；普通问答仍保持只读。

自主推进按当前任务的问题、信息增益和交付条件收束。原计划的课程日卡、固定每日时限、逐日计数、daemon 模型与 session 执行约定见 [历史归档](../archives/30-day-learning-20261115.md)，不自动延长课程或触发后台任务。证据分层、来源定位、可复现性与 Git 发布要求继续适用。

## 每周自主知识自测

原学习计划曾在 Day 7、14、21、28 通过 Docker 内调度器触发周测，现仅作历史记录；后续周测按当前任务或独立调度授权执行。实际完成必须有运行回执，
没有回执只能记为未触发。其它部署环境可以自行提供时钟，但不能把外部调度状态
写成 Wiki 已执行证据。

### 目标与动态边界

自测用于校正知识、检查跨页一致性/证据独立性、发现过强表述和遗漏反证，并主动形成研究问题。每次运行先分型：

- `weekly-learning`：真正计入周测轮次，最多主动研究两个满足硬重要性门槛的问题；
- `continuation-audit`：续跑既有 P0/P1、来源谱系或 locator 审计，只在产生新的决策相关信息时占用温故槽，不计为新知轮次；
- `maintenance`：状态对账、低风险格式或普通元数据维护，不计入周测，也不得借此升级 L3/L4。

重要问题必须至少满足一个硬条件（关键事实/解释存在实质来源冲突、缺失原始证据可能改变结论或置信度、分析不可复现且影响推断、同位素/同中子素比较可区分竞争解释，或新高质量证据可能显著限制现有结论）。措辞、格式、别名和低影响元数据不得升级为 L3/L4。

### 全局选题与双槽位

在打开具体证据页、下载文献或写入知识页之前，先做一次 Wiki 内只读的全局候选筛选。候选池至少覆盖核素/质量区、物理主题或竞争机制、实验方法/observable、证据类型和 Codex self-audit 风险；候选必须通过上述硬重要性门槛。`PLAN.md` 的 `131Ce` 数据阶段是用户方向记录，不是周测的默认选题权。

每个 `weekly-learning` 运行最多有两个槽位：

1. **温故槽**：只给 hard P0/P1、出现新独立证据或可能改变科学判断的既有问题。单纯状态修复、locator 补全或重复核验应标为 `continuation-audit`，不能独占整个周测。
2. **新知槽**：只要存在合格候选，必须从全 Wiki 的非重叠覆盖区域选择；没有合格候选时只输出核验回执，不为了填槽升级低价值问题。没有温故问题时，两个槽位可选择不同覆盖区域的新问题。

新知槽的覆盖历史从仓库内最近八次 `weekly-learning` 报告重建，不读取 Codex 宿主 memory/global/sandbox state。相同核素或 project 不得连续占据新知槽；同一核心来源集合至少冷却两个真正周测周期。hard P0、新出现的独立原始证据、实质来源冲突或用户明确指定可突破冷却，但报告必须记录例外原因。

通过重要性和冷却筛选后，按科学影响、覆盖债务、距上次检查时间、证据独立性缺口和预期信息增益排序；只在同等级候选之间使用以 ISO 周为种子的可复现随机抽选。修正规则上线后的第一轮 `weekly-learning` 新知槽不得选择 `131Ce`、Ding 2021、`127Xe` 2020 或 `129Ba` 2024，除非记录上述硬例外。

文献总量不设固定上限，但每批必须是去重、题名/DOI 明确且直接服务于两个问题之一的有限清单；在批次间按独立证据、关键 locator、竞争解释和信息增益重新评估。证据饱和、信息增益下降、验证/时间余量不足、外部来源不可得或超出两个问题时收敛或建立 WIP。未入选的重要问题写入报告 `Deferred important issues`，记录页面、证据缺口、建议路径及下次周测续研。已开始并改动文件的任务才进入 WIP。

核素问题优先比较物理上适用的同位素与同中子素。文献先查[本地馆藏](local-literature-archive.md)，再按[文献访问](literature-access.md)获取必要的原文、附录和 SI。按[归档流程](research-archive.md)保留身份、版本、访问边界与哈希，按[书目约定](../zotero-integration.md)维护引用键。

周测按上文长期授权和数据边界执行。用户真实数据须有明确用途和路径授权，单独的周测调度不扩展其使用范围。没有完整输入时先生成 readiness audit，输出来源、可复现程度、缺失 observable/locator 和 `ready`/`partial`/`not-ready` 到 `outputs/l4/<issue>-<date>/report.md`；若 readiness 产生可复用知识或研究设计，必须同步写入 `knowledge/`。`partial`/`not-ready` 只结束该问题本轮扩展，不停用周测。继续、暂停或升级仍由重要性、证据充分度、信息增益、资源、权限和实质进展决定，避免机械浅尝和无价值无限扩张。

### Git 安全门

每次运行先检查 Git/远端、dirty baseline、WIP queue、运行内 `wiki-inbox.bib` 基线和文件 overlap；独立运行之间的 Zotero 正常更新不阻断新运行。完成 H1 后先做全局只读候选筛选，再决定续跑或写入：

- active weekly/L3 WIP 只能在满足信息增益条件时占用温故槽；不能跳过新知槽筛选；
- 用户是否审核不影响最终问答、写作措辞、选题、知识写回或发布；实际证据缺口由 Agent 自主追踪和核验；
- 无法区分归属或存在 unresolved overlap 时只读检查并 safe suspend；
- 无实质发现不创建分支或 commit；
- 普通治理和周测修改继续在已核验 `main` 上小步提交；只有确有技术隔离需要时才创建分支。

周测 automation 只产生经过 Codex self-audit 的结果；通过 H3 和仓库发布检查后，按持续授权进行正常非 force push；存在技术 hard P0、检查失败或远端异常时保留本地 WIP。科学 partial/stopped 和未触发的用户审核不单独阻止发布。无实质变化时只输出可核验回执，不制造空提交。

### 自审报告与 checkpoint

每次完成都在任务中形成报告；有实质修改时同时创建 `outputs/self-tests/YYYY-MM-DD-<topic>.md`，依次包含 `Selection audit`、范围、P0、P1、低风险摘要/链接、验证与研究摘要、L3/L4 状态、文件/Git/检查状态。`Selection audit` 必须记录运行类型及是否计入周测、候选覆盖类别、两个槽位的选择结果、核心来源指纹及近期重叠、冷却例外/deferred 原因、本轮新增知识和 belief-revision 结果。

报告、计划和回执属于交代层；新增 source/project/synthesis/evidence-map/question 或其它长期资产必须在同一任务中落到 `knowledge/`，并在报告中列出 canonical 路径。没有新增知识时明确写 `verified no-op`，不以长报告文字替代知识增量。

用户默认可只阅读 P0、P1 和升级状态；Codex 不主动索要审核。低风险内容只提供摘要与可追溯链接；后续问答和论文写作的定向核验由 Agent 自主完成，不等待用户审核。

有实质变化时完成 Git 检查、Wiki lint、显式 stage；Codex self-audit 完成且无技术 hard P0 时，使用当前 rolling WIP amend 为 final 并按发布门 push。未完成 L3、L4 输入不足、技术 hard P0 或安全暂停时使用 `WIP suspend: weekly L3 YYYY-MM-DD <topic>`，不 push。同一分支继续时 amend，不创建第二个 active WIP。无实质变化不制造空 commit。

WIP 创建或 amend 成功后，即使不准备 push，也必须按 `check.md` H3 完成 post-commit reconciliation：用实际 branch + subject（subject 取自 HEAD）核对报告、Active handoff 和 WIP queue，把提交前的 `planned` / `expected checkpoint` 未来时态改为实际本地 WIP 状态；需要修正时 amend 同一个 WIP 一次并重跑 H3。WIP 自身不得在其包含的文件中记录自己的精确 hash；最终 hash 只在任务回执中报告。

Codex 对后续反馈中的科学主张回查原件，按证据决定修正范围。完成 self-audit 后即可将 WIP amend 为 `Finalize weekly self-test YYYY-MM-DD: <topic>`，并在远端无漂移且 H3/发布检查通过时自动 fast-forward main 并 push。未完成技术 hard P0 时保留本地；科学 partial/stopped 不影响已校准结果发布。论文级最终措辞仍须通过 paper evidence gate。

## 共同停止条件

- 达到 milestone 或当前证据足以支持边界清晰的结论；
- 下一步信息增益不足；
- 来源/数据/外部验证缺失；
- 权限、raw、Git、外部写入或不可逆操作边界将被触及；
- 上下文、执行时间或资源不足以可靠完成。

停止不是丢弃：记录状态、依据、剩余 gap、下一步和 continuation prompt。论文主张、正式写作措辞、用户 raw 修改、权限变化和科学发布门仍遵守相应边界；普通 Git commit/push 已获持续授权，科学 partial/stopped 不单独阻止发布，但技术 hard P0 不能越过。

## Counter-evidence requirements (all levels)

For each high-risk claim, the next L3 milestone must record the core claim, necessary companion observable, support, counter-evidence, alternative explanation, sensitivity of any missing signal to statistics/efficiency/gate/resolution/binning, discriminating prediction, falsifier, belief-revision trigger, and stop condition. If the judgment rests only on visual impression, coarse binning, or a single feeding line, retain `active-L3` or `blocked-needs-source`.

Before entering `candidate-L4`, the data manifest and analysis plan must list expected-but-absent observables, detector-response/background templates, gate/threshold/binning sensitivity, negative or random-window controls, and how a missing companion signal changes model ranking. A suspicious counter-signal never starts L4 automatically.

Each weekly self-test of a high-risk claim must include one necessary-companion check, one background/resolution/gate check, one source-independence check, and one explicit belief-revision condition. Reports record missing necessary evidence alongside newly discovered facts.
