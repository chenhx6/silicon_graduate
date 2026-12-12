---
type: source
title: "⁸⁰Se 783.5 keV 的同门反演与单点严格精度"
title_original: "Calibrated gated P–ADO inversion and strict repeat precision for 80Se"
aliases: [Se gated PADO projection, Se joint terminal-gate calibration, Se 6 degree strict precision]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "80Se clean terminal-gate projection, coherent E1 check and certified strict repeat, 2026-12-12"
year: 2026
citation_key: PADOSeJointControl20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/manifest.json"
raw_sha256: "b3eba8c174b88bf4edcd2dccd5221d8b8cf1334a3c00c506ab2d9e7ae66f49a7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-se-strict-acceptance-20261212-source, pado-se-center-precision-20261212-source, pado-composite-belt-20261212-source]
tags: [pado, se80, mixing-ratio, gate-response, confidence-coverage]
---

# ⁸⁰Se 783.5 keV 的同门反演与单点严格精度

## Summary

原单点 $(P,R)=(0.18,0.46)$、两项原标准误 0.03、角组 $90^\circ/157^\circ/90^\circ$。取向在完整离散高斯域处理，三条纯多极线核定响应。两 E2 控制框内的条件同门投影能定号和判别 E2 主导，已核定的精确竞争态仍排除该响应族的统一 20% 精度。单光子模型的 5°、6° 逐态严格通过。

## Bibliographic Record

采用 Biswas 等，*Phys. Lett. B* **881**, 140929 (2026)，主文 PDF 图 1、表 1 和刊补 PDF 第 3–4 页式 (2)–(6)、第 16 页表 I。664.5 的 $P=0.40(21),R=0.58(2)$。清洁 665.8 展示门、1035.2 未观测中间光子和两条零自旋 E2 控制的级联身份来自同一实验。相同装置的谱图与装置定标只核查约定及窗口敏感性。 [原件、实验事实和响应缺项](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/source-audit.md)

## Scope and Reading Depth

条件清洁门使用候选点阵 40/33 个有序对、固定臂间 $K=1$、近臂 P 与 ADO 分母共用权。两纯 E2 固定校准框为 $P\in[0.17,0.58]$、$R\in[1.59,1.81]$。此框是逐条原边缘一倍误差交集。目标百分率以真响应已在框内、原误差独立高斯为条件。单光子正证另假设三组独立非负角权。两个模型给出的宽度应分别用于其响应条件。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SJC-1 | 齐次线性权约束和两张射影图给真实门候选族的精确中心外包 $[-5,-1.10]$。以 16 条切平面外包原白化圆盘得到原点置信外包 $[-20/3,-1.01]$，覆盖至少 68.30870%。 | conditional-model-result | directed-continuous-projection-and-independent-audit | [投影证书](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/gate-projection.json) |
| SJC-2 | 未观测中间 E2 积分只在不同 $q$ 间去相干。重估旧权时原 E1 角比为 0.58730。修正核重新求权后，E1 角比精确回到 0.58，$P\simeq0.30543$，两 E2 仍回到 $(0.39,1.69)$，目标仍有 $-2.75,-1.82$。当两个目标生成态共存且控制角比在原边缘窗时，$P_{664.5}<0.365$。 | conditional-model-result | coherent-cascade-trace-and-directed-dual | [修订计算](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/joint-controls.json) |
| SJC-3 | 三条纯控制均符合原边缘误差。共用配对权对比小于 27.74 时有 $-2.408504,-3.083165$ 精确同律，任一态严格成功上限 31.73%。小于 12.63 的非同点见证使一个原点态的严格成功率至多 67.95832%。 | conditional-model-result | independent-positive-exposure-enclosure | [低对比见证](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/combined-gate.md) |
| SJC-4 | 5° 和 6° 的单光子保中心规则全域覆盖至少 68.27002%，逐态严格重复下界分别为 68.34690%、68.27018%。6° 同时严格上界仍是 66.79627%。6° 实际读表外包约为 $[-1.75007,-1.33504]$。 | conditional-model-result | nested-masks-and-certified-closed-observation-cells | [6° 证书](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/six-dense.json) · [逐点与逐态台账](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/README.md) |
| SJC-5 | 664.5 与 665.8 相隔 1.3 keV。已归档公开谱可核定展示门、相位与原标定约定，刊表逐线有序净峰、权重与协方差仍缺。指定窗高斯模型可产生同光子重复、两光子角色交换或有符号旁带残差等不同机制。 | source-located-plus-conditional-model-result | primary-experiment-and-instrument-replay | [原件核查](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/source-audit.md) |

## Competing Interpretations and Limitations

单光子 6° 正证依赖其声明的角权模型。终端门结果给原测量条件下的候选响应族，并未核定实际逐线准入。按原误差作出的宽外包界定报告能力，规则无关排除来自已回代的竞争态。原 40 档仍是 4 档可达、36 档排除，O09 原同律异号给 31.73% 严格成功上界。$^{135}$Pr、$^{187}$Au 的逐线分选证据缺项维持。独立核查确认相干迹、投影齐次分离、分母正性与全图边界。校准框及共同误差的条件覆盖范围已写入报告。

独立统计复核重放了 6° 的 30 个新增端点、535,680 个格的零残差存在性和 1,667 个正态分格质量。原点读表逐字节一致。对最紧段的八个代表格抽查全根外包，并以独立向下整数累加复现各段概率。全量几何外包沿用存档证书，独立几何核验覆盖上述代表格。

## Extracted Pages

[中文图文增补](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/addendum.pdf) · [复算入口](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-control-20261212/README.md) · [交付回执](../../outputs/plans/20261212-pado-se-joint-control/acceptance.md)
