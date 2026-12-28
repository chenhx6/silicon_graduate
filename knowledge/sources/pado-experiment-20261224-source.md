---
type: source
title: "P–ADO 实验点全域与高斯取向门剖面反演"
aliases: [PADO experiment RMI 20261224]
title_original: "单点 P–ADO 剖面似然反演"
created: 2026-12-24
updated: 2026-12-28
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO experimental profile RMI comparison, 2026-12-24"
year: 2026
citation_key: PADOExperiment20261224
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/manifest.json"
raw_sha256: "3dbb5be1fb87e85957dcc4d01ce3226883f5e82db1e029ea10d998c77e66c345"
historical_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/before_20261228/manifest.json"
historical_sha256: "6fdd07b5e87fc3d9a1b363691548cb0e635ee39c3bdba9c331c7af4763519d95"
lm_file: "raw/code/likelihood/outputs/P-ADO/82Kr/manifest.json"
lm_sha256: "67007dc195f5768b14cc449de6d86fa0e264e980fe0d5cdfa4476af1e05206d4"
comparison_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/lm_validation/manifest.json"
comparison_sha256: "dc0664842f5eaf8d044aeb7001b32ee67a8d2847c6397f2d798d148782ec953e"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-rmi-20261219-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, lv-2022-transverse-wobbling-136nd, guo-2024-chiral-wobbler-74br, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, likelihood, spectroscopy]
---

# 单点 P–ADO 实验剖面反演

## Bibliographic Record

[逐例结果](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results.md)与[工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/Likelihood_RMI.xlsx)对应同一套计算。每个核素的压缩数据位于 `raw/writing/pado/Upload/outputs/20261224-experiment/`，导出哈希见清单的 grids_hashed_on_export。

## Scope and Reading Depth

2026-12-24 输入为 P_ADO_preview_corrected.xlsx 的 30 条实验测量和 3 条 61Ni 虚拟对照。12 月 28 日补入 18 条 82Kr 实测混合线，现有 48 条实验和 3 条虚拟对照。全域按第 9 列 gaus2d 沿取向取最大。加门先乘以中心 0.3、标准差 0.1 的高斯权重。各自以 exp(−1/2) 为相对峰高阈值，保留全部分支。程序对 135Pr 和 136Nd 的分子采用 157.6° 和 133.6° 的 2∶1 权重，分母和偏振采用 75.5°。

## Summary

同自旋与自旋差 1 的实验记录分开统计。加门可移动峰位或消除可见分支。80Se 793.5 与 1678.7 keV 对取向门的响应方向不同。

## Key Results

### 2026-12-28 82Kr 逐格对照

[总体误差](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/lm_validation/overall.csv) · [逐跃迁核验](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/lm_validation/per_transition.csv) · [下溢检查](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/lm_validation/summary.json) · [计算记录](../../raw/writing/pado/Upload/outputs/20261224-experiment/82Kr/82Kr_reports.md)

[[rahaman-2026-82kr-negative-parity-octupole]] 表 II 的 18 条混合线按 P(90°) 和 W(157°)/W(90°) 处理。由 [[wobbling-delta-selection-20261228-source]] 回查 P、Rθ、误差、同源对照和 30 条纯多极校验线。18 对输入误差对称，按两个独立高斯密度的乘积计算。旧版输出中央差分有效内点，混合角约从 −88.99° 到 88.98° 共 17,798 点。multipoleLM 采用相同有效坐标，按角度、取向存储。两个程序逐格比较 315,843,308 点，混合角、混合比和取向轴相同。

| 核验量 | 点数 | 最大绝对差 | 均方根差 |
|---|---:|---:|---:|
| P | 315,843,308 | 2.1094e-15 | 1.4164e-16 |
| R_ADO | 315,843,308 | 7.9936e-15 | 3.7127e-16 |
| likelihood | 315,843,308 | 1.2577e-12 | 7.4547e-15 |
| relative_likelihood | 315,843,308 | 1.2657e-14 | 2.2173e-16 |
| logL_vs_old_PR | 315,843,308 | 1.1369e-11 | 1.7422e-13 |
| old_density_vs_exp_log | 315,843,308 | 9.9476e-14 | 8.3037e-16 |
| profile | 320,364 | 6.8834e-15 | 4.1752e-16 |
| gated_profile | 320,364 | 9.2149e-15 | 4.6966e-16 |

全域与加门各 320,364 个角点，RMI 阈值归属的差异均为零。458.6 keV 有 188 个极小值在两个程序间呈现零与非零差异。固定 LM 的 P 和 R_ADO，分别计算两个高斯密度的乘积和对数相加后求指数，复现 188 个差异，最大非零值约 1.48e−323。原始数据保留这些浮点下溢点，另存有限的 logL。详见 verify_lm.py 的 underflow_control。此检验适用于本组对称独立误差和点角条件。

18 条均为单段，均在扫描范围内闭合。全域、加门分别有 9、8 条包含文献参照中心，15、14 条与参照误差区间相交。209.4、362.4、847.0 keV 在两种处理中均与参照区间分离，246.5 keV 仅在加门后分离。文献 δ 与本工作共用同一采集的偏振信息，且 15 条参照为两角组 DCO 的分析结果。包含数描述本组比较。

本次总表共 204 行、两坐标各 103 条分支。48 条实测中的 ΔI=1 有 40 条，全域与加门分别包含 30 和 29 个参照中心。ΔI=0 有 8 条，对应 5 和 6 个。新增 232 幅逐例图并更新实验总图，全套 680 张 PNG。旧版 CSV 本轮由 orjson 3.13.0 批量序列化，保留原列序和 float64 往返精度。原 33 条统计字段逐项复用，旧版清单与对照表由 before_20261228 保存。

### 2026-12-24 原始样本

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| EXP1 | 自旋差 1 的实验跃迁全域和加门均有 22/24 的相容集合包含文献中心。80Se 的 1455.3 和 671.8 keV 在两种处理中均与文献区间分离。 | model-result | direct | summary.csv，axis=delta，dI=1，virtual=False |
| EXP2 | 74Br 1266.8 keV 全域两段各触一侧边界，峰位 −0.104 和 7.515。加门只保留正分支，峰位 7.872。 | model-result | direct | branches.csv，74Br_E1267_Ii10_If9 |
| EXP3 | 同自旋组全域和加门分别有 4/6、5/6 包含文献中心。80Se 793.5 keV 加门后纳入，1678.7 keV 与文献误差区间由交叠变为分离。 | model-result | direct | summary.csv，dI=0 |
| EXP4 | 61Ni 虚拟对照按 NNDC 符号，全域和加门分别有 3/3、2/3 与参考区间相交。 | model-result | direct | summary.csv，virtual=True |

## Competing Interpretations and Limitations

文献值用于同源对照，包含数无法估计覆盖率。80Se 原文第 3 页图 2 和第 4 页正文由 P 与 E2 门下的 DCO 比值提取混合比，此处使用表 1 的 Rθ 近似单角比。取向门为假设条件，分支消失不能证明唯一性。旧结果每个核素随机抽取一个同输入文件，在起始 560 个角行中各取 48 个共同参数点核对，见 sample_check.csv。136Nd 751 keV 两种剖面和最优取向由完整压缩表重读，逐点相符。

## Extracted Pages

12 月 24 日结果页的三个表按跃迁列出峰位、端点和图链接。工作簿的混合比与混合角分支页各 67 行，summary.csv 有 132 行。原始输入和旧版对照数据分别见 inputs.csv 与 sample_check.csv。

2026-12-24 重绘后共有 448 张 450 dpi PNG。观测散点取自已有二维显示缓存，横轴为角比、纵轴为偏振，按全域最大似然归一化着色。并列误差棒与散点对照均读取同一份 branches.csv。线性补图按两组 RMI 并集和参考区间取景，原 asinh 版保留长尾。每条跃迁增加一幅 08_map_grid.png。固定混合角线、固定取向线和雅可比变号边界通过显示网格插值映射到观测平面。二维似然图仅保留参考线和误差带。两种坐标的对照图、雅可比图及最优取向曲线分文件保存。全部统计表的哈希与重绘前一致。
