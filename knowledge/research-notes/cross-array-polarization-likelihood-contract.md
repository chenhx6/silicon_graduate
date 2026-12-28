---
type: research-note
title: "跨阵列伽马偏振测量的全似然合同与多跃迁校准协方差"
aliases: [cross-array-polarization-likelihood-contract, polarimetry likelihood contract, Day27 cross-array systematics]
created: 2026-10-29
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [starosta-1999-pdco-experimental-test, miller-2007-sega-polarization, garg-2019-135pr-polarization-erratum, odegard-2001-evidence-wobbling-163lu, guo-2024-chiral-wobbler-74br]
created_from: Day 27 cross-array likelihood and uncertainty covariance study; system/scripts/day27_cross_array_polarization_likelihood_contract.py
tags: [polarimetry, likelihood-contract, covariance, compton-scattering, dco-ratio, bayes-factor, bimodal-profile, Day27]
---

# 跨阵列伽马偏振测量的全似然合同与多跃迁校准协方差

## Research Trigger

跨阵列比较偏振精度时，先核对计数与标定，再比较各候选在相应几何下的响应。多条跃迁若使用同一无偏振源或灵敏度拟合，估计的 $P_i$ 可能相关。该问题与同一条线单独提取的 $P$ 和角比之间是否独立分属两层。

## Grounded Evidence

计数比和相对效率的定义见 [[starosta-1999-pdco-experimental-test]] 第 17–18 页式 (1)–(4) 和 [[miller-2007-sega-polarization]] 第 714 页式 (1)–(6)。两篇的几何因子互为倒数，见 [[gamma-ray-linear-polarization]]。

旧程序 `system/scripts/day27_cross_array_polarization_likelihood_contract.py` 的计数模拟可用来检验一阶传播。它还为角比与偏振设定了示意曲线。第 38–56 行以单线角比代替方向关联，且用 $0.0234$ 代替 $P_4(\cos30^\circ)=23/128$。取 $\delta=0$ 时，该脚本设 $a_2=0.35,a_4=0$ 并给出 $P=-0.4242$。相同 $a_2$ 下纯 M1 的点探测公式却给出 $P(90^\circ)=3a_2/(2-a_2)=+0.6364$。两者连绝对值也不一致。见 [[jones-2002-calibration-compton-polarimeters]] 第 454 页式 (8)。

因此撤回旧稿据示意曲线给出的混合比精度、分支概率、双峰位置和对历史实验的归因。旧结果 `outputs/learning-daily/20261029-DAY27-cross-mass-region-transferability-run-01/continuation-studies/cross-array-systematics/cross_array_polarization_likelihood_resolution.json` 仅用于定位历史假设。以下给出与该示意响应无关的计数误差推导。

## Provisional Reasoning

### 1. 康普顿偏振前向计数模型与误差分解

令 $X=N_\perp-\widehat B_\perp$、$Y=N_\parallel-\widehat B_\parallel$ 为两方向的净计数，$a=N_\parallel^0/N_\perp^0$ 为无偏振源比值，$D=aX+Y$。当 $D\ne0$ 且标定灵敏度 $Q\ne0$ 时，

$$
A=\frac{aX-Y}{D},\qquad P=\frac{A}{Q}.
$$

按 $X,Y,a$ 的顺序求偏导，得到

$$
\nabla A=\left(\frac{2aY}{D^2},-\frac{2aX}{D^2},\frac{1-A^2}{2a}\right).
$$

若 $V$ 是这三项的协方差矩阵，则一阶传播给出

$$
\begin{aligned}
\sigma_A^2&\simeq(\nabla A)V(\nabla A)^{\mathsf T},\\
\sigma_P^2&\simeq\frac{\sigma_A^2}{Q^2}+\frac{A^2\sigma_Q^2}{Q^4}
-\frac{2A}{Q^3}\operatorname{Cov}(A,Q).
\end{aligned}
$$

若峰窗和侧带为独立泊松计数，$X=N-cN_{\mathrm{side}}$ 的方差估计为 $N+c^2N_{\mathrm{side}}$，其中 $c$ 是侧带缩放系数。若本底期望已知且固定，只计峰窗涨落。共用侧带或标定时保留交叉项。见 [[experimental-uncertainty-propagation-and-double-root-triage]]。

### 2. 共享校准引起的多跃迁协方差

两条线的计数独立，只共享同一对标量 $a,Q$，二者相互独立且与计数独立时，

$$
\operatorname{Cov}(P_1,P_2)\simeq
\frac{(1-A_1^2)(1-A_2^2)}{4a^2Q^2}\sigma_a^2+
\frac{A_1A_2}{Q^4}\sigma_Q^2 .
$$

第二项的符号取决于 $A_1A_2$。两条线的能量不同且使用同一条标定曲线时，按各自能量对共同参数求导。若边际方差固定，相关系数为 $\rho$ 的二维高斯等密度椭圆面积是零相关时的 $\sqrt{1-\rho^2}$ 倍，具体哪一方向的误差变大要看这两个量如何组合。

### 3. 用于混合比分支的比较

当角比 $R$ 和偏振 $P$ 的观测误差独立且为固定宽度的高斯分布时，给定取向和其余响应参数，可写

$$
-2\ln\mathcal L(\delta)=
\frac{[R_{\mathrm{obs}}-R(\delta)]^2}{\sigma_R^2}+
\frac{[P_{\mathrm{obs}}-P(\delta)]^2}{\sigma_P^2}+\mathrm{const}.
$$

若协方差 $V$ 随 $\delta$ 变化，归一化高斯的 $-2\ln\mathcal L$ 还含 $\ln\det V$。按实验定义选取单线或带方向门的偏振。偏振度距零的标准差数衡量非零偏振，分支检验则比较各候选的预测，二者可得出不同结果。

## Assumptions

1. 用原始峰窗、侧带和随机门建立计数模型，记录实际缩放。
2. $a(E)$ 和 $Q(E)$ 按相应实验标定。计数很少或分母接近零时，需要核对一阶近似。
3. 取向宽度 $\sigma$ 属于初态布居模型，须与计数和标定的不确定度分开。

## Competing Explanations

不同阵列的计数、背景、接受度和标定精度都可能改变分支分辨率。多峰或宽谷也可源自物理响应重合，例见 [[pado-precision-20261203-source]]。

## Transfer Conditions

正交散射计数适用上述换算。非正交或按方位调制拟合时，按各文献的分析度定义处理。

## Failure Conditions

共享标定、计数重复使用、净峰估计相关或强度接近节点时，应重新检查简化方差和联合分布。

## Falsification or Reverse Tests

用旧程序第 82–121、138–158 行的计数部分复算场景 B。设 $N_{\mathrm{total}}=100000$、本底与信号比 0.15、本底期望固定，$a=1$、$\sigma_a=0.005$、$Q=0.20$、$\sigma_Q=0.006$，取 $A_1=0.04,A_2=0.08$。得到 $\sigma_{P,1}=0.02285$、$\sigma_{P,2}=0.02505$、协方差 $2.2700\times10^{-4}$、$\rho=0.3967$。

令 $\sigma_a=0$，共享 $Q$ 仍贡献 $7.2\times10^{-5}$，$\rho=0.1730$。再将 $A_2$ 改为 $-0.08$，$\rho=-0.1730$。两种标定误差均置零且两组计数独立时，协方差才在这个对照中归零。这些数值是误差传播示例。

## Open Questions

1. 在分段锗跟踪阵列（如 AGATA OFT 重建）中，近邻晶体间电荷感应与散射事件辨识的跨通道相关，如何具体修正分母中的协方差项？
2. 当多个门控能带存在复杂的侧馈送（side-feeding）时，本底减除协方差如何与仪器几何协方差正交解耦？

## Evidence Boundary Addendum

- 本页由 Day 27 continuation study 生成；脚本输出中的数值、阈值、相界、比例和“排他性”判断首先属于模型结果或参数扫描。
- 只有带有明确 `knowledge/sources/` locator 的句子才可作为直接来源证据；benchmark 输入、toy Hamiltonian、解析拟合和由模型反演的量不能冒称实验测量。
- 本页不把任何单一阈值、单调律、临界值或跨核素迁移规则升级为普适定理。不同核素的组态、实验响应、协方差、背景态密度和模型空间必须重新核验。
- `review_status: unreviewed` 与 `reasoning_status: provisional` 保持有效；本附录是自审边界，不是 `human-reviewed` 认证。

## Human Review

本页为 2026-10-29 Day 27 自主研学模型与解析推演产物，未经过人类物理学家正式同行复核（status: ai-draft, review_status: unreviewed）。

## Promotion or Rejection History

- 2026-10-29 建立跨阵列计数与响应模拟。
- 2026-12-28 依正交计数导数、共享标定反例和纯 M1 极限，修正协方差符号与示意响应的证据范围。
