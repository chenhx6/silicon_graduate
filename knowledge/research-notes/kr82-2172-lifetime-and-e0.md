---
type: research-note
title: "⁸²Kr 的 2172 keV 态寿命、E0 标度与 214.8 keV 馈入上界"
aliases: [KR82-E0, KR82-214, 82Kr 2171.7 keV lifetime]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [meyer-1983-82kr-spectroscopy, kemnitz-1984-82kr-collectivity-lifetimes, zemel-1985-82kr-e0, brussermann-1985-82kr-coulomb, goswamy-1994-82br-weak-lines, tuli-2003-82kr-ensdf, kibedi-spear-2005-e0-evaluation, krane-2011-82br-summing, nino-2016-82rb-82kr-angular-correlations, tuli-browne-2019-82kr-ensdf, rajbanshi-2021-82kr-critical-point, kibedi-2022-e0-82kr-evaluation]
created_from: "L4 公开原表的部分宽度和强度平衡检验"
promotion_target: kr82-critical-point-antimagnetic-rotation-and-wobbling
nuclei: [82Kr, 82Rb, 82Br]
tags: [82kr, electric-monopole, intensity-balance, lifetime, branching-ratio]
---

# 2172 keV 态的半衰期和 E0 强度能同时满足原数据吗？

**暂缓采用 2022 年汇编该行的 1.5 ns 及千倍单极强度 0.013(8)。** 与原文所引库仑激发相容的时间量级为 ps。另一次在束测量给出的平均寿命还要短。两次实验的绝对 E2 强度相差明显，现阶段分别保留。直接电子谱对 E0 分量的支持仍在。

## Research Trigger

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 的 KR82-0PLUS 保留三组冲突分支。要用单极矩区分 1488 与 2172 两态，首先须知道其中哪部分约束依赖这些分支。对照 [[kibedi-spear-2005-e0-evaluation]] 和 [[kibedi-2022-e0-82kr-evaluation]] 表 1，2171.7 态的半衰期从约 2 ps 变为 $1.5^{+0.7}_{-0.9}$ ns，同时 $10^3\rho^2$ 从约 7 变为 0.013(8)。按能量、基态 E0 及通往 777 态的 1395 光子配对，避免按在束子谱的 $0_2^+$ 与全谱的 $0_3^+$ 混配。

## Meyer 1983 原峰区核验

Meyer 原刊表 I 把 $696.86(15)$ keV 列为 $2171\to1474$，把 $1395.14(3)$ keV 分为 $2171\to776$ 的 35.1(2) 和 $2656\to1474$ 的 1.3(1)。后者约占该峰总面积的 3.6%，将它全部错误并入 2172 分支时，约化 E2 比从 4.673 变为约 4.506。图 2(b) 的图注明确写有 GAMANAL 对 697 和 698 keV 光峰作峰形分离，图 2(c) 的 777-keV 门谱显示 698 与 711 keV 峰。

这项核验提高了早期分支记录的身份可信度，却没有恢复逐道计数、积分窗、双峰拟合协方差或门响应。因此它排除了一个过于简单的合峰解释，仍不能判断 Meyer、Nino 和 2021 在弱支面积上的差异来自哪一项系统效应。[[kemnitz-1984-82kr-collectivity-lifetimes]] 的独立在束实验明确记录了侧馈时间、由强度平衡得到的侧馈强度、平滑调整以及母态有效寿命形式的级联馈入处理，但其 XML 表 2 没有可靠识别的 2172/2171 keV 直接寿命行。因而它能排除“这篇旧实验完全忽略馈入”的说法，不能把 Kemnitz 本身当作 2172 keV 的旧寿命数值来源。

## 2026-12-20 Kemnitz 1984 的寿命谱系边界

Kemnitz 1984 的出版商 XML 在印刷第 501–503 页明确给出三种方法和适用范围。DSA 用于约 0.25 ps 到数 ps，RD plunger 用于约 2 ps 到 1 ns，脉冲束 γ-r.f. 用于 ns 量级，并报告用后者确认了一个 1 ns 寿命。DSA 还使用多角度及 23°/157° 前后向谱，RD 测量使用 12 个 12–9840 μm 飞行距离。

同一寿命段给出侧馈处理。XML 可读为约 6 MeV 时侧馈时间 `0.12+0.03 ps`，激发能每降低 1 MeV 增加 0.03 ps，最高值一段为 `0.204:0.03 ps`。这些误差和符号在 OCR 中已损坏，本笔记保留原始可读字符串，不将它们改写成对称误差。侧馈强度由强度平衡得到，部分为使能量和自旋依赖平滑而调整，级联馈入用母态有效寿命处理。

这套方法学证据改变了旧解释的边界。Kemnitz 不能支持“旧寿命普遍因忽略侧馈而偏长”，因为正文明确写入了侧馈和级联馈入。它也不能单独解释 2021 年 2172 keV 态的 0.6(1) ps 与历史评价中约 2 ps 的差异，因为表 2 OCR 没有可靠识别 2172/2171 keV 行，缺少该态的原始线形、馈入强度和拟合参数。第 504–505 页 1044 keV 示例显示馈入参数能够把拟合寿命推向不同结果，但该示例属于另一条线，不能数量化迁移到 2172 keV。

2021 年论文还把 Kemnitz 的 $6_1^+$ 历史寿命写为 $4^{+2}_{-1}$ ps，并将其与长寿命 $8_1^+$ 对 1099.3 keV 衰变函数的影响联系起来。这个比较对象不是 2172 keV 的 $0^+$ 态。当前可支持的结论是，Kemnitz 提供了旧实验馈入处理的直接证据和方法学反例，不能作为 2172 keV 旧寿命的直接原始来源。

## 2022 E0 row source-chain audit

The 2022 XML table gives the 2171.7-keV row as $1.5^{+0.7}_{-0.9}$ ns with references [132–134]. Those references are Zemel 1985, Tuli–Browne 2019, and Brüssermann 1985. None of the three directly reports a nanosecond lifetime for this state. Brüssermann supplies a Coulomb-excitation E2 input, Zemel supplies conversion-electron/E0 information, and Tuli–Browne supplies evaluated level and branching records.

The 2005 E0 evaluation lists the same state as approximately 2 ps and cites Zemel 1985 and Tuli 2003. The public 2022 article does not expose a 2171.7-keV input card or worksheet that would explain the change by a factor of about 750. The 1.5 ns value is therefore retained as an unresolved evaluation output and excluded from lifetime-based physical inference.

The literal XML audit adds a unit-level control. The neighboring 1487.6-keV row is printed as
`10(3) ps`, while the 2171.7-keV row is printed as
`1.5^{+0.7}_{-0.9} ns`. The 2005 evaluation prints the same 2171.7-keV state as
approximately `2 ps`. A global ps/ns table transcription cannot account for the isolated row.
The unresolved defect is therefore localized to the 2171.7-keV evaluation input or source
mapping rather than the table-wide unit convention.

## Hrynkiewicz 1970 独立双峰控制

[[hrynkiewicz-1970-82rb-decay]] 的 ⁸²Rb 基态衰变原始实验在表 I 和图 4–5 中明确显示 698.1 keV 双峰。门谱把两项分成相对强度 2.2(7) 与 10.0(10)：弱项与 2172.4→1475.5 的 696.9-keV支路相连，强项与 1475.5→776.9 的 698.1-keV支路相连。1395.5-keV主线相对 776.9 的强度为 37.8(4.0)。

按同样的两支 E2 约化率公式，Hrynkiewicz 给出 $R=1.874$，印刷边际端点约 1.155–2.762。这个独立值接近 Nino 2016 的 1.487，并与 Meyer 1983 的 4.673 和 2021 在束的 0.162 形成第三种历史分支。它直接支持“698峰中包含两条物理线”的事实，不能单独恢复现代联合协方差。

## Grounded Evidence

| 观测或评价 | 可独立使用的量 | 关联输入或反证 |
|---|---|---|
| [[zemel-1985-82kr-e0]] 图 4、印刷 1486 | $I_K(2172)/I_K(2168)=4.1(1.0)$，作者换算 $X=0.097(24)$ | 双峰未充分分开，依赖线心、透射和标定。1488 态的 $B(E0)=3.1(5)$ e²fm⁴ 属于另一母态。 |
| [[brussermann-1985-82kr-coulomb]] 表 II–IV | 1395 光子产额在两角组独立于衰变实验。向下 $B(E2)=45^{+55}_{-33}$ e²fm⁴ 为条件拟合值 | 697/1395 输入取自 Meyer。相位环未定。不把拟合的两个矩阵元当作两次寿命测量。 |
| [[tuli-2003-82kr-ensdf]] 第 3068–3078 行 | $T_{1/2}\approx2$ ps 明指库仑激发。214.8、696.86、1395.14 的相对强度为 90(40)、14.5(6)、100.0(5) | 第一支来自 [[goswamy-1994-82br-weak-lines]]。后来的 [[krane-2011-82br-summing]] 在同一母核衰变只给上限。 |
| [[tuli-browne-2019-82kr-ensdf]] 推荐表第 1、4–5 页 | 2171.81(5) 的半衰期栏空白。214.8 安放带疑问且无强度。1395 仍列约 1.2 W.u. | 对 1395 的推荐值与库仑激发分表共用实验背景，不能重复计权。 |
| [[rajbanshi-2021-82kr-critical-point]] 主表 I、补图 8(a)、补表 II | 1395.3 的线形给平均寿命 0.6(1) ps，强度 12.1(20) W.u. | 2021 年对不能使用上门的状态用五步级联模拟旁馈，并报告改变旁馈强度时寿命变化小于 10%。2172 行不在列出的 GTT 失败状态中，但公开材料仍缺逐门拟合和协方差。主文第 3 页另说明阻止本领约 5% 的系统误差未计入。 |
| [[kemnitz-1984-82kr-collectivity-lifetimes]] 印刷 501–505 页 XML | 旧实验显式使用 DSA、RD、γ-r.f.，侧馈时间、强度平衡和母态有效寿命级联馈入 | 表 2 OCR 没有可靠识别 2172/2171 keV 行。方法证据足以排除“完全忽略馈入”，不足以给出 2172 的旧寿命或修正量。 |

## Provisional Reasoning

### KR82-E0　一个光子分支已经给出寿命上限

对已知向下 E2 光子支，能量用 MeV，强度用 e²fm⁴。沿用 [[bm1-electromagnetic-multipoles-and-single-particle-contract]] 的率常数。因每个额外退激通道贡献非负，

`lambda_gamma = 1.225e9 E_gamma^5 B(E2)` and `T_1/2 = ln(2)/lambda_total <= ln(2)/lambda_gamma`.

采用 [[nino-2016-82rb-82kr-angular-correlations]] 表 I 的 1395.26 keV，1985 发表强度的中心值给上限 **2.378 ps**。把强度取至下端 12，仍只有 **8.917 ps**。反过来，若取 2022 半衰期的下端 600 ps，所容许的强度至多 0.1783 e²fm⁴，与 12 相差约 67 倍。该检验在给定强度后无需指定 697、214.8 或 E0 的份额。强度本身仍受旧拟合假设约束。即便采用推荐表约 1.2 W.u. 的较小尺度，也只有约 4.2 ps 的上限。

对照态 1488 的 711.09 keV 支按 324 e²fm⁴ 且光子份额约 1，得到 9.606 ps，与两版汇编的 10(3) ps 相容。2021 年的 0.6(1) ps 是平均寿命，换算 $T_{1/2}=0.416(69)$ ps。将它与 99.5% 作为光子份额代入，得到 255.98 e²fm⁴，与原表 12.1 W.u. 换算的 256.07 相符。这一步检验单位和归一化，两个输入来自同一次线形分析。

### 绝对单极量随 E2 参照变化

按 2022 年式 (6)、(10) 用 $R_0=1.2A^{1/3}$ fm，$R_0^4=738.715$ fm⁴。初态自旋为零，$10^3\rho^2=1000 X B(E2)/(e^2R_0^4)$。固定该表 $X=0.083(21)$ 可得以下条件值。

| 1395 的 E2 标尺 | $B(E2)$，e²fm⁴ | $10^3\rho^2$ |
|---|---:|---:|
| 1985 年表 IV | 45 | 5.06 |
| 2021 年主表 I | 256.07 | 28.77 |

保留 2021 的强度与 2022 的 $X$，分别取误差同向端点，结果为 17.94–42.01。又固定平均寿命 0.6 ps、只在两支间归一并固定 $X$，改用 Meyer、Nino、Rajbanshi 三套光子份额分别得到 25.24、27.63、28.76。这个操作刻意隔离分支分母的影响，实际重估还须同步更新 $X$ 的 γ 归一和共同误差。两套绝对标尺与表列的 0.013 相差甚远。现有信息不足以认定某一处单位抄错或给出唯一替换值。

### KR82-214　1957 态能否容纳旧强度？

若 214.8 是同一 2172 态到 1957 态的真实分支，母态布居变化不应任意改变其对 1395 的光子比。检验所需的是末态的总退激能力，即使原测量对 215 阈值不敏感也能进行。以 Nino 表 I 的 $I_{776}=100$ 为单位，出口、入口各自求和。

- 出口为 1180.31 和 1956.97，强度分别 0.112(6)、0.043(2)。用 2019 推荐表第 4 页的总转换系数 0.000336、0.000411 得 $D=0.155055$。
- 已知入口为 523.24、699.41、987.60、1230.35、1276.93、1399.31、1608.21、1759.25、1785.85 keV，光子强度合计 $F=0.1285$。表中末态的 1956.91 和 1956.93 两种写法按 2019 衰变表第 4–5 页的共同末态核对。未加这些入口的转换或直接 β 馈入，因此为未知支留下较大空间。评价给出的直接 β 馈入本身由平衡导出，不能重复扣除。

令 $U$ 为未计入的全部退激强度，包括未列光子、非辐射道及净漏计。若已列强度可比且取 $\alpha_{215}=0.0556$，有

$$
\frac{I_{215}}{I_{1395}}\le
\frac{D+U-F}{(1+\alpha_{215})I_{1395}} .
$$

取 $U=0$，先完全忽略已知入口，保守上限 0.03855。再计入 $F$，中心上限 **0.00660**。将出口逐个取高端、已知入口和 1395 逐个取低端，放宽为 **0.01093**。相反地，2003 年推荐比的有利端点仍为 $50/100.5=0.4975$。允许 $U>0$ 再求解，原中心比 0.90 要求至少漏计 3.593 个相对单位，占所需全部出口 95.86%。采用以上有利端点至少漏计 1.859，约占 91.94%。如此大的缺口应能在独立布居、转换电子谱或效率复核中找到。这里的端点均为灵敏度范围。

### 为什么旧表能得到约 1.2 W.u.

以旧评价的 2 ps、三条光子率、E0 总强度 0.011 为输入，统一借用 2019 的转换系数。取 214.8 强度为 90 时，1395 光子份额为 0.4772，得到 1.207 W.u.。在该支为零的对照模型中份额为 0.8729，得到 2.208 W.u.。两组均已保留。该计算可解释旧值的标度，尚无评价工作表证明 2019 年沿用了相同计算。

## Assumptions

1970–2020 年代的指认须按同一母态、同一末态与光子率对齐。所有限值依赖标定与强度定义。若 214.8 另有母态，则跨布居的分支约束随之解除。表中 1957 出口的未知 E0 或漏支由 $U$ 显式承载。使用同样的归一不会消除峰形、本底和选门偏差。

## Competing Explanations

1994 年 §3.3.1 报两线与 776 符合。2011 年 §3 的 619 加 776 同晶求和能解释单谱的部分强度，但一次真级联中的同一 776 不能再完整落在另一台探测器。另一路 215 加 1180 求和可以留下 776。检验时还须考虑不同几何、随机事件和真实近邻。对在束测量，2019 推荐表另列 3951.5 → 2556.184 的 1395.4(5) keV 线。是否出现在所用门内取决于布居及后续路径，能量接近只提供候选。

## Transfer Conditions

该方法适用于缺弱支直测但末态有完整绝对或共归一退激资料的级联。先用出口总和给保守界，再逐项加入确定的其他入口。若直接 β 馈入或推荐强度来自相同平衡计算，必须剔除重复的约束。

## Failure Conditions

对 1957 态若发现可解释上述缺额的漏支、同名态分裂或原表归一错误，应重做上界。若 1395 的拟合强度经同一相位和分支重估发生数量级变化，重新评估寿命约束。原谱、逐核评价输入和相关误差缺失，暂停给出绝对 E0 推荐值。

## Falsification or Reverse Tests

优先取 1180 与 1957 两个独立下门查 215，用 776 门、随机时间窗和相邻能窗核对 1395，并改变源距检验求和。若获得在束原数据，用 1113.6 上门重取 1395 线形，并以 1081.3 门检验通向 2556 态的候选路径。初态、末态和自旋以实测符合为准。新库仑激发拟合应独立改变 697/1395 分支，并保留相位分支和分角组残差。

## 2026-12-20 Goswamy Table III control

Goswamy 1994 的 XML 表 3 只给出 619–698、619–698–776、698–776 和
554–(619)–698 keV 方向关联。相应的 (A_{22},A_{44}) 为

| cascade | (A_{22}) | (A_{44}) |
|---|---:|---:|
| 619–698 | 0.094(61) | 0.049(84) |
| 619–698–776 | 0.0001(149) | 0.004(21) |
| 698–776 | −0.321(33) | 0.254(15) |
| 554–(619)–698 | −0.020(17) | −0.009(23) |

这组表值可以作为 619/698/776 历史级联和干扰修正的直接控制。它没有 214.8–1180.1
或 214.8–1395.2 的方向关联，因此不能把 619 级联证据迁移成 214.8–1180.1
直接符合。当前结论继续保持为：Goswamy 给出 776.5 共同符合、1180.1 直接强度和
历史 619 门控制，但没有直接闭合 214.8–1180.1。

## Open Questions

KR82-E0 的下一项仍是查明 2022 年这行的隐藏输入卡或状态匹配。公开 XML 的引用链已证实没有直接纳秒寿命来源，Meyer 原件的 3.6% 邻级项也不足以改变冲突方向，不能再把完整合峰作为主解释。KR82-214 的关键是原门内的 215 与 1180 是否真正符合。2026-12-20 对 Goswamy 1994 原始 XML 的逐段核对确认，表 1 直接列出 `I(1180.1)=0.129(5)`，并重申 214.8 与 1395.2 均在 776.5 门中出现。该 XML 同时显示 §2.2 的合并门清单没有 619 keV，而 §3.3.1 和表 3 使用了 619 级联或负门。因而当前判断收紧为：Goswamy 提供了 776.5 共同符合和直接的 1180.1 强度，仍没有可复现的 214.8–1180.1 直接符合或原始峰面积。查新使用 82Kr、2171.7、214.8、E0、1985Br18、1994Go12、2011Kr06 和各 DOI，查了 NNDC 现行及历史发行包、APS、出版商 XML、Crossref 更新记录。2003 与 2019 两版及原始出版物均已参与选题。

## 2026-12-20 2022 表行内部一致性审计

新增回执 [`20261220-kr82-e0-internal-consistency.json`](../../outputs/l4/20261220-kr82-e0-internal-consistency.json) 固定 Kibédi 2022 XML 与 Rajbanshi 2021 原件哈希。表列 (X) 与 (10^3\rho^2) 反推 (B(E2)=0.1157 e^2\mathrm{fm}^4)。将 1.5 ns 和 Brüssermann 0.873 或在束 0.995 的光子分支代入，则 (B(E2)) 只有 0.0623 或 0.0710 (e^2\mathrm{fm}^4)。反过来，采用表列 (X,\rhoho^2) 所需半衰期约为 808–921 ps。

这进一步排除了“只需把 ps 写成 ns”或“只需选择一个已发表分支”即可恢复 2022 行的解释。它仍然是内部一致性诊断，不是对汇编值的新替代，也不能恢复隐藏的评价输入卡。

2022 XML 的方法段本身已经给出评价算法合同：输入来自 ENSDF/XUNDL 和尽可能可得的原始强度，电子转换系数来自 BrIcc，E0 electronic factors 来自最新表格；不确定度使用 normal、split-normal 或 rectangular 输入分布，执行 100,000 次 Monte Carlo，输出均值和 16–84% 区间。该合同足以说明评价如何传播不对称输入，不能恢复 2171.7-keV 行缺失的逐核输入向量、分支选择、producer 输出或随机种子。

## Codex Self-Audit

[复算程序](../../system/scripts/kr82_e0_lifetime.py)校验输入哈希，解析两张 XML 原表和历史固定列记录，输出[完整输入和数值](../../outputs/l4/20261219-kr82-e0-lifetime.json)。从仓库根运行 `python3 -B system/scripts/kr82_e0_lifetime.py`。独立复算取旧线能 1395.1 keV、率常数 $1.2252\times10^9$，弱端上限 8.92 ps。两种实现共用同一实验。P0 为时间量级和 214.8 关联，误差端点不相容的判断把握高，具体差异成因仍开放。P1 为 1395 的分峰、电子标定、门响应及侧馈。Meyer 原件已确认 697/698 做过分峰，剩余关键缺口是逐道拟合协方差和跨实验门选择。

## Promotion or Rejection History

2026-12-19，旧版约 2 ps 由待查转为已追到库仑激发。单支率上界与末态平衡分别限制了纳秒解释和大 214.8 分支解释。保留原始记录和反例，临时推算只用于选择复核对象。

## 2026-12-19 214.8 keV 级联能量闭合

[[goswamy-1994-82br-weak-lines]] 的两条候选路径都能在印刷能量精度内闭合。`1395.2+776.5=2171.7 keV`，`214.8+1180.1+776.5=2171.4 keV`，两者相对 2172 keV 的残差分别约 `-0.3` 和 `-0.6 keV`。同时 `214.8+1180.1=1394.9 keV`，接近直接标作 1395.2 keV 的线。这个结果支持“214.8/1180 级联可能影响 1395 峰区”的反例条件，不能由能量闭合单独证明真实峰面积或符合效率。复算脚本为 `system/scripts/kr82_2148_cascade_check.py`，回执为 `outputs/l4/20261219-kr82-2148-cascade.json`。

## 2026-12-20 Hamdy 1975 619-keV contamination control

Hamdy 1975 的表 III 2-2(c) 和相关门谱显示，619.1 keV 门下同时出现 554.3、698.3、776.5 和 1474.8 keV 线。原文将这一组标作 82Br 相关贡献，属于该学位论文的混合衰变谱学背景。它提供了一个实际的历史门身份控制：698.3–776.5–1474.8 keV 路径可以出现在含 82Br 贡献的门谱中。

这条路径必须与 2172 keV 的目标支路分开。Meyer 1983 将 696.86 keV 放在 2172→1474，将 1395.14 keV 放在 2172→776。Hamdy 的 619.1 门没有给出 2172 态的逐门计数、696.86 峰面积或 1395.14 分支，因此不能作为新的 2172 分支比。它只收紧了后续峰区分析中的污染、门纯度和母态归属审计。

复核回执为 [`20261220-kr82-hamdy-619-gate-contamination-control.json`](../../outputs/l4/20261220-kr82-hamdy-619-gate-contamination-control.json)。

## 2026-12-20 Cross-source branch normalization contract

当前四组 2172 keV 分支记录已统一保留为同一公式下的条件比较：

\[
R=\left(\frac{E_{\rm strong}}{E_{\rm weak}}\right)^5\frac{I_{\rm weak}}{I_{\rm strong}},
\]

前提是两条线来自同一母态、同一末态网络且都按 E2 处理。Meyer 1983 给出约 4.673，Hrynkiewicz 1970 由 2.2(7)/37.8(4.0) 得 1.874，Nino 2016 约 1.487，2021 在束 GTB 线形给出的支路约 0.162。Hrynkiewicz 的直接双峰分解使早期非零弱支得到独立支持，但四组来源没有共同的逐峰联合似然。

比较表和证据层级见 [`20261220-kr82-2172-cross-source-normalization-contract.json`](../../outputs/l4/20261220-kr82-2172-cross-source-normalization-contract.json)。该回执不执行 meta-analysis，也不把边际误差端点转成联合显著性。

## 2026-12-20 Evidence-layer matrix

本轮将 2172 keV 争议压缩为三个证据层级。Hrynkiewicz 双峰、Meyer 分峰、Hamdy 619 门污染控制和 Rajbanshi 2021 GTB 线形事实可进入长期知识；Hrynkiewicz/Meyer/Nino 比值与 Rajbanshi 线形比值只能在明确母态、归一、E2、sidefeeding 和误差合同后条件使用；共同 meta-analysis、Hoppes 峰区组成、2021 与早期实验的数量级差异以及 2022 E0 纳秒输入卡继续保持 blocked-needs-source。

分层回执为 [`20261220-kr82-evidence-layer-matrix.json`](../../outputs/l4/20261220-kr82-evidence-layer-matrix.json)。
