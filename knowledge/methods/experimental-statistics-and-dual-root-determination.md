---
type: method
method_type: experimental-analysis-contract
title: "实验物理统计分析、误差传播与多解/双根退化判决指南"
aliases: [双根退化判决, 实验统计分析指南, 角分布混合比拟合, 极大似然与协方差反演]
created: 2026-11-01
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
tags: [experimental-statistics, maximum-likelihood, profile-likelihood, dual-root-degeneracy, angular-distribution]
---

# 实验物理统计分析、误差传播与多解/双根退化判决指南

## Purpose

从角分布系数、协方差与附加观测评估混合比的相容集合。核素归属、相位约定、取向及探测器响应决定拟合的物理含义。

## Inputs and Assumptions

### 角分布与双根退化的数学物理机理

### (1) 方向角分布方程与拟合
在熔合蒸发反应中，定向核发射的 $\gamma$ 射线在与束流轴夹角 $\theta$ 处的角分布强度表达为 Legendre 多项式展开：
$$W(\theta) = A_0 [1 + a_2 P_2(\cos\theta) + a_4 P_4(\cos\theta)]$$
其中 $P_2(x) = \frac{1}{2}(3x^2 - 1)$，$P_4(x) = \frac{1}{8}(35x^4 - 30x^2 + 3)$。
由实验测量的各探测器角度计数 $Y_i \pm \sigma_i$，通过带协方差权重的最小二乘法（或 Poisson 极大似然法），拟合出系数向量 $\vec{a} = (A_0, a_2, a_4)^T$ 及其协方差矩阵 $\mathbf{V}_{a}$。

### (2) 多极混合比 $\delta$ 的数学双根结构
根据 Hamilton 1975 与 Rose-Brink/Krane-Steffen 理论，$a_2$ 是多极混合比 $\delta$ 的二次有理分式：
$$a_2(\delta) = \frac{B_2(I_i)}{B_0(I_i)} \frac{F_2(L L I_f I_i) + 2\delta F_2(L L' I_f I_i) + \delta^2 F_2(L' L' I_f I_i)}{1 + \delta^2}$$
对偶极-四极混合跃迁（$L=1, L'=2$），设有效取向归一化系数为 $\alpha_2 = B_2/B_0$。将其化简为关于 $\delta$ 的标准一元二次方程：
$$(a_2 - \alpha_2 F_2(2 2 I_f I_i)) \cdot \delta^2 - (2 \alpha_2 F_2(1 2 I_f I_i)) \cdot \delta + (a_2 - \alpha_2 F_2(1 1 I_f I_i)) = 0$$
二次项非零、判别式严格为正时有两个不同实根。判别式为零时两支重合，二次项消失时另解降阶方程。有效根要满足原式的定义域。仅凭一个 $a_2$ 值无法区分给出相同预测的两支，$a_4$ 和其余角组仍可能提供额外信息。

## What It Can Establish

若角分布与偏振的联合观测近似高斯，协方差 $V$ 固定可逆，令 $r$ 为观测减预测的向量。用 $r^\mathsf T V^{-1}r$ 扫描全域，逐点重拟合取向等干扰参数。只有统计独立或联合高斯且交叉协方差为零时，才直接相加独立项。见 [[pdg-2025-statistics]] 式 (40.21)、(40.40)–(40.41)。

## What It Cannot Establish Alone

- 2026-12-18　旧页将任一根处的差值 9 和 25 直接解释为排除门槛。PDG 第 40 章表 40.1 对应正则目标参数的置信域。比较两支拟合代价要按实际选根流程校准，保留全部仍相容的区间。具体反例见 [[gamma-spectroscopy-counting-and-inference]] 第 5 节。
- 对 $Y=f(X)$，$\operatorname{Var}(Y)\simeq\nabla f^\mathsf T V_X\nabla f$ 是一阶近似。明显非线性时可按联合测量模型模拟。所得区间须说明生成机制，后验概率需要先验和似然定义。见 [[pdg-2025-probability]] 式 (39.16)–(39.19)。
- [[chakraborty-2022-cs129-mixing-ratio-branches]] 第 3–4 页给出在部分取向条件下仍保留两解的实例。

## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]

## 相关研究与核验线索

- **同一观测对应异号混合比**　O09 注入算例分别改变连续误差模型与泊松共享计数，检验有竞争根时判定符号和达到指定精度的限制。 [[pado-o09-forbidden-root-20261210-source|原 P–ADO O09 的窗外精确根与重复精度上界]]、[[pado-poisson-overlap-alias-20261209-source|P–ADO 反号同点的共享泊松计数界]]
- **混合比分支跨越无穷远**　¹⁶⁶Er 的定向核拟合给出跨无穷的区间。Dufour 定理说明在局部不可辨识及共同支持等条件下，统一覆盖为何可能要求无界集合。 [[dufour-1997-impossibility-unbounded-confidence-sets|Some Impossibility Theorems in Econometrics with Applications to Structural and Dynamic Models]]、[[marshak-1985-er166-nuclear-orientation-mixing-ratios|H. Marshak（1985）]]
- **自旋假设下仍保留的多解**　⁶⁷Zn 的方向关联和 ⁴¹Ca 的角分布联合偏振拟合都给出竞争分支，比较拟合优劣前应固定所用自旋宇称。 [[bargholtz-1973-zn67-gamma-angular-correlations|Chr. Bargholtz（1973）]]、[[ca41-angular-distribution-linear-polarization|C J Lister（1980）]]
