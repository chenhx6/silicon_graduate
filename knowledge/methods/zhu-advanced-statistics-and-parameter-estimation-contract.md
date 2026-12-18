---
type: method
title: "朱永生实验统计学：参数估计、剖面误差、假设检验与蒙特卡罗方法合同"
aliases: [Zhu Experimental Statistics Contract, 朱永生实验统计学合同]
created: 2026-11-04
updated: 2026-12-18
status: active
review_status: unreviewed
method_type: experimental-statistics-contract
tags: [experimental-statistics, maximum-likelihood, minos-errors, levenberg-marquardt, hypothesis-testing, neyman-pearson, monte-carlo, rejection-sampling]
topics: [statistics, parameter-estimation, profile-likelihood, hypothesis-testing]
sources: [book-zhu-probability-statistics-in-physics, book-behnke-data-analysis-hep, book-bonamente-statistics-scientific-data]
---

# 朱永生实验统计学：参数估计、剖面误差、假设检验与蒙特卡罗方法合同

## Purpose

朱永生《实验物理中的概率和统计》给出了极大似然、最小二乘和假设检验的框架。核谱中的弱峰、混合比和共同刻度对应不同的抽样模型。教学算例见 [[gamma-spectroscopy-counting-and-inference]]。

## Inputs and Assumptions

1. **似然函数正则条件**：对数似然函数 $\ln L(\vec{\theta})$ 关于待估参数三阶可微，导数运算与积分运算可对换顺序；
2. **多维误差一阶截断**：误差传递公式基于测量量在真值附近的 Taylor 展开一阶线性截断 $\mathbf{V}_y \simeq J \mathbf{V}_x J^T$；
3. **观测模型**　带固定协方差的高斯测量可用广义最小二乘。独立泊松原始道与固定总数的多项分配各有相应似然。
4. **渐近条件**　通常要求嵌套约束、参数可识别、真值在正则内点、信息矩阵非奇异且样本量足够。

## What It Can Establish

1. **极大似然估计量有效性与 Cramér-Rao 最小方差下限（CRLB）**：
   $$V(\hat{\vec{\theta}}) \ge I(\vec{\theta})^{-1},\quad I_{jk}(\vec{\theta}) = -E\left[ \frac{\partial^2 \ln L}{\partial \theta_j \partial \theta_k} \right]$$

   上述矩阵不等式适用于满足正则条件的无偏估计量。正则大样本下 MLE 的协方差可用逆信息矩阵近似。有限样本和重参数化时核对偏倚，见朱永生印刷第 237–238 页。
2. **Levenberg-Marquardt 自适应阻尼非线性多峰解叠算法**：
   $$(J^T W J + \lambda \, \text{diag}(J^T W J)) \Delta\vec{\theta} = J^T W \vec{r}$$

   阻尼有助于稳定局部迭代。重叠峰仍需检查多起点结果、参数相关和不可辨识性。
3. **MINOS 剖面似然非对称非正态误差**：
   $$\chi_p^2(\theta_j) \equiv \min_{\vec{\theta}_{\ne j}} \chi^2(\theta_j, \vec{\theta}_{\ne j}),\quad \chi_p^2(\hat{\theta}_j \pm \sigma_{\pm}) = \chi_{\min}^2 + 1.0$$

   对一个正则目标参数，增量 1 给出渐近 68.27% 区间的端点条件。边界、多峰和稀疏计数时，应扫描全部允许集并核对覆盖。
4. **检验功效与显著性**　Neyman–Pearson 引理给出两个简单假设间、给定检验大小的最强检验。复合假设下要说明干扰参数与排序。上尾发现用 $Z=\Phi^{-1}(1-p)$，双侧等效换算用 $\Phi^{-1}(1-p/2)$。朱永生表 12.7 的双侧 $3\sigma$ 为 $p\simeq0.0027$，单侧为约 0.00135。见 [[pdg-2025-statistics]] 式 (40.46)–(40.51)。
5. **舍选抽样**　若提议密度 $g$、目标密度 $f$ 均归一且 $f\le Mg$，以 $f/(Mg)$ 接受时，平均效率为 $\int g f/(Mg)=1/M$。角分布要注明对立体角还是极角归一，计入相应测度。

## What It Cannot Establish Alone

1. 单侧非负峰强的 $Z\simeq\sqrt{q_0}$ 依赖特定的统计量和渐近分布。见 [[cowan-2011-asymptotic-likelihood-formulae]] 式 (49)–(53)。边界处还可直接按指定模型枚举或模拟。
2. 同一个方向比可有多解，偏振、角分布高阶项和内转换的区分度需按具体响应验证。分支差值的校准见 [[dco-mixing-ratio-double-root-arbitration-and-profile-likelihood]]。
3. 共同刻度或死时间模型漏项引起的偏差，需要辅助数据或替代模型检验。

2026-12-18　依朱永生式 (12.2.10) 与 PDG 表 40.1，修正了原先把轮廓端点视作精确覆盖、把固定显著性当作普遍判据的表述。

## Sources

- [[book-zhu-probability-statistics-in-physics]]
- [[book-behnke-data-analysis-hep]]
- [[book-bonamente-statistics-scientific-data]]
- [[experimental-statistics-and-dual-root-determination]]

## 相关研究与核验线索

- **少量共振的强度相关**　⁵⁸Fe 同末态初级线的相关分析用 Fisher 变换估计抽样误差，强度测量误差需另行考虑。 [[wells-raman-slaughter-1979-fe58-primary-correlations|J. C. Wells Jr.（1979）]]
- **探测器接受度的蒙特卡罗积分**　计算几何接受度时，可将均匀抽样与重要抽样或分层抽样对照。若探测效率集中在狭窄区域，要检查抽样分布是否覆盖全部有效区域，并比较加权估计的抽样误差。 [[zhu-monte-carlo-integration-and-adaptive-sampling|朱永生第十四章：蒙特卡罗积分、重要抽样与自适应分层抽样]]
- **信号窗与本底窗的单侧检验**　在两个独立泊松计数窗、曝光比已知且零信号的条件下，给定总计数后，信号窗计数服从二项分布。可用其上尾概率检验弱峰超额。 [[cousins-linnemann-tucker-2008-on-off-test|Cousins、Linnemann 与 Tucker 的 on/off 条件二项检验]]
