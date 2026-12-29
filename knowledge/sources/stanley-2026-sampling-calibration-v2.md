---
type: source
title: "按数据限制校准域的逆问题置信区间"
title_original: "Confidence intervals for functionals in constrained inverse problems via data-adaptive sampling-based calibration"
aliases: ["Stanley2026SamplingV2"]
created: 2026-12-29
updated: 2026-12-29
status: active
source_type: preprint
reading_depth: skimmed
authors: ["Michael Stanley","Pau Batlle","Pratik Patil","Houman Owhadi","Mikael Kuusela"]
year: 2026
arxiv: "2502.02674v2"
canonical_source: "arXiv:2502.02674v2"
citation_key: "Stanley2026SamplingV2"
raw_file: "raw/papers/gpt/query/20261229-pado-dco-statistics/2502.02674v2.pdf"
raw_sha256: "7794c75ce635470f05071dee5cdb0ad75b99edfcdebc562529a851b97777016c"
raw_storage_status: archived-local
archive_required: true
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "回读归档 PDF 的题名、署名、所载 arXiv 版本和版本日期。"
tags: [sampling-calibration, likelihood, inverse-problems]
---

# 按数据限制校准域的逆问题置信区间

## Bibliographic Record

Michael Stanley、Pau Batlle、Pratik Patil、Houman Owhadi、Mikael Kuusela。arXiv 2502.02674v2，2026-07-02。本页年份取所读第二版。 [原件](../../raw/papers/gpt/query/20261229-pado-dco-statistics/2502.02674v2.pdf) · [来源与哈希](../../raw/papers/gpt/query/20261229-pado-dco-statistics/manifest.json)

## Scope and Reading Depth

核读PDF 第 5–8 页，式 (2.5)、(2.6) 与第 3.1 节 Lemma 3.1、Corollary 3.2。本页保留这部分直接依据和转用条件。

## Summary

先用数据限定干扰参数，再对似然比统计量做校准时，初始区域遗漏真值的概率也要进入总误差预算。

## Key Results

| ID | 直接依据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| ST26-1 | 全域最大分位数和按目标量切片的最大分位数有不同保守性。若初始区域以概率至少 1−η 包含真参数，余下的检验预算可取 α−η。 | statistical-method | direct | PDF 第 5–8 页，式 (2.5)、(2.6) 与第 3.1 节 Lemma 3.1、Corollary 3.2 |

## Competing Interpretations and Limitations

与 [[batlle-2024-inversion-v3]] 同一作者组且共享理论基础。对取向加权后直接保留原阈值缺少这里的覆盖分配依据。该文的抽样校准及其前提与本次离散位图的逐格核查各自成立。

## Extracted Pages

与 [[sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction]] 的关联在于在观测后缩小参数域的误差代价。原件定位为PDF 第 5–8 页，式 (2.5)、(2.6) 与第 3.1 节 Lemma 3.1、Corollary 3.2。
