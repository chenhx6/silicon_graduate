---
type: system-architecture-update
graph-excluded: true
title: "硅基研究生 V3.2 · 开放式科研探索"
date: 2026-12-29
status: released
branch: main
version: "3.2"
tag: continuous-research-learning-v3.2
---

# 硅基研究生 V3.2 · 开放式科研探索

研究者单独发送 `$research-go` 即可启动本次开放科研探索，也可以在同一指令中附上想法、数据路径或时限。系统从已有项目、原件与失败经验恢复问题，比较竞争解释，选择有区分力的检验。每次检验留下依据、认识变化和下一步。V3.2 把这条路径作为 V3 的正式架构发布，供新会话、其他运行环境和后续维护者共同使用。

版本由 [CITATION.cff](../../CITATION.cff) 标明，发布点用 Gitee 的注释标签 `continuous-research-learning-v3.2` 定位。此前两版的实现用已有提交追溯。下文记录设计与验收，具体授权以[自治研究工作流](../workflows/autonomous-research.md)为准。

## 演进与决策

### V3.0

[旧版 L3/L4 试点](2026-07-l3-autonomy-l4-foundation.md)验证了从文献调查走向可复算数据研究的路径。[伴随观测反证](2026-08-06-counter-evidence-learning.md)把观测灵敏度和替代解释带入了研究判断。2026 年 11 月的 `ea439cdd` 引入研究卡、假设树、失败约束与开发和确认材料的区分。

2026 年 12 月 29 日，`9d36b90c` 将科研发散、任务编排和持续研究接到[统一入口](../../.agents/skills/research-go/SKILL.md)。研究者只需显式启动一次。科研进展按认识变化判断，局部程序测试通过只结束该动作。用户指定的范围、暂停、截止和资源上限始终优先。共享 auto、all、brainstorm 的科研分支在共享库提交 `db431fe` 中维护。缺少它们时按项目手册执行等效步骤。

### V3.1

`b4aed54a` 引入本地轮次工具，解决同一检验重复花费、失去中断现场、共同数据被重复计证和失败路线反复重开的问题。`ddaeacbb` 接入[专业能力索引](../../.agents/skills/research-go/resources.md)，`d4266707` 更新[研究方向](../../PLAN.md)。候选来源、许可和采用边界见[能力采用记录](../agent-capability-adoption.md)。

### V3.2

将架构索引、版本元数据、研究者指南、技能、长期记忆、研究模板、知识入口与实际运行规则对齐。发布预检从暂存区读取版本、日期、架构索引首行、正式记录和启动入口。仅在工作区存在的新版架构文件会触发缺件错误。开放探索的论文归入 `raw/papers/gpt/query/`，全库维护同时核对还没有来源页的按需获取清单。用真实馆藏中的版本、编译记录和重复来源校验知识检索边界。科学判断继续依赖直接证据、适用条件、不确定度和最强反例。旧版本中的人工审核要求与课程时间表只供历史追溯。

## 一次研究如何推进

| 研究步骤 | 入口与责任 | 下一步依据 |
| --- | --- | --- |
| 确定范围 | [研究技能](../../.agents/skills/research-go/SKILL.md)读取用户目标、PLAN 与现有交接。普通问答走[查询](../workflows/query.md) | 自由选题从开放问题出发。指定题目优先。维护技能和引用命令示例不会启动研究 |
| 选题与回读 | [发现工具](../scripts/research_discovery.py)扫描未结项、关联项目和跨页线索。统一检索定位原文，按需由[本地馆藏](../workflows/local-literature-archive.md)核对版本和附件 | 无题时从首项问句和 `scope:` 主题词定位专业技能、知识页和程序。主题提示只用于回读。原件定位、共同输入与证据缺口决定检验 |
| 发散与比较 | [研究方法](../../knowledge/methods/evidence-driven-research-cycle.md)组织理论、测量、统计视角，按机制和方法检查空白位置 | 措辞相近的方案逐对核对。符合相同条件的检验可共享一次执行，各自保留预测与判断 |
| 行动与转向 | [轮次决策](../scripts/research_loop.py)比较可行性、既往停滞、探索次数、区分价值与成本 | 同一题目中优先探索尚可改变判断的方向。变更输入另立版本，失败路线按新材料和科学条件复查 |
| 异常与复核 | [评议工具](../scripts/research_review.py)逐行检查预期区间，归并反方意见、共同前提和证据谱系 | 异常和空结果带来待检验问题。核查效率、门选择、背景和灵敏度，再判断是否构成反证。重复评议不增加实验独立性 |
| 形成新认识 | 总控核查原件、产物和反例，按[综合流程](../workflows/reflect.md)修订知识。正式用稿按[论文证据门](../paper-evidence-gate.md)复核 | 复核后的认识、仍成立的限制、重启条件及下一个最小检验 |

## 状态、兼容性与恢复

- **一份记录**。继续使用 `wiki-research-cycle-v1`。[研究卡](../templates/research-card.md)和[轮次手册](../../.agents/skills/research-go/rounds.md)规定可选扩展。旧记录可回放。缺少路线描述时用新 ID 加子卡，保留原动作与证据。暂存 JSON 在 `tmp/`，进入长期研究后以 `knowledge/projects/` 或 `knowledge/research-notes/` 中的相应块为准，交接携带路径和块号。报告与发布回执归 `outputs/`。
- **一个写入者**。worker 只交付材料与评议，总控用 `advance` 提交事件。更新以文件快照、相对路径和块号生成的 `base` 为条件，经互斥锁、版本复核及原子替换入账。并发冲突先重读，已收取的结果复用。禁止将研究记录本身作为其可变输入或产物。
- **先恢复，再行动**。`plan` 核对绑定的文件版本与结果。`recover` 先查在途标识，`recheck` 先核实发生变化的输入或产物。`begin` 是投递前登记。收取结果时核实实际执行，确认未投递或失败且没有可用结果时才 `release`。暂停后依原用户意图恢复，截止或预算耗尽就收尾。
- **运行环境**。原生 Goal、并行 worker 和定时调度各自核实可用性和实际状态。缺少相应工具时当前会话按同一流程顺序工作，记录自审与恢复点。文献外部服务按[访问工作流](../workflows/literature-access.md)核实，项目内的 [get-paper](../../.agents/skills/get-paper/SKILL.md) 和已有馆藏可独立使用。按[续研工作流](../workflows/scheduled-continuation.md)处理跨会话调度。研究材料的访问、分析、对外发布分别遵守[路径契约](../path-contract.md)和[归档流程](../workflows/research-archive.md)。
- **兼容与退回**。故障时先保存原记录、输入身份与已完成动作，暂停新投递。在独立检出中使用既有版本和记录副本复核。基础校验器仍可检查 V1 核心字段，旧程序无法解释的扩展由当前总控保留。发布修正采用新的前向提交，保留原始证据与已发布标签。

## 验收与后续维护

从仓库根目录可只读检查启动资料、选题与历史记录。

```bash
python3 system/scripts/wiki_research_go.py --version
python3 system/scripts/wiki_research_go.py frontier --topic '混合比' --limit 2
python3 system/scripts/wiki_research_go.py plan knowledge/projects/sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction.md
python3 -m unittest system.tests.test_research_release system.tests.test_open_research system.tests.test_research_go system.tests.test_research_cycle system.tests.test_agent_ops
```

上面第三条命令展示旧记录的恢复边界。发布当日的两条路线缺少可执行的新式检验描述，回放返回 `blocked` 和 `legacy-review`，同时保留已完成动作。需要续研时先核对新证据和复活条件，再添加可执行的子路线。

[V3.2 验收记录](../../outputs/system-audit-2026-12-29-open-ended-research-v3.2.md)覆盖技能发现、专业路由、受控数据分析、负结果转向、跨进程恢复和并发收取。合成样例验证行为。真实课题的科学价值、实际多模型协作及长时调度效果仍须分别观察。发布前依据[检查清单](../../check.md)验证完整库、任务暂存区和提交树。推送后核对远端主分支与注释标签的目标，精确提交值留在发布回执中。
