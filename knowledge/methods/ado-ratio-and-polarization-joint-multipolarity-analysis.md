---
type: method
method_type: experimental-analysis-contract
title: "在束谱学 ADO 比值、线偏振度与多极性二维联合判决指南"
aliases: [ADO比值分析, POL-ADO联合判决, 多极混合比2D扫描, Clover偏振拟合, 角分布比值法]
created: 2026-11-02
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
tags: [ado-ratio, linear-polarization, clover-detectors, multipole-mixing-ratio, dual-root-elimination, in-beam-spectroscopy]
---

# 在束谱学 ADO 比值、线偏振度与多极性二维联合判决指南

## Purpose

### 物理测量背景：全角度拟合与特征环比值的互补

在束 $\gamma$ 谱学中，角分布比 $R_{\mathrm{ADO}}$ 反映两个角组的相对辐射强度，线偏振度 $P$ 反映同一方向上两个正交电场分量的差异。两者共同约束自旋、多极性和混合比。分析前应核对两次测量选取的目标线、布居和方向门。

---

## Inputs and Assumptions

### 角分布与角比

设发射初态轴对称，正负投影等布居。对实混合比 $\delta=\gamma(E2)/\gamma(M1)$，令 $F_k(LL')=F_k(LL';I_f,I_i)$。以点探测为例，

$$
\begin{aligned}
a_2&=B_2\frac{F_2(11)+2\delta F_2(12)+\delta^2 F_2(22)}{1+\delta^2},\\
a_4&=B_4\frac{\delta^2 F_4(22)}{1+\delta^2},\\
W(\theta)&=1+a_2 P_2(\cos\theta)+a_4 P_4(\cos\theta),\\
R_{\mathrm{ADO}}&=\frac{W(\theta_1)}{W(\theta_2)}.
\end{aligned}
$$

这里 $B_k$ 是目标态实际布居的取向张量。若用完全取向时的展开系数 $B_k^{\mathrm{ref}}A_k$，则乘 $\alpha_k=B_k/B_k^{\mathrm{ref}}$，要求 $B_k^{\mathrm{ref}}\ne0$。$B_0=1$，旧稿以 $B_k/B_0$ 表示相对衰减会混淆两种表。见 [[der-mateosian-sunyar-1974-attenuation-coefficients]] 印刷第 392–394 页。

对 $30^\circ/90^\circ$，$P_2(\cos30^\circ)=5/8$，$P_4(\cos30^\circ)=23/128$，故

$$
R_{\mathrm{ADO}}=\frac{1+5a_2/8+23a_4/128}{1-a_2/2+3a_4/8}.
$$

实验角组有有限接受度时，分子和分母各按所属角组的效率、几何和门条件积分。

---

## What It Can Establish

### 与单线偏振联合求解

同一布居下，$M1+E2$ 的点探测预测为

$$
P(90^\circ)=
\frac{\tfrac32 a_2+\tfrac58 a_4-4B_2\delta F_2(12)/(1+\delta^2)}
     {1-\tfrac12 a_2+\tfrac38 a_4}.
$$

分子中的线性干涉来自 [[gamma-ray-linear-polarization]] 的 $a'_2$。代入 $a_2$ 后，其净系数为 $-B_2\delta F_2(12)/(1+\delta^2)$。固定相同带号振幅比和自旋，换成 $E1+M2$ 时分子整体反号。[[jones-2002-calibration-compton-polarimeters]] 式 (7) 给出了任意角度的等价形式。

Clover 在正交散射方向上测量计数。用无偏振源确定 $a_{\mathrm{geom}}=N_\perp^0/N_\parallel^0$，用匹配的偏振参考线确定灵敏度 $Q$。沿用 [[miller-2007-sega-polarization]] 第 714 页的定义，在分母非零时

$$
A=\frac{N_\perp-a_{\mathrm{geom}}N_\parallel}{N_\perp+a_{\mathrm{geom}}N_\parallel},
\qquad P_{\mathrm{exp}}=\frac{A}{Q}.
$$

若原实验还限定伴随光子的方向，需用与该门匹配的条件偏振。不同门下的 $P$ 应分别计算。

### 比较候选混合比

在 $R_{\mathrm{ADO}}$ 和 $P$ 独立、误差为给定对称高斯误差的近似下，给定取向宽度 $\sigma$ 时，

$$
\chi^2(\delta,\sigma)=
\frac{[R_{\mathrm{ADO}}^{\mathrm{exp}}-R_{\mathrm{ADO}}(\delta,\sigma)]^2}{\sigma_R^2}
+\frac{[P_{\mathrm{exp}}-P(\delta,\sigma)]^2}{\sigma_P^2}.
$$

固定 $\sigma$ 得到该取向条件下的曲线。若宽度未知，对每个 $\delta$ 在允许域取 $\min_\sigma\chi^2(\delta,\sigma)$ 得剖面曲线。分析中有共享标定误差时应采用相应的联合误差模型。

## What It Cannot Establish Alone

$1\to1$ 的 $F_2(11)=F_2(22)=-\sqrt2/4$，$F_2(12)=-3\sqrt2/4$，秩四被禁止。$\delta=-1/2$ 和 $-2$ 都给出 $a_2=7\sqrt2 B_2/20$、$a'_2=-9\sqrt2 B_2/40$。即使两次测量没有误差，两支也给出同一个 $(P,R_{\mathrm{ADO}})$。在初态高斯宽度 $\sigma=0.30$ 下，代入得 $P(90^\circ)=0.99145$、$R_{\mathrm{ADO}}(30^\circ/90^\circ)=0.42165$。这是对 [[pado-precision-20261203-source]] 第 2 页反例的模型复算。

2026-12-28 据此撤回旧稿中“加偏振必能排除一根”的结论。比较两个分支的最小值时，$\Delta\chi^2=9$ 到显著性的换算需要该检验的抽样分布。多解、边界和无法区分的参数点都需要检查其适用条件，见 [[experimental-statistics-and-dual-root-determination]]。


## Sources

- [[gamma-ray-linear-polarization]]
- [[multipolelm-illustrated-20261227]] 第 13–16 页
- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]

## 相关研究与核验线索

- **⁸⁰Se 的级联路径选择**　419.1 keV 的中间光子选择和 671.8 keV 的直达支路权重都会改变联合反演。两例计算只检验候选分选条件。 [[pado-se419-trigger-selection-20261209-source|⁸⁰Se 419.1 keV 的级联方向选择与同门单点见证]]、[[pado-se671-open-route-20261210-source|⁸⁰Se 671.8 keV 原点的 1449.3 keV 路径灵敏度]]
- **⁴⁰K 的角分布、角关联与偏振联合指认**　⁴⁰K 的级联同时提供 DCO、ADO 和线偏振约束。复核混合比时需保留原实验的探测器几何和取向宽度假设。 [[rahaman-2024-40k-spectroscopy|Rozina Rahaman（2024）]]
