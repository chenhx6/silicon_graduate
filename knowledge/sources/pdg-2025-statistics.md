---
type: source
title: "PDG 2025 第 40 章 Statistics · 统计"
aliases: [PDG Statistics 2025, PDG 统计, Cowan Lista Statistics, RPP 2025 第40章]
created: 2026-12-18
updated: 2026-12-18
status: active
source_type: book-chapter
reading_depth: deep-read
title_original: "Statistics"
authors: ["G. Cowan", "L. Lista"]
booktitle: "Review of Particle Physics, 2025 update, Chapter 40"
publisher: "Particle Data Group"
year: 2025
pages: "1--39"
language: en
canonical_source: "https://pdg.lbl.gov/2025/reviews/rpp2025-rev-statistics.pdf"
citation_key: cowan_2025_pdg-statistics
raw_file: "raw/papers/gpt/query/20261202-pado-one-sigma/pdg-statistics.pdf"
raw_sha256: "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0"
raw_storage_status: archived-local
archive_required: true
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "核对章首页作者、题名、修订月、页脚和 PDG 官方逐字节相同的 2025 版本，采用章内页码。"
methods: [gamma-spectroscopy-counting-and-inference]
tags: [pdg, nuclear-spectroscopy, statistics, profile-likelihood, coverage, unfolding, discovery-significance]
---

# PDG 2025 第 40 章 · 统计

## Bibliographic Record

G. Cowan、L. Lista，*Statistics*，2025 年 6 月修订。S. Navas 等（Particle Data Group），*Phys. Rev. D* **110**, 030001 (2024) 的 2025 更新版。页脚为 2025 年 12 月 1 日。章内页码与[本地 PDF](../../raw/papers/gpt/query/20261202-pado-one-sigma/pdg-statistics.pdf)一致。2026-12-18 核对官网文件与 12 月 2 日馆藏字节相同，见[两章清单](../../raw/papers/gpt/query/20261218-pdg-probability-statistics/manifest.json)。

## Scope and Reading Depth

- **Covered scope**　核过第 1 页目录，通读第 2–36 页 §§40.1–40.5，回看图 40.1–40.4、表 40.1–40.3 和关键公式，核对第 37–39 页引文及 [46] 的并列排序说明。
- **Not covered**　按问题回读文献 [11]、[28]、[37]、[46] 的相关位置。其余引文仅用于追溯，实验应用均需另给事件和响应信息。

## Paper Question and Scientific Motivation

第 2 页区分从样本估计参数、检验模型及给出区间的目的。第 25 页强调小样本下不同报告目的可能需要不同区间。第 34–36 页进一步区分预期灵敏度和一次实验的实际结果。

## Summary

从测量机制写出数据给定参数的分布，固定数据后得到似然。拟合目标、检验统计量和给它赋予尾概率的抽样分布分三步确定。例如，同一次极大化可给出峰面积、相对饱和模型的拟合优度、与零峰模型比较的发现统计量。后两者的分母和参照分布各有定义。一个拟合收敛标志无法同时回答这几个问题。

## Key Results

| ID | 原文结论与条件 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | 似然以数据为给定值。偏倚取重复实验期望，均方误差为方差加偏倚平方。MLE 的信息矩阵近似要求正则、大样本。 | model-result | direct | 第 2–5 页式 (40.1)–(40.14)，第 6 页图 40.1 | single | medium |
| S2 | 总数由参数控制时扩展似然包含总数项。固定总数的互斥分箱用多项分布，独立泊松分箱保留率信息。零计数箱对泊松偏差贡献 $2\mu_i$。 | model-result | direct | 第 6–8 页式 (40.15)–(40.19) | single | medium |
| S3 | 已知固定协方差时高斯拟合化为广义最小二乘。设计矩阵须满列秩。独立的等式约束可减少有效参数维数。 | model-result | direct | 第 8–10 页式 (40.20)–(40.35) | single | medium |
| S4 | 常数先验依赖坐标。Jeffreys 先验来自 Fisher 信息。贝叶斯因子比较边缘似然，需指定模型内部参数的归一化先验。 | model-result | direct | 第 10–12 页式 (40.36)–(40.39)，第 24–25 页式 (40.64)–(40.68) | single | medium |
| S5 | 独立控制样本进入联合似然。剖面在固定目标参数时对干扰参数寻优。贝叶斯边缘化对联合后验积分。 | model-result | direct | 第 12–13 页式 (40.40)–(40.43)，第 17–19 页式 (40.50)–(40.53) | single | medium |
| S6 | 形如 $\nu=R\mu+\beta$ 的响应可折叠预测后比较原始谱。反演时正则化降低方差也可引入偏差，合并多谱需要跨谱相关。 | author-interpretation | direct | 第 13–15 页 §40.2.7，式 (40.44)–(40.45) | single | medium |
| S7 | Neyman–Pearson 最优性针对两个简单假设。检验大小限制第一类错误，功效针对指定备择。给定零假设和排序才能计算观测尾概率。 | model-result | direct | 第 15–17 页式 (40.46)–(40.49) | single | medium |
| S8 | 浮动峰位在无峰假设下失去定义。全域检验须涵盖实际搜索范围，上穿次数可在特定条件下近似试验效应。 | author-interpretation | direct | 第 19–20 页 §40.3.2.2，式 (40.54)–(40.56) | single | medium |
| S9 | 拟合优度要报告自由度。经验分布检验可保留未分箱信息，Anderson–Darling 权重增强对尾部的敏感性。 | model-result | direct | 第 20–24 页式 (40.57)–(40.63)，图 40.2–40.3 | single | medium |
| S10 | 可信区间积分后验，最高后验密度区可断开且依赖坐标。频率学区间反演一族检验，覆盖指固定真值下重复构造的性质。 | model-result | direct | 第 25–29 页式 (40.69)–(40.77)，图 40.4 | single | medium |
| S11 | 剖面似然比渐近卡方阈值取决于联合检验的目标参数维数。以条件拟合值替代真实干扰参数作校准可能过盖或漏盖。 | model-result | direct | 第 17–18 页式 (40.50)–(40.51)，第 29–30 页式 (40.78)–(40.80)、表 40.1 | single | medium |
| S12 | 无本底泊松单侧界与似然比排序统一区间覆盖的对象不同。按数据临时切换报告规则可能漏盖。低灵敏度排除要结合本底假设下的预期上限。 | author-interpretation | direct | 第 30–34 页式 (40.81a,b)–(40.82)、表 40.2–40.3，第 38 页 [46] | single | medium |
| S13 | 发现灵敏度、上限分布和测率精度随设计而变。Asimov 期望计数给出中位发现显著性的近似，观测值还会涨落。 | model-result | direct | 第 34–36 页 §40.5，式 (40.84)–(40.89) | single | medium |

每行按单一方法综述记录。第 40 章与第 39 章共享作者。文献 [11]、[28]、[37]、[46] 是论述的上游来源，重复出现不增加独立实验数。置信度针对条件化方法的使用，未估计具体谱的系统误差。

## Method and Design Logic

1. **确定抽样单位。** 对独立的单事例变量可用未分箱乘积。若总数也含信息，再乘总数分布。对 $K$ 个箱拟合 $m$ 个可识别参数，正则渐近下，独立泊松拟合优度常取 $K-m$ 个自由度，固定总数多项拟合取 $K-1-m$ 个，后者的 $m$ 只计形状参数。若泊松模型另有一个自由归一化，两种计数相符。第 7–9、21 页。
2. **共同标定只用一次。** 给定参数后独立的主、辅样本可相乘。做固定真值的覆盖检验时，每次重复都生成主、辅数据并重新拟合。若每次从先验重抽干扰参数，得到的是对该分布平均的性能。第 12–13、18、29 页。
3. **选择检验。** 图 40.2 的右尾用于拟合优度，图 40.3 说明相同约化卡方随自由度改变含义。若用同一批数据估计分布参数，校准经验分布统计量时也要重做估计。第 20–24 页的数据条件决定可否直接查表。
4. **确定报告对象。** 图 40.4 沿固定参数水平截取接受域，沿实测值竖向反演。第 32 页 $CL_s=p_\mu/(1-p_b)$ 用同一连续统计量及该文尾向约定，离散情形要另定并列排序。第 33 页的统一带可以排除零，同时仍达不到预设的发现标准。
5. **匹配实验目标。** 若 $s,b$ 为已知期望且 $b>0$，中位发现显著性近似为 $\sqrt{2[(s+b)\ln(1+s/b)-s]}$，在 $s\ll b$ 时近似 $s/\sqrt b$。测量名义强度的相对统计精度对应 $\sqrt{s+b}/s$。有限侧窗或效率误差改变上述目标函数。第 35–36 页式 (40.85)–(40.89)。

## Analytical Reconstruction

### 2026-12-18 原页对读与复核

下列是本库按定义所做的核读。[PDG 2025 勘误页快照](../../raw/papers/gpt/query/20261218-pdg-probability-statistics/rpp2025-errata.html)中未见这两章的相应条目。

- **第 26 页末段的边缘化。** 印刷示例在联合后验 $p(s,b\mid n)$ 后再次乘了 $\pi(b)$。按第 13 页式 (40.42)–(40.43)，若联合后验已包含本底先验，则 $p(s\mid n)=\int p(s,b\mid n)\,db$。从似然开始并假设先验独立时，才写 $p(s\mid n)\propto\pi(s)\int L(s,b)\pi(b)\,db$。若两个离散本底值的先验权重为 $1:2$，重复计权会变成 $1:4$，改变推断。
- **第 35 页式 (40.83) 的尾向。** 原图印作 $\Phi((n-b)/\sqrt b)$。按 [[pdg-2025-probability]] 式 (39.27) 的下侧累积分布、第 17 页式 (40.48) 和同页上方的超额定义，应取 $p_0\simeq1-\Phi((n-b)/\sqrt b)$。标准化超额为 2 时，上尾为 0.02275，代回得到 $Z=2$，印式给 0.97725。稀疏计数直接求 $P(N\ge n\mid b)$，包含观测项。
- **第 30、31、33 页的三张表。** 两参数联合 68.27% 区阈值约 2.30。无本底、零观测的 90% 单侧上限为 2.30 个期望计数，90% 统一区间为 $[0,2.44]$。第一个 2.30 是无量纲的二次型，第二个来自 $-\ln(0.1)$。第三个由似然比排序反演，见 [[gamma-spectroscopy-counting-and-inference]]。

## Competing Interpretations and Limitations

高斯近似在参数边界、稀疏数据和分支汇合处需要检验。用同一组测量选择峰位、能窗、符合门或最有利的取向参数会改变统计量的抽样分布。条件似然处理的某些干扰量、反演得到的区间和对干扰量积分得到的概率都只对所声明的实验模型有效。

## Knowledge Impact and Learning Decision

2026-12-18　S1–S3 支持 [[poisson-maximum-likelihood-and-gamma-peak-fitting-bias]] 对有限样本偏差的限定。S5、S11 修正将剖面寻优称为边缘化以及把两支最小值差套入表 40.1 的做法。S6 与 [[book-behnke-data-analysis-hep]] 印刷第 203 页式 (6.35) 一致。S12 促成 [[feldman-cousins-unified-confidence-intervals-with-physical-boundaries]] 表值回查。有关实测输入、反例和复算写入 [[gamma-spectroscopy-counting-and-inference]]。

## Related Knowledge and Project Relations

- [[cowan-2011-asymptotic-likelihood-formulae]] 原件第 14–15 页式 (49)–(53) 给出指定单侧边界统计量的半卡方极限。它和两个离散候选分支的比较有不同的零假设。
- [[cousins-linnemann-tucker-2008-on-off-test]] 原件第 6–7 页式 (9)–(14) 给出本底未知而曝光比已知时的条件二项上尾。
- [[book-zhu-probability-statistics-in-physics]] 印刷第 431–432 页式 (12.5.9)、(12.5.15)–(12.5.17) 对照单侧和双侧换算。

## Agent self-audit triage

- P0: none identified
- **P1**　S5、S7 已按两处原图与定义核对先验使用次数和上尾方向。S11–S13 已以泊松枚举、卡方分位和统一带排序复算。以后引用显著性需具体说明扫描范围、检验分布和尾向，引用上限需核对本底是否已知及覆盖对象。
- **P2/P3**　核对修订月、PDF 指纹、表号及与原馆藏的对应关系。

## Extracted Pages

- [[gamma-spectroscopy-counting-and-inference]] 的弱峰、测率、正则化、分支和覆盖率核验。
