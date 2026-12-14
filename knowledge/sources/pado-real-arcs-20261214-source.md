---
type: source
title: "P–ADO 三核实测反演与非负分支的误差相关界"
title_original: "P–ADO projection for shared-denominator coincidence kernels and correlation dependence of the sign"
aliases: [PADO real arcs]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Shared-denominator P–ADO response and signed branch audit, 2026-12-14"
year: 2026
citation_key: PADORealArcs20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/manifest.json"
raw_sha256: "258146e739bfd1b96417bc33eaa34793de8ad0582c1921cc8d8c9843a959e08b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-arcs-20261214-source, pado-se-calibration-path-20261214-source, pado-four-control-family-next-20261212-source, pado-closure-aperture-20261213-source]
tags: [pado, alignment, correlation, coincidence]
---

# P–ADO 三核实测反演与非负分支的误差相关界

## Bibliographic Record

[中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/appendix.pdf) · [原文定位、模型条件和复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/README.md) · [逐线观测](../../raw/writing/pado/20261201-research/data/experimental_suite_inputs.json)

## Scope and Reading Depth

三核 14 条名义混合、10 条硒控制、1 条缺偏振。核对硒连续曝光、镨上游门、金有限孔径的条件候选。保留原误差，实际联合律没有测定。重用 [[pado-arcs-20261214-source]] 的 18 档覆盖下界。

## Summary

对于共分母有理响应，用白化方向导数分子的 Bernstein 系数给出整个幅比格的方向锥。系数落在同一小于半平面的锥内时，所有正向割线方向也受限。由此将双侧弧的覆盖校准扩展至给定的符合核。金的误差相关界另用正分母消元和系数正性证明。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| RA-1 | Se 783.5 在独立误差及既有 A 至 B 近臂权重全路径的外包为 [−2.804,−1.719]。纯线和五环曾用于模型构造。 | model-result | 2048 closed mixture slabs | [路径](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/pathfine.json) |
| RA-2 | 固定 Pr 747.3 上游门，零相关外包 [−1.0664,−0.3006]，负 E2 侧 −1.001 的距离 0.9405。假设相关 −0.8 时外包 [−0.9768,−0.2752]。 | model-result | inner witness and outer projection | [抽查](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/audit.json) · [敏感性](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/sensitivity32768.json) |
| RA-3 | Au 462.01 两种均衡翼窗候选在所有非奇异高斯相关下排除非负幅比。4.38 倍与增益 0.97 的候选，1.52 圆盘容许非负解的相关区间约 [−0.977078,−0.142962]，−0.8 下双侧规则也容许 +0.001。 | model-result | Bernstein positivity and interval roots | [证明数值](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/sign.json) |
| RA-4 | 10 条硒纯线在无条件单光子基线下均无法同时落入两项原一标准误窗。 | model-result | residual minimization | [逐线](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/control.json) |

## Competing Interpretations and Limitations

名义点反演不是实验重新定值。具体门和有效接受度、相对增益及两误差联合分布都可改变宽度和符号。相关区间用于假设检验，不表示实测相关。单点外包没有证明重复精度通过。原全套仍受同律反例限制。

## Extracted Pages

[逐线表](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/results.json) · [候选门](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/gates32768.json) · [非负域检验](../../raw/writing/pado/20261201-research/response-profile-study/pado-real-arcs-20261214/sign.py)
