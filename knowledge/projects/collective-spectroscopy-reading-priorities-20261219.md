---
type: project
title: "从馆藏原件检验集体运动的谱学判据"
aliases: [集体运动补读顺序, 82Kr 和 A140 实验论文补读]
created: 2026-12-19
updated: 2026-12-20
status: active
project_stage: evidence-comparison
confidentiality: public
nuclei: [82Kr, 79Se, 142Sm, 143Eu, 104Pd]
sources: [rajbanshi-2021-82kr-critical-point, rajbanshi-2024-82kr-antimagnetic-rotation, rajbanshi-2025-82kr-two-neutron-wobbling, rajbanshi-2014-142sm-article, rajbanshi-2014-143eu-article, rajbanshi-2021-79se-article, sm142-cross-band-e2-bound, eu143-same-spin-bound, se79-e1-shared-moment, sohler-2012-104pd-high-spin-structure, rather-2014-104pd-antimagnetic-arxiv-full]
tags: [collective-modes, spectroscopy, branching-ratio, lifetime, reading-priorities]
---

# 哪些测量能区分相近的集体运动解释？

## Research Question

原先为角比和偏振标定收集的论文还提供了哪些独立的结构约束？本轮从 ⁸²Kr 的三种结构解释出发，用 ¹⁴²Sm 和 ¹⁴³Eu 检查磁转动判据，再用 ⁷⁹Se 检查跨宇称强度。优先补查能改变判断的原始测量和模型定义。

## Current Hypotheses

| 问题 | 可被检验的预期 | 最强替代解释与复核入口 |
|---|---|---|
| ⁸²Kr 的 2172 keV 态是否符合第二族的衰变选择性 | 在同一态和同一比值方向下，两次衰变实验与在束实验应给出相同的约化强度排序 | 近峰、门选择、求和或标定可改变弱支。[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 的 KR82-0PLUS 已发现三组结果不相容，优先复核原谱。 |
| ⁸²Kr 的 TW2 是否优先馈入 TW1 | 同母态、校正能量与多极混合后，到 TW1 的 E2 应强于到 SP 的 E2 | 混合后强度重分配可模拟该特征。KR82-TW2 显示边际误差内存在代数反例，尚缺 1271.1 keV 混合比及联合误差。 |
| ¹⁴²Sm 的 I、III 与 IV 带是否需要不同形状 | 若 IV 带也有很强的带内四极集体性，部分率必须容纳在实测总衰变率内 | [[rajbanshi-2014-142sm-article]] 表 III–IV。IV 带 20⁻ 假设的 1121 keV 直接 E2 在中心寿命下至多 9.70 W.u.，I 带 20⁺ 为 194 W.u.。宇称、组态和重叠不同，绝对形变仍需模型。 |
| ¹⁴³Eu 的两条偶极带能否分辨额外质子顺排 | 同一自旋可由实测寿命及分支确定两带的磁强度差 | [[rajbanshi-2014-143eu-article]] 表 II 的 43/2⁺ 寿命有上限。固定另一带中心值，约 2 μN² 的增强对应约 0.63 ps。复测 459.6 keV，比较馈入门和下门，再检验中子与核芯方案。 |
| ⁷⁹Se 是否形成静态宇称双重带 | 连续同自旋近简并、E1 几何一致性及独立 E3 应相互支持 | [[rajbanshi-2021-79se-article]] 表 I–II、图 4–6 的同自旋能差约 764–1309 keV。653.3 keV 只给 E1 上限。动态八极关联与组态混合仍可行，宜核 691.0 与 1626.6 两支和同晶求和。 |

## Evidence Available

- ⁸²Kr 的 2021、2024、2025、2026 年在束论文共享一次采集。[[meyer-1983-82kr-spectroscopy]] 和 [[nino-2016-82rb-82kr-angular-correlations]] 提供衰变对照。[[kemnitz-1984-82kr-collectivity-lifetimes]] 给出独立布居的寿命方法。核对旋称伙伴时，保留不同母态和角组，具体观测与计算见 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]]。
- [[dewald-2012-ddcm-recoil-distance]] 的馈入路径和上门条件解释了为什么用同一组数据调节侧馈再回代会高估验证力度。[[shimizu-2005-high-k-precession]] 第 3、6、9、12 页则限制了从大 K 进动类推双声子强度的适用范围。
- 2014 年两篇工作的在束方法被 2025 年 ⁸²Kr 主文 [41–42] 引用。实验采集独立，方法沿用。[[rahaman-2026-82kr-negative-parity-octupole]] 图 20 中重绘的 ⁷⁹Se 数据沿用原测量。跨核比较时以母态的观测量为单位追踪依赖。

## Analysis Status

按任务开始时的馆藏索引，在缺少直接来源关联的作品中选取 raw/papers 下存在且标为主文的 PDF 路径，去掉已有来源的同哈希文件。329 个路径的实际 SHA-256 都与索引相符，折叠为 314 个哈希组。历史与当次哈希集合一致。该数包含 92 组图表、15 组非 PDF 响应、1 组截断件和多种版本与集合材料。首批七篇实验文章已建页，其余材料筛出 14 项有明确补读问题的实验资料。14 项现已各建来源页，其中 9 篇精读、1 篇通读、4 篇定向选读。[逐项核查记录](../../outputs/literature-acquisition/20261219-local-reading-audit.tsv)保留原编号、原件、哈希、旧记录和本轮处理结果。

按来源页文件头准确匹配，起始的 77 个 skimmed 记录中，28 个主路径指向 PDF、23 个指向 JSON，另有 26 个数据、网页、文本或程序等载体。JSON 中还可能登记全文，PDF 也可能只有首页。依据可检验的问题选读了上列两篇方法文献。第二批续读 [[hinohara-2015-nambu-goldstone-inertia-response]] 的两条质量路径、[[petrik-kortelainen-2018-rotational-tv-inertia]] 的惯量定义与 [[aoki-1979-linear-polarization-coefficients]] 的系数分支。后者仅有首页影印和 OCR，仍按选读。最初 77 页中本轮补读 5 页，4 页更新了阅读深度。

## Risks and Blockers

原刊的边际误差无法恢复逐门峰面积的联合似然。⁸²Kr 低自旋分支冲突和 QB2 归一化差异、¹⁴²Sm 的 III 带宇称以及 ⁷⁹Se 的弱 E1 仍须独立测量或原分析输入。不同模型曲线的吻合度不能代替这些输入。原文仅有首页或识别文本时，以原始影像可辨程度限定置信度。

## 第二批补读结果

编号 280 的 Meyer 与 240 的 Nino 已用于三组分支检验。Meyer 原件本轮完成逐表和关键图注回读，确认 1395.14 keV 含 1.3(1) 的 2656→1474 邻级项，并确认 697/698 峰曾用 GAMANAL 分离。下表为其余 12 项，包含 9 篇期刊论文或会议稿的精读，以及 3 篇学位论文的定向核读。已有局部阅读和同一实验的延伸分析按来源页追溯。

| 编号 | 原件 | 来源页、核验结果和复用条件 |
|---:|---|---|
| 248 | [Lv 等 2025，¹³⁵Nd](../../raw/papers/gpt/query/20261209-pr135-gate-calibration/evidence/lv-2025-nd135-author-manuscript.pdf) | [[lv-2025-135nd]] 表 I、图 4。按两支 E2 复得 2.055。[[135nd-2025-tipped-precession-same-lineage-extension]] 的四组同值振幅说明单一强度比无法唯一确定投影。 |
| 217 | [Lv 等 2018，¹³⁶Nd](../../raw/papers/gpt/query/20261208-pado-au-pr-response/lv-2018-136nd-aps.pdf) | [[lv-2018-136nd]] 表 I、图 2、11。D5-C 的 812.1 与 1100.5 keV 已确认同一 22⁺ 母态。按两支 E2 取跨带与带内比为 0.0706。弱支误差和混合机制仍限制手征指认。 |
| 119 | [Karmakar 等 2025，¹⁰³Pd](../../raw/papers/gpt/query/20261107-round2-mo98-e3/dae2025-103pd-octupole.pdf) | [[karmakar-2025-103pd-dae]] 图 1–3。与重 Pd 同位素比较的是 E1/E2 比，绝对 E1 的比较对象是 ¹⁰⁰Ru。单侧限值和缺失的逐态表限制倍数比较。 |
| 225 | [Li 等 2016，¹⁶⁶Re](../../raw/papers/gpt/query/20261208-pado-se-response/li-2016-166re-jurogam-ii-jyx.pdf) | [[li-2016-166re]] 表 I、图 6–7。331、398 keV 来自同一母态。假设独立误差作权重，得 480(77) ps。两支共用 212 门，缺失强度仍可影响多极性判断。 |
| 187 | [Pal 等 2025，¹⁹⁰Tl](../../raw/papers/gpt/query/20261120-pdm-response-validation/Pal2025_190Tl.pdf) | [[pal-2025-190tl]] 表 1、图 7–8。1095.1 keV 的反演用 272.1 keV 混合门。门本身的两次估计共用 DCO，须保留相关性及旧论文中的竞争宇称。 |
| 253 | [Litzinger 等 2018，⁸⁰,⁸²Se](../../raw/papers/gpt/query/20261209-se419-multipole-provenance/litzinger-irb.pdf) | [[litzinger-2018-80se-82se]] 表 I–II。⁸⁰Se 的 419 keV 母态寿命至少 105 ps。强度只依赖混合比平方，不能由寿命解出符号。⁸²Se 的 1940 keV 保留寿命上限。 |
| 235 | [Bourgeois 等 1989，¹⁸⁷Au](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf) | [[bourgeois-1989-187au]] 表 1。462 keV 的 0.20(5) 是 DCO 比，偏振栏空白。−0.25(10) 属于高自旋 464 keV。 |
| 260 | [Biswas 等 2024，⁷⁶Se](../../raw/papers/gpt/query/20261211-pado-se-ordered-gate-trace/biswas-2024-se76-dae.pdf) | [[biswas-2024-76se-dae]] 图 1–2、表 I–II。517.1、602.3、1160 keV 的能差可闭合，按图示自旋将分别要求 E8、M3、M9。优先重核初态标注，保留候选放置。 |
| 209 | [Gerst 2017，⁹⁵Kr](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf) | [[gerst-2017-95kr-thesis]] §5.3。两道拟合强度比 0.440 与 1.449 受布居和响应影响。非弹道 565 keV 光子与敲出道暂定的 565 keV 能级须分别核实。 |
| 236 | [Urban 2020，¹⁸⁷Au](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf) | [[urban-2020-187au-thesis]] 图 3.14–3.15。316.5 与 400.2 同时门选出 462，376.7 与 318.9 同时门选出 465。可复查邻峰，其他阵列须另算混入率。 |
| 239 | [Hamdy 1975，Rb 衰变](../../raw/papers/gpt/query/20261209-pado-fair-se/hamdy-1975-mcgill-thesis.pdf) | [[hamdy-1975-rb-thesis]] PDF 114–117。⁸⁰Br 的两处 0.16% 分属不同子核和归一分母。⁸⁰Se 的 1479 keV 直接布居可由电子俘获解释。 |
| 305 | [Saha 等 2012，⁸⁹Zr](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/saha-89zr-dae-2012.pdf) | [[saha-2012-89zr-dae]] 图 1。1558 keV 单门峰位只限定符合关系。另两核的偏振数据在该会议稿中属于预告。 |

## New Cross-Nucleus Constraints

- [[sm142-cross-band-e2-bound]] 将 ¹⁴²Sm IV 带 `20−` 的未观测 1121 keV 跨级 E2 限制到约 9.70 W.u.（寿命下端约 12.77 W.u.），远低于 I 带 `20+` 的 194 W.u.。该结果支持不同结构/重叠的竞争解释，不能单独证明形状共存。
- [[eu143-same-spin-bound]] 将 ¹⁴³Eu `43/2` 两带的 `Delta B(M1)` 限制为不超过 2.45 μN²，单侧寿命界不足以证明额外质子顺排。
- [[se79-e1-shared-moment]] 将 ⁷⁹Se `11/2−` 两条 E1 支路的共享内禀矩检验写成条件反证，中心比 0.891，印刷边际范围 0.671–1.154。

## Cross-Mass Octupole Calibration
## Absolute E1 Boundary from 100Ru

[[karmakar-2024-100ru-enhanced-e1-lifetimes]] 提供了比 ⁹⁸Mo、⁷⁹Se 更强的绝对强度对照：DSAM 测得 6 个高自旋能级的有限寿命和绝对 `B(E1)`，但两个高自旋端只有寿命上限，且没有高自旋 `B(E3)`。`D0` 从 `0.04(1)` 到 `0.07(2) e fm` 的分组差约为 1.34σ（仅边际误差条件），不足以确认静态八极跃迁。该案例强化了跨核证据合同：绝对 E1 是必要增量，E3 和完整协方差仍是静态解释的伴随条件。


[[karmakar-2025-2026-98mo-octupole-preview]] 提供了 A≈100 区更完整的八极候选对照。⁹⁸Mo 发现三条 E3 候选线并给出 `B(E3)/B(E2)` 和 `B(E1)/B(E2)` 比，但没有直接寿命或绝对 `B(E3)`，两条新 E3 也没有独立 DCO/偏振，关键的高自旋交错 E1 网络未观测。这个案例与 [[se79-e1-shared-moment]]、[[kr82-rh26-d0-k-sensitivity]] 共同建立了边界：相对比值和偶极矩能支持八极关联候选，但静态反射不对称性仍需要绝对跃迁、独立多极性和宇称劈裂的伴随证据。

## Cross-Nucleus Wobbling Calibration

- [[ba133-wobbling-e2-kinematic-boundary]] 显示 ¹³³Ba 的跨带 E2 比会被 `(E_in/E_out)^5` 运动学因子显著放大，且低能连接未完成多极性测量。该边界直接限制 ⁸²Kr TW2 的相对 E2 解读。
- [[pd105-doublet-wobbling-boundary]] 显示 ¹⁰⁵Pd 的 DCO 小根由联合偏振 `chi²` 选出，但论文没有给出把小根实验上严格排除的联合置信域。该案例限制将 ⁸²Kr 1271.1 keV DCO 反演当作唯一选根。
- ⁸²Kr TW2 仍需本核的逐角门谱、邻线分峰、混合比和绝对寿命，邻核只能提供证据合同和反例设计。
- [[nomura-2022-questioning-wobbling-ibfm]] 提供 ¹⁰⁵Pd 的 γ-soft IBFM 竞争模型。模型给出的混合比不等同于 Timár/Karmakar 的偏振选大根，且作者保留 wobbling 与 IBFM 替代解释的开放性。该结果限制把邻核偏振选根直接迁移到 ⁸²Kr。


## Agent active summary

2026-12-20 读取 Sohler 2012 完整原始 PDF 后，104Pd 进入当前补读主线。该文把 Rather 2014 使用的 band 2 高自旋能量链与 14+–24+ 的 E2/quadrupole 证据固定下来，但 1468 keV 顶线仍无独立多极性，(26+) 仍是 tentative。由此把 Rather 的 26+ 顶端寿命和 100% sidefeed 假设列为独立核验点。 ENSDF 2007 又以 XREF M 关联 Macchiavelli 1988 的约 1470 keV 顶端转移，但评价仍保留空多极性栏和 `(26+)`。

## Next Actions

### 2026-12-20 继续补读后的优先级修正

- **⁸²Kr 698 keV 峰区**：Hoppes 1987 的 XML 和 NIST 转录确认表 6 有 `698.3 keV`、`0.0154` 的单行发射率，但没有局部窗口、峰重心、双峰拟合、分峰面积或协方差。其 1985 年分辨率约 `1.48 keV`，与 696.86/698.37 keV 间隔约 `1.51 keV` 同量级。因此“单行身份已确认，峰区组成未确认”成为当前边界。下一步转向 Goswamy 1994 的 214.8/1180.1/1395.2 符合关系，再处理 Brüssermann 1985 的松分支耦合道约束。
- **¹³¹Xe 794 keV 版本冲突**：Lönnroth 1983 的表 IV 给出 794.6 keV、`A₂/A₀=-0.71(2)`、`A₄/A₀=-0.09(4)`、`α_K×10³=1.7(7)` 和 M1 标注，并将其接到 1600.6 keV 的 `17/2−` 态。Kaya 2018 在独立 AGATA/PRISMA 与 HORUS 实验中再次看到约 794 keV 弱线并采用负宇称路径。该组来源优先级下降到“联合响应比较”，不再是“先找原件”。
- **馆藏候选扫描**：在现有未充分学习材料中，⁸²Kr 的 Hoppes、Goswamy、Brüssermann、Gupta 四项仍是直接增益最高的历史链。跨核下一组按原件可读性排序为 ¹⁰⁴Pd Rather 2014、¹³⁷Ba/¹³⁵Xe Vogt 2017、¹⁰⁶Cd Diwanshu 2025 和 Juutinen 1994 的 Cd/Pd 高自旋实验。只有元数据的条目继续保持候选身份，不能采用其具体数值。
- **¹⁰⁴Pd 原始身份链**：Sohler 2012 的完整 13 页原件已归档并读完。band 2 的 927、1064、1193、1256、1365 和 1468 keV 级联与 Rather 2014 完全对应。1193/1256 为 E2，1365 为 quadrupole，1468 未定多极性，(26+) 仍 tentative。AMR 解释仍属于 Rather 2014 的后续寿命层，不能倒灌给 Sohler 2012。
- **Cd/Pd 早期寿命链**：Piiparinen 1993 的本地材料只有首页节录，Juutinen 1994、Pohl 1996 和 Diwanshu 2025 仍为元数据或摘要级。它们保持高信息增益候选，但在获得完整原件前不提取逐态寿命、B(E2)、组态或 AMR 数值。

⁸²Kr 2172 keV 已确认 Meyer 原表对 697/698 keV 做过分峰，1395.14 keV 还含 3.6% 的邻级项。Hrynkiewicz 1970 的独立 ⁸²Rb 实验又把 698.1 keV 明确拆成 2.2(7) 与 10.0(10) 两项，给出约化比 1.874。早期衰变结果内部相近，2021 在束结果仍单独冲突。下一步仍需逐门计数和协方差，不能再把完整合峰作为主解释。TW2 与 QB2 继续保持原有条件边界。

新优先级转为 ¹³¹Xe 794.6/794.8 keV 的原始多极性链和 ¹⁹⁰Tl 1095 keV 的独立宇称冲突。Lönnroth 1983 已给出 ¹³¹Xe 794.6 keV 的转换电子、角分布和 M1 记录，Kaya 2018 提供独立弱线身份控制。Madiba 2008 则把 ¹⁹⁰Tl 1095.0 keV 直接指认为负宇称 M1/E2，与 Pal 2025 的正宇称 E1 形成待裁决的双来源问题。

若只能复用边际误差或作者图读，保留条件结论。¹³⁵Nd 的重点已细化为 566.0/566.8 与 708.9/709.3 近能门线的逐门分峰和响应权重，现有能量闭合不能替代门宽与协方差。¹⁸⁷Au 则优先查逐门净峰和探测器响应。

### 2026-12-20 2172 keV 真符合求和可辨识性审计

Goswamy 1994 的 214.8、1180.1 和 1395.2 keV 强度已进入参数化审计。新脚本将 1395.2 峰的真符合求和分数作为显式 nuisance 参数，结果显示直接 1395.2 面积可从零延伸到观测峰上限，(I_{214.8}/I_{1395.2}^{\mathrm{direct}}) 没有有限上界。该计算支持继续追逐事件级门谱和效率协方差，暂不改变 2172 keV 分支排序。
