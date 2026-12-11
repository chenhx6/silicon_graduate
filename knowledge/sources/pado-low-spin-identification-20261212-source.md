---
type: source
title: "P–ADO 低自旋解析分支与 ⁸⁰Se 有限接受度"
title_original: "Low-spin P–ADO identification and finite-aperture inference for 80Se"
aliases: [low-spin PADO branch classification, PADO ellipse exterior centers, Se783 finite angular support]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "P–ADO rank-two classification and independent finite-aperture continuation, 2026-12-12"
year: 2026
citation_key: PADOLowSpin20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/manifest.json"
raw_sha256: "3fd9607fed7d2264b11a5d4e44fbc0b26d661e2b8a5cd5bb4756e67a07b960d8"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-marked-counts-20261212-source, pado-composite-belt-20261212-source, yamazaki-1967-aligned-angular-coefficients, wadsworth-1977-61ni-levels, samanta-2019-single-particle-configurations-61ni, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, identifiability, half-integer-spin, finite-acceptance]
---

# P–ADO 低自旋解析分支与 ⁸⁰Se 有限接受度

## Summary

在已知三组角权和共同发射态布居的单光子观测中，六类低自旋 M1/E2 跃迁的全部代数分支有闭式判别。补充 $3/2\to1/2$ 原宽度 40 档有 2 个严格重复正证和 24 个方法无关排除。已知不同角窗仍有原误差下的补充正例。$^{80}$Se 783.5 keV 的原配对测量，在三个角组各 $6^\circ$ 支撑半宽与原边缘误差下给负号、E2 主导的原读数外包，实际符合响应仍须复核。

## Bibliographic Record

计算、原刊定向阅读和输入哈希见本页归档。低自旋角系数与 T. Yamazaki, *Nuclear Data, Section A* **3**, 1–23 (1967) 的 Eq. (3)–(11) 一起使用。$^{80}$Se 原点取 Biswas 等，*Physics Letters B* **881**, 140929 (2026) 的主文表 1 和刊补 PDF 3 式 (2)。补充低自旋原件涉及 $^{197}$Au ENSDF、Wadsworth 等 (1977)、Samanta 等 (2019) 及 Wiedenhöver 等 (1995)。 [低自旋刊表核查](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/measured-pairs.md)

## Scope and Reading Depth

复算低自旋全部 M1/E2 三角允许的跃迁序列、完整离散高斯取向和固定已知角响应。$3/2\to1/2$ 补充网格使用原角组、两档误差、原 $s_0=0.30$ 和十个幅比。另对一个已知分立角窗及原读数的 $6^\circ$ 角权包络做区间核验。$^{80}$Se 783.5 直接使用刊载的两项读数和原误差，角权响应范围为条件。已获低自旋实际候选的角分布资料尚不能与偏振同次配对成原 P–ADO 点。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| LS-1 | 六个低自旋类型的全部分支由 $Vc\delta^2-kU\delta+Va=0$ 构造。可达非各向同性点上，$3/2\to1/2$ 的有向解唯一，$3/2\to3/2$ 的有限幅比唯一。另三个类型的有限双解同号，并以完整取向域筛支。 | mathematical-result | exact-coefficients-and-forward-replay | [六类表及筛支式](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/README.md#解析求根与物理分支) |
| LS-2 | 低自旋补充 40 档中，固定射线规则在原 $26^\circ$ P10 的 $+0.1,+0.5$ 由连续区间概率证书严格重复至少 76.43044%、78.05388%。全域覆盖至少 68.34093%。方法无关单竞争态界另排除 24 档，14 档未判定。 | model-result | verified-coverage-precision-and-directional-bound | [重复精度与域外投影](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/ray-repeat.md) · [40 档上界](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/descending-precision.json) |
| LS-3 | 对 $3/2\to3/2$，保留完整取向与两原角组和误差，$\lvert\delta\rvert\ge1.5$ 的严格重复至多 65.56623%。$\lvert\delta\rvert\ge5,10$ 分别至多 34.82393%、32.46825%。 | mathematical-result | exact-ray-rival-and-interval-ceiling | [等自旋高幅比证书](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/equal-spin.json) |
| LS-4 | $3/2\to1/2$ 采用独立已知、彼此不同的三个有限角窗和原 P10 误差，补充 $+0.5$ 例严格重复至少 69.90193%。对同一个点角参考读数放开各组半宽 $6^\circ$ 的角权，精确中心在 $[+0.47713,+0.53339]$，包含原误差的保守外包 $[+0.43645,+0.59633]$。 | mathematical-result-and-model-check | finite-angular-transfer-and-directed-repeat | [有限接受度证书](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/aperture-certificate.json) |
| LS-5 | $^{80}$Se 783.5 keV 维持 $(P,R)=(0.18,0.46)$、$u_P=u_R=0.03$。三个角组各放开 $6^\circ$ 的单光子角权，所有原中心根落在 $[-1.625,-1.455]$，原误差的置信外包为 $[-1.845,-1.345]$，适用于两个正态边缘的任意依赖，覆盖至少 68.29206%。 | conditional-model-result | interval-enclosure-and-marginal-coverage | [Se 原数据及校准证书](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/se-finite-support.json) |
| LS-6 | $^{197}$Au 191.437 keV 的角谱说明缺成对偏振和净峰。$^{61}$Ni 816 keV 的直接偏振和角比分属不同采集。$^{125}$Xe 的同次资料给 $P$ 和拟合角分布系数，原角比未核定。 | measured-source-availability | source-and-table-audit | [低自旋原件、定位及配对缺项](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/measured-pairs.md) |

## Competing Interpretations and Limitations

40 档补充自旋检验没有改变原 $5\to4$ 40 档工作律。原 O09 的精确同点继续阻断原全套严格通过。弱取向、分母零、纯 E2 端点与未知角矩均需各自处理。Se 原读数的 68.29206% 外包由角权及边缘正态假设导出，实际伙伴门、逐线曝光核定仍是独立条件。Pr 和 Au 保留已有逐线结果。

## Extracted Pages

[推导、逐例账本入口与复算](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/README.md) · [补充网格与 ⁸⁰Se 置信外包图](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/low-spin-and-Se.pdf) · [证书清单](../../raw/writing/pado/20261201-research/response-profile-study/low-spin-identification-20261212/manifest.json)
