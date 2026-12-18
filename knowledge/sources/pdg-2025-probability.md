---
type: source
title: "PDG 2025 第 39 章 Probability · 概率"
aliases: [PDG Probability 2025, PDG 概率, Cowan 概率论, RPP 2025 第39章]
created: 2026-12-18
updated: 2026-12-18
status: active
source_type: book-chapter
reading_depth: deep-read
title_original: "Probability"
authors: ["G. Cowan"]
booktitle: "Review of Particle Physics, 2025 update, Chapter 39"
publisher: "Particle Data Group"
year: 2025
pages: "1--9"
language: en
canonical_source: "https://pdg.lbl.gov/2025/reviews/rpp2025-rev-probability.pdf"
citation_key: cowan_2025_pdg-probability
raw_file: "raw/papers/gpt/query/20261218-pdg-probability-statistics/rpp2025-rev-probability.pdf"
raw_sha256: "5939e87442c37148f642b417f4df1ffcb8bece560d2b7032b523deed010268da"
raw_storage_status: archived-local
archive_required: true
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "第 1 页章号、题名、修订者与页脚的母本信息，页码采用章内编号。"
methods: [gamma-spectroscopy-counting-and-inference]
tags: [pdg, probability, multinomial, counting-statistics, covariance, propagation-of-errors]
---

# PDG 2025 第 39 章 · 概率

## Bibliographic Record

G. Cowan，*Probability*，2025 年 8 月修订。首页署 S. Navas 等（Particle Data Group），*Phys. Rev. D* **110**, 030001 (2024) 的 2025 更新版。页脚的 2025 年 12 月 1 日为 PDF 版面日期。定位按[章内 PDF](../../raw/papers/gpt/query/20261218-pdg-probability-statistics/rpp2025-rev-probability.pdf)页号。[馆藏清单](../../raw/papers/gpt/query/20261218-pdg-probability-statistics/manifest.json)同时登记第 40 章和勘误快照。

## Scope and Reading Depth

- **Covered scope**　通读第 1–9 页 §§39.1–39.4.8，核对表 39.1 各行、随机变量变换、协方差传播及高斯椭球的公式和原图。
- **Not covered**　参考文献仅作出处索引。文中提到的第 42 章随机数生成算法另有范围。

## Summary

一次试验是什么、哪些结果互斥、总次数是否已经固定，决定怎样计算符合计数的涨落。把实验量换成另一坐标时，须先认清手中对象是随机量的密度、离散概率还是用固定观测值写出的似然。相同的变量代换对三者有不同规则。

## Method and Design Logic

第 1 页从条件概率导出全概率与贝叶斯公式。第 2–4 页把一次观测推广到联合分布，先定义边缘、条件和协方差，再处理精确变换与局部近似。第 4–5 页用特征函数计算和的分布与累积量。第 5–9 页以典型分布展示这些关系，第 6 页用短时放射性衰变举例。第 40 章从这些给定参数的数据分布出发，讨论怎样反推参数。

## Key Results

| ID | 原文主张与适用条件 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | 给定门事件需要除以门的概率。逆向条件还需各候选的先验权重和归一化。 | model-result | direct | 第 1 页式 (39.1)–(39.5)，第 3 页式 (39.10)–(39.11) | single | medium |
| P2 | 离散累积分布包括右端点。期望线性，方差含交叉项。零相关允许非线性依赖。 | model-result | direct | 第 2–3 页式 (39.6)–(39.15) | single | medium |
| P3 | 连续密度按逆变换雅可比的绝对值加权，多对一时加总各可逆分支。离散情形加总原像概率。仅重标模型参数时直接代换。 | model-result | direct | 第 3–4 页式 (39.16)–(39.17) 及后两段 | single | medium |
| P4 | 传播矩阵 $U\simeq AVA^\mathsf{T}$ 对仿射函数精确。非线性显著与否取决于输入误差所跨的范围。 | model-result | direct | 第 4 页 §39.2.1，式 (39.18)–(39.19) | single | medium |
| P5 | 独立变量线性组合的特征函数是缩放后各特征函数的乘积。条件混合要先对条件变量平均，累积量由对数特征函数展开得到。 | model-result | direct | 第 4–5 页式 (39.20)–(39.26) | single | medium |
| P6 | 固定次数独立分类给出二项或多项计数。独立、稀有且总期望有限的二项极限为泊松。 | model-result | direct | 第 5–6 页 §§39.4.1–2，第 8 页表 39.1 | single | medium |
| P7 | 已知均值、正定协方差的联合高斯，中心化马氏距离平方服从对应维数的卡方分布。二维单位椭圆之外约有 61% 概率。 | model-result | direct | 第 6–7 页式 (39.28)–(39.30) 后的椭球段，第 8 页表 39.1 | single | medium |
| P8 | 正态样本均值用同一样本的标准差作学生化，服从 $t_{n-1}$。齐次泊松过程第 $k$ 个到达的等待时间服从 Gamma 分布。二项成功率的 Beta 先验与似然共轭。 | model-result | direct | 第 8–9 页式 (39.31)–(39.32)、§§39.4.7–8 | single | medium |

各行给出单一综述中的数学陈述。实验计数率、效率、串扰和取向均需从具体实验取得。下列恒等式核算检查条件及符号，不能为任何阵列提供独立标定。

## Analytical Reconstruction

### 从符合门到计数模型

给定门 $G$，观测另一条线 $A$ 的概率为 $P(A\cap G)/P(G)$。假设入选事例的来源 $h$ 互斥且完备，门内来源占比为

$$
P(h\mid G)=\frac{P(G\mid h)P(h)}{\sum_j P(G\mid j)P(j)}.
$$

因此即使目标线的过门效率很高，强污染线的产额仍可能使门内纯度很低。这个推断来自 P1，要用独立约束估计各项，不能互换过门效率与纯度。

设每个事例只归入一类，概率 $p_i$ 固定。表 39.1 给出 $\operatorname{Cov}(N_i,N_j\mid N)=Np_i(\delta_{ij}-p_j)$。加回总数涨落，按全协方差公式得到

$$
\operatorname{Cov}(N_i,N_j)=
\delta_{ij}p_i E[N]+p_i p_j\{\operatorname{Var}(N)-E[N]\}.
$$

固定 $N$ 时不同类负相关。泊松总数配合独立分类时，联合概率可因式分解为独立泊松项。单靠均值等于方差只能推出此式的非对角元为零。若一次级联给多个门或角组同时填数，互斥条件已失效。推导与 [[pdg-2025-statistics]] 第 7 页式 (40.17)–(40.18) 对读。

### 分布和参数的变换

若已有有符号混合比的连续概率密度 $f_\delta$，令 $u=\delta^2/(1+\delta^2)$。对 $0<u<1$，两个逆像为 $\pm d$，其中 $d=\sqrt{u/(1-u)}$。由 P3，

$$
f_u(u)=\frac{f_\delta(d)+f_\delta(-d)}{2\sqrt{u}(1-u)^{3/2}}.
$$

从指定的密度出发才有这个结果。若手中是 $L(\delta)$，改用 $\phi=\arctan\delta$ 时直接算 $L(\tan\phi)$。对给定 $u$ 做剖面可在允许的正负支上取较大似然，积分后验则按原来的概率测度加总。$u'(0)=0$，在 $\delta=0$ 附近一阶传播可能给出零宽度，即使 $u$ 仍随机。见 P3–P4 与第 40 章第 5、11、13 页。

### 分布选用与原文限定

- 第 6 页的衰变例可写成固定母核数 $N_0$、独立衰变概率 $p=1-e^{-t/\tau}$。短时才有 $p\simeq t/\tau$。第 9 页的 Gamma 等待时间使用**率** $\lambda$，均值 $k/\lambda$，同率独立指数等待时间相加才直接给出该特例。母核耗尽或存在探测死时间时，先核对过程模型。
- 第 7 页 §39.4.4 的对数正态适合正乘法因子，但上界无穷。探测效率本身受 $[0,1]$ 限制，若有固定试验数可用二项似然。独立试验中 $r$ 次成功会把 $\mathrm{Beta}(a,b)$ 更新为 $\mathrm{Beta}(a+r,b+N-r)$。校正、扣底或加权后的面积需要另建测量模型。
- 第 3 页分位数变换对严格递增变换保留分位序。连续严格递减时改取互补分位，如 $\tau=1/\lambda$ 的上端来自 $\lambda$ 的下端。离散情形按累积概率和端点定义处理。
- 第 7 页 §39.4.5 的二次型按前一节读作中心化变量，直接用非零均值向量会得到非中心项。卡方量相加的自由度相加规则需独立性或等效条件。反例是把同一个 $\chi^2_1$ 量加两次，方差为 8，$\chi^2_2$ 的方差为 4。此处为本库条件核对。

## Competing Interpretations and Limitations

短时放射性计数可能受公共触发、活时间和堆积影响。多项负相关、泊松分拆的独立性、共用事例导致的正相关都可能出现。要决定符号需检查填谱代码与事件编号。中心极限定理也要求合适的独立性、方差和极限条件，无法凭直方图形状推定尾概率。

## Knowledge Impact and Learning Decision

2026-12-18　P3–P7 限定了 [[experimental-statistics-and-dual-root-determination]] 的一阶传播和多解处理。[[book-zhu-probability-statistics-in-physics]] 印刷第 272–273 页图 8.7、式 (8.6.26) 也给出二维椭圆概率。将上述区别接入 [[gamma-spectroscopy-counting-and-inference]]，用于选择事件单位和解释联合区间。

## Agent self-audit triage

- P0: none identified
- **P1**　P3–P4 的分支求和已用 $u$ 的逆像和导数复核。上机时核对输入究竟是密度、似然还是置信集，防止给似然误乘雅可比。P6–P7 已与表 39.1 及二维解析积分交叉核对，复用时核查互斥性、共享事件与协方差秩。
- **P2/P3**　查对修订月、页脚、PDF 页数、哈希与章节入口。

## Extracted Pages

- [[gamma-spectroscopy-counting-and-inference]] 的符合门、相减、共同分母、混合比和二维椭圆算例。
