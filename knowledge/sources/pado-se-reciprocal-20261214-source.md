---
type: source
title: "硒全角伴随的共用效率、四条纯线及同一响应双根"
title_original: "Se all-partner P–ADO inversion with common detector weights and four controls"
aliases: [Se all partner double root, Se four controls gain sensitivity]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO reciprocal exposure and four-control check, 2026-12-14"
year: 2026
citation_key: PADOSeReciprocal20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/manifest.json"
raw_sha256: "ce7bccd3f5ddae471ee4640cd58c2080286695d8f4e70c63652dc264adb979e6"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-product-20261214-source, pado-se-free-weights-20261213-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, mixing-ratio, global-inverse]
---

# 硒全角伴随的共用效率、四条纯线及同一响应双根

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补第 3 页式 (2) 与第 16 页表 I。目标 783.5 keV 及对照 812.8、1207.6、1035.2、664.5 keV 的原偏振和角比。 [刊补表 I](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16)

## Scope and Reading Depth

目标两数仍为 $(0.18,0.46)$，各误差 0.03。候选洁净 665.8 keV 末级门、3 度半孔径和假设槽位。两臂分别取全部其它 Clover 伴随，含同环、无自对。用 14 个共用正因子的乘积作两光子有效曝光，臂内分别归一。偏振与角比共用近臂，剩余角比增益在 0.975–1.165。四线窗口用于检验响应，目标反演只读原两数。

## Summary

同一套固定有效权能同时使四条纯线处于各自刊值一标准误窗内，并在目标原点产生两个有限、非奇异、相互处于对方精度窗外的有号根。该曝光分布极端。独立矢量球谐计算与原有向区间证明均已核对。 [报告第 7、8 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/report.pdf#page=6)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SRC-1 | 在上述模型中，两条自旋零级联入窗要求最大与最小有效权之比超过 20。 | model-result | integer upper bounds at 16384 vertices | [15 段多仿射排除](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/contrast.json) |
| SRC-2 | 给定一组约 545.56 倍权差及增益 1.165，原点恰有 $(-2.33,0.2789701)$、$(-2.9175,0.1345199)$ 两条 $(\delta,s)$ 解。其它两套各小于 100 倍的响应可分别给 $-1.90$ 和 $-2.50$ 且四线在窗内。 | model-result | contraction, resultant isolation and quadrature | [物理解及复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/README.md) |
| SRC-3 | 固定双根响应，任意联合依赖的高斯边缘下，已声明的单侧检验给原点置信外包 $[-3.12,-1.63]$。共同误差律下两态的严格成功率各至多 31.73%。 | model-result | signed polynomial charts and equal-law bound | [根数及覆盖投影](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/roots.json) |
| SRC-4 | 两根之间存在平方标准化残差低于 0.0702 的连续路径。改候选增益至 1.1648，原点唯一精确根约 $-2.327766$，另一原态与它的角比差仅为 0.002633 个标准误，独立高斯下原严格重复率上界 31.82430%。 | model-result | directed polynomial bounds and Gaussian power | [临界增益及连续路径](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/sensitivity.json) |

## Competing Interpretations and Limitations

共同曝光、臂内归一、洁净选门和近邻能窗能否转用仍需原记录。该固定例远臂单对占 76.94%。四条对照线参与筛选，窗口本身没有联合置信解释。不同候选条件的幅比不能合并为唯一实测值。两根同为负号且 E2 占优。原 O09 的异号同律反例和原全套严格未通过结论保持。

## Extracted Pages

[独立数值核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/reviewer/numerical.json) · [中文期刊作者稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-reciprocal-20261214/journal-npr/paper.pdf)
