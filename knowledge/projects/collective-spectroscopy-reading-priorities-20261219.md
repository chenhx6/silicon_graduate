---
type: project
title: "从馆藏原件检验集体运动的谱学判据"
aliases: [集体运动补读顺序, 82Kr 和 A140 实验论文补读]
created: 2026-12-19
updated: 2026-12-19
status: active
project_stage: evidence-comparison
confidentiality: public
nuclei: [82Kr, 79Se, 142Sm, 143Eu]
sources: [rajbanshi-2021-82kr-critical-point, rajbanshi-2024-82kr-antimagnetic-rotation, rajbanshi-2025-82kr-two-neutron-wobbling, rajbanshi-2014-142sm-article, rajbanshi-2014-143eu-article, rajbanshi-2021-79se-article]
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

按任务开始时的馆藏索引，在缺少直接来源关联的作品中选取 raw/papers 下存在且标为主文的 PDF 路径，去掉已有来源的同哈希文件。329 个路径的实际 SHA-256 都与索引相符，折叠为 314 个哈希组。历史与当次哈希集合一致。该数包含 92 组图表、15 组非 PDF 响应、1 组截断件和多种版本与集合材料。首批七篇实验文章已建页，其余材料筛出 14 项有明确补读问题的实验资料。前两项 Meyer、Nino 已核读。[逐项核查记录](../../outputs/literature-acquisition/20261219-local-reading-audit.tsv)保留原编号、原件、哈希、旧记录和本轮处理结果。

按来源页文件头准确匹配，起始的 77 个 skimmed 记录中，28 个主路径指向 PDF、23 个指向 JSON，另有 26 个数据、网页、文本或程序等载体。JSON 中还可能登记全文，PDF 也可能只有首页。依据可检验的问题选读了上列两篇方法文献。后续优先衔接 [[aoki-1979-linear-polarization-coefficients]] 的系数分支和 [[petrik-kortelainen-2018-rotational-tv-inertia]] 的惯量定义，各按原件覆盖更新。

## Risks and Blockers

原刊的边际误差无法恢复逐门峰面积的联合似然。⁸²Kr 低自旋分支冲突和 QB2 归一化差异、¹⁴²Sm 的 III 带宇称以及 ⁷⁹Se 的弱 E1 仍须独立测量或原分析输入。不同模型曲线的吻合度不能代替这些输入。原文仅有首页或识别文本时，以原始影像可辨程度限定置信度。

## Next Actions

按检验价值排序。以下是原件定位和待查问题，尚未逐篇完成科学核验。编号对应核查记录，下一批先检查 A≈130 的角关联与摆动竞争解释。

| 编号 | 原件 | 先查的位置与问题 |
|---:|---|---|
| 248 | [Lv 等 2025，¹³⁵Nd](../../raw/papers/gpt/query/20261209-pr135-gate-calibration/evidence/lv-2025-nd135-author-manuscript.pdf) | PDF 2–5，图 1、4，表 I。核实 1468 keV 态、双门和新旧混合比的采集关系。 |
| 217 | [Lv 等 2018，¹³⁶Nd](../../raw/papers/gpt/query/20261208-pado-au-pr-response/lv-2018-136nd-aps.pdf) | 第 2–3、11、18 页。核 DCO 门、角组和表 I 脚注，再约束组态。 |
| 119 | [Karmakar 等 2025，¹⁰³Pd](../../raw/papers/gpt/query/20261107-round2-mo98-e3/dae2025-103pd-octupole.pdf) | 印刷 193–194，图 1–3。查 DSAM 线形，辨别绝对 E1 和比值证据。 |
| 225 | [Li 等 2016，¹⁶⁶Re](../../raw/papers/gpt/query/20261208-pado-se-response/li-2016-166re-jurogam-ii-jyx.pdf) | PDF 2–7，表 I–II，图 7。核 RDDS 分量和未见分支假设。 |
| 187 | [Pal 等 2025，¹⁹⁰Tl](../../raw/papers/gpt/query/20261120-pdm-response-validation/Pal2025_190Tl.pdf) | PDF 3–6，表 1、图 7–8。核 272 keV 线的门及 1095 keV 线的竞争解。 |
| 253 | [Litzinger 等 2018，⁸⁰,⁸²Se](../../raw/papers/gpt/query/20261209-se419-multipole-provenance/litzinger-irb.pdf) | PDF 2–11，表 I–IV。核 RDDS、DSAM 的新旧寿命和限值。 |
| 235 | [Bourgeois 等 1989，¹⁸⁷Au](../../raw/papers/gpt/query/20261209-pado-au-response/bourgeois-1989-au187-springer.pdf) | PDF 3–4，表 1、图 3。核 462–465 keV 复峰的偏振与角比列。 |
| 260 | [Biswas 等 2024，⁷⁶Se](../../raw/papers/gpt/query/20261211-pado-se-ordered-gate-trace/biswas-2024-se76-dae.pdf) | 印刷 119–120。核 558.8 keV 门及 Z(5) 对照数据的来源。 |
| 209 | [Gerst 2017，⁹⁵Kr](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf) | §5.3、PDF 53–56 和 60–61。分开检查反应道和 DALI2 响应。 |
| 236 | [Urban 2020，¹⁸⁷Au](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf) | PDF 47–49、57、59、68–70、77–78。与 235 比较单门和同时门。 |
| 239 | [Hamdy 1975，Rb 衰变](../../raw/papers/gpt/query/20261209-pado-fair-se/hamdy-1975-mcgill-thesis.pdf) | 扫描件 PDF 114–115。核母体、符合与旧限值的引用路径。 |
| 305 | [Saha 等 2012，⁸⁹Zr](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/saha-89zr-dae-2012.pdf) | 印刷 360–361，图 1。区分 1558 keV 门谱的结果与预告分析。 |

## Decisions

对 2172 keV 弱支和 7532.4 keV 双声子候选态，优先取得能改变分支排序的输入。若只能复用同一套边际误差，保留上述条件结论，转入表列的独立谱学问题。
