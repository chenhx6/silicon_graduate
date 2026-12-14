---
type: source
title: "单点 P–ADO 中心共用规则、稳定半径和离网检验"
title_original: "Jointly attainable centers, stability radii and off-grid stress tests for signed P–ADO inference"
aliases: [PADO convex simultaneous, PADO stability disks]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Common confidence rules and local stability for the original 80 frozen centers, 2026-12-14"
year: 2026
citation_key: PADOConvex20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/manifest.json"
raw_sha256: "24dfbfa6c0d2b2ab348f7dfe1b2e3ad4e40b1a65a118323833013fccc2d6d203"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-split-20261214-source, pado-arcs-20261214-source, pado-common-rules-20261214-source]
tags: [pado, confidence, precision]
---

# 单点 P–ADO 中心共用规则、稳定半径和离网检验

## Bibliographic Record

[四页推导附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/appendix.pdf) · [计算与限定条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/README.md) · [查表程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/apply.py)

## Scope and Reading Depth

原两自旋、两角组、两档误差。固定设计看过注入中心，每个设计只按测量值查询。检验全部最优解及连续取向。压力测试重用 [[pado-arcs-20261214-source]] 的噪声，结论限于原模型。

## Summary

在观测空间逐盒选择面向不相容目标的拒绝半平面，并合计全部漏盖上界。由物理像到各锚点的距离下界保留最优中心。另构造非凸小圆盘。对固定椭圆的窄邻域，用平面凸集的加权周长界证明即使满足覆盖仍可能严重依赖建表取向。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| JC-1 | 上一轮 44 个独立和 39 个未知相关的点态凸检验正例可以按设计共用规则；非凸规则两族均达到 72 个中心。 | mathematical-result | continuous parameter boxes and equal-root upper bound | [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/data/review.json) |
| JC-2 | 整数 26 度 P10 的 −5，凸保证半径 0.00276，上限 0.0153787。非凸保证半径 0.09795。均为标准化坐标。 | model-result | rival mean and certified small disk | [半径](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/data/radius.json) · [实例](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/data/example.json) |
| JC-3 | 两类表在 320 个偏移中心均未进窗。椭圆触发在设计取向时 283/320，取向换至 0.35 仅 5/320。原 655360 次抽样仅 18384 次进窗且覆盖。 | model-result | paired stress replay | [曲线](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/data/tube.json) · [查表](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/data/audit.json) |

## Competing Interpretations and Limitations

上述计数是中心附近可达性，不是原严格重复通过数。设计信息参与制表。椭圆依赖已见生成取向，不能用作无外部取向信息的实际提取推荐。此前 17 个严格正例与 63 档排除不变。真实三核分选另行检验。

## Extracted Pages

[共用半平面](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/joint.py) · [非凸圆盘](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/nonconvex.py) · [椭圆实验](../../raw/writing/pado/20261201-research/response-profile-study/pado-convex-20261214/tube.py)
