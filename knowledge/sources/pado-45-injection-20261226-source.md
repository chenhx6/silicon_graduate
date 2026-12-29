---
type: source
title: "45/90 角组的 P-ADO 注入反演与双向取向门对照"
title_original: "P-ADO injection study at 45/90 with matched and mismatched orientation gates"
aliases: [PADO 45 20261226]
created: 2026-12-26
updated: 2026-12-29
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO 45/90 injection and three-geometry comparison 20261226"
year: 2026
citation_key: PADO4520261226
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261226/manifest.json"
raw_sha256: "3be4bdc9355c9cc56f936bfa679b572b48813d7b72a04d32075fda6fed6ade49"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-rmi-20261219-source, pado-inject-virtual-20261216-source]
tags: [pado, likelihood, mixing-ratio, uncertainty]
---

# 45/90 角组的 P-ADO 注入反演与取向约束

## Bibliographic Record

[三角组图册](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/slide_figure/20261226_sigma_i_2/index.html) · [工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261226/PADO_45_90.xlsx) · [Notebook](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/study_20261226/study.ipynb) · [45/90 原始网格](../../raw/writing/pado/Upload/outputs/inject_virtual/grid_20261226/)

2026-12-29 对照原清单核验图册入口。旧 `slide_figure/20261226/index.html` 对应现有 `slide_figure/20261226_sigma_i_2/index.html`，文件大小与 SHA-256 一致。参见[输入版本登记](../../system/archives/input-versions.json)。

## Scope and Reading Depth

用 cal_p_ado 生成 P(90°) 和 W(45°)/W(90°)，用 Upload/p_ado 生成 40 份新网格。5 → 4 和 5.5 → 4.5 分别注入 s = σ/I = 0.3、0.6，δ 为 ±0.1、±0.5、±1、±5、±10。独立对称高斯标准差为 0.10 和 0.05。采用确定中心注入。以 [[pado-rmi-20261219-source]] 的 125/90 与 26/90 共 80 例为对照。旧数据复用已解码的完整网格，并逐条核对原始投影曲线和历史校验记录。

混合角输入 −89° 至 89°，步长 0.01°。整数和半整数初态的 s 扫描下限分别为 0.036 和 0.040，上限 2.000，步长 0.002。中央差分后每端各收缩一步。全部 120 例均分析全域、G(0.3, 0.1) 和 G(0.6, 0.1)。高斯权重在沿 s 取最大值或积分之前施加。每例形成 2 个坐标、3 个门条件和 3 种统计共 18 行结果。

Likelihood 直接使用 gaus2d。对每个混合角沿 s 取最大值，按相对全局峰高 exp(−1/2) 取全部 RMI 分支，在角坐标插值端点后取正切。PDM 使用导出文件中各坐标已乘绝对雅可比的密度列，角密度由每度换成每弧度，沿 s 梯形积分、面积归一化。HDI 取合计质量 0.68 的所有分支，ETI 采用 0.16、0.50、0.84 分位数。HDI 的分支中心为段内峰，ETI 的中心为中位数。

## Summary

### 同一套实验误差下的三角组对照

下表每格以 40 例为分母。RMI 列要求同时满足单段、未触及扫描边界、包含真值。HDI 和 ETI 列只统计混合角和混合比两个坐标都包含真值的案例。两种判据各自用于角组间比较。

| 角组 | RMI 全域 | RMI 匹配 | RMI 错配 | HDI 全域 | HDI 匹配 | ETI 全域 | ETI 匹配 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 125/90 | 10 | 30 | 12 | 19 | 23 | 24 | 30 |
| 45/90 | 24 | 32 | 10 | 24 | 25 | 26 | 33 |
| 26/90 | 38 | 40 | 12 | 36 | 40 | 40 | 40 |

45/90 的全域剖面峰值在所有 40 例中均接近真值，混合比最大绝对偏差约 0.00105。仍有 13 例出现多个 RMI 分支，15 例触及扫描边界，两者可以重叠。整数和半整数初态各 20 例中，单段未触边且含真值的数量分别为 13、11。匹配门后两种自旋均为 16/20，剩下的 8 例全部为 δ = ±10 且触边。δ = −5 的四例从全域多段转为匹配门下的单段未触边解。

### 两种错配方向

| 注入 s | 取向门 | RMI 含真值 | RMI 单段未触边含真值 | HDI 角坐标含真值 | HDI 比坐标含真值 | ETI 双坐标含真值 |
|---|---|---:|---:|---:|---:|---:|
| 0.3 | 全域 | 20 | 12 | 18 | 12 | 14 |
| 0.3 | G(0.3, 0.1) | 20 | 16 | 18 | 14 | 20 |
| 0.3 | G(0.6, 0.1) | 6 | 6 | 12 | 12 | 7 |
| 0.6 | 全域 | 20 | 12 | 14 | 12 | 12 |
| 0.6 | G(0.6, 0.1) | 20 | 16 | 18 | 12 | 13 |
| 0.6 | G(0.3, 0.1) | 6 | 4 | 2 | 8 | 13 |

两种错配的 RMI 都只有 6/20 包含真值，分支结构却不同。较高中心的错配门使 s=0.3 组的 20 例均变成单段，其中 14 例排除了注入值。反向错配下有 8 例多段。仅看区间段数容易高估取向门的效果。

### 几何与坐标

45/90 两种自旋在完整网格均有雅可比变号，严格等于零的网格点数均为 0。在 s=0.3 截面上，按相邻点线性插值得到的变号位置分别为 δ 约 1.383、5.638 和 1.349、8.650。在 s=0.6 截面，整数自旋未检出变号，半整数自旋在约 −20.824 和 3.287 变号。这些位置描述局部映射，具体分支数仍由每例观测与误差决定。

45/90 全域 PDM 的 HDI 在角坐标包含 32 例，在混合比坐标包含 24 例，双坐标同时包含 24 例。匹配门后分别为 36、26 和 25 例。HDI 的密度排序受坐标变换影响。ETI 的纳入判定在此次两个坐标间全部一致。以 δ = −5、初态 5.5、s=0.6 为例，匹配门下角坐标 HDI 有两段，其中一段包含真值，混合比 HDI 则排除真值。对应 RMI 单段且含真值。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| A45-1 | 全域 RMI 含真值 40/40，单段未触边 24/40，匹配后 32/40 | model-result | direct | summary.csv，theta=45、coord=delta、method=RMI |
| A45-2 | 两个错配方向的 RMI 分别含 6/20 个注入值 | model-result | direct | counts.csv，theta=45、role=mismatch |
| A45-3 | 全域和匹配门 PDM 的 HDI 双坐标同获真值分别为 24、25 例，ETI 为 26、33 例 | model-result | direct | paired.csv、overview.csv，theta=45 |
| A45-4 | 两种自旋网格均变号，均无严格零值网格点 | model-result | direct | geometry.csv、signs_5_45.npy、signs_5.5_45.npy |

## Competing Interpretations and Limitations

本次结论只对应这三组角度、两种自旋、两种取向和指定误差。确定中心注入的纳入次数没有重复抽样覆盖率的含义。匹配门使用注入时已知的取向中心，实验应用需要独立取向依据。单段仍可能很宽。RMI 的两种坐标属于同一个剖面的单调重参数化。

## Extracted Pages

verification.csv 记录 120 例来源、网格行数、点值复算与区间核验。branches.csv 保存全部分支及各自峰高或积分质量。四组图片按自旋与注入取向归档，图中按 125/90、45/90、26/90 的顺序对比。观测散点和二维色图为显示而压缩，统计使用全网格。
