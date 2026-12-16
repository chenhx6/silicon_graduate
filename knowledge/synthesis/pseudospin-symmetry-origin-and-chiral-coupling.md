---
type: synthesis
title: "原子核赝自旋对称性微观相对论起源及其与手征/八极前沿耦合专题"
aliases: [赝自旋对称性专题, pseudospin-symmetry-and-chiral-coupling, 赝自旋微观机制]
created: 2026-11-07
updated: 2026-12-17
status: active
review_status: unreviewed
scope: relativistic-pseudospin-symmetry-and-exotic-band-couplings
confidence: medium
previous_confidence: high
sources: [liang-2016-pseudospin-symmetry-review, guo-2020-pseudospin-chiral-quartet-131ba, continuation-g21-wang-2020-prc102-131ba-pseudospin-octupole, qiang-2019-high-spin-130-131ba-87zr, timar-2007-high-spin-105ag-chiral-search, wang-2020-recent-progress-multiple-chiral-doublets, ding-2012-phd-thesis-127-128i-high-spin]
tags: [pseudospin, pss, relativistic-mean-field, chirality, octupole, pcq]
---

# 原子核赝自旋对称性微观相对论起源及其与手征/八极前沿耦合专题

## Question and Scope

$^{131}\mathrm{Ba}$ 的四条近简并正宇称带 D3–D6，能否解释为两对分别含有不同赝自旋组分的手征伙伴带？**对这一特定四重带解释的置信度为中**。带间连接和相对强度支持共同讨论这四条带，但能量次序随自旋改变，跃迁也未选出唯一配对。D7、D8 是另两条负宇称带。D7 到四条正宇称带的 $E1$ 衰变，为检验八极关联提供了独立于能量简并的信息。带号沿用 [[131ba-positive-parity-pseudospin-chiral-quartet]]。

## Evidence Matrix

| 证据层次 | 原件定位与结果 | 科学判断及适用范围 |
| --- | --- | --- |
| 实验能级与连接 | [[guo-2020-pseudospin-chiral-quartet-131ba]] 刊版第 2–3 页第 2 节、图 1–3。双门符合谱支持新建 D4、D8 及延伸 D3、D5–D7。549 keV 的 D6 到 D3 和 715、721 keV 的 D8 到 D7 跃迁，其 $R_{\mathrm{ac}}$ 支持 $M1/E2$ 混合指认。 | **高**，限于论文所列带与连接。多极性来自角关联和角分布分析，图 1 括号中的自旋宇称仍为暂定。 |
| 能量、顺排与分支 | Guo 等第 3–4 页第 3.1 节、图 4。D3–D6 两两有连接，D4–D6 的排序随自旋变化。顺排约为 $8$–$10\,\hbar$，四带的 $B(M1)/B(E2)$ 大体相近，部分点误差较大。 | **中**，支持作者的 $\pi h_{11/2}(g_{7/2},d_{5/2})\otimes\nu h_{11/2}$ 组态族。顺排依赖参考转子。多数带内混合比取自角分布，少数弱线采用 $\delta=-0.2(1)$。 |
| 跨宇称相对强度 | Guo 等第 3–5 页、图 1、5。D7 超过一半的强度经 $E1$ 馈入 D3–D6。图 5 分别取 D7 的 $25/2^-$ 和 $27/2^-$ 初态，各组 $B(E1)$ 除以本组几何均值。 | **高**，限于图 1 的连接与图 5 所列相对量的定义。组内共同的寿命因子相消，归一化使各点的误差相关。本文未报告这些态的寿命和绝对跃迁强度。 |
| 手征几何与轨道占据 | [[continuation-g21-wang-2020-prc102-131ba-pseudospin-octupole]] 刊页 024313-4 至 024313-5，图 4–8。作者计算角动量取向分布，并在 $I=31/2$ 比较质子占据和单粒子成分。 | **中**，限于反射不对称三轴粒子–转子模型（RAT-PRM）的 D3/D4、D5/D6 配对。D3/D4 以 $g_{7/2}$ 成分为主，D5/D6 有较强的 $g_{7/2}$ 与 $d_{5/2}$ 混合。 |

## Synthesis

### 单粒子赝自旋的相对论条件

1969 年，Hecht 与 Adler 以及 Arima 等分别用赝自旋解释 $(n,l,j=l+1/2)$ 与 $(n-1,l+2,j=l+3/2)$ 轨道的近简并。取 $\tilde n=n-1$、$\tilde l=l+1$，两者有 $j=\tilde l\pm1/2$。例如 $2d_{5/2}$ 与 $1g_{7/2}$ 共享 $\tilde l=3$。这一分类描述单粒子伙伴，具体能隙随核势和占据而变。见 [[liang-2016-pseudospin-symmetry-review]]，arXiv:1606.08570v1 第 1 页图 1 及引言。

沿用 Liang 第 4–5 页式 (1)、(4)–(13) 的球对称局域 Dirac 平均场记号。$G$ 是上分量，$F$ 是下分量，$\epsilon$ 含静质量 $M$。令 $\Sigma=S+V$、$\Delta=V-S$，其中 $S$ 为标量势，$V$ 为矢量势的时间分量。在 $\hbar=c=1$ 下，

$$
H=\boldsymbol{\alpha}\cdot\mathbf p+\beta(M+S)+V,\qquad
M_-(r)=\epsilon-M-\Sigma(r).
$$

对 $j=l\pm1/2$ 取 $\kappa=\mp(j+1/2)$。例如 $2d_{5/2}$ 与 $1g_{7/2}$ 分别取 $-3$ 和 $4$，下分量方程的赝离心因子均为 $\kappa(\kappa-1)=\tilde l(\tilde l+1)=12$。在 $M_-\ne0$ 处，式 (13b) 中对 $\kappa$ 呈线性依赖的赝自旋–轨道项为

$$
V_{\mathrm{PSO}}(r)
=-\frac{1}{M_-^2(r)}\frac{dM_-(r)}{dr}\frac{\kappa}{r}
=\frac{1}{M_-^2(r)}\frac{d\Sigma(r)}{dr}\frac{\kappa}{r}.
$$

**在该哈密顿量内，形式条件的置信度为高。** 式 (12) 的 $d\Sigma/dr=0$ 给出精确赝自旋 $SU(2)$ 极限，按同一相位约定，伙伴态满足 $F_a(r)=F_b(r)$（第 7 页式 (34)–(37)）。式 (9) 的 $d\Delta/dr=0$ 对应普通自旋对称性。若两势在无穷远处趋零，常数 $\Sigma$ 只能取零。Liang 在式 (12) 下指出，这一极限在所讨论的核势中无法束缚核子。实际核的近似程度要看劈裂和波函数，不能从势深大致相消推出形变轨道斜率处处相同。

### 从单粒子伙伴到四条转动带

Guo 等第 4 页第 3.1 节提出，若赝自旋伙伴间的能量差与手征劈裂量级相近，四带的能量就可能交错。第 5 页第 3.2 节的计算再现了 D4 与 D5 在 $I\approx27/2$ 附近的交叉。Y. P. Wang 等补充了取向概率图。按其图 4，D3/D4 在 $I=29/2$ 呈现手征振动特征，到 $35/2$ 出现静态手征特征，至 $41/2$ 趋向主轴转动。图 5 中 D5/D6 的对应自旋为 $29/2$、$31/2$ 和 $33/2$。这些自旋标记的是模型图中的代表态，实验没有逐态测出左右手取向。

## Counter-evidence

- **旋称与组态混合。** Guo 等第 4 页指出，把 D5、D6 当作同一 $g_{7/2}$ 质子组态的两个旋称分支，会预期带间 $\Delta I=1$ 跃迁强于带内，观测的强弱次序相反。另一种解释是同一组态上的两对手征带。作者排除它依赖计算占据的差别，交叉附近的多态混合仍需检验。
- **模型低估了馈入 D5 的强度。** Guo 等第 5 页图 5 中，$25/2^-\to23/2^+$ 和 $27/2^-\to25/2^+$ 两组相对 $B(E1)$ 都出现这一偏差。作者讨论了 D5 与 D6 接近及与 D4 交叉时混合振幅的敏感性。相对分支已能约束不同组分间的干涉。
- **跨核检验。** [[timar-2007-high-spin-105ag-chiral-search]] 刊页 024307-9 图 6 中，$^{105}\mathrm{Ag}$ 的 D、G 带相差约 70 keV，强度比在误差内相容，作者仍保留中子 $g_{7/2}$ 与 $d_{5/2}$ 组态混合的解释。[[wang-2020-recent-progress-multiple-chiral-doublets]] 的 arXiv:2009.02864v1 第 6 页第 5 节转述文献 [74] 的三带计算，按能量从低到高，第一、二带被解释为赝自旋伙伴，第二、三带被解释为手征伙伴。这是模型对三带的解释，不能据此指定 $^{131,133}\mathrm{Ce}$ 的四带或通用电磁选择定则。

## Model Dependence

两篇 $^{131}\mathrm{Ba}$ 论文采用的八极参数和比较量不同。Guo 等第 5 页暂取 $\beta_3=0.05$，图 5 比较同一初态向四条带的相对 $B(E1)$。Y. P. Wang 等刊页 024313-2 第 III 节取组态限定 PC-PK1 的 $\beta_2=0.22$、$\gamma=27.1^\circ$，用能谱调节转动惯量尺度和核芯宇称劈裂。刊页 024313-3 图 3 用 $I=29/2,31/2$ 的 D7 到 D3 的 $B(E1)$ 与 D7 带内 $B(E2)$ 之比选取 $\beta_3=0.02$。作者报告在此附近改变 $\beta_3$ 约 10% 会使 $B(E1)$ 改变约 20%。两点定标没有检验 Guo 图 5 中馈入 D5 的分支。

图 3 的数据引自该文第 6 页文献 [16]，即 Guo 等。[[qiang-2019-high-spin-130-131ba-87zr]] 印刷页 68–69、75 讨论同一 GALILEO 实验谱系的带 3–8。学位论文、刊文与后续模型比较只提供一条实验数据链。$E1$ 连接与八极关联相容，单靠这种相容性无法判定稳定反射不对称形状，也无法确定赝自旋破缺与八极增强间的因果方向。

## Confidence Notes

页首 `confidence` 限定于 **$^{131}\mathrm{Ba}$ 的赝自旋–手征四重带候选解释**。对这一解释取中，依据是组态、顺排、交叉和部分跃迁趋势相互支持，同时配对有歧义、D5 存在偏差且绝对强度约束不足。对“赝自旋破缺普遍增强八极关联”的判断为低。Guo 等第 2、5 页的轨道指认给出了另一种解释。$\pi d_{5/2}$ 与 $\pi g_{7/2}$ 是同宇称赝自旋伙伴，而 $\pi d_{5/2}$ 与 $\pi h_{11/2}$ 才满足八极耦合有利的 $\Delta l=\Delta j=3$ 条件。两种关联共享 $d_{5/2}$ 成分就可能同时出现。现有计算未单独改变赝自旋劈裂来检验因果关系。

## Limitations and Missing Evidence

1. 对 D3–D6 的共同自旋区间，结合寿命、分支和混合比，传播共用归一化及弱线假设的误差，比较绝对 $B(M1)$、$B(E2)$ 和全部可测带间分支。若简单组态混合在相同误差内同样符合，降低对特定手征配对的置信度。
2. 固定由 D7 到 D3 定标的参数，预测未参与定标的 D5 馈入和其余跨宇称支路。若偏差持续，应修正混合振幅或跃迁算符。若还能同时描述独立的绝对 $E1$、$E3$ 强度和伙伴带电磁矩阵元，可加强本核的关联解释。
3. 跨核推广需在可比组态下分别改变赝自旋劈裂、八极耦合和配对，给出邻核可区分的跃迁预言，并用独立数据检验。若只改变普通组态混合就能产生同样趋势，普遍因果机制仍缺支持。

## Sources

- [[liang-2016-pseudospin-symmetry-review]] 给出单粒子判据。[[ding-2012-phd-thesis-127-128i-high-spin]] 印刷页 63–65 表 5.2、图 5.7 讨论 $^{127}\mathrm{I}$ 低位 $5/2^+$、$7/2^+$ 态的浅势阱，仅作形变和组态依赖的对照。
- [[guo-2020-pseudospin-chiral-quartet-131ba]] 与 [[continuation-g21-wang-2020-prc102-131ba-pseudospin-octupole]] 分别给出实验带号和模型配对。[[pseudospin-chiral-quartet-bands]] 说明同宇称四重带与手征–宇称四重带的区别。

## Evolution Log

2026-12-17，Codex 复核。按 Liang 式 (9)、(11)–(13) 修正旧稿下分量方程中混用的势导数。依据 Guo 图 4、5 和 Y. P. Wang 图 3–8，将原稿的确定配对及跨核因果推断收窄到本核的候选解释。这一候选解释维持中等置信度，跨核机制仍待独立检验。
