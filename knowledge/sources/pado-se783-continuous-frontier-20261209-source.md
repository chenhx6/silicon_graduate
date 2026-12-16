---
type: source
title: "⁸⁰Se 783.5 keV 单点幅比的名义临界精度、标定盒与连续方位界"
title_original: "Se-783 nominal precision frontier, wider calibration boxes, and continuous gate azimuth bounds"
aliases: [Se 783.5 nominal precision frontier, Se 783.5 wide calibration and gate azimuth]
created: 2026-12-09
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Continuation of the P–ADO response-profile report and frozen validation suite"
year: 2026
citation_key: PADOSe783Frontier20261209
raw_file: "raw/writing/pado/20261201-research/response-profile-study/continuation/manifest.json"
raw_sha256: "8d2bfae03bad72a75ac9b0e71e8e99b46a8d9f3d2a6161aa0381d260d4b95c3b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-response-profile-se783-20261209-source, pado-se783-gate-direction-20261209-source, biswas-2026-o6-like-80se-polarization-mixing, beiglbock-schachermayer-2008-borel-transport-duality]
tags: [pado, mixing-ratio, confidence-set, coincidence, detector-response]
---

# ⁸⁰Se 783.5 keV 单点幅比的名义临界精度、标定盒与连续方位界

## Bibliographic Record

Continuation of the P–ADO response-profile report and frozen validation suite。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/continuation/manifest.json)，共 42 项。

## Summary

原 $P=0.18$、$R_{\mathrm{ADO}}=0.46$、两误差 0.03 原样使用。固定名义响应时，全域校准的一维区间在 13.293% 半宽下可达，而 13.103% 或以下无法满足保根的严格重复率。标量变化在 $\lambda=0.25$ 的条件盒中仍达到原 20% 合同。连续放开两光子相对方位后，清洁终端门可在原误差下判负号和 E2 占优，幅比外包络仍远宽于合同。

## Scope and Reading Depth

Biswas 原主文表 1 和补充材料第 3 页式 (2)、第 16 页表 I 给两项原观测、极角和跃迁身份。主文 Fig. 1(b) 给出清洁门模型所参照的 665.8 keV 显示门。连续最优触发用 arXiv:0807.1468v1 PDF 第 2 页定理 1、引理 1.1 的 Borel 代价输运对偶。名义和标量规则使用原注入、原实验点的严格成功语义和整个离散高斯取向。冻结合同行为、全域覆盖、原点宽度、重复率和实际响应分别检查。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSF-1 | 固定名义响应，覆盖至少 68.27000060%，半宽 13.293% 的最坏严格重复下界为 68.29150983%。原点确定报 $[-1.792964247,-1.376710674]$，中心约 $-1.586445723$。 | model-result | direct | `nominal/certificate-13293-slack.json` |
| PSF-2 | 共同名义子分布在 1099 个有窗外精确根的闭格放置 5.6720942% 的质量，并与 52 个窗外竞争态认证其它重叠质量。对任意满足统一覆盖和保根的规则，13.103% 及更窄半宽的严格重复至多 68.26332417%。 | model-result | direct | `nominal/exclusion-certificate-13103-roots.json` |
| PSF-3 | 原 20% 半宽下，$\lambda=0.15,0.20,0.25$ 均覆盖至少 68.28%。$\lambda=0.25$ 的严格重复至少 68.56804%。$\lambda=0.399$ 的共同高斯 $\rho=-0.999$ 见证给任意合规规则的严格重复上界 68.22518%。 | model-result | direct | `calibration/crop.25-certificate.json`，`calibration/limits_certificate.json` |
| PSF-4 | 在清洁 665.8 keV 假设真门、组间单位归一、偏振与角比分母共权、相同纯 E2 控制的条件内，把相对方位放开到原极角及至少 30° 开角所容许的全域。原点范围外包为 $[-11.765,-1.360]$，至少 68.29% 覆盖范围外包为 $[-20,-1.230]$。 | model-result | direct | `azimuth/point-final.json`，`azimuth/gaussian-final.json`，`azimuth/azimuth-amplitude-checks.json` |

## Competing Interpretations and Limitations

名义窄区间和标量标定盒来自冻结的条件响应。逐次窄报在原定规则下可以随机触发，在原点确定报告。真门的连续方位证明容许比固定阵列更广的配对权，仍使用公布极角、共权和干净终端门假设。实际门有无额外级联选择和真实配对权差仍未确认。原 125°/90° 的 $+5$ 真值有反号且异主导的精确同点，在相同误差模型下固定原精度窗的严格成功率上界为 31.73%。这项反例适用于原两档误差，原全套未通过。见 [[pado-precision-acceptance-20261208-source]]。

## Extracted Pages

[续研报告、中文期刊稿和区间证书](../../raw/writing/pado/20261201-research/response-profile-study/continuation/README.md) · [原逐例表](../../raw/writing/pado/20261201-research/response-profile-study/acceptance-matrix.json)
