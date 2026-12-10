---
type: source
title: "P–ADO 单点的联合标定、保根上界与原 Se 分选审计"
title_original: "P–ADO single-point inversion with joint response calibration and branch-retaining precision limits"
aliases: [PADO joint validation, Se 783.5 calibration and correlation, O09 fixed normal marginals]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO joint-calibration, root-retention and acquisition evidence"
year: 2026
citation_key: PADOJointValidation20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-validation-20261211/manifest.json"
raw_sha256: "e35cede55d786b9c140d8d790a03a41765a49431c6e61916a67d917250e290d3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-band-validation-20261211-source, pado-frozen-alias-replay-20261210-source, pado-o09-forbidden-root-20261210-source, pado-se-coincidence-provenance-20261210-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, alignment, noise, coincidence-response, 80se]
---

# P–ADO 单点的联合标定、保根上界与原 Se 分选审计

## Summary

固定同一跃迁的原 $P,R_{\mathrm{ADO}}$、角组和两项误差，反演遍历完整离散高斯取向及两个有符号幅比图。Se 783.5 在声明的标量标定域和未知相关带内有可用的条件定量估计。原 O09 对两种主导成分给反号同点，其两档严格验收即使知道任意异分支联合依赖也已排除。原 40 个注入、14 条名义混合线和 11 条控制或缺项均保留。

## Bibliographic Record

2026-12-11 固定输入自主续研。实验读数来自 Biswas 等《Phys. Lett. B》881, 140929 (2026) 表 1 及刊补表 I、Lv 等 824, 136840 (2022) 表 1、Guo 等 828, 137010 (2022) 图 3 和刊补。Se 寿命谱取 Biswas 主文 PDF 5 图 4(a) 与刊补 PDF 14 图 3(a)，为同一观测的两版显示。同批 Kr 的近能级联查 Rahaman 等《Phys. Rev. C》113, 014309 (2026) 表 II 和图 3–4。

## Scope and Reading Depth

联合标定盒、完整名义响应逆像、有窗外精确根的保守概率界、原三个纯 E2 控制及同核公开五环寿命图。独立模型核验区分零残差原像与域外边界最小值，概率证书区分覆盖与严格重复。原题哈希、前版逐例表、原图路径和候选模型均可定位。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PJV-1 | Se 783.5 原 $(0.18,0.46)$ 与两项 0.03 误差，条件 $\rho\in[-1/8,1/8]$、$\lambda=0.41$。名义中心 $-1.586446$，原点报 $[-1.814366,-1.347751]$。覆盖至少 68.27004%，原 20% 精度的严格重复至少 68.39832%。对同一误差类的 $\lambda=0.47$，规则无关上界为 68.25334%。 | model-result | direct-computation | `se-joint/joint-410-deterministic.json`、`se-joint/upper-band.json` |
| PJV-2 | 0.41 的 1086 个启用格中，1070 格对每种允许标定处处有精确根。其余 16 格用完全取向边界弧认证。带内变动残差相关权可以移动域外中心，所有最优仍在归档中心外包内。 | proof and model-result | independent-replay | `se-joint/metric-staircase.json`、`se-joint/metric-audit.json` 的 `counterexample` |
| PJV-3 | 原 O09 的 $+5$、约 $-0.464358$ 同均值，原 P10、P20 保留全部精确根时，在各自任意已知依赖和原正态边缘下严格成功分别至多为 60.96032%、65.33697%。允许选择最坏共同律时，有限输运给出更低的 5.74815%、21.88340% 上界。 | proof and model-result | independent-replay | `alias-copula/results.json` 的 `tiers`、`alias-copula/README.md` |
| PJV-4 | 候选共同 $K=1.451$ 与最大环因子比约 22.455 时，原三条纯控制共容，Se 783.5 两个精确幅比分别约 $-2.854108,-1.890097$，原 20% 真值窗分离。固定候选槽位的环对比至 8.50 无公共归一能使三条控制共容。 | model-result | direct-computation | `se-contrast/witness.json`、`se-contrast/bound-controls-8p5-direct.json` |
| PJV-5 | 原 1035.2 五环寿命图用清洁级联、同环尺度、共用环响应解释时，候选 157° 臂的 90° 伴随平坦曝光占比至多 79.55%。在等距点槽允许任意相位和占位时至多 83.62%，低于候选带的至少 84.84%。图读敏感范围未给采样置信度，原分选口径与 Kr 串入待证。 | conditional model-result | independent-calculation | `se-experiment-audit/figure_areas.json`、`se-experiment-audit/exposure_bounds.json` |
| PJV-6 | 名义 Se 671.8 的近完全反相关带给 $+0.222540$ 和 $[0.1695,0.3221]$，严格重复至少 68.45520%。N06 两档的模型冻结双符号规则在 $[-0.50,0.50]$ 下分别至少 87.63480%、75.48936%。 | model-result | direct-computation | `se671/strip-certificate.json`、`tiers/verified-summary.json` |

## Competing Interpretations and Limitations

主结果的标量标定盒不涵盖任意能量依赖和逐对符合权。公开的寿命谱面积可约束候选共用环因子，前提涉及原逐环和逐门分选。实测目标的联合误差仍须从原计数或同步分选独立核查。原 $+5$ 反号同点在原固定模型中成立，全套严格验收仍未通过。已复算的扩大标定预算至 0.41 通过，0.41 与 0.47 间的整体可达性未定。

## Extracted Pages

[中文报告、独立期刊稿、逐例表及运行方式](../../raw/writing/pado/20261201-research/response-profile-study/joint-validation-20261211/README.md) · [交付验收](../../outputs/plans/20261211-pado-joint-validation/acceptance.md)
