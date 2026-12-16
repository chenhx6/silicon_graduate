---
type: source
title: "P–ADO 低自旋有限射线分尾与区间断口"
title_original: "P–ADO finite ray allocation and gaps"
aliases: [PADO finite ray allocation and gaps]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Finite ray allocation, 2026-12-16"
year: 2026
citation_key: PADOGaps20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/manifest.json"
raw_sha256: "ed9b26389e03fc70a9ec65548ba261dfa7bdfde844a1b64fef63d5a895bf25b7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 低自旋有限射线分尾与区间断口

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

对 3/2 到 1/2 的大幅比候选，在标准化射线的纵向位置给定后，横向噪声独立。按观测到强端的有向距离平滑分配两尾。独立核验原有区间的断口是否在一个标准误内存在连续取向路径。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| GP-1 | 固定规则新候选段覆盖下界大于 0.6827067，956 项加密判定不变。原 99/464，指定 33/80，实测仍 7/14。 | model-result | conditional probability and refinement | [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/audit.json) · [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/ledger.csv) |
| GP-2 | 再冻结 480 个中心由 120 提至 156，新增 43、退步 7。最弱取向层仅 5/160。 | model-result | separate validation | [新样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/second.json) · [设计](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/locked.json) |
| GP-3 | 旧 780 个断口中 66 个有单位距离内的连续路径。镨 747.3 和金 462 的两个断口均在其中，不能据此判成两个精确解。 | mathematical-result | continuous polynomial paths | [矩形](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/paths.json) · [折线](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/diagonal.json) · [高度](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/barriers.json) |

## Competing Interpretations and Limitations

原 464 项总角长有 17 项增加，开发选择未经同时校正。实测不含改变的序列，门条件和协方差仍有限制。覆盖不等于单次精度；保留真实竞争解，尚未全套通过。下一步考察弱取向下的射线端点和中等自旋推广。

## Extracted Pages

[新增通过](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/figure.pdf) · [断口](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/check.pdf) · [单点](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/extract.py) · [压力](../../raw/writing/pado/20261201-research/response-profile-study/pado-gaps-20261216/stress.json)
