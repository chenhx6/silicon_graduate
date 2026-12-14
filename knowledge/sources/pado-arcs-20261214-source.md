---
type: source
title: "P–ADO 两个正交观测与双侧圆弧校准"
title_original: "Two-sided angular coverage for Gaussian P–ADO orientation curves"
aliases: [PADO two-sided arc calibration]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Two-sided angular lower bounds on full orientation curves, 2026-12-14"
year: 2026
citation_key: PADOArcs20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/manifest.json"
raw_sha256: "09a933e61b1d5bbf055629adfc6309c763c2018c72e5aa0b1b35bcb3eb1564a6"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-contrast-20261214-source, pado-noise-20261214-source, pado-continuation-20261211-source]
tags: [pado, alignment, confidence]
---

# P–ADO 两个正交观测与双侧圆弧校准

## Bibliographic Record

[中文研究附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/appendix.pdf) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/observe.py)

## Scope and Reading Depth

对原 5→4、3/2→1/2 的两角和两档独立高斯误差，用 655360 个观测同时比较四种规则。重用 [[pado-contrast-20261214-source]] 的矩凸性与 [[pado-noise-20261214-source]] 的树形加速。

## Summary

保留垂直于纯 E2 支撑线及沿线的两个正交白化观测。固定幅比时曲线是凸图像的线性像。端点切线限制了两侧割线的夹角。在噪声等半径圆上合并两侧可达弧，端点另用较大半径。校准对每个生成态成立，保留全局拟合外包。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PA-1 | 两端相距至少 6 且两侧割线夹角至少 135 度时，内部半径 1.01 与端点 1.41 给出至少 68.454682% 的高斯覆盖。 | mathematical-result | integer lower quadrature | [18 档](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/calibration.json) |
| PA-2 | 原 80 中心，固定盘、单侧曲线、双侧曲线分别 5、14、18 档有限同号且整体进窗。重复进窗并覆盖的平均值为 9.39%、12.06%、13.70%。 | model-result | paired simulation | [中心与重复](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/data/all.csv) · [单侧](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/data/constant.npz) |
| PA-3 | 26 度 P10 的 −5 生成态，半整数双侧范围 [−512/89,−256/59]，整数 [−512/71,−256/99]。重复进窗并覆盖分别为 3652 次和 3 次，各 8192 次。 | model-result | single point and noisy repeats | [三例](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/data/examples.json) · [选择规则](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/data/guarded.csv) |

## Competing Interpretations and Limitations

双侧法平均覆盖低于固定盘，错误定号比例略升。扩大为选择规则可以回收部分覆盖。进窗与覆盖仍未检查全部拟合中心的相对误差。原全套严格验收仍未通过。三核真实分选和非独立误差须另核。不可用真值选择规则。

## Extracted Pages

[圆弧质量](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/calibrate.py) · [端点与方向](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/arc.py) · [割线抽查](../../raw/writing/pado/20261201-research/response-profile-study/pado-arcs-20261214/data/audit.json)
