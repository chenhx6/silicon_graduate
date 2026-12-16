---
type: source
title: "硒方向规则的高斯边缘零协方差反例"
title_original: "Gaussian marginal copulas with zero covariance limiting the Se directional rule"
aliases: [Se directional repeat Gaussian marginal zero covariance, PADO Hall cut]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO Gaussian marginal coupling boundary, 2026-12-13"
year: 2026
citation_key: PADODirectionalMarginals20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-directional-marginals-20261213/manifest.json"
raw_sha256: "97de017ef3e086dc97b8649e473c0e5e090dfbb333d48a3617c40c7f61bcd86a"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-directional-width-20261213-source, pado-pair-exposure-20261213-source]
tags: [pado, se80, Gaussian-marginals, strict-repeat]
---

# 硒方向规则的高斯边缘零协方差反例

## Bibliographic Record

Single-point P–ADO Gaussian marginal coupling boundary, 2026-12-13。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/pado-directional-marginals-20261213/manifest.json)，共 5 项。

## Scope and Reading Depth

核对方向接受区的最小割和零协方差反例，误差边缘按原设定固定。

## Summary

保持硒 783.5 keV 的原响应资格和原工作边缘误差。对冻结的方向接受区，有限报告块的任意高斯边缘耦合最坏严格重复率可由有限传输的最小割精确计算。原精确中心物理态为 **67.79058916%**，原印刷格内所核边缘态为 **65.48967654%**。两对显式绝对连续耦合都能混为两边缘仍严格高斯、协方差恰为零的联合分布，分别给 67.79058917% 和 65.48967656% 的严格成功上界。这只约束冻结方向规则的精度。主报告的正例适用于共同的联合高斯误差。 [边缘约束、零协方差和复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-directional-marginals-20261213/README.md)

## Key Results

| 核验项 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 固定边缘下的最小割界 | model-result | direct | `copula.json` |
| 零协方差耦合的上界 | model-result | direct | `zero-covariance.json` |

## Competing Interpretations and Limitations

边缘高斯和零协方差仍允许下列反例。主报告的正例另有联合高斯条件。

## Extracted Pages

`copula.json` 与 `zero-covariance.json`，复算入口为 `copula.py` 和 `zero_covariance.py`。
