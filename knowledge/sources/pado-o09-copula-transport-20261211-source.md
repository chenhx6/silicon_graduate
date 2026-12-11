---
type: source
title: "O09 原正态边缘任意依赖的全局拟合输运界"
title_original: "Transport bounds for O09 with fixed Gaussian marginals and fixed global fitting"
aliases: [O09 copula transport, O09 mask maximum flow, original normal margin worst case]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 original O09 copula transport follow-up"
year: 2026
citation_key: PADOGlobalCopula20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/o09-copula-transport-20261211/manifest.json"
raw_sha256: "1f9f6174600d6cb07162adcf974895d2bc445dffa4b24c263676df30324a2269"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-o09-global-fit-20261211-source, pado-joint-validation-20261211-source]
tags: [pado, global-fit, mixing-ratio, fixed-marginals]
---

# O09 原正态边缘任意依赖的全局拟合输运界

## Bibliographic Record

2026 年 12 月 11 日固定原输入的跟进。基于 [[pado-o09-global-fit-20261211-source]] 已核证的全域拟合失败格。

## Scope and Reading Depth

原 O09 两档、固定零相关拟合残差定义、原精确中心和两标准差、两个正态边缘允许任意联合依赖。通过有限箱容量的最大流及最小割复核已经核证的失败掩码。

## Summary

存在合法绝对连续共同误差律，使该拟合协议下两原档的严格成功都几乎被排除。失败掩码的概率上下极值有窄的数值括区。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CT-1 | 两档的失败掩码概率上确界都夹在 \([0.99993550,0.99993806]\)，各可构造同正态边缘的共同联合律，使严格成功至多 0.00645%。 | model-result | independent-replay | `certificate.json` 中 `max_failure_mass_interval` 与可行流和极小割 |
| CT-2 | 已证掩码概率的下确界，P10 夹在 \([0.88238923,0.88239017]\)，P20 夹在 \([0.87611500,0.87611595]\)。 | model-result | direct-computation | `certificate.json` 中 `min_failure_mass_interval` |

## Competing Interpretations and Limitations

极值针对当前掩码和固定的拟合度量。非高斯最坏依赖是合法构造，尚无实测存在证明。若为任意已知依赖律重新定义全局中心，应重算适用禁格。原 O09 共律精确同点仍给与算法无关的全套排除依据。

## Extracted Pages

[输运推导、证书和复算](../../raw/writing/pado/20261201-research/response-profile-study/o09-copula-transport-20261211/README.md)
