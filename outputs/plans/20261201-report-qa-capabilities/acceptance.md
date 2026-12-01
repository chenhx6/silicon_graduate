---
type: output
graph-excluded: true
created: 2026-12-01
updated: 2026-12-01
---

# 报告质量能力补齐验收

六项能力全部实现并接入现有 documents_QA/hook/发布流程；未按优先级留下能力待办。可复用方法见 [[report-production-and-verifiable-qa]]。本目录保存工程执行证据，不作为核物理事实来源。

| 能力 | 实际实现与验收 |
| --- | --- |
| 交付覆盖 | 显式 delivery 检查生成物与授权工作文稿，自动发现相应 Git 改动；保护原始材料和越界路径 |
| 报告契约 | JSON/YAML 真源、稳定ID、章节树与任务图、规格卡、确定性生成视图；语义相同的 JSON/YAML 生成一致视图 |
| 内容与证据 | 指标口径/单位/空值、跨位置数值、项目计数、标题、图件/锚点、主张与版本绑定 Agent 核验 |
| 恢复与返工 | 输入、产物、证据、指标和验收依赖推导失效范围；保存有序 rerun_plan，磁盘恢复保持已完成状态 |
| 最终交付 | 四态回执绑定契约、检查器、渲染工具版本、实际产物与页图；所有active报告在提交后仍须通过发布门 |
| 复盘与进化 | 保存每次运行历史，统计首次通过、重复缺陷、重跑与耗时；未知成本为null；确认缺陷纳入对抗回归 |

## 检查结果

- 84项相关回归通过，跳过0项；包含实际 Pandoc、PDF编译/字体/页数/文本边界、全页渲染、页图变动及提交后发布拦截。
- 真实文本报告在 pilot/ 中登记并验收。故意把6项写成7项时被拦截，按依赖给出返工范围；恢复后通过，重新读回回执后 affected_nodes 为空。见 workflow-exercise.json。
- 实际PDF演练已编译并渲染1页，主Agent查看整页与公式/正文细节。T1连字文本映射曾导致文字提取失败，生成模板加入cmap后复验通过；不把页面可见等同于文字可提取。机器/视觉回执身份见 validation.json，本地完整回执为 pdf-delivery.local.json。
- 全库结构lint基线与候选均为129个既有error，本轮无新增；路径门通过，归档0失败。未对历史全库问题作无关修复。handoff/log的历史文档诊断另见 history-diagnostics.json，本轮新增诊断为0。
- documents-qa技能结构校验、文档检查及Git范围检查按实际执行结果登记；独立代码复核的发现与修复对账见 review.json。

## 边界

机器检验覆盖声明的范围，Agent仍须检查报告清单是否完整、直接来源是否支持主张及视觉内容是否正确。没有核结构新结果或博士能力增益实验；不以角色、审核历史、评分或工具静默准入知识。

现有hook事件配置保持，修复预算结束不改变失败状态；项目交付gate独立核对完整回执。核验身份如实记self-audit/independent，不制造用户签字或独立实验支持。

稳定指针：main + feat: enforce report contracts and verifiable document delivery。实际提交/推送与最终hash只登记 delivery.local.json。
