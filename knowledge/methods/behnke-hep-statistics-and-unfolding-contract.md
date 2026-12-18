---
type: method
title: "Olaf Behnke 高能与实验核物理统计推断、Feldman-Cousins 与反褶积展开方法合同"
aliases: [Behnke-HEP-statistics-contract, Demortier-interval-contract, Blobel-unfolding-contract]
created: 2026-11-04
updated: 2026-12-18
status: active
review_status: unreviewed
method_type: statistics-method-contract
tags: [behnke, experimental-statistics, feldman-cousins, unfolding, blobels-unfolding, svd-regularization, systematic-uncertainties, profile-likelihood]
topics: [experimental-statistics, feldman-cousins, unfolding, systematic-uncertainties, hypothesis-testing]
sources: [book-behnke-data-analysis-hep, book-bonamente-statistics-scientific-data, book-zhu-probability-statistics-in-physics]
---

# Olaf Behnke 高能与实验核物理统计推断、Feldman-Cousins 与反褶积展开方法合同

## Purpose

用 Behnke 等编的统计教材讨论控制样本、弱峰检验和反褶积。章内印刷页与馆藏 PDF 的偏移随章节变化，具体引用见 [[book-behnke-data-analysis-hep]]。

## Inputs and Assumptions

1. 预先给出信号与本底模型、选门和搜索范围，并定义何种数据更不利于待检验假设。
2. 响应 $R_{ij}$ 表示真实第 $j$ 箱的事件被记入第 $i$ 箱的概率。拟合观测均值 $\nu=R\mu+\beta$ 时，效率损失、箱间迁移和本底 $\beta$ 必须与原始计数定义相符。
3. 共同系统量用共享参数及联合标定约束，或用带交叉项的协方差。直接相加方差分量要求相应误差不相关。

## What It Can Establish

1. **有限计数区间**　按指定概率模型和似然比排序构造 Neyman 带。离散下可过覆盖，边界上的下端可为零。侧窗的有限精度需纳入重复实验。参见 [[feldman-cousins-unified-confidence-intervals-with-physical-boundaries]]。
2. **展开与正则化**　对已白化的线性问题，最小化 $\lVert Ax-y\rVert^2+\tau\lVert Lx\rVert^2$。若逆存在，令 $A^\#=(A^\mathsf T A+\tau L^\mathsf T L)^{-1}A^\mathsf T$。当 $E[y]=Ax$ 时，$E[\hat x]-x=(A^\# A-I)x$。标准的 $s_i^2/(s_i^2+\tau)$ 滤波因子适用于 $L=I$ 的普通奇异值分解。一般导数惩罚要保留 $L$。见原书 §6.3.1.1 印刷第 203 页、PDF 第 238 页式 (6.33)–(6.35)。
3. **联合检验**　比较两个门设置时，变化量的方差为 $V_1+V_2-2\operatorname{Cov}(Y_1,Y_2)$。若设定间共享事例，须估计交叉项。只有特殊的协方差关系才会化为方差差的绝对值。见 [[pdg-2025-probability]] 式 (39.13)–(39.19)。

## What It Cannot Establish Alone

- 只用正则化后的平滑曲线难以判断窄结构。检验给定的本征谱模型时，可以将预测按响应折叠后和原始计数拟合，检验响应变化及偏差。见 [[pdg-2025-statistics]] 第 14 页式 (40.44)–(40.45)。
- 扫描范围和窗口相关性影响全局显著性。见 [[gamma-spectroscopy-counting-and-inference]] 的侧窗算例。
- 2026-12-18 回读教材式 (6.35)，修正了旧页“正则化无偏反演”和固定局部到全局显著性折算。对实际探测器仍需独立响应验证。

## Sources

- [[book-behnke-data-analysis-hep]]：Chapters 3, 4, 6, 8 (印刷 pp. 75–152, 187–232, 263–296 / PDF pp. 75–152, 187–232, 263–296).
- G. J. Feldman & R. D. Cousins, Phys. Rev. D 57, 3873 (1998).
- V. Blobel, *Unfolding methods in high-energy physics experiments*, DESY 84-118 (1984).
- [[book-bonamente-statistics-scientific-data]]：科学数据统计与分析.
- [[book-zhu-probability-statistics-in-physics]]：实验物理中的概率和统计.
- [[advanced-statistical-inference-feldman-cousins-and-mcmc]]：现代实验统计与 Feldman-Cousins 实战.

## 相关研究与核验线索

- **参照材料的独立性**　瞬发 γ 活化分析用多种参照材料核对元素含量。估计系统误差时须区分认证值和同一实验室用另一种方法取得的值。 [[anderson-et-al-1979-prompt-gamma-activation|D. L. Anderson（1979）]]
