---
type: source
title: "P–ADO 多根原像与真值窗质量"
title_original: "Multiplicity and reachable mass in single-point P–ADO inversion"
aliases: [PADO multiplicity]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "PDM multiplicity, 2026-12-15"
year: 2026
citation_key: PADOMultiplicity20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/manifest.json"
raw_sha256: "dfd84a82e7679912cad06a812970f71e8bfc102d11eef12dad370200511dad4b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-synthesis-20261215-source, pado-path-20261214-source, pado-neutral-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 多根原像与真值窗质量

## Bibliographic Record

[四页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/README.md) · [478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-synthesis-20261215-source]] 的原 80 档、另 384 个单次中心及 14 条名义实测响应。保持取向比 0 至 1、幅比角绝对值至多 89 度，独立对称正态工作误差。

## Summary

逐支面积权的总积分相当于对每个观测点按原像数计重。若仅将可达高斯质量逐点分配一次，分给任意幅比集合的上限为该集合对应的像在全部可达像中的条件质量。负五例的多根主要集中于大幅比内部，等分会提高小幅比质量。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MULT-1 | 整数 125 度负五 P20 的面积权、等分小支约为 47.69% 与 58.27%。任意逐点分配的小支保守下界 56.47%。 | mathematical-result | image enclosures and degree | [保守界](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/proof-128.json) · [扫描](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/scan-48-1280-64000.json) |
| MULT-2 | 负五 P10、P20 真值窗 [−6,−4] 的条件质量上限分别保守小于 3.84%、2.31%。 | mathematical-result | interval covering and winding | [窗界](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/target-256.json) |
| MULT-3 | 原 80 档有 56 档的最大窗质量数值低于 68.27%。两路积分对 478 项检查的质量与因子最大差小于 0.00045。 | model-result | two directions of quadrature | [逐窗](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/window-24.json) · [对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/summary.json) |

## Competing Interpretations and Limitations

不允许给不存在的原像分配质量。结论不约束把不可达读数投影到边界的方案，也不约束频率置信集合。数值模式存在网格敏感性，原实验真值未知。原正式定量计数不变。

## Extracted Pages

[单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/observe.py) · [积分图](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/comparison.png) · [额外加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-multiplicity-20261215/refine.json)
