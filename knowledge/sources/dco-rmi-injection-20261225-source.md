---
type: source
title: "P-DCO 和 PDCO 的上下游门注入反演研究"
title_original: "Same-model and cross-model profile likelihood for deterministic E2-gated injections"
aliases: [DCO RMI 20261225]
created: 2026-12-25
updated: 2026-12-25
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "DCO RMI two-stage injection study 20261225"
year: 2026
citation_key: DCORMI20261225
raw_file: "raw/code/PDM/analysis/benchmarks/20261225_dco_rmi/manifest.json"
raw_sha256: "c2db6d890dcb2f9fa66c22a5c72e2445a327a6c5d4e44874f3e3ff1be68c6d27"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pdm-upstream-injection-20261225-source, pdm-downstream-injection-20261225-source]
tags: [dco, pdco, likelihood, mixing-ratio]
---

# 上下游 E2 门对混合比反演的影响

## Bibliographic Record

[本地图册](../../raw/code/PDM/analysis/benchmarks/20261225_dco_rmi/index.html) · [统计工作簿](../../raw/code/PDM/analysis/benchmarks/20261225_dco_rmi/DCO_RMI.xlsx) · [复现说明](../../raw/code/PDM/analysis/research/dco_rmi/README.md)

## Scope and Reading Depth

[[pdm-upstream-injection-20261225-source]] 与 [[pdm-downstream-injection-20261225-source]] 分别提供 160 例。目标跃迁为 5 → 4 或 11/2 → 9/2，纯拉伸 E2 门在前或在后。角组为 125/90 与 26/90。两个观测量取独立对称误差 0.10。10 个注入值为 ±0.1、±0.5、±1、±5、±10。固定每个注入观测，分别使用原响应和同门序的另一偏振响应反演。每次计算全域及乘 G(0.3, 0.1) 后的剖面。

## Summary

同模型下，两种物理响应都能在全域剖面中保留注入值。难点在于其他混合比能给出几乎同样好的拟合。以单段、未触及扫描边界并包含真值作为区间结构的描述指标，320 例仅有 130 例同时满足。注入 +1 的 32 例全部满足，注入 +5、+10、−10 的各 32 例均未满足。−5 有 3 例满足。大混合比处应同时查看完整分支和混合角图。

### 两阶段结果

每行 160 次评估。单段未触边含真值一列要求三个条件同时成立。多段和触边可重合。

| 模型 | s | 处理 | 含真值 | 单段未触边含真值 | 多段 | 触边 |
|---|---:|---|---:|---:|---:|---:|
| 同模型 | 0.3 | 全域 | 160 | 74 | 84 | 68 |
| 同模型 | 0.3 | 高斯 | 160 | 113 | 27 | 44 |
| 同模型 | 0.6 | 全域 | 160 | 56 | 82 | 84 |
| 同模型 | 0.6 | 高斯 | 35 | 29 | 48 | 60 |
| 交叉 | 0.3 | 全域 | 160 | 74 | 84 | 68 |
| 交叉 | 0.3 | 高斯 | 160 | 113 | 27 | 44 |
| 交叉 | 0.6 | 全域 | 158 | 56 | 82 | 81 |
| 交叉 | 0.6 | 高斯 | 35 | 29 | 47 | 60 |

### 门序、角组与自旋

同模型全域下，每格合并两种自旋、两种偏振处理共 40 例。表中为单段未触边且含真值的次数。

| 门序 | 125/90，s=0.3 | 125/90，s=0.6 | 26/90，s=0.3 | 26/90，s=0.6 |
|---|---:|---:|---:|---:|
| 上游 | 8 | 8 | 24 | 16 |
| 下游 | 15 | 8 | 27 | 24 |

在这些注入点上，26/90 的该项计数为 91/160，高于 125/90 的 39/160。下游为 74/160，上游为 56/160。参考自旋随门序从 7、7.5 变为 5、5.5，不能把差异全部归因于门的位置。整数和半整数分别为 67/160 和 63/160，两个相邻初始自旋不足以单独确定自旋类别效应。P-DCO 和 PDCO 分别为 64/160 和 66/160，汇总数接近，单例分支仍可能变化。

### 偏振方向条件与竞争解

两种模型共享 R_DCO。在连续参数上，代入真实取向和混合比后，交叉模型的卡方为 (ΔP/0.10)²。沿取向最小化只会降低该值，再减非负全局最小值，因此偏振差小于 0.10 时，全域 Δχ² 必然小于 1。有限网格用插值复核了全部 312 次这样的反演。真值仍在区间内是较弱的判据，其中 20 次的区间段数改变。

例如上游 C039 的注入值为 +5，取向 0.6，26/90。两种偏振相差 0.01226。同模型 RMI 贯穿扫描范围。换为 PDCO 反演后得到三段，约为 [−57.29, −2.99]、[−0.99, 0.36]、[1.42, 57.29]。首尾端点为截断值。分支增多反映了阈值附近曲线的变化。

下游 D038 与 D078 的 P-DCO 注入值为 +1，取向 0.6，26/90。改用 PDCO 反演后区间分别为 [1.089, 2.797] 与 [1.023, 2.792]，对应峰为 2.274 和 2.319。反向 D118 和 D158 的峰为 0.746 和 0.735，两段区间各自保留 +1。研究范围内，真正以条件偏振生成再忽略门方向的 160 次全域评估均保留真值，不能据此认为单线公式可以替代条件偏振。

### 取向约束

在 s=0.3 的同模型组，取向门令多段案例从 84 减少到 27。在 s=0.6 处，该门对真实取向的权重仅为 exp(−4.5)，约 0.011。93 个单段未触边的结果中仅 29 个仍含真值。对真实取向缺少约束时，以全域为基准，另列加权结果，才能看出取向假设造成的偏移。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| DCO1 | 同模型全域 320 例均含真值，130 例单段且未触边 | model-result | direct | summary.csv，same、Global |
| DCO2 | 全域交叉 318 例含真值，两例排除均为单线注入后按条件偏振反演 | model-result | direct | branches.csv，D038、D078、D118、D158 |
| DCO3 | 偏振差小于 0.10 时，312 次全域交叉中 20 次改变分支数 | model-result | direct | paired.csv，Global、abs_dP_same、branch_count_change |
| DCO4 | 同模型 s=0.6 的高斯加权组仅 35/160 含真值 | model-result | direct | DCO_RMI.xlsx，总体、分组 |

## Competing Interpretations and Limitations

确定中心注入共用正算程序，未引入实验涨落。以上次数不能估计频率学覆盖率。RMI 采用 exp(−1/2) 的相对剖面阈值。分支数依赖阈值和扫描范围。单段也能很宽，近等高分支的主峰次序可能随网格改变。混合角和混合比是同一剖面的单调重参数化，区间归属相同，不能视为两份独立验证。

## Extracted Pages

完整评估见 summary.csv，全部 1786 个分支见 branches.csv，按观测配对的结果见 paired.csv。audit.csv 记录 640 组曲线与 320 个交叉似然文件的核验，figures.csv 索引 432 幅 450 dpi PNG。观测图按同模型与交叉模型分别绘制 32 幅，每幅 10 个注入观测共用坐标范围。散点位置取反演模型完整网格的角关联比和偏振，着色采用独立高斯误差模型，每个显示像素保留最高似然，按每个子图的全域峰值归一化。红点和双向误差棒标明注入观测。二维似然图的子图标题给出注入 δ，红色白边五角星标记实际注入的混合角或混合比及取向，白线为相对似然 exp(−1/2) 等高线。二维参数图仅在显示时取网格块内最大值，投影按完整网格计算。
