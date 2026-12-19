---
type: source
title: "⁷⁹Se 的八极关联、异宇称带与 E1 强度限值"
aliases: ["Rajbanshi 2021 79Se", "Evidence of octupole correlation in 79Se"]
created: 2026-12-19
updated: 2026-12-19
status: ai-draft
source_type: journal-article
reading_depth: deep-read
title_original: "Evidence of octupole correlation in 79Se"
authors: ["S. Rajbanshi", "R. Palit", "R. Raut", "Y. Y. Wang", "Z. X. Ren", "J. Meng", "Q. B. Chen", "Sajad Ali", "H. Pai", "F. S. Babra", "R. Banik", "S. Bhattacharya", "S. Bhattacharyya", "P. Dey", "S. Malik", "G. Mukherjee", "Md. S. R. Laskar", "S. Nandi", "Rajkumar Santra", "T. Trivedi", "S. S. Ghugre", "A. Goswami"]
journal: "Physical Review C"
year: 2021
volume: "104"
issue: "6"
pages: "064316"
doi: "10.1103/PhysRevC.104.064316"
language: en
canonical_source: "Physical Review C 104, 064316 (2021)"
citation_key: rajbanshi_2021_79se-octupole-correlation
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊版首页题名、22 位署名、刊头、出版日期、DOI 和页脚卷期文章号，核对同目录清单。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-79se-article.pdf"
raw_sha256: "f5fcc015a9aa8eaab31f248694214336e28722c8284e8c56e69070001f250da7"
raw_storage_status: archived-local
archive_required: true
nuclei: ["79Se"]
reaction: "76Ge(9Be,α2n)79Se"
reactions: ["76Ge(9Be,α2n)79Se"]
experiments: ["TIFR INGA"]
models: ["3D lattice CDFT (PC-PK1)", "RAT-PRM"]
observables: ["B(E1)", "B(E2)", "B(M1)", "B(E1)/B(E2)", "D0", "level lifetime"]
methods: ["gamma-gamma coincidence", "DCO", "ADO", "linear polarization asymmetry", "DSAM"]
tags: [79se, octupole-correlation, parity-doublet, e1, dsam]
---

# ⁷⁹Se 的八极关联、异宇称带与 E1 强度限值

## Bibliographic Record

S. Rajbanshi 等，*Evidence of octupole correlation in ⁷⁹Se*，Phys. Rev. C **104**, 064316，2021 年 12 月 17 日发表。[刊版 PDF](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-79se-article.pdf) 共 1,050,373 字节，实算 SHA-256 与[馆藏清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)一致。

## Scope and Reading Depth

- **Covered scope**　通读印页 064316-1 至 9，逐图核对图 1–6、表 I–II 及脚注、式 (1)–(3) 和第 6 页无编号偶极矩公式。下文用印页尾号。
- **Not covered**　引文仅核对本篇引述，未取得逐事例数据、线形拟合输入或模型波函数。所核馆藏条目仅列主文。

## Summary

⁷⁹Se 的正宇称带 I 与负宇称带 II 有多条跨宇称连接。最能定量约束八极关联的是 $11/2^-$ 态的寿命和 1626.6 keV 分支，另一条 691.0 keV 弱支的 E1 指认仍属暂定。作者重点比较的 $7/2^-$ 态大偶极矩只有上限。同自旋能差、八极软势面和现有跃迁强度仍容许动态八极涨落及不同中子组态混合，尚难确立静态反射不对称的宇称双重带。

## Method and Design Logic

作者希望在 $A\approx80$ 区从相对分支推进到绝对强度（第 1–2 页 §I）。TIFR 将 37 MeV 的 ⁹Be 经铅衬降至约 31 MeV，以 ⁷⁶Ge(⁹Be,α2n)⁷⁹Se 布居，兼顾产额更高的 ⁸²Kr。INGA 的 14 台反康普顿 Clover 记录约 $2.6\times10^9$ 个二重及以上符合事例，供矩阵和三维谱分析（第 2 页 §II）。

第 3 页式 (1)–(3) 用 157° 与 90° 互换门求 DCO 比，混合比拟合固定 $\sigma/j=0.35$。ADO 比的伴随门取其他极角，90° 线偏振不对称度 $A$ 的伴随门取其他探测器，几何校正为 1.02(1)。图 2(a) 的 137.1 keV 门及插图合门、图 2(b) 的 365.0 与 973.1 keV 合门展示符合关系。蓝色谱段放大四倍，强度取表 I。

## Key Results

| ID | 核对结果 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| Se1 | 共报 13 条跨宇称连接，其中 8 条为新线。全图新增 17 条 γ 线、8 个能级。 | experimental-fact | direct | 第 2–4 页图 1–2、§III、表 I | single | high |
| Se2 | 425.6 keV 的 M1+E2 和 653.3 keV 的 E1 支持 790.5 keV 态为 $7/2^-$。892.0 keV 的 E2 支持 1256.9 keV 态为 $9/2^-$。 | experimental-criterion | direct | 第 4 页表 I、表下左栏 | single | medium |
| Se3 | 1763.7 keV 的 $11/2^-$ 态寿命为 0.5(1) ps。1626.6 keV 线在 E2 门下 $R_{\mathrm{DCO}}=0.58(6)$，$R_\theta=0.67(7)$，$A=+0.07(4)$。 | experimental-fact | direct | 第 4 页表 I，第 5 页图 3(d)，第 6 页表 II | single | high |
| Se4 | 三维格点协变密度泛函理论（CDFT，PC-PK1）给出 $\beta_{20}=0.19$、$\gamma=0^\circ$、$\beta_{30}=0$ 的极小点，沿八极方向较软。 | model-result | direct | 第 5–6 页 §IV，第 7 页图 6，等高距 0.2 MeV | single | high |
| Se5 | 作者以 E1 增强和反射不对称三轴粒子转子模型（RAT-PRM）的符合程度支持价中子驱动的八极关联。 | author-interpretation | indirect | 第 5–7 页图 4–6、§§IV–V | single | medium |
| Se6 | 带 II 减带 I 的同自旋能差在 $I=9/2,11/2,13/2,15/2$ 依次为 1119.8、866.3、1308.9、763.7 keV，未呈连续近简并。 | our-inference | direct | 第 4 页表 I 两带的激发能相减 | single | high |

Se1–3 的新数据来自同次采集，Se1、Se3 的高置信度指向可直接核对的刊表记录。表 I 以 137.1 keV 线强度为 1000。653.3 keV 的 $R_{\mathrm{DCO}}=0.54(5)$、$A=+0.08(5)$ 支持偶极指认，偏振本身的区分力有限。第 4 页右栏把缺 DCO 的 691.0、1484.3、1580.4 keV 及 $A$ 误差涵盖零的 790.4、1484.3、1805.4 keV 都列为暂定 E1，表 I 的括号仅标出其中一部分。正文还将 1436.0 keV 列入等自旋 E1 讨论，表 I 该行的 DCO 栏为空。

### 寿命与派生强度

第 4–5 页 §III A 用多普勒频移衰减法（DSAM）同时拟合 40°、90°、115°、140°、157° 线形，覆盖带 I 六态、带 II 四态。侧馈用五步级联模拟，改变其强度使寿命变化小于 10%。$\chi^2$ 拟合误差另有约 5% 的 SRIM 阻止本领系统项未计入。第 6 页表 II 的 $\tau^a$ 引自旧工作，$\tau^b$ 来自本次测量。下表照录限值方向，原表 ↑ 为下限，↓ 为上限。

| 带 II 母态 | 寿命（ps） | $E_\gamma$（keV） | 分支（%） | $B(E1)$（$10^{-4}$ W.u.） | $\lvert D_0\rvert$（$10^{-2}$ e fm） |
| --- | --- | --- | --- | --- | --- |
| $5/2^-$ | 135(35)，引文 [22] | 365.0 | 100 | 0.8(2) | 4.0(10) |
| $7/2^-$ | 1.2(2) | 653.3，790.4 | 44(2)，36(2) | ≤7.0，≤3.2 | ≤9.4，≤6.4 |
| $9/2^-$ | ≤1.1 | 1120.1，1257.0 | 22(2)，28(2) | ≥0.8，≥0.7 | ≥3.9，≥3.3 |
| $11/2^-$ | 0.5(1) | 691.0，1626.6 | 3(1)，35(3) | 1.0(4)，0.9(2) | 3.2(13)，3.4(8) |
| $15/2^-$ | ≤0.4 | 1805.4，暂定 | 25(3) | ≥0.6 | ≥2.6 |

表 II 脚注 f 在 790.4 keV 行说明以 $\delta(M2/E1)=0$ 取上限。653.3 keV 行标 e，指向旧寿命 [24]，上限符号在第 7 页正文也可见。图 5(b) 中 $5/2^-$ 点沿用 [22]，其余派生偶极矩与对应 E1 强度共用输入。表 I 未给混合比的带内混合跃迁，表 II 按纯 M1 计算 $B(M1)$。$13/2^-$ 态只在表 I 给出分支强度，缺少本次寿命。

## Analytical Reconstruction

按 [[electromagnetic-transition-rates-weisskopf-and-alaga-rules|电磁跃迁率和 Weisskopf 单位]]，取能量单位 MeV、寿命单位 s。用表 II 分支近似光子份额 $b_\gamma$，暂略内转换并取纯 E1，则 $B(E1)=b_\gamma/(1.587\times10^{15}\tau E_\gamma^3)$，单位为 $e^2\,\mathrm{fm}^2$。⁷⁹Se 的 1 W.u. 取 $1.187\,e^2\,\mathrm{fm}^2$。

**同母态分支。** $11/2^-$ 的 691.0、1626.6 keV 支路分别得到 $0.97$、$0.86$，单位同上表。973.1 keV 的 E2 分支为 48(3)%，复得 $B(E2)=44.6$ W.u.，刊值为 $44.6\pm8.9$ W.u.。以表 I 光子强度作比，共同寿命消去。图 4(d)、5(a) 对应的比值为

$$
\frac{B(E1;11/2^-\to9/2^+)}{B(E2;11/2^-\to7/2^-)}
=\frac{1.225\times10^9}{1.587\times10^{15}}
\frac{16.1}{21.3}\frac{0.9731^5}{1.6266^3}
\simeq 0.118\times10^{-6}\,\mathrm{fm}^{-2}.
$$

**偶极矩上限。** 第 6–7 页取 $K_i=K_f=5/2$，以 $B(E1)=3D_0^2\lvert\langle I_iK_i\,1\,0\mid I_fK_f\rangle\rvert^2/(4\pi)$ 换算。653.3 keV 用本次 1.2 ps 寿命得 $6.98\times10^{-4}$ W.u. 和 $0.0945\,e\,\mathrm{fm}$，与刊表上限相符。改用脚注 e 所指旧寿命中心值 1.7 ps，强度降至 $4.93\times10^{-4}$ W.u.。若存在 M2 混入，E1 份额再乘 $1/(1+\delta^2)$。原文未给出限值的置信水平。

## Competing Interpretations and Limitations

RAT-PRM 为模拟八极关联取 $\beta_{30}=0.03$，分别在带 I 的 $9/2^+$ 和带 II 的 $7/2^-$ 对齐计算能量，故带间绝对偏移已受实验约束。图 4(c) 还显示部分 $B(E2)$ 被低估。图 5(a) 的比值更接近 ⁷⁸Br，与作者选作静态形变参照的 ¹⁴⁴Ba、²²⁴Th 有差距。引言举出 ²²⁴Ra 偶极矩近零及反射对称核中八极振动增强 E1 的反例（第 1–2、5–7 页，均按本篇转述）。

第 6 页给带 I、II 的主成分分别为 $\nu g_{9/2}$、$\nu f_{5/2}$，均取 $\Omega=5/2$。第 7 页讨论的轨道空间还包括 $p_{3/2},p_{1/2}$。按球形轨道选择定则，$g_{9/2}$ 与 $p_{3/2}$ 满足 $\Delta l=\Delta j=3$，与 $f_{5/2}$ 则为 1 和 2。后者纯单粒子 E1 受 $\Delta j=2$ 限制。组态混合、核芯极化或粒子耦合八极振动均值得对照。文中缺少 ⁷⁹Se 的直接 E3 矩阵元和同等约束下的竞争模型比较。

### 最小检验

以 1114.3 keV 馈入门选出 $11/2^-$，分别核查 691.0–935.4 和 1626.6–137.1 keV 符合。图 1、表 I 给出 $691.0+935.4=973.1+653.3=1626.4$ keV。两条级联可能产生与直达线重合的符合求和峰。比较单晶与 Clover 加回谱，以不同探测器间的级联计数、效率和侧窗约束[[in-beam-true-coincidence-summing-tcs-correction|真符合求和]]贡献。目前只有刊谱，污染大小待逐事例检验。

在两支均为纯 E1、共用 $K=5/2$ 和同一内禀矩时，$B_{691.0}/B_{1626.6}$ 的角动量系数平方比为 $33/26\approx1.27$。表 I 强度 1.1(2) 和 16.1(14) 给 $(1.1/16.1)(1626.6/691.0)^3=0.89$，表 II 的整数百分比分支给 1.12。复核未舍入分支、混合比和共用门协方差后，若比值区间排除 1.27，应放弃这对支路共用单一内禀矩的近似。相容时仍需 E3 和宇称劈裂检验静态解释。

## Knowledge Impact and Learning Decision

- **supports**　[[octupole-correlation|八极关联]]与 [[intrinsic-dipole-moment|内禀偶极矩]]的证据边界可逐支检查。绝对强度、相对强度和偶极矩共用分支，重复计权会夸大支持力度。
- **methodological-bridge**　[[pado-se-coincidence-provenance-20261210-source|Se–Kr 分选溯源]]引用同篇第 2–3 页，可回查 ADO 与偏振的伴随门定义。该记录与本页共用原文。

## Agent self-audit triage

- **P0**　Se5 已按表 II、图 5(b) 和第 7 页箭头限定。把 653.3 keV 上限当作确定值会夸大与 ²²⁸Th 的相似性。引用时保留限号及 $K$ 条件。
- **P1**　第 6 页表 II 中 Se3 的旧寿命 $1.2^{+0.6}_{-0.4}$ ps 与本次 0.5(1) ps 的标称区间分离，§III A 的总体相符评价难以代替逐态比较。需回查 [22–24] 的寿命定义、馈入及脚注 e 的归属，再评估绝对强度。691.0 keV 的弱支与求和检验须用原谱。

## Extracted Pages

另见 [[rahaman-2026-82kr-negative-parity-octupole]] 图 20(a) 对本实验的引用。表 I–II 及图 4–6 为后续比较的入口，宇称伙伴身份仍属待检验解释。
