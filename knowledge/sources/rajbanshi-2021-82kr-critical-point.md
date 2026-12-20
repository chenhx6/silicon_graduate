---
type: source
title: "Rajbanshi 等（2021）⁸²Kr 低自旋 E(5) 临界点的第二族谱与衰变检验"
aliases: ["82Kr E(5) 临界点", "Rajbanshi 2021 82Kr", "Experimental evidence of exact E(5) symmetry in 82Kr"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article
reading_depth: deep-read
title_original: "Experimental evidence of exact E(5) symmetry in 82Kr"
authors: ["S. Rajbanshi", "S. Bhattacharya", "R. Raut", "R. Palit", "Sajad Ali", "Rajkumar Santra", "H. Pai", "F. S. Babra", "R. Banik", "S. Bhattacharyya", "P. Dey", "G. Mukherjee", "Md. S. R. Laskar", "S. Nandi", "T. Trivedi", "S. S. Ghugre", "A. Goswami"]
journal: "Physical Review C"
year: 2021
volume: 104
issue: 3
pages: "L031302"
doi: "10.1103/PhysRevC.104.L031302"
canonical_source: "doi:10.1103/PhysRevC.104.L031302"
citation_key: "rajbanshi_2021_82kr-exact-symmetry"
language: en
edition: published
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊本首页题名、17 位作者、卷期、文号与 DOI，主文文献 [52] 对应刊补首页及清单中的母文标识。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-82kr-critical-point.pdf"
raw_sha256: "8d5b5141396cc82b519d570354eb597883a4259a3278cb321f8290c929f512c4"
supplemental_file: "raw/papers/gpt/query/20261210-pado-se-coincidence-provenance/rajbanshi-2021-kr82-aps-supplement.pdf"
supplemental_sha256: "5b3a95c5a6d41efb7ec812aa53aa9615f8811de484628209ad6413154f3e1492"
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
reaction: "76Ge(9Be,3n)82Kr"
residual_nuclei: ["82Kr"]
experiments: [TIFR-INGA]
models: ["E(5)", "IBA", "U(5)", "O(6)"]
observables: ["level energies", "branching ratios", "DCO", "linear polarization", "mixing ratio", "lifetime", "B(E2)"]
methods: [gamma-gamma-coincidence, doppler-shift-attenuation-method]
tags: [82kr, critical-point-symmetry, gamma-soft, iba, dsam, e2]
---

# ⁸²Kr 的低自旋谱能把 E(5) 临界点限定到什么程度？

## Summary

2172 keV 的 $0^+$ 态及其上方 3286 keV 的 $2^+$ 态给出两条约 12 W.u. 的 E2 跃迁，支持球形振子 U(5) 到 $\gamma$ 软转子 O(6) 之间的临界区解释。作者据第二族谱提出“精确 E(5)”。其中几项强度更接近六玻色子计算，理想谱的简并和零强度预言却有直接反例。**⁸²Kr 可作临界区候选，精确对称性和临界点的唯一性仍缺证据。**（主文第 4–5 页图 4–5，刊补表 II–III）

## Bibliographic Record

S. Rajbanshi 等，*Physical Review C* **104**, L031302（2021 年 9 月 7 日，Letter）。[主文](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-82kr-critical-point.pdf)和[同文刊补](../../raw/papers/gpt/query/20261210-pado-se-coincidence-provenance/rajbanshi-2021-kr82-aps-supplement.pdf)来自同一实验。两份文件分别为 999037、754227 字节，SHA-256 与[主文清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)和[刊补清单](../../raw/papers/gpt/query/20261210-pado-se-coincidence-provenance/manifest.json)逐项相符。

## Scope and Reading Depth

- **Covered scope**　通读刊本 L031302-1 至 6 和刊补第 1–13 页，核对主文图 1–5、表 I、式 (1)，刊补图 1–8、表 I–III、式 (1)–(6)。下文按各自 PDF 页码定位。
- **Not covered**　缺原始事例、逐门净峰面积、拟合协方差和模型输入文件。复算从刊表出发。前人测量按主文引述，未逐篇复核。

## 实验与态的归属

主文第 1–2 页从已知 $R_{4/2}=2.35$、$R_{6/2}=3.76$ 出发，考察首个激发 $0^+$ 上方能否重复基态族结构。图 1 的态序只覆盖本实验所见能级。下文用能量辨认态，$J^\pi_{\xi,\tau}$ 的两下标分别指模型族和族内量子数。

TIFR 的 37 MeV ⁹Be 束先穿过 10.8 mg/cm² 铅衬，以约 31 MeV 入射 4.2 mg/cm²、丰度 99% 的 ⁷⁶Ge 靶，经 3n 道布居 ⁸²Kr。INGA 的 14 台带反康普顿屏蔽的高纯锗四叶探测器取五个角度，双重及以上符合中约 80%（$2.1\times10^9$ 事例）归于 ⁸²Kr。主文第 2 页图 1 报告 9 条新线和 5 个新能级，1113.6 keV 线此前已见于 ⁸²Rb 衰变。

刊补第 2–3、6–8 页用 E2 门测量 DCO 比值 $R_{\mathrm{DCO}}$，分子取 $140^\circ$ 待测线、$90^\circ$ 门，分母互换角度。作者用 1007.6 keV E1 线选取 $\sigma/j=0.35$。$90^\circ$ 线偏振 $P=A/Q$ 的灵敏度由同批强线标定。1810.6 keV 高于表 I 标定上端 1650.4 keV，需外推 $Q$。刊补图 4 在 $2^+\to2^+$ 假设下联合拟合 $R_{\mathrm{DCO}}=0.64(6)$、$P=+0.06(6)$，给出 $\delta=-2.8^{+0.9}_{-1.4}$。

## Key Results

下表能量用 keV，平均寿命用 ps，$B(E2)$ 用 W.u.。括号为刊表末位误差，按主文表 I 注 b，向下箭头表示上限，向上箭头表示下限。

| ID | 陈述 | claim_kind | evidence_level | locator | source_independence | confidence |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | 2172 的 $0^+$ 寿命 0.6(1)。1395.3、696.9 两支分别到 777、1475，分支为 99.5(10)%、0.5(10)%，强度 12.1(20)、2.0(40)。弱支与零相容。 | experimental-fact | direct | 主文图 1、表 I，刊补图 8(a)、表 II | single | medium |
| K2 | 3286 的 $2^+$ 寿命 0.5(1)。1113.6 E2 到 2172，分支 28.1(21)%，强度 12.7(27)。1810.6 M1/E2 到 1475，分支 71.9(21)%，E2 强度 $2.5^{+0.8}_{-1.1}$。 | experimental-fact | direct | 主文表 I，刊补图 4、6、8(b)，表 II | single | medium |
| K3 | 4560 的 $2^{(+)}$ 与 4759 的 $4^+$ 分别经 1274.6、1473.4 馈入 3286。寿命 $0.5\downarrow$、$0.3\downarrow$，强度 $20.5\uparrow$、$18.5\uparrow$。前者 $\delta=+2.9(7)$ 仅据 DCO，偏振只记负号。 | experimental-fact | direct | 主文图 1、表 I 注 b，刊补图 5、8(c)，表 II 注 c | single | medium |
| K4 | 作者把 2172、3286、4560、4759 依次配为 $0^+_{2,0}$、$2^+_{2,1}$、$2^+_{2,2}$、$4^+_{2,2}$，将 2450 配为 $0^+_{1,3}$，据此主张二阶相变的精确临界点。 | author-interpretation | indirect | 主文第 4 页右栏、图 4(c)，第 5 页结论 | single | low |
| K5 | 相互作用玻色子近似（IBA）取 $H=\epsilon n_d+AP^\dagger P$，$N_B=6$，临界比 $\epsilon/A=2(N_B-1)=10$，调能标 $\epsilon=1.30$。一致 Q 形式另给 $\zeta=0.60,\ \chi=0$。 | model-result | direct | 主文第 4–5 页图 4(b)、图 5、式 (1)，刊补表 III 注 a | single | medium |
| K6 | 1475 的 $2^+$ 直达基态的 1474.8 E2 占 38.0(9)%，强度 1.9(2)。按图 4 的配态，两种计算均标 0。该支与图示零强度预言冲突。 | our-inference | direct | 主文图 4(a–c)、表 I，刊补图 7(b)、表 II | single | medium |

## Competing Interpretations and Limitations

**有限体系和理想极限。** 主文图 4 用文献 [27] 的 $B_0=B(E2;2_1^+\to0_1^+)=21.3(10)$ W.u. 定标。刊补第 13 页表 III 将 $N_B=6$ 的临界 IBA 与 $N_B\to\infty$ 的 E(5) 分列。下表前三行按光子能量标识跃迁，后两行按能级能量标识，均取刊补报值。

| 量 | ⁸²Kr | IBA 临界点 | E(5) | U(5) | O(6) |
| --- | --- | --- | --- | --- | --- |
| $B(1395.3)/B_0$ | 0.6(1) | 0.56 | 0.87 | 1.60 | 0.00 |
| $B(1113.6)/B_0$ | 0.6(1) | 0.61 | 0.75 | 0.93 | <0.54 |
| $B(1810.6)/B_0$ | 0.12(3) | 0.11 | 0.19 | 0.37 | 0.00 |
| $E(3286)/E(2_1^+)$ | 4.23 | 5.10 | 4.80 | 3.0 | 未定义 |
| $E(4759)/E(2_1^+)$ | 6.13 | 6.80 | 6.78 | 4.0 | 未定义 |

用图 1 的圆整能量除以 776.6 keV，得 4.231、6.128，均低于两种临界预言。图 4(a,b) 中第二族的 $2^+,4^+$ 简并，候选态相差 199 keV。刊补表 III 逐项列出的 $\epsilon/A$ 跨 9.2–13.9，主文图 5 的多项比较共享 $B_0$ 和部分寿命。一般的有限玻色子过渡区、同自旋态混合仍可竞争，表中没有联合拟合给出的临界参数区间。

**寿命和误差。** 主文第 3 页图 3、刊补第 10–11 页图 7–8 给出五角度多普勒频移衰减法（DSAM）线形。3286、4560、4759 态未能由上馈门提取寿命，下方门以五步级联模拟旁馈。作者改变旁馈强度时寿命变化小于 10%。所报误差未计入阻止本领约 5% 的系统贡献。$6_1^+$ 的 0.7(1) ps 与主文文献 [27] 的 $4^{+2}_{-1}$ ps 冲突，与主文文献 [36] 库仑激发的 $1.2^{+1.4}_{-0.4}$ ps 在端点相接。作者将旧值偏长归于 $8_1^+$ 馈入。

主文表 I 表注称计入寿命、分支及适用时的混合比误差，刊补表 II 注 b 却称仅计寿命。K1 的 696.9 支若只传寿命误差，得 $2.0\times0.1/0.6=0.33$ W.u.，计入分支的 200% 相对误差才接近刊值 4.0 W.u.。1113.6 支在主文图 4(c) 为 13(5)，两表均为 12.7(27)。1810.6 支除以共同标尺后，主文第 4 页报 0.1(1)，刊补表 III 报 0.12(3)。本页逐线采用表 I、II，模型比较保留表 III 原值。

## Analytical Reconstruction

**同初态复算。** 将刊补表 II 的分支 $b$ 按光子分支处理，忽略差分内转换修正。纯 E2 取 $f=1$，M1/E2 取 $f=\delta^2/(1+\delta^2)$。同一初态的两支满足

$$
\frac{B_a(E2)}{B_b(E2)}
=\frac{b_a f_a}{b_b f_b}\left(\frac{E_{\gamma b}}{E_{\gamma a}}\right)^5 .
$$

- K6 与同初态的 698.4 支比较，后者分支为 62.0(9)%，$\delta=0.6(1)$。复算 $B(1474.8)/B(698.4)=0.0551$，表 I 给 $1.9/34.6=0.0549$。因此调整共同寿命无法恢复模型的零值。
- 2172 态的 $B(696.9)/B(1395.3)=0.162$。2450 态的 $B(1673.7)/B(975.2)=(48.4/51.6)(975.2/1673.7)^5=0.0630$。按本篇在束表值，两态分别偏向 777 和 1475。两表均未给出 2450 的实测寿命，图 4(c) 红线借用 IBA 的 33 W.u. 定标，故只能用分支比检验强度分配。
- 3286 态的 $B(1810.6)/B(1113.6)=0.1997$，与表 I 中心值相除的 0.1969 接近。寿命与 $B_0$ 同时消去。令两支互补，取 1810.6 支的 69.8%–74.0%、$\delta$ 的 $[-4.2,-1.9]$ 和两线各 $\pm0.3$ keV 的极端组合，所得范围为 0.159–0.238。刊补表 III 对应 IBA 为 $0.11/0.61=0.180$，理想 E(5) 为 $0.19/0.75=0.253$。这是刊表端点敏感性检验，缺少相关误差和理论精度，不能据此给出排除显著性。

**最小复验。** 由刊补表 II 算得两条路径 $1113.6+1395.3+776.6=3285.5$ 和 $1810.6+1474.8=3285.4$ keV。刊补第 4 页称图 6(a,b) 可见 1113.6，但第 9 页的显示窗从约 1140 keV 开始。优先在 1473.4、1274.6 两个上馈门中分别取 1113.6 与 1810.6 的净峰面积比，修正效率和门选角关联，用 1395.3 和 1474.8 伴随线交叉确认。须分辨 1473.4/1474.8 近邻，另用侧窗估计本底。若两门结果超出共同误差，先查混峰和配态。若一致，再用联合误差检验上述两个预测，并独立复核 K6 的非零支路。

### 2172 keV 弱支的跨实验修正

2026-12-19，回读 [[meyer-1983-82kr-spectroscopy]] 印刷 2219 页表 I 与 [[nino-2016-82rb-82kr-angular-correlations]] PDF 5 表 I，两套 ⁸²Rb 衰变数据给相同方向的 E2 强度比分别为 4.673、1.487，均大于 1，和本篇 0.162 的偏好相反。共同寿命无法消除这一分歧。两篇另列 1488 keV 的 0⁺，本篇使用的“第二族”是模型配态。引用 K1 时限于本实验，暂停用 696.9 keV 支路作为跨实验一致的选择定则证据。2450 keV 对照和检验路径见 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]]。

## 2026-12-20 2172-keV gate and lineshape audit

补充材料图 6 的代表性门谱分别使用 776.6、698.4 和 1474.8 keV。表 II 将
2172-keV 态的 1395.3-keV 支列为 99.5(10)%、平均寿命 0.6(1) ps、
`B(E2)=12.1(20) W.u.`，696.9-keV 支列为 0.5(10)%、`B(E2)=2.0(40) W.u.`。

补充材料图 8(a) 对 1395.3-keV 线给出 GTB 多普勒线形拟合，并分别画出目标线形、
污染峰和总线形。这个图和表格说明弱支没有被作者简单删除，而是进入了分支和强度表。
公开材料仍没有逐门净峰计数、污染峰参数、积分窗、峰间协方差或完整 LINESHAPE 输入，
因此不能从图 8(a) 恢复 696.9/1395.3 的联合面积，也不能解释该在束弱支为何与
Meyer、Nino 和 Hrynkiewicz 的衰变结果相差一个数量级。

该边界与主文第 3 页关于旁馈模拟和约 5% 阻止本领系统项的说明共同适用。当前在束结果
可以作为同一采集内的分支表和线形拟合记录，不能单独作为跨实验分支排序的裁决。

## 2026-12-20 Table II uncertainty contract

补充材料第 13 页 Table II 的注释 b 明确写出，表中 (B(E2)) 的不确定度只包含寿命
不确定度。对 2172-keV 态，1395.3-keV 强支列为 (99.5(10)\%)、(B(E2)=12.1(20))
W.u.，696.9-keV 弱支列为 (0.5(10)\%)、(B(E2)=2.0(40)) W.u.。弱支的分支误差约为
200%，而表列 (B(E2)) 误差并没有把这项分支不确定度纳入。

同一 Table II 还给出 1395.3-keV 线的 (R_{\mathrm{DCO}}=0.92(13)) 和
(P=+0.41(15))，696.9-keV 线没有对应的 DCO 或偏振栏。该信息支持强支的 E2 归类，
不能为弱支面积提供独立响应约束。

因此，2021 年的 696.9-keV (B(E2)=2.0(40)) 应保留为“寿命误差合同下的表列值”。
它不能直接充当包含分支、门纯度、污染峰和线形协方差的联合弱支强度区间。

## 2026-12-20 Table II visual verification

对补充材料 PDF 第 12 页进行了原图视觉核对。2172-keV 的两行确实分别列为
1395.3 keV、E2、99.5(10)%、(R_{\mathrm{DCO}}=0.92(13))、(P=+0.41(15))、
寿命 0.6(1) ps、(B(E2)=12.1(20)) W.u.，以及 696.9 keV、E2、0.5(10)%、
(R_{\mathrm{DCO}}=1.19(18))、无偏振/混合比、(B(E2)=2.0(40)) W.u.。
页脚注 b 逐字说明 (B(E2)) 的误差只包含寿命不确定度。该视觉核对排除了 OCR 或表格转录
造成的“弱支误差合同”歧义，但仍不能补出分支协方差。

补充材料 Fig. 8(a) 的公开线形图仍提供了一个有限的响应层控制。它把 1395.3-keV
谱线分成 desired、contaminant 和 total 三条曲线，并在 GTB 条件下同时使用五个角度。
图中没有给出各曲线的峰面积、污染参数、积分窗或协方差，因此只能确认弱支相关的污染模板
进入了可视化线形分析，不能从图面恢复 696.9/1395.3 的联合 likelihood。

## Knowledge Impact and Learning Decision

本页按 [[interband-e2-strengths]] 和 [[multipole-mixing-ratio]] 的同初态条件消去寿命，保留 [[doppler-shift-attenuation-method]] 所列旁馈限制。沿用 [[gamma-soft-deformation]] 对单一能谱判据的限制，增加 K6 的分支检验和第二族的能量劈裂作为反例。[[pado-se-coincidence-provenance-20261210-source]] 已用同一刊补核查分选，证据只计一次。[[karakatsanis-nomura-2022-krypton-shape-transitions]] 表 I 复用这些实验结果，[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 对照其微观预言。

## Agent self-audit triage

- P0，K6 的非零支路已回查主图 4 和同初态分支。引用时保留与严格零预言的张力，避免以能谱相近直接认定精确对称。
- **P1**　K1–K3 的分支和寿命需原谱及共同误差复核，尤其是 1113.6 的符合与 4560 的暂定宇称。K4–K6 用于论文时须并列零强度反例、模型归一和寿命限值，检验放宽临界参数后能否同样解释观测。
- **P2/P3**　已核作者、文号、刊补归属及两份哈希。主文图 1 和刊补图 5 的 1113.6 箭头均为绿色，刊补另加红星。按主文第 2 页的逐线说明，首次观测限于重离子反应。

## Extracted Pages

主文第 2–3 页定位谱图、寿命和分支，第 4–5 页定位配态及临界计算。刊补第 7 页核 1810.6 混合比，第 8–11 页核符合与线形，第 12–13 页提供逐线输入和模型对照。
