---
type: source
title: "⁸⁰Se 783.5 keV 的同环偏振分选与共同曝光反例"
title_original: "80Se 783.5-keV polarization same-ring mask contrast"
aliases: [Se 783.5 same-ring mask, Se polarization pair exposure]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "P–ADO fixed pair-exposure contrast with hypothetical clean 665.8-keV gate"
year: 2026
citation_key: PADOSe783RingMask20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se783-mask-20261210/manifest.json"
raw_sha256: "59ad00294611eb7f9d4f24714ffe512cfcc2e848ad27511943ce8b0d8ae02013"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-se-coincidence-provenance-20261210-source, pado-se783-calibration-303-20261210-source]
tags: [pado, 80se, coincidence, polarization, detector-response]
---

# Se 783.5 keV 的偏振同环掩码

## Summary

固定同一套正值互易曝光、假设方位、665.8 keV 干净下游门和 ADO 选法。仅切换偏振是否纳入其它 90° 同环 clover，原 $P=0.18$、$R_{\mathrm{ADO}}=0.46$ 的精确幅比分别约为 $-3.098324$、$-1.998714$。两种掩码合并的原约 68.27% 外包络为 $[-3.7717,-1.4899]$。

## Bibliographic Record

实验原刊为 Biswas 等，Phys. Lett. B 881, 140929 (2026)，图 1、表 1 和补充 PDF 第 2–4、16 页。原件和同采集谱系的图表定位见 `inputs.json`。

## Scope and Reading Depth

读取原件分选措辞，对 85 个有序探测器对计算两光子条件响应。两种独立辐射实现及全取向区间复核相同；本地归档路径重放得到相同配对清单和数值。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SEMASK-1 | 偏振同环掩码切换产生两精确幅比，其 20% 真值窗不相交。 | model-result | direct-computation | `results.json` `/reciprocal_pair_exposure_witness/masks` |
| SEMASK-2 | 两候选响应和相同误差律均允许时，全域 68.27% 覆盖把严格成功率限制在 31.73%。 | model-result | derived | `results.json` `/reciprocal_pair_exposure_witness/strict_success_upper_at_either_rival_if_both_covered` |
| SEMASK-3 | 需由原 783.5 的垂直、平行净峰在异环及同环两块对照做闭合检验。 | response-diagnostic | derived | README「配对和计数对比」，原刊补式 (3)–(6) |

## Competing Interpretations and Limitations

配对曝光、活跃方位及目标线的 665.8 门是实测响应的候选解释。原图确认显示门。目标偏振和角比的实际逐线门未公开。证书约束包含这两种候选的推断，不能替代实验响应核定。

## Extracted Pages

[响应、谱线分选与复算](../../raw/writing/pado/20261201-research/response-profile-study/se783-mask-20261210/README.md)
