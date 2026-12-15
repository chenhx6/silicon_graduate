---
type: source
title: "P–ADO 剖面似然比校准与精度限制"
title_original: "P–ADO profile likelihood ratio"
aliases: [PADO profile ratio]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Profile likelihood ratio, 2026-12-16"
year: 2026
citation_key: PADOLR20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/manifest.json"
raw_sha256: "28ecd56775004ec1cfe02eff5f3436e3837d884b92afa52844050bd65d963646"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-tile-20261216-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 剖面似然比校准与精度限制

## Bibliographic Record

[六页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/report.pdf) · [478 项核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-tile-20261216-source]] 的绝对距离上限与 [[pado-bent-20261216-source]] 的位置补偿。原七字段、独立正态工作模型和双闭域不变。固定候选的临界值只能依赖假设和设计，原始似然比检验本身要对真实取向全域保证覆盖。

## Summary

用候选最小残差平方减去全局最小残差平方。理论中心读数的统计量数值不变，像外读数会使覆盖校准发生变化。用观测小格的四角和 Bernstein 系数证明连续取向的误拒下界，利用低自旋椭圆及高自旋物理像外包给出达界构造。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| LR-1 | 全部 33 种原设计均有单位临界值欠覆盖见证。不是每个实测真态都欠覆盖。 | mathematical-result | cell integration | [单位阈值与 289 个越界证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/certificates.json) |
| LR-2 | 134 档多中心，278 档有必留越界值，校准构造通过 52/464，其中原组 16/80。三核 3/14。 | model-result | continuous bands and replay | [完整表](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/ledger.csv) · [低自旋及 H148](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/expanded.json) · [硒](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/se2.json) |
| LR-3 | 相对绝对距离多通过 5 项；在 0.01、0.05 两档微扰下分别通过 33/40 和 23/40。 | model-result | perturbation diagnostic | [小位移](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/stress.json) |

## Competing Interpretations and Limitations

局部校准针对已见原样本，说明可达性，不作外推。上限不适用于临界值可随拟合位置改变的规则。原主表仍为 85/464。真实门条件和协方差未核定。

## Extracted Pages

[误拒小格](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/figure.png) · [低自旋与位移](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/check.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/observe.py)
