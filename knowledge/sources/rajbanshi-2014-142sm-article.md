---
type: source
title: "¹⁴²Sm 的形状共存证据、四极带与磁转动"
aliases: ["Rajbanshi 2014 142Sm", "¹⁴²Sm 高自旋带 I–V", "Shape coexistence in the near-spherical 142Sm nucleus"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article
reading_depth: deep-read
title_original: "Shape coexistence in the near-spherical 142Sm nucleus"
authors: ["S. Rajbanshi", "Abhijt Bisoi", "Somnath Nag", "S. Saha", "J. Sethi", "T. Trivedi", "T. Bhattacharjee", "S. Bhattacharyya", "S. Chattopadhyay", "G. Gangopadhyay", "G. Mukherjee", "R. Palit", "R. Raut", "M. Saha Sarkar", "A. K. Singh", "A. Goswami"]
journal: "Physical Review C"
year: 2014
volume: "89"
issue: "1"
pages: "014315"
doi: "10.1103/PhysRevC.89.014315"
language: en
canonical_source: "Physical Review C 89, 014315 (2014), published edition"
citation_key: rajbanshi_2014_142sm-shape-coexistence
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊版第 1 页题名、16 位作者、刊期、文章号和 DOI，与同目录清单核对。第二作者按印本拼作 Abhijt Bisoi。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2014-142sm-article.pdf"
raw_sha256: "d531e93c3a7aa434c26095d053fb4372131f6dfbc15e7da1be9bfff42c624a65"
raw_storage_status: archived-local
archive_required: true
nuclei: [142Sm]
reaction: "116Cd(31P,p4n)142Sm"
reactions: ["116Cd(31P,p4n)142Sm"]
experiments: [INGA-TIFR]
models: [shell-model, SPAC, CNS]
observables: [DCO-ratio, ADO-ratio, linear-polarization, level-lifetime, B-E2, B-M1]
methods: [gamma-gamma-coincidence, DSAM, clover-polarimetry]
tags: [shape-coexistence, triaxiality, magnetic-rotation, high-spin, 142Sm]
---

# ¹⁴²Sm 的高自旋谱能把形状共存约束到哪一步？

## Bibliographic Record

S. Rajbanshi 等，*Physical Review C* **89**, 014315，2014 年 1 月 21 日发表。刊版共 19 页，1,425,974 字节，实算 SHA-256 与[归档清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)对应条目一致。下文页码省略刊页前缀 014315-。

## Scope and Reading Depth

- **Covered scope**　通读第 1–19 页，核对图 1–19、表 I–IV、偏振标定、线形拟合、强度换算及三种模型的假设与结论。
- **Not covered**　原始符合事件、逐门谱和拟合输入未随主文提供。引文按本文转述追踪，未独立复测或重跑模型。

## Summary

**实验支持同一自旋区间内存在四极集体运动和以磁偶极退激为主的不同结构。** I、III 带有约百个 Weisskopf 单位的带内 $B(E2)$，IV 带的 $B(M1)$ 先降后回升。作者把低自旋近球形结构、IV 带磁转动和 I、III 带三轴转动联系起来。形状共存的解释依赖组态计算，尤其要保留随自旋演化的可能。I 与 III 的计算极小相近，单凭这两带还分辨不出两种静态形状（第 11–18 页，图 12–19）。

## Method and Design Logic

¹⁴²Sm 邻近 $N=82$ 闭壳和 $Z=64$ 次闭壳，作者要检验高角动量粒子与空穴能否同时产生剪刀机制和集体四极带。TIFR 用 148 MeV 的 $^{31}\mathrm{P}$ 轰击约 99% 富集的 $^{116}\mathrm{Cd}$ 靶（2.4 mg/cm²，铅背衬 14.5 mg/cm²），经 $p4n$ 道布居。INGA 的 19 台 Clover 覆盖六个角度，100 ns 窗内约 $4\times10^9$ 个二重及以上符合事件。作者用矩阵、三维符合谱和相对强度安放 63 条新线，纲图延至约 12.5 MeV（第 1–4 页，图 3–7）。

定向关联比 $R_{\mathrm{DCO}}$ 交换 140° 和 90° 的观测、开门方向，计算取 $\sigma/j=0.3$。表 II 的 a、b 分别指伸展 E2、纯伸展 M1 门。角分布比 $R_\theta$ 用全角伴随门下的 40°/90° 强度，90° Clover 线偏振 $P=A/Q$ 另需几何不对称和灵敏度标定。表 I 用 Eu 线校准，图 4 验证 907.2、919.9 keV 四极门。表 II 以 741.1 keV 强度 100.0(2) 归一，能量误差为 0.1–0.3 keV，强度误差未含效率校正不确定度（第 2–6、8 页，图 1、2、4）。

## Key Results

跃迁能量均以 keV 表示，括号保留暂定指认。各带共享本次采集、标定与纲图，符合、角比和偏振是同一实验的不同约束。

| ID | 观测与判断 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| I | 从 $18^+$ 向上，578.8、840.0、1078.0 的角比和正偏振支持伸展 E2。1249.0、1406.0 仅有 $R_\theta=1.64\pm0.26$、$1.43\pm0.21$，延至 $28^{(+)}$。 | experimental-criterion | direct | 第 4–8 页 §IV A，表 II，图 3、5(b) | single | medium |
| II | $23^+$ 经 634.5 的 M1/E2 支路接入 I 带 $22^+$。上方 817.3、1040.0 暂定 E2，至 $27^{(+)}$。两线缺偏振，表 IV 缺本带寿命。 | experimental-fact | direct | 第 4–8 页 §IV B，表 II，图 3、5，另见第 11 页 | single | medium |
| III | 544.0 接入 I 带 $20^+$，上方 557.9、815.0、923.8 为 E2，973.0 暂定 E2。544.0 在 578.8、428.0 门下 $P=+0.34\pm0.16$，在 919.9、438.9 门下接近零。作者暂取 E1，整带负宇称待定。 | experimental-criterion | direct | 第 4–8 页 §IV B，表 II，图 3、5(c) | single | medium |
| IV | $16^-$ 至 $22^{(-)}$ 主序列为 286.7、385.2、499.6、621.4、408.0、506.7。双门谱支持重排旧 385.2 位置。$20^-$ 另经 277.1、844.3 退激至同一 $18^-$。 | experimental-fact | direct | 第 5–7、9 页 §IV C，表 II，图 3、6 | single | medium |
| V | 351.8 与 352.0 双峰未解开，强度和 DCO 共用。$17^+$ 附近的延迟成分平均寿命 60(2) ns，254.0 起始门受 252.9 干扰，异能态位置和上部宇称待定。 | experimental-fact | direct | 第 5、7–10 页 §IV D，表 II 注 c、d，图 7、9 | single | medium |
| T | 线形分析给出 I、III 带三个有限 E2 强度和两个下限，IV 带四个有限 M1 强度和一个下限。 | experimental-fact | direct | 第 10–12 页，表 III、IV 及注 a、b，图 10、11 | single | medium |
| C | I、III 带的候选组态均有三轴极小，III 带另有能量更低的竞争组态。 | model-result | direct | 第 16–18 页，图 17–19 | single | medium |
| M | 作者用磁转动解释 IV，用三轴组态解释 I、III，未给 II 找到合适组态。 | author-interpretation | indirect | 第 13–18 页 §§V B–VI，图 14、17–19 | single | medium |
| A | 固定 IV 带 $20^-$ 寿命可限制假设跨级 E2 支路的强度，实际分支仍待测。 | our-inference | indirect | 图 3，表 II、III，第 10 页换算式及下文推算 | single | medium |

### 绝对跃迁强度及单侧界

下表按第 11 页表 III、IV 转录多普勒频移衰减法（DSAM）得到的母态平均寿命及其派生强度。IV 带按伸展 M1 换算。破折号表示该表未给出相应强度。

| 带 | 母态 | $E_\gamma$（keV） | $\tau$（ps） | $B(E2)$（W.u.） | $B(M1)$（$\mu_N^2$） |
| --- | --- | ---: | ---: | ---: | ---: |
| I | $20^+$ | 578.8 | $1.32^{+0.48}_{-0.35}$ | $194^{+71}_{-52}$ | — |
| I | $22^+$ | 840.0 | $0.44^{+0.14}_{-0.10}$ | $99^{+32}_{-23}$ | — |
| I | $24^+$ | 1078.0 | $\leq 0.45$ | $\geq 28$ | — |
| III | $25^{(-)}$ | 815.0 | $0.49^{+0.15}_{-0.11}$ | $103^{+32}_{-23}$ | — |
| III | $27^{(-)}$ | 923.8 | $\leq 0.43$ | $\geq 66$ | — |
| IV | $17^-$ | 286.7 | $1.05^{+0.27}_{-0.21}$ | — | $1.92^{+0.51}_{-0.39}$ |
| IV | $18^-$ | 385.2 | $0.91^{+0.25}_{-0.22}$ | — | $1.10^{+0.30}_{-0.27}$ |
| IV | $19^-$ | 499.6 | $0.76^{+0.37}_{-0.26}$ | — | $0.60^{+0.30}_{-0.21}$ |
| IV | $20^-$ | 621.4 | $1.08^{+0.42}_{-0.26}$ | — | $0.08^{+0.04}_{-0.02}$ |
| IV | $21^-$ | 408.0 | $\leq 0.57$ | — | $\geq 1.50$ |

LINESHAPE 用 Northcliffe–Schilling 阻止本领、五步侧馈级联，同时拟合 65°、90°、140° 谱。各带能辨线形的最高一级假定 100% 侧馈，故三行有效寿命是上限，强度是下限，原文未给置信水平。图 19 的两个上箭头允许更大的 E2 强度，无法由此断定随自旋持续下降。

两表计入拟合和侧馈误差。改变侧馈强度使寿命变化小于 15%。另有阻止本领系统误差，表 III 明说可达 15% 且未计入，表 IV 只列拟合和侧馈。各态共用减速模型，缺少跨态协方差。强度与寿命共享输入，分支比和总内转换系数也未逐行列全。

## Competing Interpretations and Limitations

- **低自旋**　截断壳模型 ANTOINE 取质子、中子 50–82 壳，限制至多三个质子进入 $d_{3/2},s_{1/2},h_{11/2}$，调整单粒子能并将 Bonn-A 两体矩阵元乘 1.25。作者把 $7^-$、低 $10^+$ 异能态分别归于 $\nu h_{11/2}^{-1}d_{3/2}^{-1}$、$\nu h_{11/2}^{-2}$。最低 $3^-$ 和第二个 $10^+$ 的能量再现较差，近球形判断依赖壳结构解释（第 11–13 页，图 12）。
- **IV 带**　半经典剪刀与主轴推转模型（SPAC）引入核芯转动。完全伸展的空穴角动量 $13.5\hbar$ 难以同时重现频率和强度，作者取 $j_1=5.5\hbar$、$j_2=11.5\hbar$。在 $20^-\to21^-$ 附近，组态 $\pi h_{11/2}^{1}\otimes(\nu h_{11/2}^{-2}\pi g_{7/2}^{-n})$ 从 $n=1$ 换到 3，计算剪刀角由约 11° 再开至约 45°。回弯和强度回升支持结构变化，叶片角与小扁椭形变属于模型解释（第 13–15、17–18 页，图 13、14）。
- **I–III 带**　无配对的组态依赖推转 Nilsson–Strutinsky（CNS）计算逐自旋极小化 $\varepsilon_2,\varepsilon_4,\gamma$。图 15 给出近球形、三轴及超形变候选极小，作者称 $\varepsilon_2\approx0.20,\ \gamma\approx38^\circ$ 的三轴极小约在 $20^+$ 发展，约 $32^+$ 成为同自旋最低态。后者及 $\varepsilon_2\approx0.48$ 的超形变解释超出本次观测。图 18 分别取 $18^+$ 和 $21^-$，两幅图展示相近三轴形变（第 15–18 页，图 15–19）。

I 带取 $[10(2),22(20)]$，含两个 $\pi h_{11/2}$ 质子和两个 $\nu(h_{9/2}f_{7/2})$ 中子。若 III 带取负宇称，作者提出把一个中子换到 $i_{13/2}$ 的 $[10(2),22(11)]$。增至三个 $\pi h_{11/2}$ 质子的 $[9(3),22(20)]$ 在图 17(c) 的能量残差更小，图 19 的现有强度难以取舍。I 带 $20^+$ 的 194 W.u. 也明显高于图中约 100 W.u. 的曲线，作者所称符合仅为定性。两带相近的集体性仍容许共同形变下的不同占据及形状涨落。

## Analytical Reconstruction

**II、III 带的弱连线**　按表 II、图 3 和图 5(c)，从共同的 $20^+$ 算起，两个自旋 23 态的能差为 $(840.0+634.5)-(544.0+557.9)=372.6$ keV，与作者安放的 372.2 keV 相差 0.4 keV。表 II 的相对强度仅为 0.8(21)，未定多极性。能量吻合只支持位置，尚缺可定量约束混合的带间矩阵元。

**同自旋检验（本页推算）**　以图 3 的 $9^-$ 为共同参照，按表 II 沿含 438.9、951.8 的级联累加至 I 带 $20^+$，得 4597.9 keV。沿含 907.2、1042.2、621.4 的级联至 IV 带 $20^-$，得 4866.1 keV。两态仅差约 268 keV，宇称相反，可比较退激方式，不能当成同宇称混合对。

IV 带两条路径给出 $20^-\to18^-$ 能差 $621.4+499.6=1121.0$ 和 $277.1+844.3=1121.4$ keV。设有直接跨级 E2 支路，取第一条路径的能差。按第 10 页换算式，分支比 $B_r\leq1$，总内转换系数 $\alpha_t\geq0$，因此即使把全部衰变率给这条支路，也有

$$
B(E2)\leq \frac{0.0816}{(1.121)^5\,\tau_{\mathrm{ps}}}\ e^2\mathrm{b}^2 .
$$

以 MeV、ps 代入，采用 $1\ \mathrm{W.u.}=5.94\times10^{-6}\,142^{4/3}\ e^2\mathrm{b}^2$。表 III 寿命中心值 1.08 ps 给出 **9.70 W.u.**，改用下误差端 0.82 ps 得 **12.8 W.u.**。这是给定寿命的速率上界，未见线的探测上限仍待测定。I 带 $20^+\to18^+$ 的 194 W.u. 明显更强，但组态和波函数重叠也能影响跃迁强度，不能据此求出形变比。单位约定见 [[bm1-electromagnetic-multipoles-and-single-particle-contract]]。

**最小复核**　用 IV 带上方 408.0 和下方 385.2 keV 双门，在 1121 keV 附近拟合本底与峰面积，以 621.4、277.1 两条路径核验布居和效率，计入符合求和、角关联及漏支，报告分支或指定置信度的上限。同步重拟合 $20^-$ 侧馈。若恢复的部分率超出总率，先复查归属、求和峰和寿命。另用 III 带上方 815.0 或 923.8 keV 门复测 544.0 的偏振，分解邻近 543.3 线。若支持同宇称连接，须重选 III 带的 CNS 候选。

## Knowledge Impact and Learning Decision

本例支持 [[shape-observable-matrix]] 关于带内强度、带间连接和势能极小各有适用范围的判断。沿用 [[lifetime]] 的分支与侧馈条件，得到同自旋的条件上界。按 [[dco-ratio]] 保留实际门型，544.0 的两组偏振也说明需要逐门复核。与 [[poves-2020-limits-assigning-nuclear-shape]] 的联系在于形状局域化还需涨落约束。与 [[rajbanshi-2014-143eu-article]] 对照时，注意两篇表中最高可拟合态的寿命限号。

## Agent self-audit triage

- **P0**　表 III、IV 顶部有效寿命只给上限。III 带暂定宇称、IV 带 20⁻ 的条件推算均不足以单独确认形状共存。引用时按同自旋检验的分支假设限定。
- **P1 · III 带与组态**　第 4 页 §IV B 与表 II 支持暂定宇称。图 3 和表 II 另列 $29^{(-)}$，第 17 页总结写至 $28\hbar$。第 15、18 页将第一组中子空穴写作 $g_{7/2}d_{5/2}$，第 16–17 页组态说明出现 $d_{3/2}s_{1/2}$。引用时保留组态简码，待核原计算占据表。第 17 页末引文中的约 20° 与本篇 CNS 的约 38° 分开使用。
- **P1 · 寿命与归属**　表 III、IV 脚注决定三条单侧界。第 10 页的 578.9、815.4 按表 II、IV 和图 11 记作 578.8、815.0。第 14 页一处写成偶极带 II，按 §V B、图 14 和总结归入 IV。低自旋 $7^-$ 平均寿命在第 9 页与图 8 图注为 205(4) ns，图内为 214(3) ns，图 3 标 214 ns。两值保留，待核勘误或原时间谱。
- **P2/P3**　核对刊版身份、表头单位、图号、页码和归档哈希。

## Extracted Pages

第 1–4 页为动机、采集和角响应，第 5–9 页为逐线表、纲图与门谱，第 10–12 页为时间谱、线形和强度，第 12–18 页为壳模型、SPAC、CNS 与总结，第 18–19 页为参考文献。
