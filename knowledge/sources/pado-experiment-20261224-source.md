---
type: source
title: "P–ADO 实验点全域与高斯取向门剖面反演"
aliases: [PADO experiment RMI 20261224]
title_original: "单点 P–ADO 剖面似然反演"
created: 2026-12-24
updated: 2026-12-24
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO experimental profile RMI comparison, 2026-12-24"
year: 2026
citation_key: PADOExperiment20261224
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/manifest.json"
raw_sha256: "a9ae42ebcced22373890719a21f3386f37a1b8a6772128cdd04342cfb9220bc9"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-rmi-20261219-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, lv-2022-transverse-wobbling-136nd, guo-2024-chiral-wobbler-74br, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, likelihood, spectroscopy]
---

# 单点 P–ADO 实验剖面反演

## Bibliographic Record

[逐例结果](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results.md)与[工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/Likelihood_RMI.xlsx)对应同一套计算。每个核素的压缩数据位于 `raw/writing/pado/Upload/outputs/20261224-experiment/`，导出哈希见清单的 grids_hashed_on_export。

## Scope and Reading Depth

输入为 P_ADO_preview_corrected.xlsx 的 30 条实验测量和 3 条 61Ni 虚拟对照。全域按第 9 列 gaus2d 沿取向取最大。加门先乘以中心 0.3、标准差 0.1 的高斯权重。各自以 exp(−1/2) 为相对峰高阈值，保留全部分支。程序对 135Pr 和 136Nd 的分子采用 157.6° 和 133.6° 的 2∶1 权重，分母和偏振采用 75.5°。

## Summary

同自旋与自旋差 1 的实验记录分开统计。加门可移动峰位或消除可见分支。80Se 793.5 与 1678.7 keV 对取向门的响应方向不同。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| EXP1 | 自旋差 1 的实验跃迁全域和加门均有 22/24 的相容集合包含文献中心。80Se 的 1455.3 和 671.8 keV 在两种处理中均与文献区间分离。 | model-result | direct | summary.csv，axis=delta，dI=1，virtual=False |
| EXP2 | 74Br 1266.8 keV 全域两段各触一侧边界，峰位 −0.104 和 7.515。加门只保留正分支，峰位 7.872。 | model-result | direct | branches.csv，74Br_E1267_Ii10_If9 |
| EXP3 | 同自旋组全域和加门分别有 4/6、5/6 包含文献中心。80Se 793.5 keV 加门后纳入，1678.7 keV 与文献误差区间由交叠变为分离。 | model-result | direct | summary.csv，dI=0 |
| EXP4 | 61Ni 虚拟对照按 NNDC 符号，全域和加门分别有 3/3、2/3 与参考区间相交。 | model-result | direct | summary.csv，virtual=True |

## Competing Interpretations and Limitations

文献值用于同源对照，包含数无法估计覆盖率。80Se 原文第 3 页图 2 和第 4 页正文由 P 与 E2 门下的 DCO 比值提取混合比，此处使用表 1 的 Rθ 近似单角比。取向门为假设条件，分支消失不能证明唯一性。旧结果每个核素随机抽取一个同输入文件，在起始 560 个角行中各取 48 个共同参数点核对，见 sample_check.csv。136Nd 751 keV 两种剖面和最优取向由完整压缩表重读，逐点相符。

## Extracted Pages

结果页的三个表按跃迁列出峰位、端点和图链接。工作簿的混合比与混合角分支页各 67 行，summary.csv 有 132 行。原始输入和旧版对照数据分别见 inputs.csv 与 sample_check.csv。

2026-12-24 重绘后共有 448 张 450 dpi PNG。观测散点取自已有二维显示缓存，横轴为角比、纵轴为偏振，按全域最大似然归一化着色。并列误差棒与散点对照均读取同一份 branches.csv。线性补图按两组 RMI 并集和参考区间取景，原 asinh 版保留长尾。每条跃迁增加一幅 08_map_grid.png。固定混合角线、固定取向线和雅可比变号边界通过显示网格插值映射到观测平面。二维似然图仅保留参考线和误差带。两种坐标的对照图、雅可比图及最优取向曲线分文件保存。全部统计表的哈希与重绘前一致。
