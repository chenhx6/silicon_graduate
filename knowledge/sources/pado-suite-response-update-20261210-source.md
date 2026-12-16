---
type: source
title: "P–ADO 原全套精度矩阵的七条谱线响应续证"
title_original: "Frozen P–ADO validation matrix with seven additional measured-line response checks"
aliases: [PADO December 10 validation ledger, PADO original suite response update]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Frozen original two-geometry, two-error-tier validation suite and measured-line responses"
year: 2026
citation_key: PADOSuiteResponseUpdate20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/validation-20261210/manifest.json"
raw_sha256: "42216b693cbb2d19039fd399dfb66374111a02b5819dfb2876bc46e631552eb7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se783-continuous-frontier-20261209-source, pado-se671-terminal-cascade-20261210-source, pado-se671-open-route-20261210-source, pado-pr-ring-polytope-20261210-source, pado-au-opening-bound-20261210-source]
tags: [pado, mixing-ratio, validation, detector-response]
---

# P–ADO 原全套精度矩阵的七条谱线响应续证

## Bibliographic Record

Frozen original two-geometry, two-error-tier validation suite and measured-line responses。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/validation-20261210/manifest.json)，共 3 项。

## Scope and Reading Depth

核对 40 个注入用例及实测表与原版的对应关系，逐线记录条件响应。

## Summary

机器表保留原 40 个注入用例、14 条名义混合拟合及 11 条纯多极对照或观测缺项。新增七条实测谱线的条件响应证据均由原中心和原误差回验，并绑定准确的逐线证书。原全套严格定量未通过。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSC10-1 | 新表的原 54 行与 11 条纯多极或缺项，同原已发布明细逐项相等。 | scientific-data-record | direct | `acceptance-matrix.json` 的 `rows`、`excluded_pure_or_missing` 和 `prior_acceptance_ledger` |
| PSC10-2 | 新增复核对两个 Se、三个 Pr、两个 Au 目标分别给出原输入条件下的响应与原误差证书。 | model-result | direct | `conditional_continuation_by_line` 的 7 项及各归档 locator |

## Competing Interpretations and Limitations

条件证书未改变原注入、实测值、对称误差或既有认证口径。某一响应条件下的窄幅比区间不能替代原实验响应。原固定同点及重复精度上界仍构成全套未通过的直接证据。

## Extracted Pages

[全套逐例数据与复算说明](../../raw/writing/pado/20261201-research/response-profile-study/validation-20261210/README.md) · [报告与中文稿](../../raw/writing/pado/20261201-research/response-profile-study/continuation/README.md)
