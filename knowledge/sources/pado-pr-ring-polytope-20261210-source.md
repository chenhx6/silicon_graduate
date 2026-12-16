---
type: source
title: "¹³⁵Pr 三条原谱线的分环曝光多面体与混合比精度"
title_original: "Pr-135 ring exposure polytope and single-line signed mixing ratio"
aliases: [Pr-135 angular display calibration, Pr ring exposure polytope]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Lv et al. Fig. 2 original green error bars, Table 1, and full signed P–ADO inverse"
year: 2026
citation_key: PADOPrRingPolytope20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pr-ring-polytope/manifest.json"
raw_sha256: "7d576828a54d64cff3f704a98630629ec0309adcb1e956421523522959fcdce9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, pado-global-geometry-20261209-source, pado-pr135-same-campaign-gates-20261209-source]
tags: [pado, mixing-ratio, detector-response, pr135]
---

# ¹³⁵Pr 三条原谱线的分环曝光多面体与混合比精度

## Bibliographic Record

Lv et al. Fig. 2 original green error bars, Table 1, and full signed P–ADO inverse。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/pr-ring-polytope/manifest.json)，共 6 项。

## Summary

原 Fig. 2 的绿色分环误差条与原表 1 的三个角比中心，允许一个严格正且有十个闭域顶点的角组权集合。各线仍以本线原观测和原误差独立反演。在该模型内，原中心的三个幅比外包络均位于狭窄的负幅值范围。原误差下，747.3 的外包络跨越等混合，813.2、450.2 均存在无界分支与纯 E2。中心反演的稳定性不代表原误差下能精确报告幅比。

## Scope and Reading Depth

直接核对 Lv 等主文第 3 页 Fig. 2(a,c,e) 的原绿标与误差条，表 1 的原中心，以及刊补第 1 页式 (1) 的分组。保留 $75.5^\circ,104.5^\circ$ 分母、$133.6^\circ,157.6^\circ$ 分子及原偏振参考角。要求图示强度与表值有共同权且图示误差条为响应相容盒。此假设未确认实际两项逐线门。以原正态边缘导出约 68.29% 覆盖，允许任意依赖。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRP-1 | 十个有理权顶点上的原中心外包络，依次为 $[-0.51970,-0.49360]$、$[-0.37249,-0.36831]$、$[-0.31505,-0.29702]$。 | model-result | direct | `pr-polytope.json`，`closed_weight_vertices`、`independent_physical_outer/center` |
| PRP-2 | 747.3 原误差的约 68.29% 外包络为 $[-9.98036,-0.26673]$。813.2 及 450.2 的外包络有无界支，且均有原误差盒内的纯 E2 单点回代。 | model-result | direct | `pr-polytope.json`，`independent_physical_outer/original_errors`；`pr-vertex-roots.json` |
| PRP-3 | 区间结果式核对了三条线的多组严格正权。某些权能对齐全部已刊角比和图示误差条，而不产生某一条线的目标精确中心。 | model-result | direct | `pr-vertex-roots.json`，向第 5 或第 7 顶点的严格内部权 |

## Competing Interpretations and Limitations

实测同门的近环与后环权、净峰、偏振分选及联合误差仍需直接证据。使用原图与角比构造响应相容集合，有待证明图示与目标采用同一选门及能量归一。区间以该模型和确定的图示相容约束为条件，外包络内部的兼容性需看已认证的逐点回代。原全套精度仍未通过。

## Extracted Pages

[三条原 Pr 线、分环权与完整复算](../../raw/writing/pado/20261201-research/response-profile-study/pr-ring-polytope/README.md)
