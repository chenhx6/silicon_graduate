---
type: source
title: "Se 783.5 原单点的 0.453375 标定盒与全度量保根"
title_original: "The 0.453375 deterministic scalar calibration box at the original Se 783.5 point"
aliases: [Se 783.5 calibration 0.453375, original Se deterministic trigger]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Original Se scalar calibration continuation after the three-nuclide response audit"
year: 2026
citation_key: PADOSeBox45337520261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se783-box-follow-on-20261211/manifest.json"
raw_sha256: "f58ce750f5ef208a17e46ff91bf97f3832dd9d074af8cc1e86c18c575d130e16"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-three-sample-transfer-20261211-source, pado-joint-validation-20261211-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, 80se, mixing-ratio, detector-calibration]
---

# Se 783.5 原单点的 0.453375 标定盒与全度量保根

## Summary

固定原观测 $(0.18,0.46)$、原角组、两项 0.03 原误差及 $[-1/8,1/8]$ 高斯相关带。使用每格对整标定域的完全保根和连续覆盖认证，把严格定量通过的标定盒扩大到 0.453375。原 0.46347 的规则无关排除仍成立。

## Bibliographic Record

2026-12-11 固定输入续研。原 Se 读数来自 Biswas 等 Phys. Lett. B 881, 140929 (2026)，主文表 1 及刊补表 I。原标定族、精度窗及各原对照由三核续研账本追溯。

## Scope and Reading Depth

冻结名义单光子模型、完整离散高斯取向、两幅比图、纯 E2 及原高斯误差带。每格检验所有允许标定和所有正定残差度量的全域拟合中心。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSBX-1 | 标定预算 0.453375 的全域一维覆盖至少 68.2700384%，严格重复至少 68.2719125%。原点中心 $-1.586445723$，区间 $[-1.807828,-1.355913]$ 含带内全部可能原点拟合中心。 | model-result | direct-computation | `certificate.json` 的 `coverage_lower`、`strict_repeat_lower`、`reported_original_interval` |
| PSBX-2 | 1152 个启用闭格均对所有允许标定有零残差物理原像；逐格保所有精确根。与原规则无关排除 0.46347 之间尚未判定。 | model-result | direct-computation | `certificate.json` 的 `all_roots_and_centers` 与前轮 `se-statistics/dual-46347.json` |

## Competing Interpretations and Limitations

名义响应、各标量标定范围和高斯相关带必须由实际符合分选核证才可解释实测幅比。当前严格重复下界与门槛的差距较小。不同标定盒下的规则分别冻结，概率余量不作为单调性指标。原全套科学验收仍受 O09 精确反号同点排除。

## Extracted Pages

[0.453375 确定性证明与复算](../../raw/writing/pado/20261201-research/response-profile-study/se783-box-follow-on-20261211/README.md) · [中文报告与逐例表](../../raw/writing/pado/20261201-research/response-profile-study/three-sample-transfer-20261211/README.md)
