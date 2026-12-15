---
type: source
title: "P–ADO 低自旋条件分配与端点补偿"
title_original: "P–ADO conditional allocation"
aliases: [PADO tail allocation]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Tail allocation, 2026-12-15"
year: 2026
citation_key: PADOTails20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/manifest.json"
raw_sha256: "b13b26a589d59f325d6116e672e4680d2e03e583296ff5212bf23df35780efdf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 低自旋条件分配与端点补偿

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/report.pdf) · [原 478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/master.csv) · [复核说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/README.md)

## Scope and Reading Depth

承接 [[pado-similar-20261215-source]] 的低自旋射线与 [[pado-endcap-20261215-source]] 的端点校准。在原七项输入、共同分母、独立高斯误差、原双闭域下计算。只改初态自旋 3/2 且候选幅比绝对值大于 1 的检验。新增两批 216 和 160 个中心与原数据分开。

## Summary

沿候选理论射线条件化后，垂直分量的真均值不随取向变化。用均匀混合角与均匀取向比的设计分布，在固定条件概率下优化主段参考平均角长度。弱端作对称补偿，强端保留四个标准误。完整单位剖面改为 0.49 的中心保护，原条件上限不适用。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| TA-1 | 原注入由 79 到 83/464。原组 24/80。低自旋 57/196，原 14 条名义实测仍为 4 项。 | model-result | direct replay and refined design | [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/master.csv) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/weak256.json) |
| TA-2 | 第二批分散点从 13 到 14/144，近邻从 2 到 15/16。分散组 U015 退步。 | model-result | frozen second design | [冻结记录](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/freeze2.json) · [两批表](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/holdout.csv) |
| TA-3 | 四个改善点的 96 次小扰动从 72 到 96 次通过。规则针对该问题修正，不代表实际重复率。 | model-result | boundary diagnostic | [修正前](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/stress.json) · [修正后](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/stable.json) |

## Competing Interpretations and Limitations

原 196 个低自旋点有 38 个角宽增长，定号数相同但 H182 与 H197 状态互换。候选分区与弱端补偿均有开发数据，参考测度影响结果。未提升实际三核精度。下一步应量化高自旋轨迹弯曲带来的覆盖与精度代价。

## Extracted Pages

[改善例](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/figure.png) · [新增样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/check.png) · [最终入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-tail-20261215/stable.py)
