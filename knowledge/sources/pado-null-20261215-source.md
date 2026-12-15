---
type: source
title: "P–ADO 四阶消元、取向单调性与多支重合"
title_original: "P–ADO rank-four elimination"
aliases: [PADO rank-four pivot]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Rank-four elimination, 2026-12-15"
year: 2026
citation_key: PADONull20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/manifest.json"
raw_sha256: "f3ab093c1fb23716c3d5efbf7643bed8bbb06fff3dda5ff5a01652d75e680ef5"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 四阶消元、取向单调性与多支重合

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/report.pdf) · [478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/ledger.csv) · [复核说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/README.md)

## Scope and Reading Depth

承接 [[pado-endcap-20261215-source]] 和 [[pado-moments-20261215-source]]。固定共同分母单光子响应、角组和原误差。主反演取向比 0 至 1，幅比角绝对值至多 89 度。纯线放宽布居仅作敏感性对照。

## Summary

取 $C=R-1-\lambda P$，以秩四的两个角因子确定系数。可消去分子中的秩四项，分母仍含全部取向项。对核验的 21 种组合，非零时固定混合比后读数随取向严格单调，求中心化为一维。零值需逐根反演偏振，多个孤立幅比可能共享整段观测。测得 $P=0,R=1$ 不推出等布居。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| RN-1 | 478 项回放复现全部 610 个精确根，最大幅比差小于三乘十的负十一次方。 | model-result | independent scalar search | [中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/blind.json) · [核对](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/all.json) |
| RN-2 | 4 种设计有共享偏振段。整数升阶 26 度为 −3.663140 和 −0.173721。三种设计有限取向可达原点。 | mathematical-result | interval roots and nonzero Jacobian | [区间](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/zeros.json) · [回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/special.json) |
| RN-3 | 464 项仅用消元量可定号 89 项，双量矩形 296 项，原端点校准 329 项，原精度 79 项。 | model-result | same-input comparison | [总表](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/ledger.csv) |
| RN-4 | 硒 665.8 的单高斯距离 5.213 可被高斯布居混合消除，740.7 的混合距离约 2.764。 | model-result | intensity cone and continuous support bound | [纯线](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/control.json) · [混合](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/mix.json) |

## Competing Interpretations and Limitations

消元量不单独决定幅比。重合例为理论构造，不能当成镨实测线的竞争分支。实验门条件、分母角权和取向布居的适用性仍有限制。后续可检验在非零组合下把第二读数条件化是否改善精度。

## Extracted Pages

[负五](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/figure.png) · [重合与控制](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/control.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-null-20261215/observe.py)
