---
type: source
title: "硒 783.5 keV 的连续曝光共用区间与舍入上界"
title_original: "Shared confidence tables under continuous calibration uncertainty and a rounded-data upper bound"
aliases: [PADO selenium wide exposure]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Exposure path tolerance of a single printed selenium P–ADO point, 2026-12-14"
year: 2026
citation_key: PADOWide20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/manifest.json"
raw_sha256: "67782e5131af20badcb30509030f4eee66d4d1da2f3d713eb4f962b08bf2a76a"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-five-ring-20261214-source, pado-se-calibration-path-20261214-source, pado-four-20261214-source]
tags: [pado, confidence, exposure, selenium]
---

# 硒 783.5 keV 的连续曝光共用区间与舍入上界

## Bibliographic Record

[中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/appendix.pdf) · [复算条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/observe.py)

## Scope and Reading Depth

沿用 [[pado-se-five-ring-20261214-source]] 的 665.8 洁净末级门和 A、B 曝光，固定增益 1.165，P 和角比各标准误 0.03。原显示格中心 (0.18,0.46)，闭域 0 ≤ σ/Iᵢ ≤ 1 和幅比角绝对值 ≤ 89 度。联合高斯。曲线及控制线参与构造，没有独立分选认证。

## Summary

按近臂曝光份额连续混合，两端给出全部拟合根范围。按每个格的中心和原真均值格共同构造有号区间，用全域漏盖积分验证，严格成功下界对原真均值格取最坏值。另用逐格拟合竞争见证与似然加权上界排除过长路径。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SW-1 | 份额上限 17%、相关绝对值至多 0.08，覆盖至少 68.274%，严格重复至少 68.522%。 | model-result | continuous response and Gaussian derivative bounds | [17% 复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/h17/replay.json) |
| SW-2 | 份额上限 18%、相关绝对值至多 0.03，覆盖至少 68.271%，严格重复至少 68.330%。原点区间 [−2.2369704,−1.6005889]。 | model-result | continuous response and Gaussian derivative bounds | [18% 复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/h18/replay.json) |
| SW-3 | 允许从 A 至 39.6% 的整段，逐格保留所有中心且统一覆盖的规则，在原真均值格中一态的成功率至多 68.2415654%。 | mathematical-result | 216 forced exclusions and a rounded two-state test | [竞争证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/h18/universal.json) |

## Competing Interpretations and Limitations

表在原点后开发，有限格外返回全域。实际曝光份额和误差依赖未知。不能用候选表的小误差作为实验重新定值。18% 到 39.6% 间的最优边界仍未判明，原全部注入未通过。

## Extracted Pages

[原始格和拟合根](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/h18/geometry.json) · [近臂槽位校准量](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/calibration.json) · [独立积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-wide-20261214/h18/verify.json)
