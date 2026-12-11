---
type: source
title: "单点 P–ADO 的有限标定精度、真门重复检验与有限角响应"
title_original: "Finite calibration, true-coincidence repeat precision and finite-angle response of single-point P–ADO"
aliases: [PADO response-robustness followup, Se-783.5 true-gate B repeat, Pr 813.2 finite angle, Au 462 split near exposures, O05 common band table]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 Se/Pr/Au finite-response and O05 common-rule continuation"
year: 2026
citation_key: PADOResponseRobustness20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/response-robustness-20261211/manifest.json"
raw_sha256: "6b625a092dcfb6a426c6142110772e7fe28ce3f0efdee7b062bd39f784e9e7ca"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-positive-correlation-frontier-20261211-source, pado-se-ordered-gate-trace-20261211-source, pado-o05-power-frontier-20261211-source, pr813-external-geometry-20261211-source]
tags: [pado, 80se, 135pr, 187au, mixing-ratio, coincidence-response]
---

# 单点 P–ADO 的有限标定精度、真门重复检验与有限角响应

## Summary

原 Se 783.5 的固定候选 B 真门响应在已知零相关时通过逐次原精度；另有有限纯级联标定的原点曝光预算。Pr 813.2 的两类有限角分布获得规则无关上界和同一固定响应的反号同点见证。Au 462 清洁真门放开偏振与角比分母相互独立的近角权，并单独核证残留灵敏度。原 O05 的共用规则扩展至更宽的未知带内相关。

## Bibliographic Record

2026-12-11 研究续证。Biswas 等，Phys. Lett. B 881, 140929 (2026) 主文 PDF 4 表 1 及刊补 PDF 16 表 I。Lv 等，Phys. Lett. B 824, 136840 (2022) 主文表 1、图 2 及刊补 PDF 3 图 4、PDF 5 表 1。Guo 等，Phys. Lett. B 828, 137010 (2022) 主文图 3 及刊补 PDF 1–3。

## Scope and Reading Depth

逐项保持原几何、误差、偏振和角比分选量。按原全离散高斯取向和射影幅比域核验，纯多极用于响应标定。正例区分固定已知响应的逐次重复与标定不确定度下的原点覆盖。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRR-1 | 固定 Se 783.5 B 真门及已知零相关，原点为 $-200/77$，区间 $[-3.071990,-2.110529]$。完整覆盖至少 68.57097%，逐次原 20% 精度至少 69.35324%。 | model-result | independent-replay | `se-calibration/repeat/certificate.json` 的 `strict_repeat_probability_lower`、`at_original_point` |
| PRR-2 | 有限纯控制标定，A/B 保住原点 20% 窗的曝光相对半宽达 6.530% 和 0.772%。联合原点盒覆盖至少 68.514%，二十格清洁计数示例分别为 50 万、5000 万。有限计数、背景、角核与跨能量转用是条件。 | model-result | independent-replay | `se-calibration/results.json` 的 `joint_coverage_union_bound`、`witnesses` |
| PRR-3 | Pr 813.2 的任意 $\pm2^\circ$ 支撑权、$\rho\in[-0.92,1]$，以及独立的 $12^\circ$ 轴对称角矩、$\rho\in[-0.90,1]$ 有 68.25949% 上界。另一套 $\pm4^\circ$ 支撑内同一固定有限响应精确给 $-0.37213755$ 与 $+100$。 | model-result | independent-replay | `pr813/finite-support-2-r92.json`、`finite-zonal-12.json`、`fixed-response-alias.json` |
| PRR-4 | Au 462 允许三类有序曝光独立，在清洁真门与声明增益、$\rho\in[-0.60,1]$ 时至多 58.89326%。单独允许每个近角分选至多 0.6% 的状态相关连续残留，在 $[-0.40,1]$ 时至多 61.97408%。 | model-result | independent-replay | `au462/clean-separated.json`、`varying-contamination.json` |
| PRR-5 | 原 O05 同一张表保护 $[0.22975,0.50]$，严格重复至少 68.27140%。规则无关排除至 0.22632，剩余间隔宽 0.00343。 | model-result | direct-computation | `o05/belt-certificate.json`、`exclusion-negative-certificate.json` |

## Competing Interpretations and Limitations

原 Se 两个真门见证仍缺同次有序控制净峰来裁决，固定 B 正证不能替代这种标定。Pr 真实有限角矩与 Pr–Au 联合误差、Au 翼窗残留率尚待同次原件。原 O09 共同误差律下的反号精确同点仍排除全套严格通过。

## Extracted Pages

[中文报告、独立期刊稿、复算和最新版逐例表](../../raw/writing/pado/20261201-research/response-profile-study/response-robustness-20261211/README.md) · [交付验收](../../outputs/plans/20261211-pado-response-robustness/acceptance.md)
