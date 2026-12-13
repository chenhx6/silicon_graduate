---
type: source
title: "单点 P–ADO 全局拟合中心与两侧竞争态精度界"
title_original: "Global P–ADO centres and two-sided confidence bounds"
aliases: [PADO global centres, PADO dual bounds]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO global fit and dual integration, 2026-12-14"
year: 2026
citation_key: PADOIntegerCentres20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/manifest.json"
raw_sha256: "61167f2821bc4742946f44ad748ec85fa13e9ddcd596eaf9731ba62f2aac425e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-point-frontier-20261214-source, pado-joint-exposure-frontier-20261212-source, pado-marked-counts-20261212-source, pado-se-calibration-path-20261214-source]
tags: [pado, minimax, point-estimation, projection]
---

# 单点 P–ADO 全局拟合中心与两侧竞争态精度界

## Bibliographic Record

原 5→4、补充 3/2→1/2，80 个固定注入态的本地可复算研究。[入口和参数](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/README.md)

## Scope and Reading Depth

沿用原两角组、独立高斯误差与完整取向。生成态取 0.30。全局中心计算与任意覆盖规则的概率界使用同一响应。半整数中心来自 [[pado-point-frontier-20261214-source]]。

## Summary

先计算所有等优中心进入有号窗的概率，再放开中心要求，使用窗外两态在覆盖约束下给出联合上界。两种检验区分估计偏差与区间精度。[报告第 15–17 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/report.pdf#page=14)

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| GC-1 | 整数全局中心达标 9/40。原 −5 的 125 度 P10 进窗概率至多 2.417%，26 度 P10 约 39.255%。 | model-result | cell enclosures and Green integral | [积分复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/review/verification.json) |
| GC-2 | 两自旋共 49 档中心失败、14 档仅中心通过、17 档有逐档严格构造。 | model-result | joined original ledgers | [逐档](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/all.json) |
| GC-3 | 逐态覆盖至少 68.27% 时，两侧竞争态独立排除原 63 档窄报。整数 N09 P10 中心进窗 75.117%，含真值且整集入窗至多 60.670%。 | model-result | positive-part integral with outward rounding | [竞争态](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/bounds.json) · [核验程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/certify.py) |
| GC-4 | 整数 −5，125 度半宽 4.99 的 P10/P20 上界分别为 31.957%、31.851%。26 度 P10 半宽 3 上界 64.021%，P20 半宽 4.5 上界 67.270%。 | model-result | fixed errors, widened acceptance window | [额外 36 组](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/minus-five.json) |

复核 GC-4 时把附表数组接到 bounds.json 数组尾部后运行同一 certify.py。半宽只改变验收窗，原实验误差保持。表内数值是上界，不能直接解释成估计误差。

## Competing Interpretations and Limitations

权重与取向可以任意选来证明上界。没有测定取向，也未证明最优半宽。原始实验分选资格仍须另核。各档存在性不能推出一张统一表同时达标。区间覆盖和整集入窗的重复率是两项不同要求。

## Extracted Pages

[中文作者稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/journal-npr/paper.pdf) · [积分与几何](../../raw/writing/pado/20261201-research/response-profile-study/pado-integer-centres-20261214/centres.tex)
