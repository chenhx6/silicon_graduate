---
type: source
title: "P–ADO 纯 E2 极限与四边求解"
title_original: "Pure E2 limit and boundary initializations"
aliases: [PADO seam]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Pure E2 limit, 2026-12-15"
year: 2026
citation_key: PADOSeam20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/manifest.json"
raw_sha256: "344f4cb330552088d4836d40f042552ecf35213aea3d6feb86572cb5f49c9e9d"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-path-20261214-source, pado-offset-20261214-source, pado-contrast-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 纯 E2 极限与漏根检查

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/README.md) · [新注入表](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/profiles.csv)

## Scope and Reading Depth

原 80 档和 14 个名义实测输入。保留取向比 0 至 1、幅比角绝对值至多 89 度，另外检验纯 E2 邻域。新 216 项单次注入用于测试初值漏根。参照 [[pado-path-20261214-source]]、[[pado-offset-20261214-source]]。

## Summary

通过纯 E2 的路径与通过零幅比的路径有不同的必经残差。倒数幅比一次近似会漏根，保留二次项并加入幅比及取向端点候选，继续用全域消元兜底。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SEAM-1 | 触边 10 档中 9 档可连续通过纯 E2。负一 P10 的正支在校准规则下若延拓约至 68.79226。 | mathematical-result | interval inversion | [距离](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/limits.json) · [校准](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/calibration.json) |
| SEAM-2 | 正十 P10 的双根在有限主域必经距离约 4.503，补充的倒数路径约 0.2453。 | mathematical-result | polynomial path and lower section | [路径](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/seam.json) |
| SEAM-3 | 216 例单次补充测试初版找回 215 个生成态。修订后回放补回 5 到 5 负八。全域反演确定 277 根、155 例中心唯一，32 例单位剖面宽度合格。 | model-result | frozen holdout then replay | [初版](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/holdout.json) · [剖面](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/profiles.csv) |

## Competing Interpretations and Limitations

额外延拓不合并主域的正负端点。新例的宽度诊断未校准。修订后回放不能当作未参与设计的结果。共同物理核的交叉计算不验证实际分选。原单次计数保持不变。

## Extracted Pages

[入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/observe.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/seam.png) · [边界复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-seam-20261214/edges.json)
