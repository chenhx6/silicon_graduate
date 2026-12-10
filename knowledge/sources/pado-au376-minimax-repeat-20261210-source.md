---
type: source
title: "¹⁸⁷Au 376 keV 原误差下的连续最不利重复精度界"
title_original: "Au-187 376-keV continuous least-favorable repeat-precision bounds under the original errors"
aliases: [Au376 minimax repeat precision, Au376 0.171 width bound]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Au-187 376-keV frozen nominal response, original uncertainties and continuous witness replays"
year: 2026
citation_key: PADOAu376MinimaxRepeat20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/au376-repeat-20261210/manifest.json"
raw_sha256: "e5b5ac02fe0a0468d1e687e0068444b3eea948654d8f67d805ae0a7c242b6cda"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-suite-response-update-20261210-source, pado-global-geometry-20261209-source, pado-fitted-center-20261209-source]
tags: [pado, mixing-ratio, confidence-set, identifiability, au187]
---

# ¹⁸⁷Au 376 keV 原误差下的连续最不利重复精度界

## Summary

在原名义单光子响应、原中心 $(-0.12,0.39)$、原两轴误差 $(0.115,0.050)$、原角组和完整离散高斯取向下，使用连续最不利观测律认证方法无关的重复精度上界。边缘各为原正态，依赖允许随物理态变化。

## Bibliographic Record

本课题的连续统计证书。原 Au 376 数值和对称化边界见 Guo 等 2022 期刊图 3(a) 和逐例冻结表。

## Scope and Reading Depth

仅针对 Au 376 固定单光子名义响应的频率重复精度。分别认证原半宽 0.10 和加宽至 0.171 时的必要界。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AUR-1 | 原半宽 0.10，在全域覆盖至少 68.27%、整段落在真值窗和逐次保根的条件下，最坏重复概率至多 40.824261%。连续验证了 257 个处处有窗外精确根的观测格。 | model-result | direct | `certificate.json` 的 `witness-original.json` |
| AUR-2 | 即使半宽为 0.171，在全域覆盖和整段落在真值窗的条件下，最坏重复概率仍至多 68.212535%，可排除该宽度及以下的方案。 | model-result | direct | `certificate.json` 的 `witness-wide-coverage.json` |
| AUR-3 | 核验对手时用同一连续子分布的两轴容量及标准差，不依赖拟合损失、窄报规则或优化器成功。 | theory | direct | 同目录 `README.md` 的子测度不等式及 `replay.py` |

## Competing Interpretations and Limitations

宽窗界使用物理态间也可变的联合依赖。公用同一个高斯律的原窗已有另一个历史上界。真实 Au 的响应、事件计数律和配对权未由名义证书识别。此上界量化重复精度，不能直接规定一次原点区间。

## Extracted Pages

[对手分配与复算](../../raw/writing/pado/20261201-research/response-profile-study/au376-repeat-20261210/README.md)
