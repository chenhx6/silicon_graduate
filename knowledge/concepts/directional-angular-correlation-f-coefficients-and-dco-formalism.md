---
type: concept
title: "方向角关联与方向角分布：Yamazaki F系数、DCO形式理论与双根退化代数解析"
aliases: [方向角关联F系数, Yamazaki F-coefficients, DCO形式理论, 方向角分布W(theta), 双根退化代数解析]
created: 2026-11-02
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
tags: [angular-distribution, directional-correlation, f-coefficients, dco-ratio, mixing-ratio, dual-roots, yamazaki]
---

# 方向角关联与方向角分布：Yamazaki F系数、DCO形式理论与双根退化代数解析

## Definition

在低能核结构与在束 $\gamma$ 谱学中，**方向角分布（Directional Angular Distribution, AD）**与**取向态方向角关联（Directional Correlation from Oriented States, DCO）**是确定核激发态自旋、宇称以及多极混合比 $\delta(E2/M1)$ 的核心实验手段。

采用发射约定，取向初态自旋 $I_i$ 写在末位，$I_f$ 是末态自旋。用 Clebsch–Gordan 系数和 Wigner $6j$ 符号表示普通方向系数，

$$
F_k(LL';I_f,I_i)=(-1)^{I_f+I_i+L+L'-1}
\sqrt{(2L+1)(2L'+1)(2I_i+1)}
\langle L\,1,L'\,{-1}\mid k\,0\rangle
\begin{Bmatrix} I_i&I_i&k\\ L'&L&I_f\end{Bmatrix}.
$$

对轴对称且 $w(M)=w(-M)$ 的初态，奇秩取向张量消失。辐射可探测的秩还满足 $k\le 2I_i$ 和 $\lvert L-L'\rvert\le k\le L+L'$。偶极、四极混合时，除归一化项外至多保留 $k=2,4$。

## Necessary Assumptions

1. 只保留选定的两个允许多极成分，采用实发射振幅比 $\delta$。其他多极分量若有可观贡献，需增加相应项。
2. 令 $\sum_M w(M)=1$。高斯模型取 $w(M)\propto\exp[-M^2/(2\sigma^2)]$。对给定的实际布居，

   $$
   B_k=\sqrt{2I_i+1}\sum_M(-1)^{I_i-M}w(M)
        \langle I_i M,I_i\,{-M}\mid k0\rangle,\qquad B_0=1 .
   $$

3. 完全取向参考分布对整数自旋取 $M=0$，对半整数自旋取 $M=\pm1/2$ 各半。$B_k^{\mathrm{ref}}\ne0$ 时，定义 $\alpha_k=B_k/B_k^{\mathrm{ref}}$。未观测馈入需先传播布居，若有外场扰动，还须考虑相应时间演化。

## Discriminating Observables

### 1. 角分布和线偏振共用的取向

以下记 $F_k(LL')=F_k(LL';I_f,I_i)$。对点探测，

$$
\begin{aligned}
W(\theta)&=1+a_2 P_2(\cos\theta)+a_4P_4(\cos\theta),\\
A_k(\gamma)&=\frac{F_k(LL)+2\delta F_k(LL')+\delta^2F_k(L'L')}{1+\delta^2},\\
a_k&=B_k A_k(\gamma)=\alpha_k[B_k^{\mathrm{ref}}A_k(\gamma)] .
\end{aligned}
$$

最后一个等号适用于定义了相对衰减的秩。使用普通 $F_k$ 时保留实际 $B_k$。使用表列的完全取向角分布系数时，方括号已包含在表中，只乘 $\alpha_k$。例如纯 $2\to0$ 的 E2 线，若只布居 $M=0$，$B_2=-\sqrt{10/7}$，$F_2(22)=-\sqrt{5/14}$，得到 $a_2=5/7$。$\alpha_2=1$ 时直接用 $F_2(22)$ 会连符号也算错。参见 [[der-mateosian-sunyar-1974-attenuation-coefficients]] 第 392–394 页、[[jones-2002-calibration-compton-polarimeters]] 第 455 页式 (9)。

同一线的偏振响应保留相同的 $B_k$，再对辐射项作偏振代换。具体见 [[gamma-ray-linear-polarization]]。

### 2. DCO 比值与偏振方向门

令 $W(\theta_t,\theta_g)$ 表示按实际相对方位和接受度求和后的目标线与门线符合强度，角组次序按所分析的实验定义。以一种常见次序为例，

$$
R_{\mathrm{DCO}}=\frac{W(\theta_1,\theta_2)}{W(\theta_2,\theta_1)} .
$$

交换角组时须保留级联顺序。即使假定符合强度因子化为两个单线强度的乘积，上式仍含有门线角比的倒数。PDCO 的偏振还需分别算两个电场分量的符合强度，见 [[droste-1996-pdco-formalism]] 与 [[multipolelm-illustrated-20261227]] 第 25–31 页。

### 3. 由二阶系数反解混合比

固定 $B_2$，取 $L=1,L'=2$，消去正分母 $1+\delta^2$ 得

$$
\begin{aligned}
A\delta^2+B\delta+C&=0,\\
A&=a_2-B_2F_2(22),\\
B&=-2B_2F_2(12),\\
C&=a_2-B_2F_2(11).
\end{aligned}
$$

当 $A\ne0$ 时，实根由 $\delta=(-B\pm\sqrt{B^2-4AC})/(2A)$ 给出。判别式为零时两根合并，小于零时该中心值在给定模型下无实根，还须检查测量误差。当 $A=0$ 时，$B\ne0$ 给出一个有限根 $-C/B$。若 $A=B=0$，则 $C=0$ 时所有有限混合比都满足，否则无有限根。允许纯四极的自旋序列还应单独检查 $\lvert\delta\rvert\to\infty$ 端点。

## Supporting Evidence

1. **普通方向系数的数值核对**。用上式及 [[multipolelm-illustrated-20261227]] 所用的 $3j,6j$ 表示复算，以下按初、末态自旋 $I_1,I_0$ 列出四位小数。
   - $I_1 = 1, I_0 = 0, L=1, L'=1$: $F_2 = +0.7071$
   - $I_1 = 1, I_0 = 1, L=1, L'=1$: $F_2 = -0.3536$
   - $I_1 = 1, I_0 = 1, L=1, L'=2$: $F_2 = -1.0607$
   - $I_1 = 1, I_0 = 1, L=2, L'=2$: $F_2 = -0.3536$
   - $I_1 = 1.5, I_0 = 1.5, L=1, L'=2$: $F_2 = -0.7746$
   - $I_1 = 2, I_0 = 0, L=2, L'=2$（纯延伸 $E2$）: $F_2 = -0.5976, F_4 = -1.0690$。
2. **卢希庭《原子核物理（修订版）》第 7 章 §7.6 对账**：
   核实了方向角关联展开式与级联角动量代数关系的中文权威表述（印刷 pp. 176–183 / PDF pp. 186–193）。
3. **单元回归测试套件支持**：
   在 `system/tests/test_directional_correlation_f_coefficients.py` 中编写并通过了全部 6 项双根往返与对称性检验。

## Counter-evidence and Competing Interpretations

在固定其余输入时，精确复现同一个 $a_2$ 的两支对这一项有相同的残差。比较两支需要检查 $a_4$、偏振、内转换等量各自的分辨能力。$1\to1$ 的两项对角系数相同，$k=4$ 禁止。用 $\delta$ 和 $1/\delta$ 代入，两支的单线 $P$ 与角分布也相同，见 [[pado-precision-20261203-source]]。

## Our Current Position

2026-12-28 修正了旧稿中以 $\alpha_k$ 直接乘普通方向系数的写法，并撤回偏振必然选根的推断。旧的 `directional_correlation_f_coefficients_calculator.py` 在计算展开系数时把名为 `alpha2`、`alpha4` 的输入直接乘 $A_k$。按本页定义，这两个乘数在点探测时应取实际 $B_2,B_4$。该脚本的参数名易与衰减表混淆。

## Sources

- [[book-lu-nuclear-physics-chinese]]：卢希庭《原子核物理（修订版）》第 7 章 §7.6（印刷 pp. 176–183）。
- [[book-wu-nuclear-experiment-methods]]：吴治华《原子核物理实验方法（第三版）》第 1 章与第 10 章。
- [[book-hamilton-electromagnetic-interaction]]：W. D. Hamilton (ed.), *The Electromagnetic Interaction in Nuclear Spectroscopy* (1975), Chapter 12 & Appendix 2。
- [[wobbling-mixing-ratio-phase-and-transition-diagnostics]]：双根裁决边界与摆动模式证伪判据。

## Evolution Log

- 2026-11-02 建立方向系数和反解笔记。
- 2026-12-28 将普通方向系数、取向张量及完全取向参考系数分开，并用纯 E2 和 $1\to1$ 的混合跃迁复核。

## 相关研究与核验线索

- **纯 E2 参照与角关联本底**　⁵⁹Co 可用理论上消失的四阶项检查散射和堆积，¹³²Xe 的纯 E2 门附近还需处理未分辨邻峰与偶然符合。 [[eriksson-gidefeldt-1973-co59-mixing-ratios|L. Eriksson（1973）]]、[[krane-steffen-1971-xe132-mixing-ratios-report|K. S. Krane（1971）]]
