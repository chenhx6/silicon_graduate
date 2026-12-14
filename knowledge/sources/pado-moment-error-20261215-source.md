---
type: source
title: "P–ADO 取向曲线的端点校准"
title_original: "Endpoint error calibration with moment geometry"
aliases: [PADO moment error]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Moment curve error calibration, 2026-12-15"
year: 2026
citation_key: PADOMomentError20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/manifest.json"
raw_sha256: "3a6897e5ca8558142bc02aac45e624649e8e662cc7672b10522d6fcf757873eb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-moments-20261215-source, pado-offset-20261214-source, pado-strip-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 磁子态矩的端点校准

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/final.csv)

## Scope and Reading Depth

沿用 [[pado-moments-20261215-source]] 的 310 项输入。取向比 0 至 1、幅比角绝对值至多 89 度，误差独立正态。固定校准规则后另取 96 个新中心，同一物理模型。

## Summary

矩曲线的定向投影有仿射分子、正凸分母。两端投影导数与弦同为正，足以保证内部单调。利用斜率证书在取向端点内侧增加小幅横向余量，缩短外侧延伸。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| ME-1 | 适用段投影长度至少 3 时，端点半径 1.64、内侧增量至多 0.045，校准覆盖至少 68.27%。 | mathematical-result | normal probability enclosures | [下和](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/extended-mass.json) |
| ME-2 | 开发时参考 H070 与 H148，补充 216 例中合格从 30 到 32，原 80 和实测 14 仍分别为 22 与 4。310 项中角总长度 82 项缩短、128 项增加。 | model-result | matched single readings | [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/final.csv) · [距离核查](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/verification.json) |
| ME-3 | 冻结后 96 项两版均为 20 项合格且判定逐例相同，未显示普遍收益。 | model-result | deterministic comparison | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/validation.json) |

## Competing Interpretations and Limitations

宽度变化源于接受规则，不能据此给原精确根排序。模型共用且校准开发已见部分案例。原整数负五并列根和实际 INGA 分选冲突仍在。切勿把各版较窄区间逐线拼接。

## Extracted Pages

[单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/readout.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/compare.png) · [详细结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-moment-error-20261215/final.json)
