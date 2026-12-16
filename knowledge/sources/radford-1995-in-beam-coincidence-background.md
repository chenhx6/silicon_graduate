---
type: source
title: Radford 1995 在束 HPGe 多重符合连续本底与反应道修正
aliases: [Radford gamma gamma background, E2 bump correction]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: read
title_original: Background subtraction from in-beam HPGe coincidence data sets
year: 1995
canonical_source: D. C. Radford, Nuclear Instruments and Methods in Physics Research A 361, 306–316 (1995)
citation_key: Radford1995CoincidenceBackground
raw_file: raw/papers/gpt/query/20261201-nuclear-experiment-courses/Radford.pdf
raw_sha256: f0e33c2feb18f8f726578474b8a2032182495f1fb86fb7e64903ae07e7cb89f9
raw_storage_status: archived-local
archive_required: true
tags: [radware, gamma-gamma, coincidence, continuum, nuclear-spectroscopy]
authors: ["D. C. Radford"]
journal: "Nuclear Instruments and Methods in Physics Research Section A"
volume: "361"
pages: "306--316"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "期刊原文第 306 页题名、署名、卷年与页码。"
---

# Radford 1995 在束 HPGe 多重符合连续本底与反应道修正

## Bibliographic Record

D. C. Radford，*Nuclear Instruments and Methods in Physics Research A* **361**, 306–316 (1995)。[课程随附原文](../../raw/papers/gpt/query/20261201-nuclear-experiment-courses/Radford.pdf)及[既有归档清单](../../raw/papers/gpt/query/20261201-nuclear-experiment-courses/manifest.json)。

## Scope and Reading Depth

精读引言、二维公式及反应道修正，核对高阶扩展的用途。与 [[li-zhihuan-gamma-gate-covariance-20261203]] 的课程全矩阵回放相互对应。

## Summary

从对称符合矩阵的一维投影分出连续与峰成分，用投影交叉乘积描述二维连续本底。原文进一步用 E2 bump 门改善混合反应道下的局部本底。

## Key Results

| 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 局部峰旁门会传播旁带涨落，而且仍可留下与门峰真符合的康普顿及准连续辐射 | method-limit | direct | §1，PDF 第 1 页 |
| 二维本底用总投影的外积减去峰投影外积，再除以矩阵总计数 | statistical-method | direct | §2 式 (2)–(3)，PDF 第 2–3 页 |
| 不同反应道的连续谱可能被全局平均分别欠扣和过扣，作者用 E2 bump 投影作修正 | author-interpretation | direct | §4，图 3–5，PDF 第 5–7 页 |

## Extracted Pages

PDF 第 1–3 页给出局部侧门与全局本底的物理范围，以及 EUROGAM 的门谱示范。第 5–7 页比较多反应道下的未修正与修正谱。§5 将方法扩展至高阶符合。

## Competing Interpretations and Limitations

本底由同一矩阵的投影及背景估计建立，净矩阵的统计误差需要传播共享输入及模型选择。原文的二维基本式描述连续本底，含偶然峰–峰对的 prompt 输入仍需要独立的时间结构检查。课件只实现基本式。
