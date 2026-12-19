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

这项核验提高了早期分支记录的身份可信度，却没有恢复逐道计数、积分窗、双峰拟合协方差或门响应。因此它排除了一个过于简单的合峰解释，仍不能判断 Meyer、Nino 和 2021 在弱支面积上的差异来自哪一项系统效应。[[kemnitz-1984-82kr-collectivity-lifetimes]] 的独立在束实验则确认旧寿命分析曾显式处理侧馈和级联馈入，不能把全部寿命差异概括为“旧实验未处理馈入”。

## 2022 E0 row source-chain audit

The 2022 XML table gives the 2171.7-keV row as $1.5^{+0.7}_{-0.9}$ ns with references [132–134]. Those references are Zemel 1985, Tuli–Browne 2019, and Brüssermann 1985. None of the three directly reports a nanosecond lifetime for this state. Brüssermann supplies a Coulomb-excitation E2 input, Zemel supplies conversion-electron/E0 information, and Tuli–Browne supplies evaluated level and branching records.

The 2005 E0 evaluation lists the same state as approximately 2 ps and cites Zemel 1985 and Tuli 2003. The public 2022 article does not expose a 2171.7-keV input card or worksheet that would explain the change by a factor of about 750. The 1.5 ns value is therefore retained as an unresolved evaluation output and excluded from lifetime-based physical inference.

## Grounded Evidence

| 观测或评价 | 可独立使用的量 | 关联输入或反证 |
|---|---|---|
| [[zemel-1985-82kr-e0]] 图 4、印刷 1486 | $I_K(2172)/I_K(2168)=4.1(1.0)$，作者换算 $X=0.097(24)$ | 双峰未充分分开，依赖线心、透射和标定。1488 态的 $B(E0)=3.1(5)$ e²fm⁴ 属于另一母态。 |
| [[brussermann-1985-82kr-coulomb]] 表 II–IV | 1395 光子产额在两角组独立于衰变实验。向下 $B(E2)=45^{+55}_{-33}$ e²fm⁴ 为条件拟合值 | 697/1395 输入取自 Meyer。相位环未定。不把拟合的两个矩阵元当作两次寿命测量。 |
| [[tuli-2003-82kr-ensdf]] 第 3068–3078 行 | $T_{1/2}\approx2$ ps 明指库仑激发。214.8、696.86、1395.14 的相对强度为 90(40)、14.5(6)、100.0(5) | 第一支来自 [[goswamy-1994-82br-weak-lines]]。后来的 [[krane-2011-82br-summing]] 在同一母核衰变只给上限。 |
| [[tuli-browne-2019-82kr-ensdf]] 推荐表第 1、4–5 页 | 2171.81(5) 的半衰期栏空白。214.8 安放带疑问且无强度。1395 仍列约 1.2 W.u. | 对 1395 的推荐值与库仑激发分表共用实验背景，不能重复计权。 |
| [[rajbanshi-2021-82kr-critical-point]] 主表 I、补图 8(a)、补表 II | 1395.3 的下门线形给平均寿命 0.6(1) ps，强度 12.1(20) W.u. | 侧馈与门选择进入线形拟合。主文第 3 页另说明阻止本领约 5% 的系统误差未计入。 |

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

## Open Questions

KR82-E0 的下一项仍是查明 2022 年这行的隐藏输入卡或状态匹配。公开 XML 的引用链已证实没有直接纳秒寿命来源，Meyer 原件的 3.6% 邻级项也不足以改变冲突方向，不能再把完整合峰作为主解释。KR82-214 的关键是原门内的 215 与 1180 是否真正符合。查新使用 82Kr、2171.7、214.8、E0、1985Br18、1994Go12、2011Kr06 和各 DOI，查了 NNDC 现行及历史发行包、APS、出版商 XML、Crossref 更新记录。2003 与 2019 两版及原始出版物均已参与选题。

## Codex Self-Audit

[复算程序](../../system/scripts/kr82_e0_lifetime.py)校验输入哈希，解析两张 XML 原表和历史固定列记录，输出[完整输入和数值](../../outputs/l4/20261219-kr82-e0-lifetime.json)。从仓库根运行 `python3 -B system/scripts/kr82_e0_lifetime.py`。独立复算取旧线能 1395.1 keV、率常数 $1.2252\times10^9$，弱端上限 8.92 ps。两种实现共用同一实验。P0 为时间量级和 214.8 关联，误差端点不相容的判断把握高，具体差异成因仍开放。P1 为 1395 的分峰、电子标定、门响应及侧馈。Meyer 原件已确认 697/698 做过分峰，剩余关键缺口是逐道拟合协方差和跨实验门选择。

## Promotion or Rejection History

2026-12-19，旧版约 2 ps 由待查转为已追到库仑激发。单支率上界与末态平衡分别限制了纳秒解释和大 214.8 分支解释。保留原始记录和反例，临时推算只用于选择复核对象。

## 2026-12-19 214.8 keV 级联能量闭合

[[goswamy-1994-82br-weak-lines]] 的两条候选路径都能在印刷能量精度内闭合。`1395.2+776.5=2171.7 keV`，`214.8+1180.1+776.5=2171.4 keV`，两者相对 2172 keV 的残差分别约 `-0.3` 和 `-0.6 keV`。同时 `214.8+1180.1=1394.9 keV`，接近直接标作 1395.2 keV 的线。这个结果支持“214.8/1180 级联可能影响 1395 峰区”的反例条件，不能由能量闭合单独证明真实峰面积或符合效率。复算脚本为 `system/scripts/kr82_2148_cascade_check.py`，回执为 `outputs/l4/20261219-kr82-2148-cascade.json`。
