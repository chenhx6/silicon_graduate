---
type: source
title: "Rajbanshi 等 2025 年的 ⁸²Kr 双中子横向摆动候选与旋称伙伴对照"
aliases: [82Kr TW1 TW2, 82Kr QB1 SP]
created: 2026-12-19
updated: 2026-12-20
status: active
source_type: experimental-paper
reading_depth: deep-read
title_original: "Conclusive evidence of a two-neutron multiphonon transverse wobbling mode in 82Kr"
authors: ["S. Rajbanshi", "R. Palit", "Habibur Rahaman", "G. Manna", "Sajad Ali", "S. Chakraborty", "G. H. Bhat", "S. Jehangir", "J. A. Sheikh", "F. S. Babra", "R. Banik", "S. Bhattacharya", "S. Bhattacharyya", "P. Dey", "Md. S. R. Laskar", "G. Mukherjee", "S. Nandi", "H. Pai", "Rajkumar Santra", "T. Trivedi"]
journal: Physical Review C
year: 2025
volume: "111"
pages: "L061301"
doi: "10.1103/PhysRevC.111.L061301"
canonical_source: "https://doi.org/10.1103/PhysRevC.111.L061301"
language: en
citation_key: rajbanshi_2025_82kr_wobbling
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 出版版首页题名、作者、卷号、文号和 DOI，补件从主文文献 [70] 及下载清单定位。"
raw_file: raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf
raw_sha256: f2f4f7d0c0f4b38e7bb1f55f3e6675da4f3b581e1b2a5994bcd33f48648a7db3
supplement_file: raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf
supplement_sha256: 155a31894ca99620e11734af05f00b565c255a184ae075ec30e5e3354575d25f
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
reaction: "76Ge(9Be,3n)82Kr"
reactions: ["76Ge(9Be,3n)82Kr"]
experiments: [INGA-TIFR]
models: [TPSM]
methods: [DSAM, DCO, linear-polarization, gamma-gamma-gamma-coincidence]
observables: [mixing-ratio, B-E2, B-M1, lifetime, wobbling-energy]
tags: [82kr, wobbling, signature-partner, two-quasiparticle, triaxiality]
---

# ⁸²Kr 的 TW1 与旋称伙伴有何区别，TW2 又多了一层什么假设？

## Bibliographic Record

S. Rajbanshi 等，*Physical Review C* **111**, L061301，2025 年 6 月 2 日发表。[主文](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf)与[期刊补充材料](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf)合用。以下页码分别从各 PDF 首页计。

## Scope and Reading Depth

- Covered scope 包括主文 1–7 页的科学主线、图 1–4 和表 I，补件 2–8 页的门、标定、布居与寿命处理，图 1–10、表 I–V 及附录 A 的收敛检验。重点逐行核对补表 II、III 与主表 I。
- Not covered 包括原始符合事件、逐门效率和本底协方差的重建、全部线形重拟合、TPSM 程序复现。补件附录中的逐次程序日志仅用于核查作者选取模拟规模的理由。

## Summary

同一组偶自旋 QB1 态接受两条奇自旋带的馈入。作者报告的 TW1 带间电四极强度在能逐点比较的 9、11、13 自旋处均高于 SP。TW2 的关键证据则是一条相对强度比和两条有混合比的带间线。将 TW2 指认为第二个摆动声子，需要额外检验它对 TW1 的选择性及绝对强度。

## Paper Question and Scientific Motivation

作者在第 1–2 页提出，能谱上的偶奇分裂也可能由旋称伙伴产生。偶偶核双准粒子情形尤其需要寿命来约束不同带的形变与跃迁强度。本实验在同一核内保留一个竞争分支 SP，因而可以比较相同初始自旋、相同末态的电磁性质。

## Method and Design Logic

- 第 2 页及补件 2–5 页。37 MeV 的 ⁹Be 束先穿过 10.8 mg/cm² 铅层，到达 4.2 mg/cm² 的富集 ⁷⁶Ge 靶时约为 31 MeV，能量不确定度约 0.2 MeV。14 台 Clover 位于 40°、90°、115°、140°、157°，记录约 2.6 × 10⁹ 个二重及以上符合事件。补图 5、6 的双门谱支持分支放置，图示放大倍数只用于显示。
- 补件式 (1)–(6)、表 I。伸展 E2 门下，$R_{\mathrm{DCO}}$ 为待测 157°、门 90° 的强度除以交换角度的强度。用 1007.4 keV E1 线校验固定的 $\sigma/j=0.35$。90° 散射给 $P=A/Q$，无偏源几何修正约 1.02(1)。$Q=(a+bE_\gamma)Q_0$ 中 $a=0.51(3)$、$b=-1.16(35)\times10^{-4}$ keV⁻¹，$Q_0$ 中用 MeV 除以 0.511 MeV。多条线共用标定和取向假设。
- 补件 6–8 页、图 9–10、表 III–V。五角 DSAM 联合拟合，优先在上方跃迁开门（GTT），再用结果约束下门（GTB）的侧馈。五步侧馈模型中改变馈入强度所致寿命变化小于 10%，作者给出的 GTT 误差取 $\Delta\chi^2=1$ 加约 5% 阻止本领项的平方和开根。带顶受统计限制，保留上限。附录 A 与表 V 的 1147.8、1383.0 keV 两例从 1 万到 10 万条模拟轨迹分别给 1067 至 1061、215 至 222 fs。该检查只涉及模拟离散化。

## Key Results

| ID | 陈述与证据 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| KR25-1 | QB1 以 3462.2 keV 的 8⁺ 为高自旋参照。TW1 和 SP 的 9⁺ 分别在 4896.5、5012.3 keV。TW2 的 10⁺、12⁺、14⁽⁺⁾ 位于 6476.4、7532.4、8801.3 keV。序号限于本图。 | experimental-fact | direct | 主图 1，补图 1、5–6，补表 II | single | high |
| KR25-2 | TW1 的 1399.8 keV 线给 $R_{\mathrm{DCO}}=0.24(1)$、$P=+0.15(4)$，SP 的 1651.4 keV 线给 1.21(6)、−0.59(20)。二者均馈入 4610.0 keV 的 10⁺。 | experimental-fact | direct | 主图 2，补表 II 第 19 页，补图 7–8 | single | high |
| KR25-3 | TW2 的 1522.2 keV 线给 0.34(5)、+0.14(6)，作者取 $\delta=-2.5^{+0.7}_{-0.9}$。相对于 1055.9 keV 带内线，出带与带内 E2 强度比为 0.69(35)，M1 与带内 E2 比为 0.18(9) μN²/(e²b²)。 | experimental-fact | direct | 主表 I 注 d、e、g，补表 II 第 20 页 | single | medium |
| KR25-4 | 作者按 QB1、TW1、TW2 依次指派零、一、二声子，SP 为非优选旋称伙伴。 | author-interpretation | direct | 主文第 4–6 页 | single | medium |
| KR25-5 | TPSM 的 8ℏ 态在短轴投影 8ℏ 处集中，9ℏ 态在中、长轴的零投影消失。模型在高自旋给出更宽的分布，并高估 TW1 和 SP 的带间 M1。 | model-result | direct | 主图 4 插图及第 5–6 页 | single | medium |

## Nuclear Structure Information

以下为主表 I 的寿命和带间量。括号为原文末位误差。$\delta$ 采用 E2/M1 顺序，$B(M1)$ 的单位为 $10^{-3}$ W.u.。箭头按原注 c 保留单侧界限。

| 初态 | 至 QB1 的能量（keV） | $\delta$ | 平均寿命（fs） | 带间 B(E2)（W.u.） | 带间 B(M1) |
|---|---:|---:|---:|---:|---:|
| TW1 9⁺ | 1434.3(7) | −1.44(14) | $306^{+26}_{-23}$ | $14.0^{+1.8}_{-1.7}$ | $12^{+2}_{-1}$ |
| TW1 11⁺ | 1399.8(7) | −1.52(13) | $208^{+23}_{-19}$ | $16.0^{+2.5}_{-2.3}$ | 11(2) |
| TW1 13⁺ | 1349.0(8) | −1.04(22) | $132^{+23}_{-18}$ | $11.3^{+3.5}_{-3.3}$ | 16(5) |
| TW1 15⁽⁺⁾ | 1237.0(8) | −1.24(24) | ≤144 | ≥6.8 | ≥10 |
| SP 9⁺ | 1550.1(7) | +0.44(7) | $220^{+22}_{-20}$ | 3.2(9) | 33(9) |
| SP 11⁺ | 1651.4(7) | +0.58(8) | $152^{+20}_{-17}$ | $3.9^{+0.8}_{-0.7}$ | 26(5) |
| SP 13⁺ | 1678.0(8) | −0.56(9) | $104^{+22}_{-17}$ | $3.3^{+0.9}_{-0.8}$ | $24^{+7}_{-6}$ |
| SP 15⁽⁺⁾ | 1700.0(9) | +0.52(10) | ≤93 | ≥1.7 | ≥25 |

按刊载混合比中心值，TW1 四条线的 E2 光子份额依次为 67.5%、69.8%、52.0%、60.6%，SP 为 16.2%、25.2%、23.9%、21.3%。1349.0 keV 的混合比误差跨越等份点。1678.0 keV 的 $P=+0.05(2)$ 也说明只看偏振符号会误判。1237.0 keV 的偏振栏仅印正号，1700.0 keV 留空，公开数据不足以逐线重算这两个解的排除力度。

## Authors' Interpretation and Model Results

作者以带内强度相似支撑共同内禀结构。主表 I 在 11⁺ 给出 TW1 和 SP 的带内值分别为 $35.8^{+6.1}_{-5.7}$ 和 $21.1^{+4.7}_{-4.4}$ W.u.，可检验的是量级与变化趋势。带间 M1 的理论偏差提示 TW1 与 SP 可能耦合，作者说明当前计算未包含该效应。两个中子在 $g_{9/2}$ 上的排列及短轴方向来自模型。第 6 页将不同激发结构分别联系到 O(6)、U(5) 的说法需要限定组态。

## Competing Interpretations and Limitations

TW2 只有 1579.8、1522.2 keV 两条至 TW1 的线给出混合比，前者为 −2.1(9)。主表 I 对应能量误差分别为 (8)、(7)，补表 II 均为 (9)，计算使用共同中心值。1459.0 keV 与三条至 SP 的线仍缺 $\delta$。低强度、未给出的联合误差以及可能的组态混合，限制了第二声子指认。TW2 的绝对寿命在主表 I 和补表 III、IV 均无可用数值。

## Analytical Reconstruction

2026-12-19 校核时发现补表 III 把寿命和侧馈时间栏均印成 ps。主表 I 及补表 IV 把相同的寿命数字列为 fs，补表 V 亦用 fs。将 1147.8 keV 纯 E2 的 1061 fs 代入向下跃迁率，忽略内转换得 18.25 W.u.，与刊值 18.3(13) 相符。若照 ps 读取则为 0.01825 W.u.。本库采用 fs。侧馈列还可由补件第 8 页给出的关系在 4610 keV 处估算出 0.304 ps，与表中 301 的 fs 量级相符。侧馈值只用于量级核对。原件和表头照录保留，未见本轮检索覆盖内的正式勘误。

**侧馈外推还存在精度问题。** 对补件第 8 页的外推式取 $E^*=14.73$ MeV、斜率 0.03 ps/MeV，按 QB1、TW1、SP 带顶能量分别得 127.5、180.2、166.3 fs。补表 III 的 140、198、183 分别对应约 0.033 ps/MeV。印刷斜率的舍入可产生这种差别，实际输入待核。补表 IV 的 91、93 两处向下箭头标 c，定义上限的是注 d，按主表 I 注 c 和补表 III 核准方向。

**同母态分支。** KR25-3 两个比值由同一组分支和混合比导出。以主表 I 的中心值和 [[high-spin-lifetime-strength-deformation]] 的率系数重算，1522.2 keV 的 $R_1=0.1793$、$R_2=0.6943$。1271.1 keV 的刊表上限分别为 0.54 和 0.53。令该线纯 M1 或纯 E2，复得 0.596 和 0.529。前一个值与刊载上限有差异，未见具体取限处方。两种纯多极极限互斥，不能同时取到。

**带顶单侧界。** TW1、SP 的两个 15⁽⁺⁾ 态若只代入寿命上限和中心分支、中心混合比，分别给出约 11.65、2.87 W.u.。这与主表 I 的 6.8、1.7 W.u. 下限不同。分支和混合比同时变化会改变界限，原文缺完整联合取限方法，引用时沿用原刊限号和数值。

## Knowledge Impact and Learning Decision

以往 [[pado-se-response-20261208-source]] 使用这批数据校验响应。本轮将逐带证据、寿命单位和 TW2 分支灵敏度并入 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]]。主文第 2 页和文献 [41–44] 中，[[rajbanshi-2014-142sm-article]]、[[rajbanshi-2014-143eu-article]] 提供方法先例，[[rajbanshi-2021-82kr-critical-point]] 和 [[rajbanshi-2024-82kr-antimagnetic-rotation]] 与本研究共用采集。

## Data availability boundary

APS 全文的数据可用性声明写明，支持该论文发现的数据不公开，只能向作者合理请求取得。当前补充材料不含逐事件矩阵、逐角净峰、联合协方差或 ANGCOR 输入。因此 1271.1/1269.0 的分峰、选根和三支联合强度不能从公开附件进一步重拟合。

## 2026-12-20 supplementary gate and lifetime audit

补充材料第 5–6 页对三重符合的门清单给出了明确记录。`gatelist a` 包含
776.6、1044.2、1099.3 和 542.1 keV，`gatelist b` 在此基础上加入
1147.8 和 1383.0 keV，`gatelist c` 加入 1147.8 keV。作者用这些清单分别与
1147.8、1434.3、1550.1、1494.3、1399.8 和 1651.4 keV 线建立共同谱，
并在同一段新跃迁清单中列出 1271.1 keV。该段文字没有把 1271.1 keV 唯一绑定到
某一幅双门图，因此它能固定门清单和跃迁发现范围，不能恢复该线的逐门净计数。

补充材料第 7–8 页还说明，寿命分析优先使用上门（GTT）来消除目标态的侧馈，
再用下门（GTB）提取侧馈时间。对 QB1 的 18⁺、TW1 的 15⁺、TW2 的 14⁺ 和
SP 的 15⁺，GTT 谱受到统计不足影响，作者没有从 GTT 独立提取寿命。TW2 的
14⁺ 因而继续依赖 GTB、五步侧馈模型和由低能级结果外推的侧馈时间。作者报告改变
侧馈强度时寿命变化小于 10%，但该变化没有进入 GTT 缺失状态的联合协方差。

这条原始方法边界使 1271.1 keV 的 DCO 双根检验与 14⁺ 顶部寿命约束保持分层。
公开材料支持相对分支和条件混合比检验，不能把 14⁺ 的单侧寿命界当作独立完整寿命，
也不能据此闭合 TW2 的绝对 (B(E2))。

## 2026-12-20 1271.1/1269.0 邻线原件审计

补充材料第 14–15 页的 Figure 5(a)、(c)、(d) 在部分双门谱中直接以
`1269.0+1271.1` 合并标签显示两条邻近线。Figure 6(a)、(b) 又单独标出 1269.0 keV
作为对照。这个图面证据支持邻线在共同谱中同时出现，提升了门响应混入风险的直接性，
但没有给出两峰面积、峰形、门宽或逐角 DCO 计数。

补充材料第 20 页 Table II 仍明确分开两条跃迁。1269.0(7) keV 是 8801.3-keV
14⁽⁺⁾ 到 7532.4-keV 12⁺ 的带内 E2，(R_{\mathrm{DCO}}=0.98(9))。1271.1(7) keV
是 7532.4-keV 12⁺ 到 6261.4-keV 11⁺ SP 的 E2+M1 连接，(R_{\mathrm{DCO}}=0.41(7))。
两线相差约 2.1 keV。

因此，原件支持“同一部分双门谱中存在邻线共同响应风险”，不支持直接把两线合并成一条，
也不提供混入比例。1271.1 keV 的偏振和混合比栏为空，双根仍然保留。

## Agent Self-Audit Triage

- P0，KR25-3、KR25-4。主表 I 与补表 II 的 12⁺ 衰变分支支持一个相对强度比。将该比直接写成绝对二声子增强会遗漏竞争分支与寿命。按综合页的同初态比较限制措辞，待 1271.1 keV 混合比及 7532.4 keV 态寿命核实。
- P0，寿命量纲。主表 I、补表 III–V 和 1147.8 keV 率式已交叉核对，按上节处理千倍误差风险。
- P1，KR25-2、KR25-5。保留固定取向、两条带顶偏振信息和 M1 残差，重拟合时需逐门取向及联合似然。

## Extracted Pages

主文第 2–6 页，补件第 3–8、10–22、28 页为复算入口。原始混合比定义见 [[lange-kumar-hamilton-1982-multipole-admixtures]]，单位见 [[nndc-e2-weisskopf-direction-and-lifetime-ratio]]。
