---
type: concept
title: "DCO multipole mixing ratio double-root arbitration and profile likelihood"
aliases: [dco-double-root-arbitration, multipole-mixing-ratio-dual-roots, delta-profile-likelihood, weisskopf-ceiling-arbitration]
created: 2026-11-03
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
tags: [in-beam-spectroscopy, dco-ratio, multipole-mixing-ratio, double-root-problem, linear-polarization, internal-conversion, weisskopf-limit, profile-likelihood, error-propagation]
---

# DCO multipole mixing ratio double-root arbitration and profile likelihood

## Definition

### Definition and Mathematical Origin of Double Roots

For a mixed M1 and E2 transition, let $\delta$ be the signed E2/M1 amplitude ratio. Fix the spin sequence, stretched E2 gate, alignment, geometry and phase convention. If both angular yields are quadratics in $\delta$ divided by $1+\delta^2$, their ratio is

$$R_{\text{DCO}}(\delta) = \frac{W(\theta_1, \theta_2; \delta)}{W(\theta_2, \theta_1; \delta)} = \frac{A_0 + A_1 \delta + A_2 \delta^2}{B_0 + B_1 \delta + B_2 \delta^2}$$

Equating $R_{\text{DCO}}(\delta) = R_{\text{exp}}$ yields a quadratic algebraic equation:
$$c_2 \delta^2 + c_1 \delta + c_0 = 0$$
with coefficients
$$c_2 = A_2 - R_{\text{exp}} B_2, \quad c_1 = A_1 - R_{\text{exp}} B_1, \quad c_0 = A_0 - R_{\text{exp}} B_0$$

For $c_2\ne 0$ and $\Delta=c_1^2-4c_2c_0>0$, the two candidates are
$$\delta_1 = \frac{-c_1 - \sqrt{\Delta}}{2 c_2}, \quad \delta_2 = \frac{-c_1 + \sqrt{\Delta}}{2 c_2}$$
Retain only candidates with a defined original ratio. A vanishing discriminant gives a repeated root. If $c_2=0$, solve the remaining equation and check the pure higher multipole limit separately. The sign and size of the roots depend on the coefficients.

## Additional observables

### 1. Compton linear polarization

Evaluate $P(\delta)$ in the same geometry, alignment and phase convention as the angular measurement. The predicted signs and the separation must be calculated for each branch. For a fixed positive-definite joint Gaussian covariance $V$, use

$$
r=\begin{pmatrix}R_{\mathrm{DCO}}(\delta)-R_{\mathrm{obs}}\\ P(\delta)-P_{\mathrm{obs}}\end{pmatrix},
\qquad \chi^2=r^\mathsf T V^{-1}r .
$$

Shared events and calibration data can correlate the terms. Profile the common nuisance parameters together. At the true parameter the residuals still fluctuate. See [[pdg-2025-statistics]] Eqs. (40.21), (40.40)–(40.41).

### 2. Internal Conversion Coefficient ($\alpha_K$) Arbitration
From BrIcc theoretical conversion coefficients:
$$\alpha_K(\delta) = \frac{\alpha_K(M1) + \delta^2 \alpha_K(E2)}{1 + \delta^2}$$
The expression depends on $\delta^2$. Two opposite signs with equal magnitude give identical predictions. Account for electron and photon efficiencies, contamination and common normalization.

### 3. Lifetime and branching

For a total branch fraction $f$ including conversion and a level mean life $\tau$, the photon rate is $f/[\tau(1+\alpha_{\mathrm{tot}})]$. Multiply by $1/(1+\delta^2)$ and $\delta^2/(1+\delta^2)$ for the M1 and E2 photon rates. Specify the transition direction and the reference unit when converting strengths. A Weisskopf estimate supplies a scale. Applying a hard veto requires separate evidence. See [[nndc-e2-weisskopf-direction-and-lifetime-ratio]].

### 4. Likelihood-ratio calibration

For each candidate region $B$, compare its best fit with the best fit on the full physical domain. Calibrate this statistic under $B$ with the same branch search and nuisance treatment. A pointwise regular profile interval and the gap between two fitted minima involve different reference distributions. See [[pdg-2025-statistics]] pp. 17–19 and 29–30, and the two-prediction counterexample in [[gamma-spectroscopy-counting-and-inference]].

## Necessary Assumptions

Specify the gate transition, admissible spins, phase convention, attenuation and angular response. Verify that the denominator is nonzero and the measured quantities retain a calibrated joint error model.

## Discriminating Observables

For each branch compare the predicted polarization, higher angular terms and conversion coefficient with data. Check the fit of the preferred branch itself. A large gap can arise with both fits poor.

## Supporting Evidence

[[chakraborty-2022-cs129-mixing-ratio-branches]] Table I and Fig. 4 show separate angular-distribution and DCO ambiguities for the 668 and 692 keV lines in ¹²⁹Cs. The angular-distribution analysis uses a fixed alignment width.

## Counter-evidence and Competing Interpretations

In [[huang-2021-mo92-angular-distribution-two-solutions]] PDF p. 7, the measured 244 keV angular distribution permits a second solution even though earlier work favors the smaller magnitude. The paper uses its own E1/M2 convention. This example demonstrates ambiguity in angular distributions under another multipolarity assignment.

## Our Current Position

2026-12-18　旧页将 ¹³⁵Pr 728 keV、¹³⁴Pr 422 keV 的[程序预设](../../system/scripts/analysis/double_root_dco_polarization_statistical_arbitrator.py)作为实测基准，并把两支差值映射成 100% 置信度。预设参数只用于演示。实测引用需回原始谱学记录。PDG 表 40.1 的阈值以正则目标参数的似然比为对象。旧页的固定排根规则和固定 W.u. 上限都缺少相应的抽样校准或独立物理约束。

## Sources

- [[pdg-2025-probability]] 式 (39.13)–(39.19) 和 [[pdg-2025-statistics]] 式 (40.50)–(40.51)。
- [[book-zhu-probability-statistics-in-physics]] 印刷第 395–396 页，受约束空间相对全空间的似然比。
- [[chakraborty-2022-cs129-mixing-ratio-branches]] 印刷第 146–147 页，式 (4)–(9)、表 I 与图 4。

## 相关研究与核验线索

- **¹²⁹Cs 的角分布与方向关联双根**　对旧数据固定取向宽度重拟合后，部分跃迁在方向关联比曲线上仍有两个交点，须保留两支解及取向假设。 [[chakraborty-2022-cs129-mixing-ratio-branches|S. Chakraborty（2022）]]
