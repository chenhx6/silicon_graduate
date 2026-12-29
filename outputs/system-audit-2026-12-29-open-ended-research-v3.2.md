---
type: output
title: "硅基研究生 V3.2 发布验收"
created: 2026-12-29
updated: 2026-12-29
tags: [architecture, open-research, release-audit]
---

# 硅基研究生 V3.2 发布验收

本次验收以 [V3 架构记录](../system/architecture-updates/2026-12-29-open-ended-research.md) 和 [检查清单](../check.md) 为依据。版本标识为 `continuous-research-learning-v3.2`，实际发布点以远端注释标签解引用的提交为准。自审范围是入口、记录、检索、证据身份、运行与恢复。

## 版本和入口

- 对照 V3.0 启动、V3.1 轮次工具与专业能力索引的提交，回填[架构索引](../system/architecture-updates/README.md)。同步读者与 Agent 入口、长期记忆、专家协议、模板、归档、交接和检索规则。保留旧课程、历史报告和真实审核记录的时间语境。
- 本机 Codex 的技能列表重新加载后，抽查的 44 个技能均可用。项目入口显示“硅基研究生 V3.2 · 开放科研探索”，默认提示为 `$research-go`。共享 auto、all、brainstorm 的科研分支在本机可读。脚本版本来自 `CITATION.cff`，沿用 `wiki-research-cycle-v1` 记录格式。
- 在临时 Git 仓库复现架构文件仅存在于工作区的情况。普通路径检查可以读到该文件，暂存区检查返回 `RELEASE_RECORD`。补入正式记录后通过。改错入口版本、清空索引、重复版本字段和非法发布日期均被检出。
- 复核科研方法及技能的连接。旧的统一选根与模式门槛改为按具体模型、响应、误差和竞争解释核验。按题目发现专业资料后，已有经验须回到相应原件。

## 轻量回放

在隔离的临时目录使用标明为 simulation 的比较表。一个读数超出声明区间，另一个缺失，两个输入都留在结果中。用同一输入绑定在多个进程间依次启动、预登记、暂停、恢复、登记已验证动作、转向、停止。观察结果依次为 `execute → recover → pause → recover → pivot → stop`。回收一次，消耗一个测试成本单位，两个角色均由同一模拟执行者返回，结果标记为自审。

并发回归覆盖两个进程同时提交相同结果。[旧项目](../knowledge/projects/sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction.md)的两条历史路线可回放已执行动作，缺少新路线字段时返回 `legacy-review`，消耗为零。真实项目文件的回放前后哈希相同。

无参数入口首项为 [¹²⁶Cs 选择定则问题](../knowledge/questions.md#open)。首次检查时只取了首句，遗漏后面的手征主题标签。修正后，问句和既有 `scope:` 提示电磁算符、手征与跨核比较三个方向。理论、测量、统计三方的发散输入仍只取问句。对当日 55 条开放项逐条检查，均能提示至少一处专业回读方向。核对了[能力表](../.agents/skills/research-go/resources.md)的 17 个专题、16 个专业技能、57 个不同知识路径和 45 个计算子命令。提示只用于发现材料，适用性与结论由实际证据决定。

## 复核结果

| 项目 | 当日结果 | 验收范围 |
| --- | --- | --- |
| 运行与工程回归 | 276 项通过 | 19 个系统测试模块，含启动、研究循环、并发、检索、归档、文档、报告和发布 |
| get-paper | 31 项通过 | 本地复用、身份匹配、获取和归档的离线测试 |
| 知识检查 | 2,406 页、18,220 条 Wiki 链接、1,354 个来源哈希，错误 17 → 0，警告 39 → 22 | 页面结构、链接、来源身份与定位字段 |
| 检索同步 | 2,409 个活跃 QMD 文档与知识文件逐页哈希一致，向量和刷新队列待办为零 | 统一检索含 2,407 页，按设计排除 index 和 overview 两个导航页 |
| 归档核验 | 1,354 个来源、485 份清单，涉及 46,139 条成员记录 | 同文件可被多份清单引用。旧格式的 30 份获取回执另列，未计入通过的清单数 |
| 报告核验 | 39 份有效契约的回执通过 | 对照 2,087 个产物登记项和 604 个页面附件，复用已有核验记录 |

22 项警告中，21 个来源缺少引用键，按来源逐项运行书目检查均属 `private-or-out-of-scope`，没有可自动分配的条目。另 1 项为任务开始时已有的两处稿件改动，均在发布清单之外。

本机配置所指的 Paper Search 外部启动器缺失。对包装器使用隔离测试，确认传递了新的论文目录。项目内 get-paper 和本地馆藏可用。此次验收限于本地流程和证据身份，未运行实际科研课题、外部 WoS 请求、多模型协同或跨日 Goal。

## 全库一致性

升级前的完整 lint 检出 17 个错误。按原件逐一回查稿件字段和哈希、同一论文与题录、编译数据与原刊的归属。Poves 同版作者稿的来源主张合并，比较推理保留为同名研究笔记。四个受影响 DOI 各自返回唯一的论文身份。主题地图补入未连接的旧研究入口。

此前全库自动发现只覆盖旧学习目录，另有 171 份按需归档的清单未从来源页触达。加入 `gpt/query/` 后逐项核对。两份旧获取记录由后续正式清单以原路径和哈希绑定，一份旧 v1 清单的 `entries` 数组按标准成员规则验过。复核口径见[归档工作流](../system/workflows/research-archive.md)。

两份 P–ADO 清单共涉及四件路径或内容版本变化。核验原始哈希与大小后登记同字节迁移、已留存工作簿和仅追加的执行计划。恢复 [2026-12-19 报告契约](plans/20261219-pado-rmi/contract.json)时，按[版本表](../system/archives/input-versions.json)核对现行计划整文件哈希，提取开头 3,974 字节并核对旧哈希，作为契约同目录下的 `plan-20261219.local.md`。快照、历史回执和原件均在本地。

报告 PDF 在跨文件系统扫描字体时超过 30 秒。将契约、338 个产物与 165 个附件按原路径复制到隔离的本机临时目录，每件核对 SHA-256。使用相同检查器与工具重验，356 项均通过。再从 Wiki 原路径复验回执，产物与页面附件相对原回执均无字节变化。PDF 共 165 页，未嵌入字体数和越界文本数均为零。

## 验证入口

```bash
python3 system/scripts/wiki_research_go.py --version
python3 -m unittest system.tests.test_research_release system.tests.test_open_research system.tests.test_research_go system.tests.test_research_cycle system.tests.test_agent_ops
python3 -m unittest system.tests.test_wiki_archive_gate system.tests.test_wiki_automation_preflight
python3 -m unittest discover -s .agents/skills/get-paper/scripts -p test_get_paper.py
python3 system/scripts/wiki_automation_preflight.py --full --lint
```

上列为分项复验入口。完整归档与已登记报告的复核需要本地原件和历史回执。版本一致性测试可在安装了 PyYAML 的公开检出中独立执行。版本显示命令只需要 Python 标准库。
