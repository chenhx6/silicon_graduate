---
type: source
title: "P–ADO 高自旋嵌套椭圆、三根与弯折校准"
title_original: "P–ADO nested ellipses and multiple roots"
aliases: [PADO nested ellipses and multiple roots]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Nested ellipses, 2026-12-16"
year: 2026
citation_key: PADOCross20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/manifest.json"
raw_sha256: "62cd07c7d6a4d068dd793e2e774a6223a25c3c1c2fd179cf2adc8e9ead9690af"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 高自旋嵌套椭圆、三根与弯折校准

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-margin-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

将固定取向的混合响应写成正分母的射影二次曲线。如果系数矩阵处处非奇异，且雅可比分子在完整幅比圆上严格同号，则椭圆支撑函数沿取向单调，任一可达观测至多有一组参数。低自旋乘积 7/25 早见 [[pado-moments-20261215-source]] 附录第 3 页。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CE-1 | 5 到 4、偏振和分母 90 度时，余弦平方至少 0.61444017 保证全域单值，大于零且不超过 0.61444016 时非单射。五种通过充分条件的几何共 66 点。 | mathematical-result | interval polynomial signs | [分界](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/threshold.json) · [证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/nested.json) |
| CE-2 | 五组名义几何各有一个模拟三根例。 | model-result | isolated resultant roots | [模拟输入和根](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/roots.json) · [反演回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/replay.json) |
| CE-3 | 高自旋正大幅比弯折区分配后 87/464、25/80、4/14。冻结后分散 5/192，邻域 27/64，原为 5 与 12。 | model-result | frozen replay | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/ledger.csv) · [概率复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/verify.json) |

## Competing Interpretations and Limitations

点角分界不外推到有限接受度。三根并非镨金实测中心的解。原正五例用于设计，邻域有一项退步，原 18 项角宽增加。单次精度仍未普遍解决，需进一步处理附加远支和负幅比。单点反演始终保留等优根。

## Extracted Pages

[椭圆](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/figure.pdf) · [冻结检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-cross-20261216/extract.py)
