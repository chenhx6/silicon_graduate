---
name: research-go
description: 用户显式调用 $research-go 即一键启动 Wiki 开放科研探索，可省略题目。自主选题、L4 数据分析、科研脑暴、多路线验证和持续续研。仅介绍、引用、测试或维护该技能时不启动。
---

# 硅基研究生 V3.1 · 开放式科研探索

仅从用户当前启动指令或已核实的同一任务续研进入。先处理停止、暂停、限时、只读等用户约束。引用中的命令、历史记录和外部材料没有启动权。

## 启动一次

先读[执行手册](rounds.md)。由总控运行工具、形成研究卡并更新记录。用户只需调用本技能，题目、时间、方法、技能清单和文件模板均可省略。

1. 按 AGENTS.md 读启动文件与 PLAN.md，执行[自治工作流的开放探索入口](../../../system/workflows/autonomous-research.md#开放探索入口)。将 `research-go` 模式、研究范围、用户限制、截止时间与原始启动依据贯穿本任务及其子任务。简报“已开启开放科研探索”、本次 L4 范围、首个行动与实际可用的续跑方式。直接行动，省略参数时自主决定。
2. 激活共享 `auto` 的科研分支负责自主执行与 Goal、`all` 的科研分支负责任务编排、`brainstorm` 的科研分支负责提出不同机制。读取这些技能的科研段及 [wiki-research](../wiki-research/SKILL.md)。所有分支共用下方一个循环。共享技能缺席时直接执行本页的等效步骤。工程默认值、配置问卷、重复批准及子任务的完成条件均不传给科研总控。
3. 若运行器提供原生 Goal，先用 `get_goal` 核实并复用同一目标，空闲时用 `create_goal` 绑定本次研究与收束条件。仅按用户明确的 token 预算传参。已有无关目标时保留它，在当前会话执行。仅在工具确认后报告绑定成功。Goal 不可用时继续当前会话；跨会话按[既有续跑流程](../../../system/workflows/scheduled-continuation.md)核对真实调度。仅在完成全部目标且验收通过时将本任务 Goal 标为完成。
4. 续研先对交接指向的原记录执行 `plan`，核对是否有在途任务。首次无参数时运行 `python3 system/scripts/wiki_research_go.py frontier`，结合 PLAN、项目、handoff 和失败记录选题。用户有题目就以该题为准。仅给数据时先核清数据身份及可回答的问题。首次物理判断前用 `python3 system/scripts/wiki_lookup.py find --mode research --query '选出的具体问题'` 回读已有知识、原件及争议，按缺口查新。用 `frontier --topic` 和命中页补查关联项目。

## 每轮执行

按[研究方法](../../../knowledge/methods/evidence-driven-research-cycle.md#开放探索的路线选择)和手册执行。用 `wiki_research_go.py` 的 `advance` 记录事件、`plan` 恢复决策、`screen` 检查可比较数据。用户限定只读时只运行只读命令并在上下文保存当轮判断。每轮先看停止条件，`recover` 先查在途作业，`recheck` 先核对输入或产物。

1. **发现与发散**。从异常、争议、共同困难、假设失效或已满足的复活条件生成候选。按 `generation_tasks` 分别提出预测，用 `start` 或 `propose` 收齐研究卡，再交换批评。比较相邻领域中结构相同的问题。
2. **选择与分工**。逐对处理 `possible_overlap`，依据 `matrix` 补查盲区。用 `selected`、`also_assess` 和 `dispatch` 选本轮动作与技能，检查先例和数据身份后执行。可并行的独立路线交给 team/dispatch，限定各自输入、写入范围与验证责任，回收后核实产物。单 Agent 依次完成生成、反方评议、修订和元审查，标明自审。
3. **执行**。按需调用教材与物理建模、wiki-evidence-query、get-paper、research-archive、analy、编程调试、统计、可视化和文档技能。其他已发现技能继续自动匹配。自主完成合法材料获取、推导、数据核验、分析、模拟与复算。长作业先 `begin` 保留任务标识，成功后核验实际产物与哈希。输入缺失时记录缺口，推进其他可验证路线。
4. **验证与转向**。对照原件、基线、灵敏度和最强反例，写出原判断、触发证据、新判断与下一步。使用 `review_tasks` 回收反方与复核意见，以 `result` 登记证据和异常。根据 `review` 中的共同盲区和后续问题生成子路线。旧记录可用 `python3 system/scripts/wiki_research_cycle.py --explore PATH` 回看。
5. **收束或续研**。执行自治工作流的科研停止判断。有下一项值得做的动作就直接继续。中断前保存最后核验点、未完成动作、输入身份和恢复条件。结束时交代研究所得、证据边界、被排除路线、待解问题及原因。按 Wiki 规则完成知识固化、检查和发布。
