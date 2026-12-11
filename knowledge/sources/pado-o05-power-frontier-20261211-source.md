---
type: source
title: "原 O05 P10 单点的中等正相关精度前沿"
title_original: "Moderate positive correlation limits for the original O05 P10 P–ADO injection"
aliases: [O05 positive correlation gap, O05 signed mixing ratio]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 extension of the frozen O05 P10 correlation frontier"
year: 2026
citation_key: PADOContinuityO0520261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/o05-power-frontier-20261211/manifest.json"
raw_sha256: "cab0c8924e8dce138921a369c1fafa5247f9bf516d08bfd45457dd11513fb9e3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-band-validation-20261211-source, pado-positive-correlation-frontier-20261211-source]
tags: [pado, mixing-ratio, alignment, frequentist-coverage]
---

# 原 O05 P10 单点的中等正相关精度前沿

## Summary

使用原旧角组 125°/90° 的 $-0.1$ 低误差注入。连续中等正相关正例向左延伸至 0.234，任意规则的排除向右延伸至 0.2255859375。原 68.27% 一维覆盖、逐次保根及双侧幅比宽度保留。

## Bibliographic Record

2026-12-11 计算附记。原观测、角组、误差及源证书继承 [[pado-band-validation-20261211-source]]。

## Scope and Reading Depth

已知适用的共同固定高斯相关子带，每张确定性报告表逐次只读两项观测。覆盖遍历全有号幅比、完全和无取向及纯 $E2$。竞争态排除适用于任意满足全域覆盖的规则。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| OPP-1 | 原 O05 P10 的正例相关子带合计为 $[0.234,0.5]$。最靠左的冻结表严格重复至少 68.27302%，原点报 $[-0.19960938,-0.00302734]$。 | model-result | direct-computation | `refined-contract-certificate.json` 的 `coverage_lower`、`success_probability_continuous`、`original_point` |
| OPP-2 | 新排除延至 $0.2255859375$。在 $[0.21875,0.2255859375]$ 上，任意满足覆盖的规则严格重复至多 68.26757%。两侧之间未决的开区间宽约 0.00841。 | model-result | direct-computation | `extension-certificate.json` 的 `method_independent_continuous_extension`、`strict_repeat_upper` |

## Competing Interpretations and Limitations

各正例使用分别冻结的表，子带并集的条件可达性不能直接移作同一规则对整个区间的功效。本例属于原注入，实际实验的联合误差与真门仍需独立核对。原全套严格验收受 O09 同点排除。

## Extracted Pages

[计算附记、最新逐例表和运行入口](../../raw/writing/pado/20261201-research/response-profile-study/o05-power-frontier-20261211/README.md)
