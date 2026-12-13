---
type: source
title: "P–ADO 十候选点精度界与半整数椭圆投影"
title_original: "Finite minimax bounds and physical projection for signed P–ADO point estimates"
aliases: [PADO ten-state point recovery, PADO projected ellipse]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO minimax and ellipse calculation, 2026-12-14"
year: 2026
citation_key: PADOPointFrontier20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/manifest.json"
raw_sha256: "6ef005c52f0f68b174d8a09bb9c8d57d34c667cd0654150c42c67ac8d0dae633"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-exposure-frontier-20261212-source, pado-marked-counts-20261212-source, pado-se-calibration-path-20261214-source]
tags: [pado, minimax, point-estimation, projection]
---

# P–ADO 十候选点精度界与半整数椭圆投影

## Bibliographic Record

冻结的原两几何、原对称误差、整数注入及补充半整数 40 档。独立 9j 重耦合核对物理均值，球算术与有理分区核算概率。 [题设](../../raw/writing/pado/20261201-research/01-research-question.md)

## Scope and Reading Depth

只取原两数。对有号点精度放宽为给定候选均值的最小最大判别，另用完整连续取向椭圆核对实际半整数点估计。原独立高斯，生成态 $s_0=0.30$。所有判别均在重复抽样前固定。

## Summary

十个候选共用规则的最差成功率可严格夹逼。三态同时正确的要求比逐对判别更强。完整取向投影使补充半整数点精度通过行从 16 增至 22。 [报告第 13、14 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/report.pdf#page=12)

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PT-1 | 125 度整数 5→4 十候选的最优最差成功率约为 60.6554%、53.3898%。固定单条规则最多同时达标的候选数各为 9、8。另六组可达 10。 | model-result | weighted decision cells and rational envelopes | [判别界](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/verified.json) |
| PT-2 | 125 度整数高偏振误差的三态 $-5,-1,-0.5$，三对分别超过 73%，三态共用的最优最差正确率约为 63.1983%。 | model-result | independent polygon and boundary integration | [80 行独立核对](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/review/recomputed.json) |
| PT-3 | 原半整数 3/2→1/2 的有号点精度由直接射线的 16/40 增至椭圆投影的 22/40。22 档中 13 档另有严格区间正证，9 档仍存在严格区间排除。 | model-result | two independent Gaussian integrals and 4000000 trials | [连续点精度与原表](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/README.md) |

## Competing Interpretations and Limitations

有限候选规则知道全部无噪声均值，真实取向未知的连续估计只继承其上界。最多同时通过的 77 行允许为选中子集预先制表，逐组优化最差成功率的那套表实际通过 62 行。全套严格区间验收仍受 O09 同律及其它精度排除限制。半整数投影对特定自旋、单光子响应及工作度量成立。

## Extracted Pages

[中文论文](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/journal-npr/paper.pdf) · [全局投影](../../raw/writing/pado/20261201-research/response-profile-study/pado-point-frontier-20261214/projected.json)
