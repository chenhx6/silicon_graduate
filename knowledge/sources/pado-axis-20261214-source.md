---
type: source
title: "P–ADO 单点恢复的同轴竞争与二维精度上界"
title_original: "Two Gaussian rivals for signed mixing ratios"
aliases: [PADO axis rivals]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Two-rival precision, 2026-12-14"
year: 2026
citation_key: PADOAxis20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/manifest.json"
raw_sha256: "862572cd998020156fa7defa6d40f4592e974dbfb29806d5dc5f0169d4f2df4b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-pr-repeat-20261214-source, pado-real-arcs-20261214-source, pado-domain-20261214-source]
tags: [pado, confidence, correlation, rounding]
---

# P–ADO 单点恢复的同轴竞争与二维精度上界

## Bibliographic Record

[三页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/appendix.pdf) · [原始材料与复算条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/README.md) · [逐例上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-domain-20261214-source]] 的 80 档注入及 [[pado-real-arcs-20261214-source]] 的三核响应。取向比 0 至 1，幅比角绝对值至多 89 度。独立正态为工作假设，另查共同相关系数。

## Summary

固定一轴预测量，寻找窗外且另一轴偏移较小的竞争解。再对两个任意竞争态沿均值连线积分，限制任意满足逐态覆盖的报告在原精度窗内成功的概率。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AX-1 | 同角比或同偏振排除 57 档，相关绝对值至多 0.50 时统一排除 53 档。 | mathematical-result | bracketed roots and Gaussian tests | [同轴界](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/correlation.json) · [回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/audit.json) |
| AX-2 | 两个任意窗外态独立复算出原 63 档排除。5 到 4、26 度、偏振标准误 0.10 的负五注入严格成功至多 35.79%。 | mathematical-result | interval integration | [二维上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/chord.json) |
| AX-3 | 14 条名义混合线和 6 个门模型的拟合模拟起点分别有 11 和 5 个被二维上界排除。 | model-result | conditional simulations | [附录第 3 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/appendix.pdf#page=3) |

## Competing Interpretations and Limitations

硒 338.5、419.1 keV 的模拟起点与实测中心不同。真实分选未定，候选模型复用实测读数。上界未排除不能推出可达。未引入真值取向作为反演输入。

## Extracted Pages

[同轴](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/axis.py) · [二维检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/chord.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-axis-20261214/bounds.png)
