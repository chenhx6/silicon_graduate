---
type: concept
title: "Feldman-Cousins unified confidence intervals with physical boundaries"
aliases: [feldman-cousins-unified-intervals, feldman-cousins-method, poisson-physical-boundary, unified-confidence-belt]
created: 2026-11-03
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
tags: [statistics, feldman-cousins, unified-approach, confidence-intervals, physical-boundary, poisson-process, upper-limits]
---

# Feldman-Cousins unified confidence intervals with physical boundaries

## Definition

In experimental nuclear and particle physics, measurements of small signals (such as rare isomer decays, faint candidate wobbling or chiral linking transitions, or search for neutrinoless double beta decay) frequently involve unknown parameters with an explicit physical boundary:
$$\mu \ge 0$$
where $\mu$ is the expected signal count, accompanied by a known or measured expected background $b \ge 0$.

For a known background mean $b$, the Feldman–Cousins (FC) construction uses a Neyman belt with a preselected likelihood-ratio ordering. Choosing a one-sided or central interval after looking at the data can lead to undercoverage.

$$
R(n\mid\mu)=\frac{P(n\mid\mu+b)}{P(n\mid\mu_{\mathrm{best}}+b)},\qquad
\mu_{\mathrm{best}}=\max(0,n-b).
$$

For each $\mu$, include outcomes in decreasing order of $R$ until the acceptance probability reaches at least the requested confidence level. Include all outcomes tied at the cutoff, as discussed in [[pdg-2025-statistics]] p. 38, note to Ref. [46]. Invert the accepted sets at the observed count. The lower endpoint is zero when the observation belongs to the acceptance set for $\mu=0$. Even a count above the background mean can satisfy this condition.

## Necessary Assumptions

1. **Background model**. The Poisson rows below use a known background mean. A finite sideband adds a sampling distribution. Include this in the joint model and check the resulting coverage for each relevant background.
2. **Poisson or Gaussian Likelihood**: The total count $n$ obeys a Poisson distribution with mean $\mu + b$, or an observable $x$ obeys a Gaussian distribution $x \sim \mathcal{N}(\mu, \sigma^2)$ with $\sigma$ known.
3. **Physical Non-negativity Constraint**: The parameter of interest satisfies $\mu \ge 0$.

## Discriminating Observables

For the specified model and a fully constructed belt, the probability that the interval includes the true signal is at least the nominal level. This statement concerns the whole interval. At $b=3$ and 90% confidence, $n=5$ still gives $[0,6.99]$. The lower endpoint is constrained to be nonnegative, although the measurement $n-b$ itself can be negative.

## Supporting Evidence

| Model | Observed values in order | Published 90% FC intervals in the same order | Locator |
| --- | --- | --- | --- |
| Poisson, $b=0$ | 0, 1, 2, 3 | $[0,2.44]$, $[0.11,4.36]$, $[0.53,5.91]$, $[1.10,7.42]$ | FC Table IV, PDG Table 40.3 |
| Poisson, $b=3$ | 0, 2, 5, 6 | $[0,1.08]$, $[0,3.04]$, $[0,6.99]$, $[0.15,8.47]$ | FC Table IV, Zhu Table 11.1, left column |
| Gaussian, known $\sigma=1$ | $-2.0$, $-1.5$, 0, 2.0 | $[0,0.40]$, $[0,0.56]$, $[0,1.64]$, $[0.58,3.64]$ | FC Table X, in units of $\sigma$ |

For zero events at zero background, the preselected 90% one-sided bound is 2.30 in PDG Table 40.2. The unified interval in Table 40.3 has upper endpoint 2.44.

## Counter-evidence and Competing Interpretations

1. **Downward fluctuations.** At $n=0$, changing $b$ from 0 to 3 changes the published 90% upper endpoint from 2.44 to 1.08. A strong downward fluctuation can produce a small upper endpoint even in an experiment with little sensitivity. Report the expected limit under background alone where relevant.
2. **Other orderings and priors.** Zhu, Table 11.1, gives 2.42 for the modified construction at $n=0,b=3$. With a constant prior on nonnegative signal and known $b$, $n=0$ gives a posterior proportional to $e^{-\mu}$, hence a 90% credible upper bound of 2.3026. Each number depends on the procedure.

## Our Current Position

**2026-12-18 复核。** 旧页混列了 0.95 和 1.08。二者都能复现，报告时需说明构造。固定 $b=3$、$n=0$、90% 水平时，有两步不同的处理。

1. [仓库计算器](../../system/scripts/analysis/feldman_cousins_unified_confidence_interval_calculator.py) 的 `calculate_poisson_fc_interval(0, 3, cl=0.90, mu_max=12)` 仅扫描当前本底。步长 0.005 时上端为 0.950。解析上，$R(7\mid\mu)=R(0\mid\mu)$ 给出 $\mu=7\exp(3/7-1)-3=0.953027$。在此点两侧，比零计数排序更靠前的集合由 1–6 变为 1–7，累积概率从约 0.875 跳到 0.932。代码逐项截断，并列点和有限扫描范围也要检查。
2. [Feldman 与 Cousins 原件](../../raw/papers/gpt/query/20261202-pado-one-sigma/feldman-cousins-arxiv.pdf) 第 8 页 §IV.A 说明，对断开的反演区间取外端点，并按本底扫描结果延长必要的区间，使固定观测下的上端随 $b$ 非增。作为交叉核算，解 $\sum_{k=1}^7 P(k\mid t)=0.90$ 的下降支得 $t=4.53194$，令 $t=8\exp(b/8-1)$ 即得跳变位置 $b\simeq3.45366$。其右侧未延长的上端趋近 $t-b\simeq1.078$。表 IV 第 37 页与朱永生印刷第 382 页表 11.1 左栏均列 1.08。引用刊表时按此列。旧 $n=6$ 泊松值及 $x=-1.5$ 高斯值也按表 IV、X 的显示精度修正。

PDG 与朱永生复述同一构造。脚本检查只覆盖上述算例，未作整个参数域的覆盖认证。

## Sources

- [[pdg-2025-statistics]] 第 28–33 页、表 40.2–40.3 及第 38 页 [46]。[[gamma-spectroscopy-counting-and-inference]] 对照无本底解析计算。
- FC 采用馆藏 arXiv:physics/9711021v2 第 7–8、37、40 页，SHA-256 为 be73bc5d702935aec2135ec5bb00be6a7113b9a17f2bed2b7753ad1ff9c42007，见[原归档清单](../../raw/papers/gpt/query/20261202-pado-one-sigma/manifest.json)。
- [[book-zhu-probability-statistics-in-physics]]: 朱永生, 《实验物理中的概率和统计（第二版）》, 科学出版社 (2006), 第11章 小信号测量的区间估计, 印刷第 377–382 页 / PDF 第 393–398 页，式 (11.2.1)–(11.2.4)、表 11.1。
- Feldman, G. J., Cousins, R. D., *Unified approach to the classical statistical analysis of small signals*, Phys. Rev. D 57, 3873 (1998).
- Roe, B. P., Woodroofe, M. B., *Setting confidence belts for bounded parameters*, Phys. Rev. D 60, 053009 (1999).
