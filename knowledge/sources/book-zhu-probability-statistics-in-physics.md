---
type: source
title: "朱永生 2006 - 实验物理中的概率和统计（第二版）"
aliases: [朱永生实验物理统计, Zhu 2006 Probability and Statistics, 实验物理中的概率和统计]
created: 2026-11-01
updated: 2026-12-18
status: ai-draft
review_status: unreviewed
source_type: book
reading_depth: read
title_original: "实验物理中的概率和统计（第二版）"
authors: [朱永生]
publisher: "科学出版社"
year: 2006
citation_key: "zhu_2006_books-experimental-statistics"
pages: "671"
isbn: "7-03-016986-7"
canonical_source: "朱永生, 《实验物理中的概率和统计（第二版）》, 科学出版社 (2006)"
raw_storage_status: archived-local
archive_required: true
library_file: "raw/books/实验物理中的概率和统计_朱永生著.pdf"
raw_file: "raw/books/实验物理中的概率和统计_朱永生著.pdf"
raw_sha256: "e97062665497c597609d58c23dfa977824c43e73d3ae8cb4ca3c0855e381894b"
nuclei: []
reactions: []
experiments: []
models: [maximum-likelihood, least-squares, profile-likelihood, feldman-cousins, hypothesis-testing]
tags: [books, experimental-statistics, error-propagation, parameter-estimation, dual-root-degeneracy, hypothesis-testing]
---

# 朱永生 2006 - 实验物理中的概率和统计（第二版）

## Bibliographic Record

- **书名**：实验物理中的概率和统计（第二版）（现代物理基础丛书 10）
- **著者**：朱永生（中国科学院高能物理研究所）
- **出版信息**：科学出版社（北京东黄城根北街 16 号），2006 年 4 月第 2 版，2006 年 4 月第 2 次印刷（1992 年 2 月第 1 版）。
- **书号与定版**：ISBN 7-03-016986-7（978-7-03-016986-0），中国版本图书馆 CIP 数据核字 (2006) 第 016593 号。
- **全书规模**：671 物理 PDF 页；正文印刷页 1–655（PDF 页码与正文印刷页码偏移量为 $\Delta = +16$）。
- **本地原件**：`raw/books/实验物理中的概率和统计_朱永生著.pdf`
- **原件 SHA-256**：`e97062665497c597609d58c23dfa977824c43e73d3ae8cb4ca3c0855e381894b`

## Scope and Reading Depth

初次阅读覆盖封面、版本和部分章节，2026-11-27 馆藏核对见下文。2026-12-18 对照 PDG 重查扫描页，优先使用印刷页码，加 16 为物理 PDF 页码。

- **Covered scope**　目录 PDF 第 10、12–14 页。第 8 章印刷第 228–290 页，重点回看第 237–238、271–273 页。第 9 章印刷第 291–352 页，核对第 300–301、326–330 页。第 11 章核对第 377–382 页。第 12 章复核第 394–396、398、429、431–432、434、440 页。
- **Not covered**　本次按统计主张回读，早期其它章节的馆藏覆盖另见文末。DCO 与偏振的具体响应、核素实测和分支检验需另查谱学来源。

## Summary

教材用估计量的重复抽样性质解释偏倚，用二维高斯例区分单轴误差和联合似然域，随后讨论小信号的区间与信号检验。引入核谱学实例时，需另行说明本底、计数单位和尾概率约定。

## Key Results

| ID | 陈述与物理内容 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| ZHU-1 | 正则条件下极大似然估计具备渐近性质，有限样本可有偏。非线性变换可以改变偏倚。二维正态例的 $Q=1$ 椭圆仅包含约 0.393 的联合概率。 | model-result | direct | 印刷第 237–238 页式 (8.3.1)–(8.3.2)、第 271–273 页图 8.7 和式 (8.6.26)，PDF 第 253–254、287–289 页 | false |
| ZHU-2 | 固定总数的直方图有一个归一化约束。以观测数代替模型方差是大计数近似，低计数特别是空道需另行处理。 | model-result | direct | 印刷第 326–328 页式 (9.5.4)–(9.5.10)，PDF 第 342–344 页 | false |
| ZHU-3 | 对已知平均本底 $b$，按受限最大似然值定义排序，再构造接受域。有限本底测量的误差在 §11.4 单独讨论。 | model-result | direct | 印刷第 377、382 页，PDF 第 393、398 页 | false |
| ZHU-4 | 子空间相对全空间的似然比有大样本卡方近似。报告显著性要说明尾向，表 12.7 的 $3\sigma$ 对应双侧 $p=0.0027$。 | model-result | direct | 印刷第 395–396 页式 (12.2.9)–(12.2.14) 及其后文，第 431–432 页式 (12.5.9)、(12.5.15)–(12.5.17) 和表 12.7 | false |
| ZHU-5 | $\mu_{\mathrm{best}}=\max(0,n-b)$。在 $b=3$、90% 水平，表 11.1 左栏给 $n=0$ 和 $n=5$ 的区间分别为 $[0,1.08]$ 和 $[0,6.99]$。右栏为改进方案。 | model-result | direct | 印刷第 377 页式 (11.2.1)–(11.2.4)、第 382 页表 11.1，PDF 第 393、398 页 | false |
| ZHU-6 | 将似然比用于核谱混合比分支需另建取向和角响应模型，并校准两支比较的抽样分布。教材给出通用检验原理。 | our-inference | indirect | 印刷第 395–396 页，结合 [[pdg-2025-statistics]] 第 17–19、29–30 页与 [[gamma-spectroscopy-counting-and-inference]] 第 5 节反例 | false |
| ZHU-7 | 书中二次拟合例给出常数项与二次项相关系数约 $-0.63$。传播到新点时交叉项的方向由协方差与导数共同决定。 | model-result | direct | 印刷第 300–301 页，PDF 第 316–317 页，例 9.3 前的协方差矩阵与相关系数 | false |

## Competing Interpretations and Limitations

2026-12-18 回读修正。旧 ZHU-6 将 DCO 排根阈值直接归给教材，所引印刷第 440 页实为 §12.7 的符号检验。§12.2.2 比较受限空间与全空间。两候选支的极小值差需要独立校准。旧 ZHU-2、ZHU-7 的固定低计数分界、相关系数范围和误差放大倍数也超出所引例题，现按扫描页列实际条件。ZHU-1–5、7 为单本教材的模型结论，ZHU-6 为本库迁移，均按条件使用（medium）。对指定核素仍须查门条件与原始计数。

## Extracted Pages

- [[pdg-2025-probability]] 与 [[pdg-2025-statistics]] 对照第 8 章的二维似然域、第 12 章的单侧和双侧换算。
- [[feldman-cousins-unified-confidence-intervals-with-physical-boundaries]] 核对第 11 章表值及算法约定。
- [[zhu-advanced-statistics-and-parameter-estimation-contract]] 汇总估计与检验的条件。

## 2026-11-27 — 馆藏原件与覆盖核对

- A random trial can be repeated under the same conditions and has known possible outcomes, with the individual outcome uncertain. The text calls repetitions independent when their outcomes do not affect one another. The die example’s OCR reads ‘16’; the six-outcome context supports ‘1/6’.（Physical PDF p. 17, §1.1, coin and die examples and the paragraph defining 随机试验）
- A partition consists of pairwise disjoint events whose union is the sample space. The die example uses {1,2}, {3,4}, and {5,6}. The prose recovers the pairwise condition lost in the equation OCR.（Physical PDF pp. 19–20, §1.1, Eq. (1.1.1) and Fig. 1.7）

## 2026-11-27 — 馆藏原件与覆盖核对

- Three events can satisfy all three pairwise independence identities while failing the triple identity P(ABC) = P(A)P(B)P(C), which mutual independence also requires.（Physical p. 24, §1.3, (1.3.12)）
- The two-scan estimate assumes independent scans and equal detection probabilities across target events within each scan. With scan totals n₁ and n₂ and positive overlap m, the probability relations give an estimated population n₁n₂/m and efficiencies m/n₂ and m/n₁. Each efficiency estimate depends on the other scan.（Physical pp. 28–30, 例 1.5 扫描效率, 图 1.10）

## 2026-11-27 — 馆藏原件与覆盖核对

OCR 段记概率模型、统计量及公式符号。

- For independent summands, the characteristic function of the sum is the product of their characteristic functions. For Poisson variables with means λ₁ and λ₂, this product has the Poisson form exp[(λ₁ + λ₂)(exp(it) − 1)], so the sum is Poisson with mean λ₁ + λ₂. For nonnegative integer-valued variables, the probability generating function gives the corresponding product rule.（PDF 49–52, equations (2.5.5)–(2.5.6), (2.5.9), and the properties following (2.6.1)）
- For an affine transformation Y = TX + a, the exact relations are E(Y) = T E(X) + a and Cov(Y) = T Cov(X) Tᵀ. For a differentiable nonlinear transformation, the text uses Cov(Y) ≈ S Cov(X) Sᵀ, with S the Jacobian at the input means, under a small-error, first-order approximation. Independent inputs can still produce correlated outputs when the outputs share inputs.（PDF 80–86, §§3.8–3.9, eqs. (3.8.2)–(3.8.5) and (3.9.10)–(3.9.15). The coordinate example is on PDF 87–88.）
- Given n events in duration T from a homogeneous Poisson process, the count in a subinterval of duration t has the binomial law with parameters n and t/T. The related histogram result uses fixed bin probabilities p_j and a Poisson total of mean λ, yielding independent Poisson bin counts with means λp_j.（Physical PDF pp. 109–111, equations (4.4.2)–(4.4.4)）

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 139 §4.12 给多维正态的归一化及二次型；PDF 181 §5.2 的二项逼近保留参数条件。PDF 493 Fig. 13.3 的斐波那契搜索与 PDF 522 Fig. 13.11 的单纯形流程已补原图。PDF 668 为附表，671 为索引。

- For independent summands, the characteristic function of the sum is the product of their characteristic functions. For Poisson variables with means λ₁ and λ₂, this product has the Poisson form exp[(λ₁ + λ₂)(exp(it) − 1)], so the sum is Poisson with mean λ₁ + λ₂. For nonnegative integer-valued variables, the probability generating function gives the corresponding product rule.（PDF 49–52, equations (2.5.5)–(2.5.6), (2.5.9), and the properties following (2.6.1)）
- For an affine transformation Y = TX + a, the exact relations are E(Y) = T E(X) + a and Cov(Y) = T Cov(X) Tᵀ. For a differentiable nonlinear transformation, the text uses Cov(Y) ≈ S Cov(X) Sᵀ, with S the Jacobian at the input means, under a small-error, first-order approximation. Independent inputs can still produce correlated outputs when the outputs share inputs.（PDF 80–86, §§3.8–3.9, eqs. (3.8.2)–(3.8.5) and (3.9.10)–(3.9.15). The coordinate example is on PDF 87–88.）
- Given n events in duration T from a homogeneous Poisson process, the count in a subinterval of duration t has the binomial law with parameters n and t/T. The related histogram result uses fixed bin probabilities p_j and a Poisson total of mean λ, yielding independent Poisson bin counts with means λp_j.（Physical PDF pp. 109–111, equations (4.4.2)–(4.4.4)）
- For a jointly normal n-vector X with mean μ and positive-definite covariance V, rotating into covariance eigenvector coordinates and standardizing gives n independent standard normals. Thus Q = (X − μ)ᵀV⁻¹(X − μ) has the χ²ₙ law, and the ellipsoid Q < C contains probability F(C;n).（PDF 139–143, equations (4.11.25) and (4.12.9)–(4.12.12)）

## 结项原图复核

PDF 4 核科学出版社 2006 年 4 月第二版及第二次印刷。PDF 17–588 为第 1–14 章，589–593 书目，594–668 附表，669–671 例题索引。PDF 234 的寿命区间为 320.9–929.4 小时。PDF 130 的 `>25%` 为原印字样，切比雪夫给出绝对偏差小于两个标准差的概率下界 75%。PDF 437 Table 12.3 的 17.3 GeV 理论、实测列合计为 2346、2327。按表列输入直接复算的 χ² 约 4.44，原文报告 5.95，保留未核归一化口径。
