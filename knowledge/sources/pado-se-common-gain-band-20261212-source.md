---
type: source
title: "⁸⁰Se P–ADO 定号对共同臂间归一的敏感性"
title_original: "Sensitivity of signed 80Se P–ADO inversion to common interarm gain"
aliases: [Se common gain interval, Se sign with unknown dependence and gain]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Sensitivity of signed 80Se gated inversion to common interarm gain, 2026-12-12"
year: 2026
citation_key: PADOSeGainBand20261212
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-finite-calibration-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, gain, confidence-coverage]
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/gain-band/manifest.json"
raw_sha256: "1a0323d51122332ce0a813e2eb8786aa9048b68a417d571b53080dd3811deeda"
---

# ⁸⁰Se P–ADO 定号对共同臂间归一的敏感性

## Summary

共同候选清洁终端门归一 $K$ 在 0.90–1.10 时，目标及 812.8 keV 控制的原高斯边缘允许任意联合依赖。输入 783.5 keV 的原单点和误差，完整取向内得到负号和有限幅值的置信外包 $[-25,-0.40]$，覆盖至少 68.43036%。

## Bibliographic Record

Biswas 等原刊表 I 的目标和 812.8 keV 控制来自 [[biswas-2026-o6-like-80se-polarization-mixing]]。归一与误差条的选择是本任务条件，不是原实验的归一测量。实际曝光缺项见 [[pado-se-joint-control-20261212-source]]。

## Scope and Reading Depth

共用条件清洁 665.8 keV 有序探测对和一个固定但取值未知的 $K$，原角、原两项误差和全取向域。目标的 $R$ 误差矩形经各端除以 $K$ 的允许端点外包。812.8 控制的 $R$ 下限经除以 $K$ 上端外包。两个 $P$ 约束及边缘并集界沿 [[pado-se-finite-calibration-20261212-source]]。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SGB-1 | 当共享 $K\in[0.90,1.10]$ 且其余候选门响应成立，原点覆盖至少 68.43036%，幅比限于 $[-25,-0.40]$。全域分离核证 636 个闭箱并排除纯 E2 接缝。 | conditional-model-result | directed-continuous-projection | [共用增益范围证书](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/gain-band/gain-dependence.json) |

## Competing Interpretations and Limitations

两线共用逐对曝光及真实 $K$ 属于条件。结论支持有号信息，可达到的幅比精度还受实际响应限制。原 40 档仍按主报告的 4/36 保留，O09 共同观测律反例继续排除统一严格通过。

## Extracted Pages

[响应、覆盖及复算](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/finite-calibration/gain-band/README.md)
