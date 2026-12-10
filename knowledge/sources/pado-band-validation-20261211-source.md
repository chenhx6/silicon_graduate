---
type: source
title: "单点 P–ADO 的相关带严格重复与纯多极响应核查"
title_original: "Fixed-input P–ADO validation for a correlation band, heterogeneous correlations and pure-cascade controls"
aliases: [Se 783.5 PADO correlation band, PADO fit cell precision, O09 heterogeneous Gaussian correlations]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 fixed-input P–ADO correlation-band and exact physical inverse validation"
year: 2026
citation_key: PADOBandValidation20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/validation-20261211/manifest.json"
raw_sha256: "bc9b6b9023f5219adaf73fe875c1a1ac61e495f6860cc35add76428cc231feff"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-continuation-20261211-source, pado-report-evidence-20261211-source, pado-o09-forbidden-root-20261210-source, pado-se783-mask-20261210-source]
tags: [pado, 80se, mixing-ratio, correlated-errors, detector-response]
---

# 单点 P–ADO 的相关带严格重复与实测响应

## Summary

固定名义 Se 783.5 原响应及两项原误差，取向曲线法在已知零相关和预先校准的有限未知相关带下均通过原 20% 严格重复。新增 O05 的正相关带证书。原 O09 反例在允许已知异相关的模型中仍受逐次保根的严格上界。原三个 Se 纯 E2 控制窗不能排除声明的一套强曝光偏置响应族。

## Bibliographic Record

2026-12-11 固定输入续研。实验原件以 Biswas 等、Lv 等、Guo 等的原表与附录定位。以此前代数、曲线法、逐门及保根证书作复算依赖。

## Scope and Reading Depth

Se 确切 157° 名义响应几何、整个离散高斯域与纯 E2 边界；O05 原低档误差；O09 原两档误差；Se 的候选双光子门、共用曝光归一及三个纯 E2 控制。全套 40、14、11 行照原文保留。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PVB-1 | 固定名义 Se 783.5 在已知零相关下严格重复至少 73.47144%。取未知但预定在 $[-0.125,0.125]$ 的联合高斯相关并集时，严格下界为 68.47356%，覆盖为至少 68.47473%。原点报中心约 $-1.586446$、并集外包 $[-1.757658,-1.439971]$。 | model-result | direct-computation | `tube/strict-zero.json`、`tube/band-eighth.json`、`tube/union-at-original.json` |
| PVB-2 | O05 P10 原注入在 $[0.4375,0.50]$ 取得严格下界 73.16205%。在 $[0.0625,0.21875]$ 有规则无关的 68.10723% 上界。 | model-result | direct-computation | `o05/o05-certificate.json`、`o05/o05-exclusion.json` |
| PVB-3 | O09 在两支允许不同且已知的高斯相关时，原 P10、P20 的逐次保根严格上限分别为 35.2100%、43.5728%。 | proof and model-result | derived-and-replayed | `different-correlation/results.json` `geometry` |
| PVB-4 | 非单位组间曝光的候选清洁门通过三个纯 E2 控制，并使原目标有 $-3.39565844,-2.12821174$ 两个精确响应候选。强曝光偏置尚未实测。 | model-result | direct-computation | `se-common-response/certificate.json` `continuous_family_pure_controls`、`endpoint_witnesses` |

## Competing Interpretations and Limitations

实际 Se 的逐线响应和协方差尚无独立实测证据。候选真门的反例需要较强的角环曝光差。原四同点的科学全套仍未通过，实测 Pr 和 Au 的已知条件边界沿前证据。修改文稿的通过状态不覆盖实际科学验收。

## Extracted Pages

[研究续报、修订稿和逐例计算](../../raw/writing/pado/20261201-research/response-profile-study/validation-20261211/README.md) · [文档验收](../../outputs/plans/20261211-pado-band-validation/acceptance.md)
