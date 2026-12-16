---
type: source
title: Rolke、López 与 Conrad 的计数剖面似然及覆盖率
aliases: [Rolke on-off likelihood, 低计数剖面区间]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: read
title_original: Limits and Confidence Intervals in the Presence of Nuisance Parameters
year: 2005
canonical_source: Rolke et al., Nuclear Instruments and Methods in Physics Research A 551, 493–503 (2005)
citation_key: RolkeLopezConrad2005
doi: 10.1016/j.nima.2005.05.068
raw_file: raw/papers/gpt/query/20261203-li-course-sparse-inference/rolke-lopez-conrad-profile.pdf
raw_sha256: eb8ee4ad2d72b0c351ae49527c74c444c596f301443824ae2531d3dea93bcf49
raw_storage_status: archived-local
archive_required: true
tags: [poisson, sideband, profile-likelihood, coverage]
journal: "Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment"
volume: "551"
pages: "493--503"
authors: ["Wolfgang A. Rolke", "Angel M. López", "Jan Conrad"]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原件或来源页的题名与出版标识相符。作者表和卷页按 Crossref DOI 记录补齐。"
---

# Rolke、López 与 Conrad 的计数剖面似然及覆盖率

## Bibliographic Record

W. A. Rolke、A. M. López、J. Conrad，*Nuclear Instruments and Methods in Physics Research A* **551**, 493–503 (2005)，DOI `10.1016/j.nima.2005.05.068`。核读 [arXiv `physics/0403059v5` 原件](../../raw/papers/gpt/query/20261203-li-course-sparse-inference/rolke-lopez-conrad-profile.pdf)，预印本第 5–13 页。

## Scope and Reading Depth

聚焦泊松信号和泊松本底辅助测量、物理边界、零计数处理和覆盖率。与 [[li-zhihuan-sparse-count-inference-20261203]] 的简单边界检验对应。

## Summary

原文将本底作为由独立侧窗约束的干扰参数，每个假定信号率下重新剖面本底。文中另处理负估计与零计数，覆盖率依赖具体边界构造及修正。

## Key Results

| 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 信号和控制各自累计独立的泊松计数。给定信号率，本底二次式有解析解 | model-derivation | direct | PDF 第 5–6 页 §2.1 |
| 普通 90% 的单参数阈值为约 2.706。文中单独定义有界和无界的参照值，给出零计数的外推修正 | statistical-method | direct | PDF 第 9–11 页 §2.3 |
| 覆盖检查要指定真信号、真本底、相对统计和效率。文中的蒙特卡洛检查针对其规定的区间构造 | model-validation | direct | PDF 第 12–13 页 §3；图 4 |

## Extracted Pages

§2.1 PDF 第 5–6 页给出 on/off 双泊松式以及解析剖面。§2.3 第 9–11 页给出物理约束、负信号估计和零计数处理。§3 第 12–13 页解释覆盖率条件及试验配置。

## Competing Interpretations and Limitations

普通受限最大似然加常数渐近阈值与原论文采用零计数修正后的完整方法是两套区间。课例的枚举只验证前一种。信号漏入侧窗、未知相对曝光和两个能区共用事例需要单独建模。
