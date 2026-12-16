---
type: source
title: "P–ADO 同自旋平滑补偿的第二次冻结检验"
title_original: "P–ADO smoothed transverse calibration"
aliases: [PADO smoothed transverse calibration]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Smoothed calibration, 2026-12-16"
year: 2026
citation_key: PADOBowFlat20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/manifest.json"
raw_sha256: "f3f497a1ddc07fd28afd9f6dcaf6b4bf1d38d3829425b7f6645e8513e69563c3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 同自旋平滑补偿的第二次冻结检验

## Bibliographic Record

[两页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-bow-20261216-source]]、[[pado-raylimit-20261216-source]]、[[pado-gaps-20261216-source]]、[[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

同自旋弯曲轨迹的横向接受带改用两尺度函数。对不足以保证覆盖的位置局部加宽，沿用分段积分、均值插值余量和原全域中心。第一批 192 项已参与修订。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| BF-1 | 1828 格最低数值覆盖下界超过 0.682798。硒 895.2 额外远段消失，原注入试算 104/464。 | model-result | calibration and replay | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/check.json) · [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/ledger.csv) |
| BF-2 | 新 288 项通过数为基准 33、第一版 22、修订版 31。修订版相对基准新增 1 项，退步 3 项，网格加密后判定不变。 | model-result | separate validation | [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/new.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/fine.json) |

## Competing Interpretations and Limitations

固定位置偏好仍影响精度。第二次冻结后未超过基准，保留主方法 103/464、36/80、名义 7/14，不按开发成绩替换。两轮名义模型均未重新确定实测协方差和门条件。

## Extracted Pages

[宽度](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/figure.pdf) · [第二次检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/check.pdf) · [冻结摘要](../../raw/writing/pado/20261201-research/response-profile-study/pado-bowflat-20261216/sealed.json)
