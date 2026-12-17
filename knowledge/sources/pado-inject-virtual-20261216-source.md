---
type: source
title: "P-ADO 两组角度的 20 个中心注入与三种投影"
title_original: "P-ADO 单点注入的似然投影与混合比对照"
aliases: [PADO inject virtual]
created: 2026-12-16
updated: 2026-12-17
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO inject_virtual, 2026-12-16"
year: 2026
citation_key: PADOInjectVirtual20261216
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/manifest.json"
raw_sha256: "8421d631bf8075318b241b676665e4ed65ef1d75ea09ea4e0cdde06e17cfd533"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-single-point-20261202-source]
tags: [pado, mixing-ratio, likelihood, injection]
---

# P-ADO 两组角度的中心注入

## Bibliographic Record

[原表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/cal_p_ado/inject_virtual.xlsx) · [分析本](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/inject_virtual.ipynb) · [报告](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/report.pdf)

## Scope and Reading Depth

与 [[pado-single-point-20261202-source]] 的两组几何对照。5 到 4 的 20 个确定中心使用同一组绝对误差 0.10 和 0.05。原程序的完整表第 9 列为 gaus2d，第 3 和 5 列给出两种坐标的雅可比加权结果。扫描取向步长 0.002，内点范围 0.042 到 0.998。沿取向积分或取最大值后，分别按弧度步长和混合比实际步长归一化。每种坐标直接使用相应的原程序密度列。全局、硬门和高斯门独立评估。

## Summary

高斯中心与注入取向都为 0.30，宽度 0.10。两种剖面的峰位接近注入值。对同一案例，积分测度会影响等尾区间和高密度分支。两组角度各有 10 个中心，共 480 条投影曲线。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| IV-1 | 高斯积分的最大众数绝对偏差在 125 度组为 2.429，在 26 度组为 0.290。两种剖面在两组均小于 0.00105。 | model-result | direct | A4 报告第 66–69 页，ABC.csv 的 delta 行 |
| IV-2 | 注入负五时，直接剖面的 68% HDI 在 125 度组分两段且触及两端，在 26 度组为单段，约为 [-7.30, -2.50]。 | model-result | direct | 报告第 72 页，branches.csv 的 delta 行 |
| IV-3 | 混合角直接剖面的 ETI 在两组各纳入 7 个真值，HDI 各纳入 10 个。 | model-result | direct | 报告第 12 页，ABC.csv 的 angle、C 行 |
| IV-4 | 原报告的全网格精确零值计数均为 0。125 度组出现变号，26 度组未检出变号。 | software-audit | direct | 报告第 1 页，jacobian.csv 及 20 份原程序报告的 Full-grid diagnostic |
| IV-5 | 对同一批 20 例、三种门、两种投影的 120 对结果，PDM 的 ETI 端点及中位数换回弧度后最大差值低于 5.1e-6 rad，ETI 纳入判断全部一致，HDI 有 8 对改变。似然 ETI 有 16 对改变。 | model-result | direct | 报告第 124 页，comparison.csv 按角组、真值、门和投影配对 |
| IV-6 | 125 度组按混合比全域积分，似然 ETI 宽度中位数为 73.9684，纳入 10/10。PDM 为 0.9408，纳入 6/10，遗漏两端正负 5 和 10。 | model-result | direct | 报告第 144、157 页，comparison.csv 的 delta/global/integral 行 |
| IV-7 | 全域积分、125 度组、混合比负五的似然 HDI 分三段，含真值的一段质量为 5.2%，正侧一段为 45.8%。PDM 的单段 HDI 未包含真值。 | model-result | direct | 第 124、157 页，branches.csv 的 delta/global/integral 及 branch_mass |

## Competing Interpretations and Limitations

各投影来自同一批理论中心。网格极大值受离散精度影响，近等高分支仍可能存在。中位数和区间依赖扫描边界及归一化测度。这里的 68% 为曲线质量，重复采样下的覆盖率需要单独检验。有限网格未命中精确零点时，相邻点之间仍可能过零。

## Extracted Pages

[角度与混合比主表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/delta_all_thetaS125_26_ABC.csv) 和 [分支表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/delta_all_thetaS125_26_branches.csv) 对应报告第 8–15 页和第 66–73 页。以上表名共用前缀 `delta_all_thetaS125_26_`。

报告第 2 页为逐例索引。第 3–7 页列出全部观测中心。第 16–65 页与第 74–123 页分别给出 20 例的混合角与混合比图，每对几何各占 5 页，依次为二维分布、取向补偿、投影与区间、高斯门以及硬门。

第 9、10 页与第 67、68 页分别对照混合角和混合比的注入值与评估区间。高密度区间（HDI）在同一密度阈值下保留全部分支，质量合计为 68%。等尾区间（ETI）的端点为第 16 和 84 百分位，中位数为第 50 百分位。混合角以 pi 的倍数标注刻度。

报告第三部分见第 124–162 页。第 125 页和第 144 页按混合角和混合比分别列出六种处理的配对结果。每一对比较使用相同中心、门和投影。120 对包含同一中心的六次处理，区间纳入数描述本组确定注入。

2026-12-17 图版按坐标、方法组织。多段 HDI 按整个归一化分布的质量标注，各段合计 68%。纵轴分别定标，比较数值时以刻度为准。
