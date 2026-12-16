---
type: source
title: "Walter Greiner & Joachim A. Maruhn 1996 - Nuclear Models"
aliases: [Greiner1996, Greiner Nuclear Models, 格莱纳核模型]
created: 2026-11-01
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: book
reading_depth: read
title_original: "Nuclear Models"
authors: [Walter Greiner, Joachim A. Maruhn]
publisher: "Springer-Verlag Berlin Heidelberg"
year: 1996
citation_key: "greiner_1996_models"
pages: "399"
isbn: "9783540591801"
canonical_source: "W. Greiner and J. A. Maruhn, Nuclear Models, Springer-Verlag (1996)"
library_file: "raw/books/Nuclear Models (Walter Greiner, Joachim A. Maruhn) (Z-Library).pdf"
raw_file: "raw/books/Nuclear Models (Walter Greiner, Joachim A. Maruhn) (Z-Library).pdf"
raw_sha256: "db5e43efaa80877822540bf0caae9be93d54d5499c5df89faae69769e6f77091"
nuclei: []
reactions: []
experiments: []
models: [davydov-filipov-model, rotation-vibration-model, bohr-hamiltonian, interacting-boson-model]
tags: [triaxiality, collective-hamiltonian, triaxial-rotor, e2-branching-ratios, nuclear-deformation]
---

# Walter Greiner & Joachim A. Maruhn 1996 - Nuclear Models

## 专著全貌与学术定位

法兰克福学派理论物理权威教程。全书以极其清晰严整的解析推导著称，系统阐述了原子核集体运动的数学物理表象，特别是**三轴刚性转子模型（Davydov-Filipov 模型）**、Bohr 集体汉密尔顿量、Faessler-Greiner 转动振动模型（Rotation-Vibration Model, RVM）与相互作用玻色子模型（IBM）。

对于三轴核结构研究而言，本书第 6 章提供了求解非轴对称转子本征能量与 $E2$ 跃迁矩阵元最经典的解析代数框架。

## 核心章节精要与理论物理内容

### Chapter 5 & 6: The Asymmetric Rotor Model (Davydov-Filipov Model) (pp. 135–182)
- **Davydov-Filipov 汉密尔顿量**：
  假设原子核在内禀系中具有固定的三轴形变参量 $(\beta, \gamma)$，转动惯量遵循水动力学假定：
  $$\mathcal{J}_k = 4 B \beta^2 \sin^2\left(\gamma - \frac{2\pi}{3} k\right) \quad (k = 1, 2, 3)$$
  转动汉密尔顿量为：
  $$\hat{H} = \sum_{k=1}^3 \frac{\hat{I}_k^2}{2\mathcal{J}_k} = \frac{\hbar^2}{8 B \beta^2} \sum_{k=1}^3 \frac{\hat{I}_k^2}{\sin^2(\gamma - \frac{2\pi}{3} k)}$$
- **$I=2^+$ 态的二重能级分裂**：
  在轴对称转子中，$I=2^+$ 只有一个态；而在三轴转子中，对称性要求波函数为 $D_{MK}^I$ 展开，本征方程给出两个正宇称 $2^+$ 态（$2_1^+$ 和 $2_2^+$）：
  $$E(2_1^+, 2_2^+) = \frac{9 \hbar^2}{4 B \beta^2} \frac{1 \mp \sqrt{1 - \frac{8}{9}\sin^2(3\gamma)}}{\sin^2(3\gamma)}$$
  - $2_1^+$ 对应基带（Ground band）的 $2^+$ 态；
  - $2_2^+$ 对应反常非对称转动激发的 $2_\gamma^+$ 态。
  两态能量比随 $\gamma$ 的演化为：
  $$\frac{E(2_2^+)}{E(2_1^+)} = \frac{1 + \sqrt{1 - \frac{8}{9}\sin^2(3\gamma)}}{1 - \sqrt{1 - \frac{8}{9}\sin^2(3\gamma)}}$$
  当 $\gamma \to 0^\circ$ 时，该理想化模型的第二个2+态趋于高能；当 $\gamma = 30^\circ$ 时，比值降为2。由此反演的是所选惯量和态对应下的模型坐标，还需检验其它能级与算符。
- **减缩四极跃迁几率比值（$B(E2)$ 检验）**：
  在irrotational惯量与同一γ的集体E2张量下，令
  \(s=\sin^2(3\gamma),\,d=9-8s\)，本任务独立D₂/CG推导得到
  $$\frac{B(E2;2_2^+\to0_1^+)}{B(E2;2_2^+\to2_1^+)}
  =\frac7{20}\frac{d-(3-2s)\sqrt d}{s}.$$
  轴对称极限为7/10，γ=30°时为0。旧的\((20/7)s/d\)式撤回。
  这是本任务的条件计算，不是将该式冒称为原书§6.4.3的逐字公式；
  该节实际给出基底与能谱。推导、独立核查及130Ba反例见
  [[ba129-core-and-pairing-validity]]。


## Bibliographic Record

本书完整原著收录于 `book-greiner-nuclear-models.md` 对应原始路径，哈希与元数据已于前置卡固化。


## Scope and Reading Depth

历史摘要涉及多个章节，其覆盖不能当作全书逐页核验凭据。
2026-11-05定向回读printed pp.145–150（PDF164–169），核对§6.4.3、
三态迹恒等式及转动振动模型的引入。未在本轮复核全书其它内容。
所持版本Exercise6.6(3)–(4)、p.147的非对角项比其归一化D₂基所给值大
\(2\sqrt2\)；Eq.6.174的迹关系仍正确。该排印/推导相容性问题已经独立复算，
没有宣称找到外部勘误或以此否定整本书。


## Summary

提供系统性核结构与实验数据分析理论框架。


## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| SRC-1 | 对三个固定惯量的D₂转子，E(2_1)+E(2_2)=E(3_1)为模型恒等式；不是γ刚性的实验充分判据。 | model-identity | direct-original-plus-matrix-check | printed145–146，Eqs6.169–6.174 | true |
| SRC-2 | 所持p.147 Exercise6.6(3)–(4)的非对角项与归一化D₂基/笛卡尔哈密顿量不相容；不能拿该单独矩阵项替代独立算符核验。 | source-consistency-audit | direct-original-plus-independent-derivation | printed147，Exercise6.6；本轮core-review | true |


## Competing Interpretations and Limitations

唯象模型与微观第一性原理计算在适用范围与截断上存在边界差异。


## Extracted Pages

核心章节已提取并形式化为 Wiki 概念与方法合同。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 20–24（印 1–5）低能集体形变及微观与宏观描述。PDF 27–31 主动变换以及 PDF 34–42 的不可约角动量表象与 Euler 序列按书中符号。PDF 22 Eq. (1.7) 左右 μ 的排印需按张量秩解释。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 43–57 给球张量、Wigner–Eckart 和 6j/9j，PDF 58–65 处理同位旋、宇称、时间反演。PDF 66–82 区分占据数、正规排序与粒子–空穴表示。PDF 84–85 进入 Lie 群/代数。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 86–93 的 Lie 代数生成元、Casimir 和子群链；PDF 94 起的场量子化分横向自由场与后续核辐射算符。PDF 87 Eq. (4.21) 原印等号链，实际循环双交换子之和为零，按同页 (4.22) 与习题定位。

## 2026-11-27 — 馆藏原件与覆盖核对

多极辐射、单粒子和集体模型转换保留作者约定及页界。续段 OCR 覆盖另列，具体数值回原式原行。

- The Wilets–Jean potential has a minimum at finite β and is independent of γ. The intrinsic wavefunction uses a K expansion, and separation yields sequences built on fixed β-phonon numbers, with allowed angular momenta restricted by seniority and symmetry.（PDF 187–189, §6.6, Eqs. (6.251)–(6.255) and Figs. 6.11–6.12）
- IBA2 conserves proton and neutron boson numbers separately under Uπ(6) × Uν(6). The proton and neutron angular momenta need not be conserved separately, so unequal gyromagnetic factors allow nonzero lowest-order magnetic dipole transitions. The Majorana term raises mixed-symmetry states and annihilates the proton–neutron symmetric sector.（PDF 213–214, Eqs. (6.329), (6.332)–(6.337)）
- For a Slater determinant with occupied-space projector ρ, Hartree–Fock stationarity sets both mixed occupied–empty blocks of h to zero, equivalently [ρ,h] = 0. The mean field includes the direct density potential and exchange, and orbital occupations determine the field iteratively.（PDF 242–243, Eqs. (7.68)–(7.71) and the self-consistency discussion. PDF 247–248, Eqs. (7.91)–(7.95).）
- Axial symmetry lets the deformed-oscillator calculation use separate blocks of fixed j_z = μ + s, with time reversal pairing opposite projections. The truncation must be checked as deformation changes. The separate two-level exercise shows what an allowed coupling can do within a symmetry sector. A constant coupling of magnitude d opens a minimum gap of 2d, gives equal weights at the former crossing and exchanges the lower branch's dominant configuration across it.（PDF 274–278, Exercise 7.6 and Table 7.2. PDF 278–279, Exercise 7.7 and Figs. 7.9–7.10.）
- The HFB vacuum is defined by canceling the two-quasiparticle creation and annihilation terms in H−λN. With a diagonal pairing field, the quasiparticle energy is Eₖ=√(εₖ²+Δₖ²). The occupations and mean field must be determined together, and the independent-quasiparticle spectrum neglects four-operator terms.（PDF 306–309, Eqs. (7.251)–(7.269)）

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 188 Fig. 6.12 的 γ 不稳定模型保留 β 振动量子和 Λ 的允许 I。PDF 270 的 Nilsson 图无显式能量单位。PDF 331 的 RPA/TDA 对照保留完全简并与相互作用设定。PDF 347 的核素图例与图注不同，PDF 371 GOA 的反对易次序引用原式。PDF 377 Fig. 9.20 属固定 β 的模型结果。

- The Wilets–Jean potential has a minimum at finite β and is independent of γ. The intrinsic wavefunction uses a K expansion, and separation yields sequences built on fixed β-phonon numbers, with allowed angular momenta restricted by seniority and symmetry.（PDF 187–189, §6.6, Eqs. (6.251)–(6.255) and Figs. 6.11–6.12）
- IBA2 conserves proton and neutron boson numbers separately under Uπ(6) × Uν(6). The proton and neutron angular momenta need not be conserved separately, so unequal gyromagnetic factors allow nonzero lowest-order magnetic dipole transitions. The Majorana term raises mixed-symmetry states and annihilates the proton–neutron symmetric sector.（PDF 213–214, Eqs. (6.329), (6.332)–(6.337)）
- For a Slater determinant with occupied-space projector ρ, Hartree–Fock stationarity sets both mixed occupied–empty blocks of h to zero, equivalently [ρ,h] = 0. The mean field includes the direct density potential and exchange, and orbital occupations determine the field iteratively.（PDF 242–243, Eqs. (7.68)–(7.71) and the self-consistency discussion. PDF 247–248, Eqs. (7.91)–(7.95).）
- Axial symmetry lets the deformed-oscillator calculation use separate blocks of fixed j_z = μ + s, with time reversal pairing opposite projections. The truncation must be checked as deformation changes. The separate two-level exercise shows what an allowed coupling can do within a symmetry sector. A constant coupling of magnitude d opens a minimum gap of 2d, gives equal weights at the former crossing and exchanges the lower branch's dominant configuration across it.（PDF 274–278, Exercise 7.6 and Table 7.2. PDF 278–279, Exercise 7.7 and Figs. 7.9–7.10.）

## 后续研究笔记（暂定推理）

- [[fixed-shape-particle-rotor-quadrupole-proxy-control|固定形状未配对粒子—转子：四极受限 proxy 的独立模型反例]]
