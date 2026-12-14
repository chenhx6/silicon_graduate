---
type: source
title: "P–ADO 磁子态矩的一元反演"
title_original: "Moment inversion of P–ADO"
aliases: [PADO moments]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Gaussian moment curve, 2026-12-15"
year: 2026
citation_key: PADOMoments20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/manifest.json"
raw_sha256: "531b7ad048436f844db4ec5a57500ef69609ad7c481bd4801e58f40dee61467c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-seam-20261214-source, pado-offset-20261214-source, pado-contrast-20261214-source, pado-low-spin-identification-20261212-source]
tags: [pado, injection, profile, INGA]
---

# 磁子态矩与竞争根

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/ledger.csv)

## Scope and Reading Depth

原 80 档、14 条混合实测及 [[pado-seam-20261214-source]] 的 216 例。共同强度分母、原取向比 0 至 1、幅比角绝对值至多 89 度。误差采用 [[pado-offset-20261214-source]] 的独立高斯工作规则。

## Summary

令 Q 为四阶与二阶取向矩之比，Y 为二阶矩倒数。对至少三组磁子态绝对值，离散高斯布居给出严格递减凸曲线 Y(Q)。由两观测构造候选所需的 Q、Y，先用四个二次不等式限制倒数幅比，再求该曲线与候选轨迹的交点。低自旋仍用 [[pado-low-spin-identification-20261212-source]] 的有向二次式。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MOM-1 | 磁子态矩方程在 310 项中复现 377 个精确根，两条硒线无精确原像。负五例的精确中心必要范围约 [−15.3184,−4.2712]。 | model-result | moment inversion and independent elimination | [交点](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/results.json) · [必要条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/screen.json) |
| MOM-2 | H145 的四阶项翻转简化干涉对比。完整中心为 −8，取向比 0.15。5 到 6 的 24 个双根均同号但主导多极相反，5 到 5 的 13 个双根有 7 个异号。 | model-result | tensor calculation | [报告第 3、4 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/appendix.pdf#page=3) |
| MOM-3 | 新 216 例中单位剖面宽度合格 32 例，校准后 30 例。共 701 个非截断剖面端点的距离复核偏差均小于 0.000263 个标准误。 | model-result | secant construction | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/ledger.csv) · [端点](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/chords.json) |

## Competing Interpretations and Limitations

精确中心筛选范围不能代替带误差的区间。浮点求交需要区间消元核验，退化态另行处理。算法共用物理模型，不能验证 INGA 实际分选。测试点上的双根类型不能直接推广为全域定理。

## Extracted Pages

[入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/observer.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/geometry.png) · [矩回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-moments-20261215/audit.json)
