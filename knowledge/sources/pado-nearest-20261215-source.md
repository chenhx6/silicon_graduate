---
type: source
title: "P–ADO 物理像外最近点与折叠聚集"
title_original: "Projection onto the physical P–ADO image"
aliases: [PADO nearest]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Projected mass, 2026-12-15"
year: 2026
citation_key: PADONearest20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/manifest.json"
raw_sha256: "09aee0a604dc9273363f86a601a73b84c723c85ba55d6f66fa4021c349866881"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-multiplicity-20261215-source, pado-path-20261214-source, pado-integer-centres-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 物理像外最近点与折叠聚集

## Bibliographic Record

[四页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/README.md) · [478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-multiplicity-20261215-source]] 的 478 项、原两轴标准误、取向比 0 至 1 和幅比角绝对值至多 89 度。可达点权重等分，像外读数按原标准误投到物理响应像。另对 125 度整数负五的两档核验任意平局处理下的连续界限。

## Summary

整数负五 P20 的小支权重因保留像外点而下降，但大量权重集中到内部折叠线附近。其位置与 [[pado-path-20261214-source]] 的精确根间必经截面相近。不能将投影峰直接选作实验中心。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| NP-1 | 整数 125 度负五 P20 小支约从 58.27% 降到 30.68%，真值窗内约 0.40%。 | model-result | triangulation and crosscheck | [分解](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/table.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/refine.json) |
| NP-2 | 原负五 P10 和 P20 至少 44.80% 和 44.09% 的总观测权重只能投到 (−10,−6)。 | mathematical-result | supporting half-plane and interval signs | [连续界](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/strip.json) |
| NP-3 | 同样两档任意原像及最近点平局分配下，窗 [−6,−4] 的总质量小于 1.86% 和 1.17%。 | mathematical-result | regularity and Gaussian radial bound | [法向核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/proof.json) |

## Competing Interpretations and Limitations

原 80 档中窗质量达到 68.27% 的数值计数从 24 变为 31；这不等价于整段宽度合格，原单次 22 档未变化。投影权重不代表分支真值概率。补充组的网格差异和实际谱线的选门条件限制解释。

## Extracted Pages

[诊断入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/observe.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/figure.png) · [支撑界](../../raw/writing/pado/20261201-research/response-profile-study/pado-nearest-20261215/support.py)
