---
type: concept
title: "Gamma-Ray Linear Polarization"
aliases: [linear polarization of gamma rays, gamma-ray polarization, physical gamma polarization, 线偏振度计算公式, 伽马射线线偏振, Hamilton 式 (15.12), P-ADO 与 P-DCO 单线偏振]
created: 2026-07-13
updated: 2026-12-28
status: active
review_status: unreviewed
tags: [gamma-ray-polarimetry, polarization, parity, multipolarity]
---

# Gamma-Ray Linear Polarization

## Definition

取束轴与光子传播方向张成的平面为参考面。$W_\parallel$ 和 $W_\perp$ 分别指电场在面内和垂直于该面的辐射强度。令 $\theta$ 为发射系中光子与束轴的夹角，则

$$
P(\theta)=\frac{W_\parallel-W_\perp}{W_\parallel+W_\perp},
\qquad -1\le P(\theta)\le 1 .
$$

分母必须为正。无辐射的方向上，偏振度无定义。[[jones-2002-calibration-compton-polarimeters]] 第 453 页式 (1) 用 $\xi$ 表示电场方位，式 (2) 中的 $\phi$ 指康普顿散射方位。

旧文献还使用两电场分量的强度比 $p=J_0/J_{90}$。同一参考面下，$P=(p-1)/(p+1)$，所以 $p>1$ 对应正偏振。参见 [[taras-1971-phase-defined-polarization-formulas]] 第 338 页式 (34) 和 [[vaillancourt-taras-1974-three-multipole-formulas]] 第 339 页式 (53)–(56)。

## 偶极与四极混合的单线计算式

设发射初态绕束轴对称，磁子态布居满足 $w(M)=w(-M)$，两多极振幅之比为实数。采用 [[book-hamilton-electromagnetic-interaction]] 第 12 章式 (12.168)、(12.184)–(12.185) 的发射约定。记 $F_k(LL')=F_k(LL';I_f,I_i)$，取向初态自旋在最后。$M1+E2$ 取 $\delta=\gamma(E2)/\gamma(M1)$、$\eta=+1$，$E1+M2$ 取 $\delta=\gamma(M2)/\gamma(E1)$、$\eta=-1$。角分布的干涉项取 $+2\delta F_2(12)$。

点探测时，令 $x=\cos\theta$，在以下展开中将两条单位立体角强度都乘 $4\pi$，使总强度的角平均为 1。$B_k$ 取目标线发射前的实际取向张量，$B_0=1$。取向和普通方向系数的定义见 [[directional-angular-correlation-f-coefficients-and-dco-formalism]]。

$$
\begin{aligned}
a_2 &= \frac{B_2}{1+\delta^2}
  \left[F_2(11)+2\delta F_2(12)+\delta^2 F_2(22)\right],\\
a_4 &= \frac{B_4}{1+\delta^2}\,\delta^2 F_4(22),\\
a'_2 &= \frac{\eta B_2}{1+\delta^2}
  \left[\tfrac12 F_2(11)-\tfrac13\delta F_2(12)+\tfrac12\delta^2 F_2(22)\right],\\
a'_4 &= -\frac{\eta}{12}a_4 .
\end{aligned}
$$

正交电场强度的和为 $1+a_2P_2(x)+a_4P_4(x)$，差为 $a'_2P_2^2(x)+a'_4P_4^2(x)$。后两项的上标 2 是缔合勒让德函数的阶数。代入多项式可直接求值。

$$
\begin{aligned}
P(\theta)
&=\frac{3(1-x^2)a'_2+\tfrac{15}{2}(1-x^2)(7x^2-1)a'_4}
        {1+\tfrac12(3x^2-1)a_2+\tfrac18(35x^4-30x^2+3)a_4},\\
P(90^\circ)
&=\frac{3a'_2-\tfrac{15}{2}a'_4}{1-\tfrac12a_2+\tfrac38a_4}.
\end{aligned}
$$

电磁号 $\eta$ 已计入 $a'_2,a'_4$。角分布二阶项恰好抵消时，直接算 $a'_2$，可避开 $a_2=0$ 处的除零。纯 E2 极限给出 $(3a_2+1.25a_4)/(2-a_2+0.75a_4)$，与 Jones 第 454 页式 (4) 一致。

### 二阶项的正负号

对 $M1+E2$，Steffen 与 Alder 式 (12.192)、(12.198) 中的光子角动量耦合给出普通系数 $F_k(LL')$ 的偏振乘数。用第二振幅决定相位，可写成

$$
(-1)^{L'+1}\sqrt{\frac{(k-2)!}{(k+2)!}}\,
\frac{\begin{pmatrix}L&L'&k\\1&1&-2\end{pmatrix}}
{\begin{pmatrix}L&L'&k\\1&-1&0\end{pmatrix}}.
$$

只对本页用到的非零分母作此代换。二阶的有序对 $11,12,21,22$ 依次得到 $+1/2,-1/6,-1/6,+1/2$。因 $F_2(12)=F_2(21)$，两项干涉合并给出 $-1/3$。四阶只留下 $22$，乘数为 $-1/12$。参见 [[vaillancourt-taras-1974-three-multipole-formulas]] 式 (26)、(32) 和 [[longfellow-2026-gretina-energy-ordering-polarization]] 第 2 页式 (3)、式 (10) 下方的代换。

同一条 M1+E2 发射线若采用 [[rose-brink-1967-phase-defined-angular-distributions]] 第 319 页式 (3.39)，按 [[krane-steffen-1970-cd110-mixing-ratios]] 式 (5) 换算为 $\delta=-\delta_{\mathrm{RB}}$。Longfellow 的混合方向系数 $R_2(12)$ 与本页的 $F_2(12)$ 也差一个负号，故 $\delta_{\mathrm{RB}}R_2(12)=\delta F_2(12)$。改变混合比的符号只能改变奇次项。

Twin 第 15 章式 (15.12) 的原印符号与以上约定及纯 E2 极限冲突。这里采用第 12 章的推导，尚未查到出版方勘误。校勘和场强复算见 [[multipolelm-illustrated-20261227]] 第 15–16 页式 (40)、(41)、(47)。[[green-1971-polarization-isotropic-angular-distributions]] 第 330 页表 1 取 $B_2=B_4=1$ 作形式检验。按 $a_2=0$ 的精确解和纯端点复算，49 个偶极与四极算例的 $P(90^\circ)$ 均复现到印刷精度。两个中间系数的末位差异见讲义附录。

### 两个可复算的反例

- **相同的 E2 份额可以有不同偏振。** $3/2\to1/2$ 的 $M=\pm3/2$ 各占一半。在 $90^\circ$，两通道强度之比由 $(W_\parallel,W_\perp)\propto((\sqrt3+\delta)^2/4,\delta^2)$ 给出。$\delta=+\sqrt3,-\sqrt3$ 的 E2 份额均为 $75\%$，偏振分别为 $0,-1$。按辐射份额直接平均两个纯多极的偏振度会丢失干涉项。见 [[multipolelm-illustrated-20261227]] 的 IL11。 即使假设两种辐射互不相干，求合成偏振时也要按该方向的强度加权。参见 [[taras-1971-phase-defined-polarization-formulas]] 的 T71-D22-R110-1。
- **不同的 E2 份额也可以有相同偏振。** $1\to1$ 的 $F_2(11)=F_2(22)=-\sqrt2/4$，且秩四被禁止。同一布居下，$\delta=-1/2,-2$ 的 E2 份额为 $20\%,80\%$，两者的 $a_2,a'_2$ 完全相同。任意有强度的方向上，单线偏振与角分布均无法区分这两支。见 [[pado-precision-20261203-source]] 第 2 页。

## 从散射计数恢复偏振度

康普顿散射优先发生在垂直于电场的方向。对匹配标定的正交散射计数，以上标 $0$ 表示无偏振源，同一组数据有两种等价的写法。

$$
\begin{aligned}
a&=\frac{N_\parallel^0}{N_\perp^0},&
A&=\frac{aN_\perp-N_\parallel}{aN_\perp+N_\parallel},\\
a_{\mathrm{geom}}&=\frac{N_\perp^0}{N_\parallel^0}=\frac1a,&
A&=\frac{N_\perp-a_{\mathrm{geom}}N_\parallel}{N_\perp+a_{\mathrm{geom}}N_\parallel}.
\end{aligned}
$$

第一种见 [[starosta-1999-pdco-experimental-test]] 第 17–18 页式 (1)–(4) 和 [[jones-1995-clover-compton-calibration]] 第 557 页式 (1)–(3)，第二种见 [[miller-2007-sega-polarization]] 第 714 页式 (1)–(6)。代入无偏振源计数，两式均应给出零。分母非零且灵敏度 $Q\ne0$ 时，$A=QP$，故 $P_{\mathrm{exp}}=A/Q$。$Q$ 与有限立体角衰减系数 $Q_k$ 各有独立定义。

对其他角响应须另作换算。例如 [[garciaraffi-1995-nonorthogonal-compton-polarimeter]] 第 629 页式 (6)–(12) 的点探测模型在 $0^\circ,60^\circ$ 方位给出 $A=QP/(1-QP/3)$，故 $P=A/[Q(1+A/3)]$。Longfellow 等第 3 页式 (17) 的方位调制幅度另有归一化 $A_0=Q\overline P/2$。

## P-ADO、P-DCO 与 PDCO

按 [[pdco-pdm-response-contract-20261118]] 的定义，P-ADO 和 P-DCO 的偏振来自单线。只要目标线发射前的密度矩阵和观测方向相同，两者的理论 $P$ 相同。上游有未观测跃迁时，先传播初态布居。PDCO 的偏振保留伴随光子的方向门，须按级联次序和门几何计算两条符合强度。多探头合并时，先将电场参考轴统一，再按相应接受度分别累加平行和垂直强度，最后求差和比。见 [[droste-1996-pdco-formalism]] 和 [[multipolelm-illustrated-20261227]] 第 22–31 页。

令 $C_{\parallel,j},C_{\perp,j}$ 为分析目标光子、对伴随光子两偏振求和后的符合强度。$w_j$ 表示第 $j$ 个已统一分析轴的几何单元在求和时的共同权重。则

$$
P_{\mathrm{PDCO}}=
\frac{\sum_j w_j(C_{\parallel,j}-C_{\perp,j})}
     {\sum_j w_j(C_{\parallel,j}+C_{\perp,j})}.
$$

例如 $5\to4\to2$，第一步纯 M1，第二步纯 E2，初态高斯宽度 $\sigma=1.50$。两光子极角均为 $90^\circ$，测第一条线的偏振。相对方位由 $0^\circ$ 改为 $90^\circ$，P-DCO 的单线偏振均为 $-0.34343$，PDCO 的条件偏振从 $-0.56041$ 变为 $-0.17578$。这是理想点探测模型的复算，参见 [[droste-1996-pdco-formalism]] 第 522 页式 (20)–(21) 和第 524 页图 7 的级联。

### 2026-12-28 数值核对范围

- [[multipolelm-illustrated-20261227]] 所列校验脚本将闭式与 multipoleLM 0.1.0、multipolePDM 0.1.2 各比较 819 个单线点。$P$ 的最大绝对差依次为 $9.99\times10^{-16}$、$2.36\times10^{-15}$。另按 4 条级联、5 组几何、点门和均匀方位平均两种方式核对 40 个 PDCO 算例，实谐波展开与 multipoleLM 的 $P$ 最大绝对差为 $3.33\times10^{-16}$。
- 为同时检验各次幂项和总电磁号，取 $I_i=1/2,1,\ldots,9$，$I_f=I_i-1,I_i,I_i+1$，保留同时允许偶极、四极的 51 对自旋。逐个取 $\lvert M\rvert$，非零时正负投影各半。固定方位角 $0.4$ 弧度，用 $\theta=17.5^\circ,52^\circ,90^\circ,132^\circ$，$\delta=-3,-0.5,0,0.5,3$，共 5860 组。在每组内分别相干叠加两种电磁组合的纯多极振幅，比较 $4\pi W_\parallel,4\pi W_\perp$ 与闭式的和差还原值，最大绝对差 $8.88\times10^{-16}$。E1+M2 是这里额外作的振幅检验，程序的混合输入为 M1+E2。

## Evidence Layers

- **Physical observable:** `P` describes the emitted photon and depends on transition multipolarity, mixing, parity, magnetic-substate population and emission angle.
- **Detector observable:** a Compton setup measures a count asymmetry `A`, not `P` directly.
- **Detector response:** the sensitivity `Q(Egamma)` maps the asymmetry to a polarization estimate, often through `P=A/Q` after the relevant geometry and convention are fixed.
- **Model/formalism:** angular-distribution coefficients, Rose-Brink mixing ratios, alignment widths and array coverage determine the expected `P(theta)`.

## Important Boundary

Jones 2002 gives `|P|=1` examples for special maximum-alignment and pure-transition cases. Those examples are calibration limits, not a universal property of ordinary in-beam transitions. Longfellow 2026 further shows that a polarization-asymmetry sign alone cannot generally identify electric versus magnetic character when mixing and Delta-J alternatives remain.

## Necessary Assumptions

- The reaction plane, quantization axis, detector azimuth convention and electric/magnetic sign convention must be defined.
- The alignment or magnetic-substate population used for `W(theta)` must be stated; a special calibration alignment cannot be silently transferred to another in-beam reaction.
- Detector response, accepted Compton angles and background treatment must be separated from the nuclear polarization model.

## Discriminating Observables

Physical `P(theta)`, count asymmetry `A` or `A0`, sensitivity `Q`, angular-distribution coefficients and independent DCO/ADO or mixing-ratio information are complementary observables. No single sign is a universal discriminator.

## Supporting Evidence

Jones 2002 supplies the P/A/Q definitions and calibration limits. Go 2024 demonstrates a response-and-likelihood path for a known polarized line. Longfellow 2026 connects angular distributions, Compton-plane asymmetry and in-beam tracking-array coverage.

## Counter-evidence and Competing Interpretations

Pure angular-distribution signs, a positive or negative asymmetry, or a high detector sensitivity can remain compatible with more than one multipolarity or mixing-ratio branch. Response and alignment uncertainties can therefore compete with a simple electric/magnetic reading.

## Our Current Position

Use linear polarization as an independent constraint whose physical meaning is calibrated and geometry-specific. Keep `P`, `A`, `Q`, `epsilon`, alignment and mixing-ratio assumptions separate until the source-level equations and conventions have been checked.

## Sources

- [[compton-polarimetry]]
- [[linear-polarization-asymmetry]]
- [[polarization-sensitivity]]
- [[experimental-asymmetry]]
- [[jones-2002-calibration-compton-polarimeters]]
- [[go-2024-demonstration-nuclear-gamma-ray-polarimetry-cdte]]
- [[longfellow-2026-gretina-energy-ordering-polarization]]

## Project Relation

This concept is the physical-P layer of [[gamma-ray-linear-polarization-in-nuclear-spectroscopy]]. It must remain separate from measured asymmetry, detector sensitivity, detection efficiency and angular-distribution alignment parameters.

## 相关研究与核验线索

- **角分布各向同性时的线偏振**　密度矩阵给出纯电、纯磁辐射的偏振差别。若母态有取向，混合项可使强度各向异性抵消，同时保留有限的线偏振。 [[tolhoek-cox-1953-oriented-nuclei-polarization|H. A. Tolhoek（1953）]]、[[green-1971-polarization-isotropic-angular-distributions|Linear polarization measurements on isotropic gamma-ray angular distributions]]
