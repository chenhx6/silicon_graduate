---
type: source
title: "原 Se 783.5 keV 的加权曝光与共用相关带"
title_original: "Weighted ordered calibration and the common correlation-banded 80Se P–ADO rule"
aliases: [PADO Se weighted control, Se 783.5 48M instrument control, Se common unknown correlation]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO weighted ordered calibration replay"
year: 2026
citation_key: PADOSeWeightedCalibration20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-weighted-calibration-20261211/manifest.json"
raw_sha256: "1386538b280572241316ef526abbe3ef78d60f0d235024658c737b2d3c35ae5c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-b-joint-calibration-20261211-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, 80se, mixing-ratio, coincidence-response, confidence-coverage]
---

# 原 Se 783.5 keV 的加权曝光与共用相关带

## Bibliographic Record

2026 年 12 月 11 日原单点实验的模型与标定统计续研。原 \(^{80}\mathrm{Se}\) 读数及角组出自 Biswas 等，*Physics Letters B* 881, 140929。[[biswas-2026-o6-like-80se-polarization-mixing]]

## Scope and Reading Depth

保持原两项读数、0.03 的两个标准误差、清洁 665.8 keV 条件真门和完整取向域。逐格传播纯控制曝光并核对共用 A/B 顺序规则。目标尺度与纯控制转用的条件承继前次报告。

## Summary

将相对曝光变化按参考控制概率的平方根加权，并直接包住各角臂强度和线偏振的变化。较保守的 1.5 亿和 3.8 亿清洁事例充分例分别可降至 4200 万和 4800 万。在同一个未知小相关带内用纯控制计数选择 A 或 B。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PWC-1 | B 零相关条件下，4200 万个构造清洁控制事例给 68.34540% 覆盖下界和 70.44796% 严格重复下界。 | model-result | direct-computation | `weighted-certificate.json` 的 `uniform_coverage_lower`、`control/strict_repeat_lower_at_B` |
| PWC-2 | A 的原点仍为 \([-2.29159,-1.66690]\)，在 \(\lvert\rho\rvert\le0.03\) 下的覆盖及严格重复至少 68.93682% 和 81.80508%。相关带端点下重新保护所有全局中心。 | model-result | independent-replay | `candidate-a/rho-03.json` 的 `rho_uniform_coverage_lower`、`rho_uniform_strict_joint_repeat_lower`、`boundary_pivot` |
| PWC-3 | 共用规则允许未知 \(\lvert\rho\rvert\le0.008\)，A 用前 200 万例，B 用累计 4800 万例。覆盖至少 68.41283%，两参考态的严精度重复分别至少 81.80508%、71.14017%。B 原读数报 \([-2.95499,-2.21303]\)。 | model-result | direct-computation | `combined-certificate.json` 的 `full_domain_one_dimensional_coverage_lower`、`strict_repeat_lower_A`、`strict_repeat_lower_B` |

## Competing Interpretations and Limitations

数字来自冻结的条件研究，计数规模是充分构造。实际 \(^{80}\mathrm{Se}\) 的同次曝光、净峰和协方差仍无原分选核定。上一轮固定纯控概率但允许目标两臂尺度变化时的精确同点保持。原 \(125^\circ/90^\circ\) 注入的 O09 反号共律同点继续排除全套定量通过。[[pado-se-b-joint-calibration-20261211-source]]

## Extracted Pages

[加权标定附记、证明与全部复算入口](../../raw/writing/pado/20261201-research/response-profile-study/se-weighted-calibration-20261211/README.md)
