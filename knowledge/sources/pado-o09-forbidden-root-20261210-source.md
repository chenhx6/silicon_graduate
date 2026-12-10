---
type: source
title: "原 P–ADO O09 的窗外精确根与重复精度上界"
title_original: "Original P–ADO forbidden-root region and strict repeat-power limits"
aliases: [O09 forbidden root, original O09 repeat power]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Original O09 and three original 125-degree aliases, continuous interval certificates"
year: 2026
citation_key: PADOForbiddenRootO0920261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/o09-forbidden-root-20261210/manifest.json"
raw_sha256: "d59bd57e844a06d1e46e5956e37ec608a5f9c7a473d97df54ae8374f8876ae19"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-frozen-alias-replay-20261210-source, pado-fold-common-noise-region-20261208]
tags: [pado, confidence-set, mixing-ratio, identifiability]
---

# 原 O09 的窗外根与重复精度

## Summary

对原 $+5$ 注入的低误差档，以连续观测矩形认证窗外精确原像。已知独立高斯误差下，加入各向同性竞争态的覆盖约束给出原严格成功上限 29.04222%，按 0.6827 覆盖的小数口径为 29.04196%。已知共同相关系数为 −0.99 时有 18.44550% 上界。只知两个原正态边缘时，一个合法的共同误差律给出 6.4453125% 的最坏上界。

## Bibliographic Record

本课题的原 125°/90° 固定输入复审。Poincaré–Miranda 判据回到 Kulpa, Acta Univ. Carolin. Math. Phys. 34(2), 75–82 (1993)，印页 80 定理 5。[原件清单](../../raw/papers/gpt/query/20261210-pado-poincare-miranda/manifest.json)

## Scope and Reading Depth

量化窗外有根的观测禁区，保持原两档误差及全取向。另以 9j 响应核验 2,101 个连续矩形，以独立概率积分和分位包围核查误差律。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| O09B-1 | 窗外原像加各向同性竞争态给原 O09_P10 已知零相关的 29.04222% 上界。 | model-result | direct-computation | `verification.json` `/cases/O09/tiers/P10/isotropic_rival_independent_error_dual` |
| O09B-2 | 原 O09_P10 在指定共同相关下上界 18.44550%。一条绝对连续的共用依赖律给 6.4453125%。 | model-result | direct-computation | `verification.json` `/cases/O09/tiers/P10/common_gauss` 与 `checkerboard_ceiling` |
| O09B-3 | 四个原注入的八档误差里有六档达到更紧的任意依赖上界，另外两档保留此前的两态界。 | model-result | direct-computation | README 的 P10／P20 表 |

## Competing Interpretations and Limitations

这些上界适用于原名义几何、声明误差和逐次保留全部精确根的判据。它们本身不提供存在可达最优规则的下界。绝对连续误差见证的依赖律可在每行不同，某一行的竞争态需要同一个联合律。

## Extracted Pages

[连续逆像、概率界与代码](../../raw/writing/pado/20261201-research/response-profile-study/o09-forbidden-root-20261210/README.md)
