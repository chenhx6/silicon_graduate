---
type: source
title: "¹⁴³Eu 两条磁转动候选带的寿命与质子顺排检验"
aliases: ["Rajbanshi 2014 143Eu", "¹⁴³Eu DB I 与 DB II"]
created: 2026-12-19
updated: 2026-12-19
status: ai-draft
source_type: journal-article-experiment-and-model
reading_depth: deep-read
title_original: "Multiple magnetic rotational bands based on proton alignment in 143Eu"
authors: ["S. Rajbanshi", "Abhijit Bisoi", "Somnath Nag", "S. Saha", "J. Sethi", "T. Bhattacharjee", "S. Bhattacharyya", "S. Chattopadhyay", "G. Gangopadhyay", "G. Mukherjee", "R. Palit", "R. Raut", "M. Saha Sarkar", "A. K. Singh", "T. Trivedi", "A. Goswami"]
journal: "Physical Review C"
year: 2014
volume: "90"
issue: "2"
pages: "024318"
doi: "10.1103/PhysRevC.90.024318"
language: en
canonical_source: "S. Rajbanshi et al., Physical Review C 90, 024318 (2014)"
canonical_edition: published
citation_key: "rajbanshi_2014_143eu-multiple-magnetic"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊版首页核对原题、16 位作者顺序、卷期、文章号、DOI 和出版日期，逐页核对页脚及同目录清单。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2014-143eu-article.pdf"
raw_sha256: "4cc410dfadea231ad55d94b35a247e91006a58b876d31cc69ae82ecc80f7931d"
raw_storage_status: archived-local
archive_required: true
nuclei: ["143Eu"]
reaction: "116Cd(31P,4n)143Eu"
experiments: ["TIFR INGA"]
models: [SPAC, TRS]
observables: [ADO, linear-polarization, level-lifetime, B-M1, rotational-frequency]
methods: [gamma-gamma-coincidence, Compton-polarimetry, DSAM]
tags: [143Eu, magnetic-rotation, shears-mechanism, proton-alignment, DSAM]
---

# ¹⁴³Eu 两条磁转动候选带的寿命与质子顺排检验

## Summary

两条相反宇称的偶极带各有三个随自旋下降的 $B(M1)$ 中心值，符合剪刀闭合时横向磁矩减小的预期。作者把高激发带的增强归于多一个 $h_{11/2}$ 质子顺排。**表 II 中两带唯一共同的初态自旋是 $43/2$，其中正宇称态只给出强度下限。** 因而同自旋增幅和具体质子占据的证据弱于带内趋势（§I、表 II、图 5、§IV）。

## Bibliographic Record

S. Rajbanshi 等，*Physical Review C* **90**, 024318，2014 年 8 月 22 日出版。[刊版原件](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2014-143eu-article.pdf)共 521,266 字节，实算 SHA-256 与[馆藏清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)对应条目一致。

## Scope and Reading Depth

- **Covered scope**　全文第 024318-1 至 024318-7 页，下文用末位页码。逐页核读摘要、§§I–V、图 1–6、表 I–II 及脚注、模型公式、致谢与参考文献。
- **Not covered**　引文本身的原始数据、独立勘误检索、逐事件符合谱、完整侧馈与阻止本领输入、SPAC 数值程序。以下复算以刊表为起点。

## 从符合关系到宇称

作者用靠近 $N=82$ 壳隙、$Z=64$ 亚壳隙的 ¹⁴³Eu 检验两条带能否主要靠改变质子组态形成。文献 [23] 用 ¹¹⁰Pd(³⁷Cl,4n) 已报告这两条级联，宇称暂定。本次 ¹¹⁶Cd(³¹P,4n)¹⁴³Eu 采用 148 MeV 束流、2.4 mg/cm² 的 99% 富集靶和 14.5 mg/cm² 铅衬，TIFR 的 19 台反康普顿 Clover 记录约 $4\times10^9$ 个二重及以上符合事件，分选时间窗 100 ns。两次布居可交叉核对纲图，表 II 寿命只来自本次 INGA 采集（第 1–3 页，§§I–III）。

- **角分布和偏振**　ADO 比 $R_\theta=I(140^\circ)/I(90^\circ)$ 在另一轴对其余角度开门，伸展偶极、四极的参照约为 0.6、1.6。90° 康普顿不对称度 $A=(aN_\perp-N_\parallel)/(aN_\perp+N_\parallel)$，源标定 $a=0.98\pm0.02$，$P=A/Q$ 的灵敏度 $Q$ 沿用文献 [20]。845.5 keV 的 $R_\theta=1.88(22)$、$P=-0.37(25)$ 被指认为 $\Delta I=0$ 的 M1，说明须核对自旋差（第 2–3 页，表 I）。
- **带内与带间**　图 1 和表 I 从 $35/2^{(+)}$ 起列出 DB I 的 188.2、275.5、361.3、459.6、572.2、537.0 keV，从 $41/2^{(-)}$ 起列出 DB II 的 228.3、303.2、408.8、517.1、565.0 keV。两带分别有四条和两条带内线测得负 $P$。DB II 到 DB I 的 649.8、806.7 keV 分别有 $(R_\theta,P)=(0.74(9),+0.35(21))$、$(0.87(11),+0.67(38))$，作者据此指认 E1。单线偏振误差较大，940.0 keV 缺 $P$，保留其 (E1) 及表中括号。
- **伴随支路复核**　由表 I 沿两条路径求 $E(43/2^-)-E(43/2^+)$，得 $806.7-459.6=347.1$ 和 $649.8-303.2=346.6$ keV，差 0.5 keV。表 I 以 293.4 keV 强度为 100，$I_\gamma>15$ 时能量误差为 0.1 keV，其余为 0.3 keV。$43/2^-$ 的 228.3、806.7 keV 两支相对强度为 11.6(14)、9.4(16)，误差未含小于 5% 的效率修正不确定度。

## Key Results

### 寿命与磁偶极强度

表 II 的全 Clover 结果如下。$\tau$ 来自多普勒频移衰减法（DSAM）线形拟合，$B(M1)$ 由寿命和衰变分支推得。表 I 将 188.2、228.3、517.1 keV 暂指认为 (M1)。

| 带 | 初态 $I^\pi$ | $E_\gamma$（keV） | $\tau$（ps） | $B(M1)$（$\mu_N^2$） |
| --- | --- | ---: | ---: | ---: |
| DB I | $37/2^+$ | 188.2 | $1.10^{+0.20}_{-0.17}$ | $2.86^{+0.52}_{-0.44}$ |
| DB I | $39/2^+$ | 275.5 | $1.23^{+0.15}_{-0.12}$ | $1.99^{+0.24}_{-0.19}$ |
| DB I | $41/2^+$ | 361.3 | $0.99^{+0.14}_{-0.10}$ | $1.15^{+0.16}_{-0.12}$ |
| DB I | $43/2^+$ | 459.6 | $\leq 1.22$ | $\geq 0.48$ |
| DB II | $43/2^-$ | 228.3 | $0.79^{+0.14}_{-0.12}$ | $2.93^{+0.52}_{-0.45}$ |
| DB II | $45/2^-$ | 303.2 | $0.52^{+0.10}_{-0.08}$ | $1.77^{+0.34}_{-0.27}$ |
| DB II | $47/2^-$ | 408.8 | $0.63^{+0.10}_{-0.08}$ | $1.32^{+0.21}_{-0.17}$ |
| DB II | $49/2^{(-)}$ | 517.1 | $\leq 0.55$ | $\geq 0.75$ |

作者在带下开门，用 LINESHAPE 按 1.5 fs 步长计算反冲速度，联合拟合 65°、90°、140° 谱。图 3 的 303.2、408.8 keV 有污染峰分量。537.0、565.0 keV 统计不足，572.2 keV 受强 569.6 keV 线干扰。两带各自最高可拟合态假定 100% 侧馈，给出寿命上限、强度下限（第 3–5 页，图 2–3、表 II 注 a、b，图 5b 上箭头）。

所报寿命误差来自 $\chi^2$ 极小值附近，未计可达 15% 的阻止本领系统误差。DB I 同次采集的单晶分析给出 $B(M1)$ 依次为 2.48、1.84、0.97、$\geq0.37$ $\mu_N^2$，支持几何处理下的同向趋势。图 4 只展示其中两条线。两种处理共享事例和阻止本领，DB II 也缺单晶对照（第 4–5 页）。DB II 的 45/2 与 47/2 两点按刊表误差展开分别为 1.50–2.11 和 1.15–1.53 $\mu_N^2$，有重叠。

### 剪刀与核芯的耦合

作者的主轴推转剪刀模型（SPAC）将剪刀角动量与核芯转动 $\mathbf R$ 耦合。总能量含 $R^2/[2J(I)]$ 和 $v_2P_2[\cos(\theta_1-\theta_2)]$。图 6 在 $\hbar\omega=0.210$ MeV 的总 Routhian 面（TRS）给出两套假定组态的弱长椭球极小值 $\beta_2\approx0.10$。据此取粒子沿转轴、空穴沿形变轴的初始排列，固定 $\theta_2=0$ 后对 $\theta_1$ 极小化（第 5–6 页，§IV）。

| 带 | 作者采用的组态 | $(j_1,j_2)$（$\hbar$） | $v_2$（MeV） |
| --- | --- | --- | ---: |
| DB I | $\pi(h_{11/2})^2(g_{7/2})^{-1}\otimes\nu(h_{11/2})^{-2}$ | (11.5, 8) | 0.95 |
| DB II | $\pi(h_{11/2})^3(g_{7/2})^{-2}\otimes\nu(h_{11/2})^{-2}$ | (12, 8.5) | 1.40 |

图 5 两带共用 $g_1=-0.01$、$g_2=1.21$，图 5a 标出 $J_i=4.9$、$J_f=9.0$（原图单位 $\mathrm{MeV}^{-1}$），$I_{\mathrm{tr}}=21.5$、$\Delta=0.60$。作者认为跨 $Z=64$ 激发一个质子可同时解释宇称翻转、转动频率与磁强度。

## Competing Interpretations and Limitations

若固定质子组态，作者认为中子进入 $i_{13/2}$ 能量代价较大，所试中子激发方案难以同时重现实验频率与 $B(M1)$。文中只画出优选方案，缺替代曲线、拟合优度差和参数相关性。核芯转动惯量、刃长及相互作用均可影响比较，表 II 又缺绝对 $B(E2)$，组态混合与随自旋改变的集体性仍需检验（第 5–6 页，§§IV–V）。

## Analytical Reconstruction · 最小检验

1. **同自旋增幅。** §IV 讨论约 $2\,\mu_N^2$ 的增强。固定 DB II 的 $43/2^-$ 中心值 2.93 后，由表 II 得 $\Delta B=B_{\mathrm{II}}-B_{\mathrm{I}}\leq 2.45\,\mu_N^2$。这是条件上界，差值符号仍待定。固定 459.6 keV 的分支与混合比，利用 $B(M1)\propto1/\tau$ 和表中成对限值，可得 $B_{\mathrm{I}}\tau_{\mathrm{I}}\approx0.48\times1.22=0.5856\,\mu_N^2\,\mathrm{ps}$。增幅为正要求 $\tau(43/2^+)$ 大于约 0.20 ps，增幅达 $2\,\mu_N^2$ 则对应约 0.63 ps。

   可先用 649.8 keV 馈入门与原带下门分别拟合 459.6 keV 线形，显式处理馈入延迟、侧馈和共同阻止本领，再联合 228.3 与竞争的 806.7 keV 分支传播误差。若差值区间跨零，带间增强对质子顺排的鉴别力随之减弱。

2. **零核芯极限。** 由图 5 的固定刃长和三角不等式，$R\geq I-j_1-j_2$。表 II 各带最高自旋态 $43/2^+$ 与 $49/2^{(-)}$ 分别要求 $R\geq2\hbar$ 和 $R\geq4\hbar$。有双侧误差的 $41/2^+$ 与 $47/2^-$ 也至少需 $1\hbar$ 和 $3\hbar$。该反例排除这套刃长下仅靠闭合到达高自旋的方案。要区分核芯贡献与换组态，需在共同的惯量及有效 $g$ 因子约束下比较质子、中子两解，并用同带跨越 E2 强度或上限检验集体性。

## 关键主张

| ID | 陈述 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| Eu1 | 符合、ADO 与偏振支持两条异宇称级联 | experimental-criterion | direct | 第 2–3 页图 1、表 I | single | medium |
| Eu2 | 两带各有三项双侧误差和一项单侧限值 | experimental-fact | direct | 第 4–5 页图 2–4、表 II 注 a、b | single | medium |
| Eu3 | 选定组态下 SPAC 可描述带内衰减和频率趋势 | model-result | indirect | 第 5–6 页图 5–6 | single | medium |
| Eu4 | DB II 源于额外的质子顺排 | author-interpretation | indirect | 第 6 页 §IV 右栏、§V | single | medium |
| Eu5 | 同自旋增强幅度未定，固定刃长需核芯贡献 | our-inference | indirect | 表 II、图 5，以上两项复算 | single | medium |

## Knowledge Impact and Learning Decision

本例支持 [[shears-mechanism]] 按组态检验闭合的做法，限制 [[magnetic-rotation-and-shears-mechanism]] 中忽略核芯并要求严格单调的近似。两带间的 E1 连线不足以确定一次带内交叉或剪刀重开，与 [[rajbanshi-2014-142sm-article]] 对照时应区分带间连线和带内强度的证据。

## Extracted Pages

第 2–5 页定位 ¹⁴³Eu 高自旋 DB I、DB II 的跃迁与寿命，第 5–6 页定位组态比较。图 5 的星号沿用文献 [18] 的 [[podsvirova-2004-141eu-dipole-lifetimes|¹⁴¹Eu 寿命资料]]，只作邻核对照。[[wang-kailong-2017-37s-143eu-lifetimes-thesis|¹⁴³Eu 低激发态定时]] 涉及另一能区。

## Agent self-audit triage

- **P0**　表 II 的 43/2⁺ 寿命为上限。两带同自旋的增强量不能用中心值减下限直接确定，按 Eu5 仅引条件上界。
- **P1 · Eu1–Eu2、Eu5（remains-open）**　表 I 的 228.3 keV 缺偏振，表 II 的 459.6 keV 受侧馈限制。优先核对原谱、分支、转换与混合修正，按上述门重拟合同自旋差值，保留两处单侧约束。
- **P1 · Eu3–Eu4（remains-open）**　第 5 页印出的混合二阶偏导为零不足以保证二维极小。复算时按第 6 页的一维条件核查极小值，并取得中子方案的参数和残差后再评估排他性。
