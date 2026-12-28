---
type: source
title: "W. D. Hamilton 1975 - The Electromagnetic Interaction in Nuclear Spectroscopy"
aliases: [Hamilton1975, Hamilton电磁相互作用, 电磁跃迁核谱学圣经]
created: 2026-11-01
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
source_type: book
reading_depth: read
title_original: "The Electromagnetic Interaction in Nuclear Spectroscopy"
authors: [W. D. Hamilton (editor)]
publisher: "North-Holland Publishing Company / American Elsevier"
year: 1975
citation_key: "editor_1975_electromagnetic-interaction"
pages: "956"
isbn: "0-7204-0275-1"
canonical_source: "W. D. Hamilton (ed.), The Electromagnetic Interaction in Nuclear Spectroscopy, North-Holland (1975)"
library_file: "raw/books/The Electromagnetic Interaction In Nuclear Spectroscopy.pdf"
raw_file: "raw/books/The Electromagnetic Interaction In Nuclear Spectroscopy.pdf"
raw_sha256: "93b32a8debb66ad036229d860ad56f0434dc49b56edd32f1628af1d71a21ae00"
nuclei: []
reactions: [in-beam-gamma, coulomb-excitation, radioactive-decay]
experiments: []
models: [orientation-parameters, angular-distribution, directional-correlation, polarization-correlation]
tags: [bk-parameters, ak-coefficients, f-coefficients, u-coefficients, mixing-ratio-delta, dual-root-solution]
---

# W. D. Hamilton 1975 - The Electromagnetic Interaction in Nuclear Spectroscopy

## Key Results

| ID | 陈述与物理内容 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| HAM-1 | 轴对称、正负投影等布居的偶极与四极混合辐射，点探测角分布的展开系数为 $a_k=B_k(I_i)A_k(\gamma)$。普通方向系数 $F_k(LL';I_f,I_i)$ 最后一个自旋是发射初态。 | model-result | direct-original-page-check | 第 12 章印刷第 539、542 页，式 (12.168)、(12.170)、(12.184)–(12.185) | false |
| HAM-2 | 未观测中间辐射以去取向系数 U_k 传递统计张量；混合辐射按各多极辐射强度加权，U_0=1，多步传播为各步 U_k 连乘。U_k 不是直接修改 Gaussian 宽度 sigma 的函数，也不能笼统断言所有张量/角分布都逐步变弱；理想伸展级联有各射线角分布相同的条件结果。 | model-result | direct-original-page-check | Ch.12 §5.2.2, printed552/PDF563 Eqs12.209–12.213; printed553/PDF564 Eq12.219 | false |
| HAM-3 | 固定自旋序列、布居、方向和电场参考轴，将相同阶数的电、磁成分互换并保持同一有符号幅比时，两个正交分量互换，线偏振度反号。对称等布居可给出零偏振。 | model-result | direct-original-page-check | 第 12 章式 (12.192)、(12.198)，第 15 章式 (15.9) 和 (15.15) | false |
| HAM-4 | 固定取向时，单个角分布系数反解实混合比可产生两支。能否由偏振区分，取决于两支的正交强度比。 | model-result | derived | 第 12 章式 (12.184)–(12.185)、(12.198)，反例见下 | false |
| HAM-5 | 高斯磁子态布居是一种初态模型。以实际布居算 $B_k$，或将完全取向下的展开系数乘 $B_k/B_k^{\mathrm{ref}}$，二者等价的前提是同一非零参考张量。 | method/formalism | cross-source-derivation | 第 12 章印刷第 521 页式 (12.80)–(12.81)，Der Mateosian 与 Sunyar 第 392–394 页式 (3)–(6) | false |

## 专著概况与定位

全书 956 页，汇集了 Steffen, Alder, Rose 等电磁理论宗师的经典篇章，被公认为实验核物理中电磁多极辐射与角关联测量领域“最为完备的圣经”。现代高自旋实验谱学所使用的方向角分布（AD）、方向角关联（DCO）、偏振角分布（ADO/POL）与多极混合比 $\delta$ 符号约定（Rose-Brink 约定 vs Krane-Steffen 约定），均源于本书的严格推导。

## 核心章节精要与物理内容

### Chapter 12: Directional Distributions and Correlations of Radiation（角分布与角关联理论）
- **定向态取向张量和跃迁系数**。用 $a_k$ 记归一化角分布的展开系数。轴对称、正负投影等布居时，单线偶极与四极混合给出 $W(\theta)=1+a_2P_2(\cos\theta)+a_4P_4(\cos\theta)$。点探测时 $a_k=B_k(I_i)A_k(\gamma)$。固定自旋并选用高斯初态模型后，可由 $w(M)\propto\exp[-M^2/(2\sigma^2)]$ 求 $B_k$。已知有上游馈入时还需传播布居。
- **中间未观测跃迁的去取向 $U_k$ 系数**：
  若级联经过未观测跃迁 $I_1 \to I_2$，则取向衰减为 $B_k(I_2) = B_k(I_1) U_k(I_1 I_2 L)$。

### Chapter 14 & 15: Linear Polarization & Correlation Formulae（线偏振与相关公式）

- **线偏振度与分析轴**。Twin 在第 716 页式 (15.9) 取 $\psi=0^\circ$ 的电场强度减去 $\psi=90^\circ$ 的电场强度。第 718 页式 (15.16) 中 $N$ 的下标指散射方向，康普顿散射优先发生在垂直于电场的方向。对两方向探测效率相同的偏振计，灵敏度为 $Q$。

$$
P(\theta)=\frac{W_\parallel-W_\perp}{W_\parallel+W_\perp}
=\frac{N_\perp-N_\parallel}{Q(N_\perp+N_\parallel)}.
$$

- **混合比的候选解**。采用上述归一化，跃迁的二阶系数为

  $$
  A_2(\gamma)=\frac{F_2(11)+2\delta F_2(12)+\delta^2 F_2(22)}{1+\delta^2}.
  $$

  由 $a_2=B_2 A_2$ 反解时，有限实根的个数取决于首项系数和判别式。两个候选能否分开须比较各自的 $a_4$ 和偏振预测。[[pado-precision-20261203-source]] 第 2 页给出 $1\to1$ 在两者上都重合的情形。


## Bibliographic Record

本书完整原著收录于 `book-hamilton-electromagnetic-interaction.md` 对应原始路径，哈希与元数据已于前置卡固化。


## Scope and Reading Depth

同一 956 页原件由逐段原文、原页转写和重点图表核验组成。见本文末尾 2026-11-27 全卷覆盖，以及正式队列的各章范围。


## Summary

提供系统性核结构与实验数据分析理论框架。


## Competing Interpretations and Limitations

唯象模型与微观第一性原理计算在适用范围与截断上存在边界差异。


## Extracted Pages

核心章节已提取并形式化为 Wiki 概念与方法合同。

## 2026-11-19：未观测传播的原页定位

本次仅复核Gaussian及U传播相关页，不扩展为全书重读：printed521/PDF532 Eqs12.80–12.81；printed552/PDF563 Eqs12.209–12.213；printed553/PDF564 Eqs12.214–12.219。第12章作者为R. M. Steffen与K. Alder，Hamilton为全书编者。纯多极U由Eq12.210的6j表达式定义；混合辐射强度加权见Eq12.209，该式注明未计内转换。传播作用于布居/统计张量，不保证下游仍为单参数Gaussian，也不能以sigma_after=U*sigma替代。方向门保留的条件关联不能用未观测辐射的全方向求和代替。这里的级联去取向不等同于外场对中间态的时间依赖扰动。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 519–525 / 印 508–514 的密度矩阵与取向张量经迹归一、旋转和不可约分解。PDF 533–534 Figs. 12.2–12.3 是重离子束流取向模型。PDF 534–537 Eqs. (12.83)–(12.100) 声明 helicity 顺序与线偏 Stokes 分量的角度号。PDF 541–542 Eqs. (12.122)–(12.129) 给分析器效率矩阵及旋转 90° 后的正交通道，按探测坐标与幅约定使用。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 560–568 的方向关联保留级联顺序、两次发射的 B/A 约定、混合符号和几何。PDF 568 的 Eqs. 12.239–12.240 给 cos 2Ψ，印 557 同页式 (12.241)、(12.245) 的半角字样与此冲突，按密度矩阵与分析器旋转式复查。PDF 572–593 处理共振散射、各类算符和自旋耦合、宇称及时间反演判据。引用偶 rank 时保留定宇称与螺度求和条件。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 594–601 记静场、带号 Larmor 频率及共转 RF；PDF 602–614 的二阶弛豫依短记忆假设、统计对称和时间门，并存 Eqs. 13.128–13.129 的印式系数疑点与式 (13.123) 的归一化回检。PDF 615–628 在所用变量下横向相位写为 φ₂−φ₁−ω_Bt，谐波相位与寿命积分分开。轴向四极符号判定另要求可用的奇阶极化与已知场梯度符号。

## 2026-11-27 — 馆藏原件与覆盖核对

Tables 13.2–13.3 在指定转轴、入出 rank 和随机轴向 EFG 平均时给相应频率权重。PDF 642–644 的混合场需对随机轴向梯度的相对方向平均，固定磁场保留优选方向，ω_Q 与轴向能隙 ω₀ 需区分。PDF 645–653 的超精细耦合和驰豫采用各自的介质自由度与时间条件。

## 2026-11-27 — 馆藏原件与覆盖核对

有限接受度与静态取向源是不同因素。相关衰减和实例的使用需随原书几何、效率定义与源条件。表 14.1、图及公式的本地定位 PDF 656–669。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 670–682 取向源分布、P 分量和两探测器相关；PDF 683–695 Figs. 14.6–14.14、Eqs. (14.32)–(14.38) 区分非相邻 γ、三次混合及转换电子技巧。保留被勘误部分的版本缺口。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 698 Fig. 14.15 的平行／垂直比与差值的符号须随级联面定义。PDF 699–703 的 B 系数为第一发射规范，Q 是非负 E2 份额。PDF 712–743 Twin 章保留 Krane–Steffen 与 Rose–Brink 的符号差，15.22 的拟合阈值与方差条件分列。

## 2026-11-27 — 馆藏原件与覆盖核对

第 17 章及后部 OCR 的主题证据是连续读段的一部分。PDF 678 贴纸与 PDF 954–955 的复刻图处理单独回核，早期第 1–11 章的范围尚待实读。

- For a planar detector biased at 1900 V, Table 17.5 reports a 255 eV shift in the separation between the 2175 keV full-energy peak and the 2180 keV double-escape peak for incidence parallel to the electric field, relative to perpendicular incidence.（PDF 820–821, §4.2.1 and Table 17.5）
- The 19 ppm uncertainty of the shared energy reference sets a floor for absolute energies on that scale. The authors propose removing the common contribution in quadrature before weighting calibration points and restoring it in quadrature afterward. Averaging independent statistical errors can improve precision, while averaging retains the shared scale uncertainty.（PDF 824–825, discussion following Table 17.7）
- Exact focusing requires constant ray deviation and equal angles of incidence and reflection relative to the atomic planes. In the approximate transmission designs, a flat lamina is bent to radius 2R and its neutral surface touches the focal circle of radius R at the crystal midpoint. Cauchois uses an extended source and focuses different wavelengths simultaneously at different positions. DuMond places an ideal line source on the focal circle and selects one wavelength per orientation in a given order.（Physical PDF 853–858, chapter 18 §2, figs. 18.1–18.4）
- For repeated visual-overlay measurements, Reidy aligns the diffraction profiles from opposite sides of the crystal planes and estimates each position uncertainty from the range of reasonable overlaps. The positions are reduced to first diffraction order before averaging. The assigned uncertainty is the larger of the standard deviation of the mean and the estimate obtained by combining the individual overlay uncertainties in quadrature. The exact normalization of the latter expression is illegible in the OCR. The text treats one or two measurements separately because they give too little information for a meaningful scatter-based estimate.（PDF 882–883, Chapter 18, §5）
- Each displayed combination of two spin indices and L has four tabulated values. For (8, 8, 0), all four are 1.0000. For (8, 8, 1), they are 0.9861, 0.9583, 0.9167, and 0.8611. The last value for (6, 5, 3) is legibly negative, −0,1229, with a decimal comma in the OCR. The exact coefficient labels, definitions, and units cannot be established from these blocks.（PDF 911–912, printed pp. 900–901, appendix table）

## 2026-11-27 — 馆藏原件与覆盖核对

Ch. 16 Eqs. (16.8)–(16.10) 区分 Zeeman 尺度及寿命宽度，Ch. 17 将 Ge 峰 FWHM 与质心精度以及成形底宽与 RC 常数分别登记。PDF 678 与 954 的式 (14.30)–(14.31) 字形对应，贴纸修改 rank 上界及 PDF 693 的 α_K(E2)。

- In the point-nucleon, long-wavelength treatment, the isoscalar E1 operator is proportional to the center-of-mass coordinate and gives no internal transition. The remaining rank-one isovector term forbids T = 0 → T = 0 for exact isospin. At T₃ = 0 its Clebsch–Gordan coefficient also vanishes for equal initial and final T, so T = 1 → T = 1 is forbidden there as well. Isospin mixing can produce weak E1 strength, and the analogous M1 rules are approximate because M1 retains a small isoscalar spin term.（Physical PDF pp. 52–55, Chapter 2 §2, eqs. (2.7)–(2.17).）
- The pairing-plus-quadrupole model retains coherent J = 2, T = 0 particle–hole quadrupole correlations and J = 0, T = 1 like-particle pairing. The time-dependent Hartree–Bogolyubov treatment uses deformed quasiparticles, constrains neutron and proton numbers in expectation, and keeps terms through second order in slow collective time dependence. The resulting quadrupole Hamiltonian includes β and γ motion and K mixing. Explicit two-quasiparticle excited configurations lie outside its collective space.（PDF 91–100, §§4.1–4.4, especially Eq. (3.136), and PDF 125, §6）
- Kumar’s second-order scalar invariant is a sum of squared E2 matrix elements and can be nonzero even when the spectroscopic moment vanishes. It fixes the intrinsic quadrupole magnitude. The signed third-order invariant sums products of three E2 matrix elements and fixes cos(3γ) after normalization by the second-order invariant. This extraction assumes no rotational wave function. Converting the invariants into a deformation and semiaxes requires the equivalent-ellipsoid definition and a charge-radius or volume input.（PDF 130–135, especially equations (4.5)–(4.8) and (4.12)–(4.26). Scope restated on PDF 148.）
- In the ideal recoil-distance model, a recoil travels through vacuum at constant speed v and stops on a timescale short compared with its mean life τ. For flight path s, exponential decay gives the stopped fraction I_stopped/(I_stopped + I_flight) = exp(−s/(vτ)). The first-order shift of the in-flight component is ΔE/E₀ = (v/c) cos θ, with θ measured from the recoil direction.（PDF pp. 322, 324–326, Chapter 9 §§1–2.1, Figs. 9.2–9.3）

## 2026-11-27 — 全卷通读范围与原式核查边界

PDF 2–3 起页明确 North-Holland 及 American Elsevier 印记。各章作者必须随原页引用。K. Alder 与 R. M. Steffen 第 1 章 PDF 29、37、49 区分约化矩阵元、无量纲幅比及速率的能量幂。K. Kumar 第 3 章 PDF 75 的 E2/M1 取法按其相位约定。PDF 51 Table 2.1 的跃迁率单位和幂、PDF 116–117 的不同实验列与模型列按原图核对。

第 6–8 章分属 Löbner、Newton、Skorka。PDF 184–321 的定时、库仑激发与 NRF 的采集和转引均按相应章作者、示例和外部实验保留。Allen 第 9 章 PDF 331 Fig. 9.7 为仪器配置示意，PDF 334 Eqs. (9.2)–(9.4) 的衰减因子依赖减速模型及寿命积分。

第 10–11 章 PDF 394–395、442、445、457、477–478、491、503、506 区分部分波、有穿透修正的内部转换、实际测得的亚壳比、归一化与图中的引文参数。第 12–15 章按各自的框架引用：统计张量、方向相关、有限接受度、单 γ 或 γγ 符合的偏振及混合比分支，就第一、第二次发射分别跟随 B 与 A 的系数相位。PDF 678（印 667）用 PDF 954 的无贴纸同版正文恢复，贴纸修正 rank 上界及 PDF 693 的 α_K(E2)，复页只作为原文见证。

第 17 章 PDF 798 Fig. 17.6 的标定响应、803–804 的谱例及 810 Table 17.2 的拟合成分按原页定位。PDF 11、151、183、351、655、745、849、887、913、937、953 共 11 张空白；PDF 954–955 是复页，PDF 956 为出版广告。知识复用时仍回相应图、式或表行。

## 后续研究笔记（暂定推理）

- [[a130-rewrite-sec-5-7-angular-distribution-dco-polarization-reconciliation-20261114|A130博士论文第5.7节角分布、DCO与线偏振理论一致性核查与对齐]]

## 2026-12-27 第十五章线偏振系数的符号

回查第 12 章 Steffen 与 Alder 印刷第 539、544–545 页和第 15 章 P. J. Twin 第 716–718 页，分别为 PDF 第 550、555–556 和 727–729 页。采用式 (12.168) 的取向自旋放在最右、式 (12.192) 用第二振幅的磁项相位、电场平行减垂直。对实 M1+E2 混合，将式 (12.198) 的两个正交分析分量作差，在二阶的 11、12、21、22 项依次得到 1/2、−1/6、−1/6、1/2。四阶 22 项为 −1/12。第 15 章上标 2 表示偏振系数，关联勒让德函数上标也取 2。

式 (15.12) 印作干涉项正三分之一和纯四极项负二分之一。干涉项的符号受混合比约定影响，纯四极项在相同的普通方向系数下与 (15.15) 的纯极限冲突。式 (15.12)–(15.14) 还须避免内外重复取电磁号。取 2→0 纯 E2、正负 1 投影各半，在 90 度直接得到电场平行与垂直相对强度 1.25 与 0，式 (15.15) 给出偏振 1。沿用负的二阶四极项只能得到 1/7。推导、原印式和实际计算式见 [[multipolelm-physical-response-20261227]] 第 10–12 页。用 [[green-1971-polarization-isotropic-angular-distributions]] 第 330 页的 49 个偶极四极算例校核了混合项。上述判断是按统一约定进行的自洽性检查，未取得第 15 章的正式勘误。

## 2026-12-28 式 (15.12) 的相对符号与总符号

此前本页摘要在电场强度中把 $90^\circ$ 写在减号前，混入了散射计数的次序。回查 Twin 第 716、718 页式 (15.9)、(15.16)，已改为电场平行减垂直、散射计数垂直减平行。$P$ 为偏振度，$Q$ 为偏振计灵敏度。

第 702 页图 15.1 中 $I_1$ 为发射初态，原印式 (15.12) 却把它放在 $I_2$ 前。统一为第 539 页式 (12.168) 的 $F_k(LL';I_f,I_i)$，按第 542 页式 (12.184)–(12.185) 取 $\delta=\gamma(E2)/\gamma(M1)$，未分析偏振时含 $+2\delta F_2(12)$。由第 544–545 页式 (12.192)、(12.198) 和 $F_2(12)=F_2(21)$ 得

$$
a'_2=\frac{\eta B_2}{1+\delta^2}
\left[\frac12 F_2(11)-\frac13\delta F_2(12)+\frac12\delta^2 F_2(22)\right],
\qquad a'_4=-\frac{\eta a_4}{12}.
$$

原书第 717 页指定 $M1+E2$ 取 $\eta=+1$、$E1+M2$ 取 $\eta=-1$。若系数已含 $\eta$，代入 (15.14) 时去掉式前的 $\pm$。对 $1\to0$、只布居 $M=0$，在 $90^\circ$ 处，纯 M1 与 E1 应分别给 −1 和 +1，重复乘号会给出两个 −1。直接从分量检验三项乘数与纯多极极限的算例见 [[multipolelm-illustrated-20261227]] 第 15–16 页。

## 2026-12-28 交叉核验与摘要修正

[[longfellow-2026-gretina-energy-ordering-polarization]] 第 2 页式 (10) 下方给出三项二阶代换 $1/2,-1/6,1/2$。配上式 (3) 的交叉项系数 2，得到上式。[[jones-2002-calibration-compton-polarimeters]] 第 454 页式 (7) 化简到相同的 $a'_2,a'_4$。直接计算式和实验计数约定见 [[gamma-ray-linear-polarization]]。

旧摘要 HAM-4 将二次关系误写为必有两实根，HAM-5 将示意取向宽度和固定偏差幅度当作通例。依上面的反例和 [[der-mateosian-sunyar-1974-attenuation-coefficients]] 的原表定义，已撤回这两项推断。
