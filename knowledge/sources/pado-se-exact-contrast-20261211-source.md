---
type: source
title: "Se 783.5 的精确原点与非互易环曝光阈值"
title_original: "Exact-center exclusion at hit/gate contrast 1.80 for Se 783.5"
aliases: [Se 783 exact center contrast, PADO hit gate threshold]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783.5 exact-center response check with asymmetric per-ring efficiencies"
year: 2026
citation_key: PADOSeExactExposure20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-exact-contrast-20261211/manifest.json"
raw_sha256: "bb544c16632b673eb19555eedf85dd022ed6ce555a82bbef971492fc28cfe961"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-gaussian-sweep-20261211-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, 80se, coincidence-response, detector-calibration]
---

# Se 783.5 的精确原点与非互易环曝光阈值

## Summary

按清洁候选门、固定点槽和独立命中端与门端环因子建模。当相对非互易对比不超过 1.80，四个逐环寿命显示范围与两个自旋零纯控制排除目标原测量中心的精确原像。此界用于无残差响应核查，原 68.27% 误差矩形的排除仍用单独的 1.09 证书。

## Bibliographic Record

截至 2026-12-11 的固定输入续研。原 Se 刊文 PDF 4 表 1、刊补 PDF 14 图 3(a) 及 PDF 16 表 I，另见前轮逐环图读与候选点槽原件回链。

## Scope and Reading Depth

原目标 $0.18,0.46$，全离散高斯取向、正负射影幅比、纯 E2、任意公共正归一和偏振同环准入比例。图读、控制只作为响应校验。原测量误差仍沿主验收。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCX-1 | 固定点槽和可转用环因子的两端模型中，$\Gamma\le1.80$ 时没有目标精确中心原像。四幅比图均完成闭区间对偶验证。 | proof and model-result | direct-computation | `certificate.json` 的 `charts` |
| PCX-2 | 1.80 的结论只针对精确中心，不能替代原误差矩形的 1.09 排除及对比小于 1.16 的矩形内见证。 | model-result | derived | `README.md` 与 `gaussian-sweep-20261211/se-nonreciprocal/README.md` |

## Competing Interpretations and Limitations

原净峰的计数尺度、清洁性、有限接受度、逐方向掩码和转用环因子需采集研究。1.85 的中心排除尚留未决闭格。相同条件下原全套仍有 O09 反号精确同点。

## Extracted Pages

[中心排除、适用条件和复算](../../raw/writing/pado/20261201-research/response-profile-study/se-exact-contrast-20261211/README.md)
