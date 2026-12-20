---
type: source
title: "⁸²Kr 的反磁转动候选带 QB2 与寿命限值"
aliases: ["Rajbanshi 2024 82Kr AMR", "⁸²Kr 双剪刀与 QB2"]
created: 2026-12-19
updated: 2026-12-19
status: ai-draft
source_type: journal-article-experimental
reading_depth: deep-read
title_original: "Antimagnetic rotation in the shape-phase transition point nucleus 82Kr"
authors: ["S. Rajbanshi", "G. Manna", "R. Palit", "Abhijit Bisoi", "Habibur Rahaman", "Sajad Ali", "F. S. Babra", "R. Banik", "S. Bhattacharya", "S. Bhattacharyya", "P. Dey", "Md. S. R. Laskar", "G. Mukherjee", "S. Nandi", "H. Pai", "Rajkumar Santra", "T. Trivedi"]
journal: "Physical Review C"
year: 2024
volume: "109"
issue: "6"
pages: "064308"
doi: "10.1103/PhysRevC.109.064308"
language: en
canonical_source: "Physical Review C 109, 064308 (2024)"
citation_key: "rajbanshi_2024_82kr-antimagnetic-rotation"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "刊版 064308-1 题名、17 位作者、卷期、文章号、出版日期及 DOI，核对同目录归档清单。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2024-82kr-antimagnetic-rotation.pdf"
raw_sha256: "636b96d52f8f6df7bf03f52b7c826ab34711d22478f5f77690d61f599b104159"
raw_size: 844918
raw_mtime: "2026-12-08T04:16:44.580634+00:00"
raw_storage_status: archived-local
archive_required: true
comparison_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf"
comparison_sha256: "f2f4f7d0c0f4b38e7bb1f55f3e6675da4f3b581e1b2a5994bcd33f48648a7db3"
comparison_supplement_file: "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf"
comparison_supplement_sha256: "155a31894ca99620e11734af05f00b565c255a184ae075ec30e5e3354575d25f"
nuclei: ["82Kr"]
reaction: "76Ge(9Be,3n)82Kr"
reactions: ["76Ge(9Be,3n)82Kr"]
experiments: ["TIFR INGA"]
models: ["JUN45", "semiclassical rotor plus shears"]
observables: ["lifetime", "B(E2)", "J(2)", "R_DCO", "linear polarization"]
methods: ["DSAM", "gamma-gamma-gamma coincidence"]
tags: [82kr, antimagnetic-rotation, band-termination, dsam, wobbling]
---

# ⁸²Kr 的反磁转动候选带 QB2 与寿命限值

## Summary

⁸²Kr 第二个 $8^+$ 态上方，QB2 的三个有限寿命给出随自旋下降的带内 $B(E2)$，动力学转动惯量与该强度之比上升。作者据此将 $8^+$ 至 $16^+$ 解释为反磁转动（AMR）。**有限值只覆盖 $10^+$ 至 $14^+$。** $16^+$ 只有强度下限和比值上限，仍容许强度回升。2025 年摆动研究沿用同次采集，取 QB1 为零声子参考带。QB2 经多条支线接入 QB1。

## Bibliographic Record

S. Rajbanshi 等，*Physical Review C* **109**, 064308，2024 年 6 月 10 日发表。页码简写为文章号后的页序。主文与两份比对材料的字节数、SHA-256 均与[原件清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)相符。

## Scope and Reading Depth

- **Covered scope**　[2024 年刊版](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2024-82kr-antimagnetic-rotation.pdf)第 1–10 页全文，复核表 I 及脚注、图 1–8、式 (1)–(2) 和第 8 页模型公式。定向比对 [2025 年主文](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf)第 2–4、7 页与[补充材料](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf)第 2、7–8、11、19–22 页。
- **Not covered**　原始逐事件数据、逐门拟合输入和协方差缺失，无法重放线形拟合。早期寿命及邻核磁矩按本文转述。2025 年论文仅核对数据来源、带成员和误差口径。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| Kr24-1 | 符合关系、角关联与偏振支持 QB2 延至 $16^+$，更高四态暂定 $(18^+)$ | experimental-fact | direct | 第 3–5 页，表 I、图 1–3 | single | medium |
| Kr24-2 | 五个角度的线形给出三项有限平均寿命和一项上限 | experimental-fact | direct | 表 I 注 b–e，图 4–5，§III A | single | medium |
| Kr24-3 | 作者以强度下降、比值上升排除平滑终止，主张同轨道双剪刀 | author-interpretation | indirect | 第 1–2、6、8–9 页，图 6–8 | single | medium |
| Kr24-4 | 壳模型在 $16^+$ 预测强度回升，与半经典曲线分歧 | model-result | direct | 第 7–8 页，图 6(a)、7(b,c) | single | medium |
| Kr24-5 | 2025 年沿用采集和部分 QB1 能级，摆动侧带与 QB2 的母态及退激线各异 | our-inference | direct | 两文图 1(a)，2025 年第 2 页及文献 [44]、补表 II | multiple-dependent | medium |

### 如何确定 QB2

TIFR 用迎束的 $10.8\ \mathrm{mg/cm^2}$ 铅衬将 $^9\mathrm{Be}$ 从 37 MeV 降至约 31 MeV（界面不确定度约 0.2 MeV），轰击 $4.2\ \mathrm{mg/cm^2}$、富集度 99% 的 $^{76}\mathrm{Ge}$ 靶，经 3n 道布居 ⁸²Kr。INGA 的 14 台反康普顿 Clover 在 $40^\circ,90^\circ,115^\circ,140^\circ,157^\circ$ 记录约 $2.1\times10^9$ 个归属 ⁸²Kr 的二重及以上事例。式 (1) 通过互换 $157^\circ/90^\circ$ 的观测与 E2 门求定向态角关联比，式 (2) 用 $90^\circ$ 散射计数求不对称度 $A$，几何修正 $a=1.02(1)$，表 I 列线偏振度 $P$（§II）。

图 2 双门谱显示 1392.8 与 1662.4 keV 彼此符合，且与 805.8、1188.9 keV 同现。按表 I 从 $10^+$ 到 $16^+$，四条带内线的相对强度依次为 100.0(29)、50.3(32)、23.4(28)、12.9(21)。另有 212.5(3) keV 支线从 QB2 的 $10^+$ 到 QB1 的 $10^+$，强度 3.9(5)。图 3 四条高能线均伴随下方级联，作者报告四线彼此不符合，故并列馈入 $16^+$。按 1173.0、1354.0、1740.0、1853.0 keV 顺序，$R_{\mathrm{DCO}}$ 依次为 0.90(11)、0.88(9)、0.96(9)、0.86(9)，缺少 $P$，相应的 10239.5(9)、10420.5(8)、10806.5(8)、10919.5(9) keV 母态均暂定为 $(18^+)$。

### 寿命、约化跃迁几率与转动惯量

表 I 的本次测量列为 $\tau^b$。能量用 keV，平均寿命 $\tau$ 和侧馈时间 $\tau_s$ 用 ps，$B=B(E2;I\to I-2)$ 用 $e^2\mathrm{b}^2$，$\mathcal{J}^{(2)}$ 用 $\hbar^2/\mathrm{MeV}$，末列为两者相除的单位。按脚注 c 将箭头译成限值。

| $I^\pi$ | $E_x$ | $E_\gamma$ | $R_{\mathrm{DCO}}$ | $P$ | $\tau$ | $\tau_s$ | $B$ | $\mathcal{J}^{(2)}$ | $\mathcal{J}^{(2)}/B$ |
|---|---|---|---|---|---|---|---|---|---|
| $10^+$ | 4822.4(6) | 805.8(4) | 0.95(4) | +0.52(17) | 1.67(21) | 0.30(3) | 0.14(2) | 10.4 | 74.3(93) |
| $12^+$ | 6011.3(8) | 1188.9(5) | 1.02(5) | +0.57(22) | 0.39(5) | 0.26(3) | 0.09(1) | 19.6 | 217.8(279) |
| $14^+$ | 7404.1(9) | 1392.8(5) | 1.07(6) | +0.45(21) | 0.34(5) | 0.22(2) | 0.05(1) | 14.9 | 298.0(596) |
| $16^+$ | 9066.5(10) | 1662.4(6) | 0.88(7) | +0.59(38) | $\le 0.52$ | 0.17(2) | $\ge 0.01$ | 21.0 | $\le 2100$ |

多普勒频移衰减法（DSAM）采用 LINESHAPE、SRIM 阻止本领和一万条反冲历史，联合拟合五个角度的谱。图 4 在下方跃迁开门（GTB），以五步级联模拟侧馈。图 5 仅对 $10^+,12^+$ 有足够统计在上方开门（GTT），用这两态的寿命约束 GTB 侧馈。$14^+,16^+$ 沿用外推式 $\tau_s=(14.73-E_x/\mathrm{MeV})\times0.03\ \mathrm{ps}$。最高可见展宽线的有效寿命 0.52 ps 也输入下层拟合，故各行相关。它是 1662.4 keV 线的有效寿命输入，不是 16+ 态独立提取的完整寿命。改变侧馈强度使寿命变动小于 10%，作者报告的拟合误差未含约 5% 的阻止本领系统项（第 5–6 页）。表 I 的 $\tau^a=1.7(3),0.56(10)$ ps 来自文献 [26] 的 $10^+,12^+$，旧寿命只覆盖这两态。

### 2026-12-20 GTT、馈入与 16⁺ 上限审计

原文第 5 页和图 5 说明，只有 $10^+$、$12^+$ 状态有足够统计执行上门（GTT）分析。
$14^+$、$16^+$ 的 GTT 谱缺少统计，文中以低能状态结果外推这两态的侧馈时间，并将
最高可见展宽线的 $0.52$ ps 作为 1662.4 keV 线形拟合的有效寿命输入。这个数值支持
表 I 的单侧寿命界，不能作为独立的 $16^+$ 完整寿命测量。

图 3 报告 1173.0、1354.0、1740.0 和 1853.0 keV 四条高能线彼此不符合，同时与
下方 QB1 级联符合。该事实支持作者把它们分别放置为通向 $16^+$ 的并列馈线，但公开
图表没有逐线事件数、随机窗、效率校正后的互符合上限或共同侧馈协方差。四条线不能
直接当作四次独立的 $16^+$ 侧馈测量。

因此，QB2 的 16⁺ 末点同时受三层条件约束。能级放置依赖四条线的符合拓扑，寿命上限
依赖单条 1662.4 keV 线形和外推侧馈，绝对 $B(E2)$ 还依赖分支、转换和阻止本领。公开
材料不足以把这三层压缩成独立的联合似然。

### 2025 年摆动带复用了哪些能级

2025 年 *Physical Review C* **111**, L061301 第 2 页说明同批数据曾用于 AMR 工作，第 7 页文献 [44] 即本篇。补充材料第 2 页的 $2.6\times10^9$ 是采集总数，2024 年第 2 页的 $2.1\times10^9$ 限定为 ⁸²Kr 事例。两文共用装置、阻止本领和侧馈模型，2025 年将约 5% 阻止项计入寿命误差（补充材料第 8 页、表 IV）。按两文图 1(a) 和补表 II、IV 对照，能量均为 keV。

- **共用的 QB1** 从基态经 776.6、1820.8、2920.1、3462.2、4610.0 至 5993.0。2025 年将其作为零声子带，经 7487.3、8960.3 延至 10480.3。该带 $10^+,12^+$ 的退激线为 1147.8、1383.0。2024 年 QB2 从第二个 $8^+$ 起，经 554.3、1096.4 接到 3462.2、2920.1，另经上述 212.5 支线接到 4610.0。
- **最易误配的两态** 为 QB2 的 6011.3(8) $12^+$ 和 TW1 的 6010.2(9) $11^+$。前者经 1188.9 到 4822.4，后者经 1399.8 到 4610.0、经 1114.0 到 4896.5。即使激发能误差区间相交，退激路径也能区分两态。
- **TW2** 的 $10^+$、$12^+$、$14^{(+)}$ 位于 6476.4、7532.4、8801.3，通过 1055.9、1269.0 串联，各有到 TW1 和旋称伙伴带 SP 的分支。2025 年图注限定下标为该图所列状态的编号。QB2 的四条寿命线均未列入 2025 年表 I，不能把 TW2 当作改名的 QB2 或第二次独立寿命测量。

## Competing Interpretations and Limitations

**作者的双剪刀图像。** 第 6–8 页据图 8 的 $N=46$ 同中子素对齐及 ⁸⁴Sr、⁸⁶Zr 的 $g$ 因子类比，为 QB2 取 $\nu(g_{9/2})^{-2}\otimes\pi(g_{9/2})^2$。两中子空穴对齐给 $8\hbar$，反向的两质子绕转轴对称闭合，横向磁矩相消。受泡利原理限制，两质子最多再给 $(9/2+7/2)\hbar$。仅在核芯贡献 $R\approx0$ 且组态固定时，上限为 $16\hbar$。这个自旋上限源于可用的磁量子数，单凭终点仍难区分双剪刀和平滑终止。低自旋 E(5) 解释沿自文献 [25]。

**两种计算的分歧。** 第 6 页引述的早期解释把第二个 $8^+$ 归于质子对。图 6(b) 半经典转子加剪刀模型用四个质子中子对，选 $V_{\pi\nu}=0.9$、$V_{\pi\pi}=0.7$ MeV 拟合 $I(\omega)$，由有效四极矩估计 $\lvert\beta\rvert\approx0.13$，总罗斯面计算约为 0.15。图 7(b,c) 的 NuShellX/JUN45 大空间壳模型在 ⁵⁶Ni 芯外开放质子、中子的 $1f_{5/2},2p_{3/2},2p_{1/2},1g_{9/2}$。至 $16^+$ 质子 $g_{9/2}$ 平均占据偏低，$18^+$ 才明显增加。$10^+$ 至 $16^+$ 的计算强度依次为 0.0500、0.0094、0.0018、0.0231 $e^2\mathrm{b}^2$。前三点偏低，末点回升仍满足实验下限。微观占据对固定双质子图像的支持有限。

## Analytical Reconstruction

- **平滑终止的反证有多强。** 引言的典型平滑终止预期 $\mathcal{J}^{(2)}$ 随 $B$ 下降、比值近常数。前三点比值中心值上升，对此解释不利。惯量本身先升后降，比值又与强度共享寿命输入，辨别力受限。按同带相邻线差分 $\mathcal{J}^{(2)}(I)=4\hbar^2/[E_\gamma(I+2)-E_\gamma(I)]$，能量取 MeV 得 10.44、19.62、14.84 $\hbar^2/\mathrm{MeV}$，第三项与刊值 14.9 略差。把 1173.0(5)、1354.0(5)、1740.0(6)、1853.0(6) keV 四条平行馈线逐一试作延续，得 $-8.17,-12.97,51.55,20.99$。仅末支复现表列 21.0，图 3 和表 I 均不足以指定它为同组态延续。负值只反映试配的能量差变号。
- **半经典归一化。** 第 8 页印作 $B=5(eQ_{\mathrm{eff}})^2\sin^4\theta/(32\pi)$，$\theta$ 为质子角动量与转轴夹角。代入文中 $eQ_{\mathrm{eff}}=1.0\ e\,\mathrm{b}$，即便取 $\sin^4\theta=1$，上界也仅为 $0.0497\ e^2\mathrm{b}^2$，低于前两项实验值及图 6(a) 红线。复现绝对强度还需核对计算实际采用的四极矩定义与归一化。
- **最小检验。** 用原始事例分别以上述四条馈线开门，联合拟合 1662.4 keV 五个角度的线形，逐门检查 1392.8 伴随峰与污染，和 GTB 一起扫描侧馈及共用阻止尺度。在纯 E2、单位分支、忽略内转换的条件下，按 [[roy-2011-cd110-systematics-antimagnetic]] 的 RO11-D26C-005 换算，$B=0.0816/[\tau(\mathrm{ps})E_\gamma^5(\mathrm{MeV})]$。要使 $B_{16}$ 低于 $B_{14}$ 刊表中心值 0.05，$\tau_{16}$ 需超过约 0.129 ps。现有寿命上限容许两侧。实测应带入分支与转换修正，联合比较 $B_{16}-B_{14}$ 的区间。若区间全为正，固定四极矩下单调闭合的预期失效。若跨零，末点的升降仍待辨别。

### 2026-12-19 追溯归一化

原先按第 8 页印出的公式无法达到表 I 前两项强度。本轮回查该式所引的两份原件。文献 [10] [[roy-2011-cd110-systematics-antimagnetic]] 刊版第 323 页式 (1) 与文献 [59] [[roy-chattopadhyay-2011-odd-cd-antimagnetic-rotation]] 作者稿第 4 页式 (9) 均印 $15/(32\pi)$。后者第 3 页将 $\theta$ 定义为单刃与对齐方向的夹角，两刃间角为 $2\theta$。这与本篇采用单刃到转轴的角度相容。

用同一标称 $eQ_{\mathrm{eff}}=1.0$ eb，前人系数允许的峰值为 0.1492 e²b²。取文中近似静止核芯的极限，以 $I=8+9\cos\theta$ 作连续经典几何检验，$I=10,12,14,16$ 给 0.1348、0.0961、0.0461、0.00657 e²b²。前三项落在刊表误差内，最后一项小于刊表下限 0.01。该例忽略核芯增量与相同质子的量子终止限制，未拟合作者的角度。故系数差能解释部分定标疑点，实际计算所用角度、四极矩定义、限值舍入和程序仍需查证。保留印刷式和原始数据。

## 2026-12-20 四条上馈线的门条件补充

正文 Figure 3 使用的 gate list d 把 1173.0、1354.0、1740.0 和 1853.0 keV 四条线
与下方 QB1 级联进行比较。作者报告四条线彼此不符合，并将它们放置为通向 9066.5-keV
16⁺ 的并列馈线。共同符合关系有一个原文限定，1383.0-keV 线不属于该共同下游符合集合。

因此可复用的直接表述是：四条高能线支持共同下游拓扑和并列馈入放置，1383.0-keV
例外应保留在门清单中。该结果没有提供逐线事件数、随机窗、效率校正互符合上限或
共同侧馈协方差，不能把四条线当成四次独立的 16⁺ 侧馈测量。

## Knowledge Impact and Learning Decision

本篇给 [[antimagnetic-rotation]] 和 [[band-termination]] 增加同轨道质子与中子空穴的候选例。借鉴 ¹¹⁰Cd 的逐线差分与有效寿命检查，发现 $16^+$ 的惯量依赖馈线选择，相关分支及归一化对照见 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]]。

## Agent self-audit triage

按[摄入策略](../../system/workflows/ingest-strategies.md#agent-self-audit-triage)核查。

- **P0**　Kr24-3 的定标问题已隔离。第 8 页及所引两式相差三倍，图线的绝对定标仍缺计算输入。引用时仅据表 I 说明前三点趋势，末点只作界限。
- **P1**　Kr24-2、3 的末点与模型定标仍待逐门谱和原计算输入。按图 1(a) 与第 6、8 页正文记带头 4016.5 keV，第 3 页写 4016.1、图 6(b) 图注写 4106.5。$10^+$ 强度取表 I 的 0.14(2)，图 7(b) 标 0.13(2)。分支处理及原始拟合表待核，保留刊内差异。
- **P1**　2025 年补表 III 寿命表头写 ps，数值与该文表 I、补表 IV 的 fs 列相同。比对时采用后两表的 fs。

## Extracted Pages

[[moments-of-inertia]] 用于核对同带差分，[[doppler-shift-attenuation-method]] 用于追踪侧馈与阻止误差，[[signature-tip-shears-discrimination-contract]] 用于核对带身份和电磁分支。
