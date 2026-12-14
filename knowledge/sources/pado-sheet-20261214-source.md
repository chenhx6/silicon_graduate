---
type: source
title: "P–ADO 有向射线法的二维连续精度与反号上界"
title_original: "Uniform strict recovery on a continuous mixing-ratio and alignment rectangle"
aliases: [PADO ray sheet, PADO signed reflection bound]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Continuous ray confidence sets for the 3/2 to 1/2 P–ADO response, 2026-12-14"
year: 2026
citation_key: PADOSheet20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/manifest.json"
raw_sha256: "c6e9e33b624626133369301cd7b0c16bfcfdb4659210c6c8c1d8eba5242286c1"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-transfer-20261214-source, pado-domain-20261214-source, pado-marked-counts-20261212-source]
tags: [pado, confidence, alignment, precision]
---

# P–ADO 有向射线法的二维连续精度与反号上界

## Bibliographic Record

[四页中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/appendix.pdf) · [复算及条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/observe.py)

## Scope and Reading Depth

固定 3/2→1/2、原 26 度和 125 度点响应、P10/P20、角比误差 0.05、独立高斯。反演取向比 0 到 1、幅比角 −89 至 89 度含两端。与 [[pado-transfer-20261214-source]] 区别在于生成幅比和取向同时连续变化。

## Summary

沿用 [[pado-marked-counts-20261212-source]] 的二阶射线几何。使用白化横向绝对距离 1.30 与沿射线下限 −1.10，取方向检验反演与受限全局拟合中心的并集。正向射线及法线等值线给出观测小格内的全部可能端点。真幅比和取向小盒的概率用观测矩形并集的内积分下界。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SH-1 | 26 度 P10，δ 从 0.10 到 0.60，生成取向 0 至 0.35，严格成功逐态至少 68.456%。缩至 0.10 至 0.50 时至少 74.208%。 | model-result | directed Gaussian sums and continuous boxes | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/verify.json) |
| SH-2 | 同几何 P20，δ 从 0.22 至 0.32，生成取向 0 至 0.35，逐态至少 70.435%。 | model-result | closed rectangle sums | [概率数组](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/26-2-180-780.npz) |
| SH-3 | 同几何在 −0.60 至 −0.10 上，对每个相同生成取向，任何单点规则的等幅平均上界分别为 59.338% 与 49.534%。 | mathematical-result | continuous normal overlap bound | [镜像上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/reflection.json) |

## Competing Interpretations and Limitations

负侧平均上界不排除孤立负幅比达标。125 度没有由本充分事件证得连续正例。独立抽样不能替代最坏盒证明。数值入口对重根采用双精度，数学结果针对解析规则。原基准正例与本方法不能按未知真值切换，三核实测仍须另验。原全套没有通过。

## Extracted Pages

[闭格证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/proof.py) · [原 80 档同样本回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/replay.json) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-sheet-20261214/sheet.png)
