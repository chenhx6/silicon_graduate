---
type: source
title: "原 N07 P10 中负相关段的精度接续"
title_original: "Strict precision across the original N07 P10 correlation boundary"
aliases: [PADO N07 edge, N07 small rho gap, N07 moderate correlation]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 N07 P10 local correlation continuation"
year: 2026
citation_key: PADON07Edge20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/n07-edge-20261211/manifest.json"
raw_sha256: "d8dcdbd600ddf82d289ed5701c4e9feec98035afe31ee4021b7119b5a8c88708"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-o09-global-fit-20261211-source, pado-joint-validation-20261211-source]
tags: [pado, mixing-ratio, conditional-covariance, strict-repeat]
---

# 原 N07 P10 中负相关段的精度接续

## Bibliographic Record

2026 年 12 月 11 日固定原输入的跟进。[[pado-o09-global-fit-20261211-source]]

## Scope and Reading Depth

原 \(5\to4\)、\(26^\circ/90^\circ\)、\(90^\circ\) 偏振和 \((0.10,0.05)\) 原误差。保全部原像与全局最优中心，幅比和取向两端都保留。所有新统计带均针对固定共同高斯相关。

## Summary

在原几何与读数不变时，以新增子带缩小可达精度和规则无关排除之间的间隔。逐子带复算及原观测端点均已保留。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| N7-1 | 按子带选表时，连续可达域由 \([-1,-0.328125]\) 延到 \([-1,-0.3173828125]\)。靠近右端的新表覆盖至少 0.6827000074218194，严格重复至少 0.6833860441066922。原读数报 \([0.40781250,0.598046875]\)，保唯一中心 \(+0.5\)。 | model-result | independent-replay | `edge-320-certificate.json` 与 `edge-317-certificate.json` |
| N7-2 | 规则无关排除的中负边界连续到 \(-0.31170654296875\)，未决开段宽 0.00567626953125。 | model-result | independent-replay | `edge-311707-negative.json`、`edge-negative-bridge-negative.json` 与旧连续证书 |

## Competing Interpretations and Limitations

接续使用不同子带的表。整段相关未知且无法选出适用表时，未给一张覆盖全部连续段的功效证书。更靠右的另一个正侧候选未完成连续覆盖。实验协方差及原全套反例仍沿原证据。

## Extracted Pages

[子带、原读数及复算](../../raw/writing/pado/20261201-research/response-profile-study/n07-edge-20261211/README.md)
