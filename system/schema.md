---
type: system-schema
graph-excluded: true
version: 0.2.0
updated: 2026-12-29
---

# 页面类型与字段规范

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

## 允许的核心类型

| type | 目录 | 用途 |
|---|---|---|
| source | `knowledge/sources/` | 一份原始来源的可追溯笔记 |
| nucleus | `knowledge/nuclei/` | 单个核素的汇总页 |
| band | `knowledge/bands/` | 一条能带或双重带的证据页 |
| concept | `knowledge/concepts/` | 物理现象、形变与解释框架 |
| experiment | `knowledge/experiments/` | 反应、束流、靶、装置和数据集 |
| model | `knowledge/models/` | 理论模型、哈密顿量和计算框架 |
| observable | `knowledge/observables/` | 可计算或测量的诊断观测量 |
| method | `knowledge/methods/` | 实验分析、数据处理或计算方法 |
| synthesis | `knowledge/synthesis/` | 多来源综合及反向检验 |
| project | `knowledge/projects/` | 当前研究项目状态 |
| decision | `knowledge/decisions/` | 有依据的研究决策 |
| failure | `knowledge/failures/` | 失败路线、原因与复活条件 |
| research-note | `knowledge/research-notes/` | 受控保存高价值、尚未成熟的暂定研究推理 |
| output | `outputs/` | 可复用报告、草稿或审计结果 |

## 所有正式知识页的公共字段

```yaml
---
type:
title:
aliases: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: ai-draft
tags: []
---
```

`status` 可取：`ai-draft`、`active`、`deprecated`、`redirect`。

`confidentiality` 仅描述材料性质。公开 Git 仓库中的 tracked 内容仍然公开，写入私有材料须核对实际授权。

## 可选历史信息

| 字段 | 旧记录的含义 |
| --- | --- |
| `review_status` | 页面历史标注，可见 `unreviewed`、`human-reviewed`、`verified`、`needs-human-review` |
| `needs_review` | 主张表中的历史布尔标注，旧表可保留 `true` 或 `false` |
| `high_confirmed_by`、`high_confirmed_date` | 旧版确认人和日期，仅供追溯 |

所有类型的新页、新主张均可省略这些字段和人工审核区块，包括 `confidence: high` 的页面。缺省值不推断为待审。保留既有历史，仅按真实事件和实际范围记录用户批注。Codex 自审、置信度调整和知识晋升均不补填、清除或改写历史标注。

## Source 阅读完成状态

`reading_depth` 是 source 的实际阅读完成状态，不是用户摄入模式。允许值为：

- `metadata-only`：只完成元数据整理；
- `skimmed`：完成摘要、结论或选定关键位置的初步阅读；
- `read`：完成正文主线阅读；
- `deep-read`：在完整正文主线基础上，核查关键方法、数据、图表/公式及与任务相关的补充证据。

source 还应在正文明确记录 `Covered scope` 与 `Not covered`。局部问题即使核查很深，也不能据此把未完整阅读的全文标记为 `deep-read`。三种用户摄入模式由 `system/workflows/ingest.md` 定义，不得从 `reading_depth` 反推用户模式，也不得建立一一对应关系。

## Research-note 状态与字段

`research-note` 是“暂定研究推理”的受控中间层，不是 source 或正式 synthesis。页面状态和推理处置分别记录：

- `status`：页面的一般生命周期；沿用公共枚举。
- `reasoning_status`：推理的科学成熟度与处置；允许值仅为 `provisional`、`promoted`、`rejected`、`superseded`、`withdrawn`。

新 note 从 `reasoning_status: provisional` 开始。`unreviewed` / `reviewed` 不得写入 `reasoning_status`。`revised` 是 `Promotion or Rejection History` 中的历史事件，不是稳定状态；修订后仍回到相应稳定枚举。

Research note 还必须包含：

- `evidence_sources`：至少一个现有 source 或可核查证据入口；
- `created_from`：产生该推理的授权任务类型，例如 ingest、reflect、project 或 synthesis；
- `promotion_target`：尚未晋升时可留空，晋升后指向正式 project/synthesis/method/concept 等 owning page。

`promoted` 表示 Codex 核实依据与适用条件后，正式页面已吸收推理并回链 note 和原始 source。研究笔记仍需以原件支撑具体主张。`rejected`、`superseded`、`withdrawn` 均保留简短处置原因和触发证据。

## 可选的开放科研记录

项目或研究笔记可在正文中保存 `research-cycle` JSON 块。V3.2 沿用 `wiki-research-cycle-v1`，轮次版本与 Wiki 发布版本分别维护。基本字段见[研究方法](../knowledge/methods/evidence-driven-research-cycle.md#optional-machine-checked-record)，路线、输入、评议、异常及事件格式见[轮次手册](../.agents/skills/research-go/rounds.md)。每个问题保留一份权威记录，交接指向其路径与块号。基础结构检查与原件、执行结果核验分别完成。

## 科学主张字段

不要求每条主张单独建文件，但重要结论必须在正文或表格中记录：

- `claim_kind`: `experimental-fact`、`experimental-criterion`、`author-interpretation`、`model-result`、`our-inference`、`synthesis`；
- `evidence_level`: `direct`、`indirect`、`contextual`、`none`；
- `source_independence`: `single`、`multiple-dependent`、`multiple-independent`；
- `confidence`: `low`、`medium`、`high`；
- `locator`: 页码、图号、表号、能级或数据位置。

在表中或紧邻主张的正文说明置信度依据，包括统计与系统误差、来源依赖、适用条件、竞争解释和反证。修正时记录日期、原判断、触发证据及 locator、理由、新判断和剩余不确定性，见[证据政策](evidence-policy.md)。

来源页用 `citation_key` 连接 `raw/zotero/wiki-auto-generated.bib`。核对作品、版本及作者，优先复用已有键。新增公开书目时可在 `bibliography_basis` 记录身份核对依据。`bibliography_verified` 只表示书目信息已核对，实际阅读范围由 `reading_depth` 和原文定位说明。材料集合、访问记录和缺少独立出版身份的附件可留空，写作时追溯具体作品。

如果 DOI 属于母文或关联论文，保留 `related_article_doi`，并在 `doi_scope` 标明 `parent-research-article` 或 `related-research-article`。检索和自动书目按各自的作品身份匹配。

## 实验反应道

单一反应直接写入 `reaction`。多分支实验保留原始总式，另用 `reaction_channels` 逐支列出完整反应，例如 `["11B(96Zr,4n)103Rh", "11B(96Zr,3n)104Rh"]`。各支须与靶、束流及 `residual_nuclei` 一致。设施综述用 `reaction_scope: facility`，无入射束的放射源标定用 `reaction_scope: source-calibration`。

## 时效规则

不使用“超过两年自动过时”的通用规则。

- 已发表的实验数值和经典理论定义：默认低波动，除非出现勘误或新测量冲突。
- 物理解读、候选指认和领域综述：中等波动，出现新证据时复核。
- 项目状态、待办、计算环境和合作信息：高波动，30 天未更新即提示检查。
- 时效提示不等于内容错误，只表示需要重新确认。

## Slug

- 普通术语：英文小写连字符，例如 `chiral-doublet-bands.md`。
- 核素：质量数在前、元素符号小写，例如 `130ba.md`。
- 能带：`核素-稳定标签`，例如 `130ba-band-1.md`；不得把可能变化的物理解读直接写入文件名。
