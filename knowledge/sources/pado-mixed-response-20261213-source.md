---
type: source
title: "单点 P–ADO 复合门、同点和全相关置信反演"
title_original: "Mixed coincidence response, equal-law alternatives and calibrated P–ADO confidence inversion"
aliases: [mixed coincidence PADO, Se783 convex gate mixture, Au376 seven gate aliases, O09 width decision frontier]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Fixed-input PADO mixed-response continuation of 2026-12-13"
year: 2026
citation_key: PADOMixedResponse20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/manifest.json"
raw_sha256: "fad985144904a71b0ce86d2ef68a365c6df18311efba0d5e3cdc171138a08d66"
raw_storage_status: archived-local
archive_required: true
fixed_yield_file: "raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/se-fixed-yield/manifest.json"
fixed_yield_sha256: "b064ad8a280991bc00559f435e5a8ce740d36a543d56263899bede203f609328"
evidence_sources: [pado-se-gate-window-audit-20261213-source, pado-se-gate-delivery-20261213-source, pado-common-calibration-aliases-20261212-source, pado-composite-belt-20261212-source]
tags: [pado, mixing-ratio, se80, au187, confidence-coverage, identifiability]
---

# 单点 P–ADO 复合门、同点和全相关置信反演

## Summary

Se 783.5 在相容的复合伴随门模型中有连续原像。方向检验和原舍入格证书给更窄的保守幅比集合。Au 376.7 的七门候选有精确同目标律与八项展示峰证据一致的两态。O09 另核证在定号机会与 E2 份额区间宽度间的四态最优界。

## Bibliographic Record

以 Biswas 等 Phys. Lett. B **881**, 140929 (2026) 原刊补表 I、Guo 等 Phys. Lett. B **828**, 137010 (2022) 图 3(a) 和刊补图 1、原冻结 O09 注入及对应复算为据。中文报告与期刊作者稿配套归档。

## Scope and Reading Depth

Se 模型按非负清洁分量相加，不同门共用目标幅比和固定原误差，物理取向全域。原两位小数的条件置信集合只读原 \(P,R_{\rm ADO}\)。Au 附实际数据未公开的范围。O09 的达到上界在四态实验中证明，主要验收沿完整域的原门槛。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PMR-1 | Se 783.5 三门候选下，原点精确幅比投影的内部已核含整个 \([-2.060,-1.560]\)，全局外包 \((-2.075,-1.540)\)。另在三个门全部共享同一等权时，\(-1.990\) 与 \(-1.540\) 仍同原均值，且各在另一态的原 20% 窗外。 | conditional-model-result | closed positive mixtures and interval support | [Se 全域计算](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/se/README.md) |
| PMR-2 | 固定方向的侧段检验与圆盘合用，允许任意共同高斯相关。原两位小数 \((0.18,0.46)\) 给约 68.27% 报告 \([-2.205,-1.432]\)，覆盖至少 68.3087%。完整舍入格的全部全局中心均保留。固定原点报告范围仍不满足原窄幅比要求。 | conditional-model-result | continuous rejection and complete-rounding-cell coverage | [可执行两输入入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/se/original_readout.py) |
| PMR-3 | 两个 Au 376.7 七门候选在规定的八项刊图峰面积检查下同原 \(P,R\)，\(\delta=-0.303\) 与 \(-0.183\)。同加性误差律下每态原半宽 0.10 的严格重复至多 31.73%。 | conditional-model-result | exact rational-center response and interval masks | [原七门复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/au376/README.md) |
| PMR-4 | 原 O09 四态中若决定性单支报告概率为 40%，兼保两根且 E2 份额跨度不超过 0.790 的达成率至多 15.8357%（P10）、13.8013%（P20），四态中可精确达到。纯 M1 对手另给全域上界。 | mathematical-and-model-result | likelihood ordering and constructive sharp frontier | [O09 证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/o09/PROOF.md) |
| PMR-5 | Se 三门均用同一等权曝光、相对产额固定 \((0.100,0.897,0.003)\) 时，仅让两个物理取向变化，\([-1.636,-1.538]\) 的每个幅比都精确生成原点。此构造的两态间隔为 0.098，尚不能排除这个较窄模型的原 20% 精度。 | conditional-model-result | closed contraction boxes for fixed relative yields | [固定产额附记](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/se-fixed-yield/README.md) |

## Competing Interpretations and Limitations

实际 Se 伴随窗、去重逻辑与两个臂的曝光仍待核。假设错选窗时的响应情况见 [[pado-se-gate-window-audit-20261213-source]]。不把候选的负号与 E2 占优升级为实测唯一幅比。原主 40 档为 4 可达、36 排除，补充半整数 13 可达、27 排除，三核原表 25 条。研究目标保持进行。

## Extracted Pages

[中文报告、作者稿、复算与原逐例表](../../raw/writing/pado/20261201-research/response-profile-study/pado-mixed-response-20261213/README.md) · [文档验收](../../outputs/plans/20261213-pado-mixed-response/acceptance.md)
