---
type: source
title: "Se 783.5 keV 加权纯控的计数重新核证"
title_original: "Retuned pure-control counts for the common Se P–ADO rule"
aliases: [PADO 34M and 37M clean-control bounds, Se retuned integer gates]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO weighted observation-table count retuning"
year: 2026
citation_key: PADOSeRetunedCounts20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-retuned-counts-20261211/manifest.json"
raw_sha256: "0b6d0405ce63e6c5032ece6e53951b9a885304c762fee46082fa0401b5a9da76"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-weighted-calibration-20261211-source, pado-se-b-joint-calibration-20261211-source]
tags: [pado, 80se, mixing-ratio, calibration, covariance]
---

# Se 783.5 keV 加权纯控的计数重新核证

## Bibliographic Record

2026 年 12 月 11 日固定输入的可复现续研。目标读数及几何来自 Biswas 等，*Physics Letters B* 881, 140929 (2026)。

## Scope and Reading Depth

保持此前通过的加权曝光物理域、目标标准化观测闭格与区间端点。只对纯控制整数触发、概率和联合最优解排除重算。[[pado-se-weighted-calibration-20261211-source]]

## Summary

承继原 0.03 的两个标准误差和完整取向。把整数计数门改为真响应盒半宽的 0.58，在较低清洁计数预算仍可核证全域覆盖和严格重复。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRC-1 | 零相关 B 在 3400 万清洁计数下，覆盖至少 68.34540%，原严格重复至少 68.94128%。 | model-result | direct-computation | `certificate.json` 的 `standalone_zero_rho_B` |
| PRC-2 | 相关只知在 \([-0.008,0.008]\) 时，共用规则用 200 万前缀 A 或累计 3700 万 B，完整域覆盖至少 68.41283%，严格重复至少 81.80508% 与 69.04408%。 | model-result | direct-computation | `certificate.json` 的 `joint_band_rule` |

## Competing Interpretations and Limitations

构造计数是充分例。相同纯控概率下的目标尺度精确同点、原实测缺少同次曝光与误差证据，以及 O09 共律反号限制仍适用。[[pado-se-b-joint-calibration-20261211-source]]

## Extracted Pages

[附记、可运行入口与证书](../../raw/writing/pado/20261201-research/response-profile-study/se-retuned-counts-20261211/README.md)
