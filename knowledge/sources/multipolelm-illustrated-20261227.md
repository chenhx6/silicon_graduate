---
type: source
title: "P-ADO、P-DCO 与 PDCO 的图解讲义"
title_original: "Illustrated lecture on gamma-ray angular distributions, directional correlations and linear polarization"
aliases: [三模式图解讲义, 取向核方向关联图解, 读图算例与精确同角比双根]
created: 2026-12-27
updated: 2026-12-28
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Illustrated physical response lecture, edition 1.3.1"
year: 2026
citation_key: MultipoleLMIllustrated20261227
raw_file: "raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261228/manifest.json"
raw_sha256: "51c95637d7f9fdcb97774abbabfbf541d07fb2ac6c88fc95ce2e65bb3265a62e"
previous_edition_file: "raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/manifest.json"
previous_edition_sha256: "7fb14a109ec3a105a7a8fe55bfd1a61b2101d20e82a7b52f8dbf3674c4a16be7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [multipolelm-physical-response-20261227, multipolelm-formula-20261226-source, droste-1996-pdco-formalism, starosta-1999-pdco-experimental-test, kramer-flecken-1989-use-dco-ratios, green-1971-polarization-isotropic-angular-distributions, book-hamilton-electromagnetic-interaction, krane-steffen-1970-cd110-mixing-ratios, vaillancourt-taras-1974-three-multipole-formulas, der-mateosian-sunyar-1974-attenuation-coefficients]
methods: [angular-distribution, dco-ratio, angular-correlation, linear-polarization]
tags: [gamma-spectroscopy, dco, pdco, multipole-mixing-ratio, polarization]
---

# 取向核的角分布、方向关联与线偏振图解

## Bibliographic Record

[第 1.3.1 版中文讲义](../../raw/writing/pado/20261224_submitted_v2/material/formula/main.pdf)共 63 页、34 幅图、18 张表。首页按公式索引，第 2 页按物理问题索引。第 15–16 页核验发射相位和式 (47)。[第 1.3.0 版快照](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261228/previous-1.3.0/main.pdf)的式 (47) 保留原书印式。更早两版由 [[multipolelm-physical-response-20261227]] 和 [[multipolelm-formula-20261226-source]] 定位。第 1.2.0 版的 PDF 与 TeX 按原清单字节固定在 [previous-1.2.0](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/previous-1.2.0/main.pdf)。

## Scope and Reading Depth

复核 [[droste-1996-pdco-formalism]] 第 523–524 页和图 7、[[starosta-1999-pdco-experimental-test]] 第 17–19、22–23 页的图 1、3、7 及表 1、2，[[kramer-flecken-1989-use-dco-ratios]] 第 334 页的表 1 和图 2，以及 [[green-1971-polarization-isotropic-angular-distributions]] 第 330 页表 1。计算采用 [[book-hamilton-electromagnetic-interaction]] 第 12、15 章与本讲义说明的发射约定。旧例的假设、超差和不确定性沿用 1.2.0 版。

[文献数值与位置](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/literature.json)记录 Clover 的八个标定点、镱核门线能量、四组实测偏振、候选理论栏和重算几何。[模型数值](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/values.npz)和[检查记录](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/checks.json)另存。图 11、22 采用原刊数据重绘。图 17、26、31 根据文献条件计算。其余新图为这版的示意、限定模型算例或既有复算的可视化。

## Summary

方向选择可分成点、圆环、全空间三种接受范围。对轴对称初态，整圈消去不同投影的交叉项，保留固定极角下的布居。全空间积分还要累加不同极角的贡献。对一个方向比的两个混合解，观察不同光子的偏振可能给出不同的区分能力。先指定发射次序、门选择、两电场参考轴和比值方向，才可叠加不同来源的响应曲线。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| IL1 | 自旋 2 的等布居与按投影递增次序取 (1,2,0,2,1)/6 的布居都有二阶矩 2。后一分布的四阶取向为 −0.623610，纯四极到自旋 0 的相对强度在 0、90 度分别为 5/3、5/4。 | model-result | direct and analytical | 第 6–7 页图 4，matched |
| IL2 | 对 5→4，初态宽度 1.50，混合比取 −0.50 与 +0.50 时四极强度都占 1/5。26/90 度的单线角比分别为 0.27461 与 1.66683。 | model-result | cross-checked | 第 9、13、15 页图 5、8、10，single |
| IL3 | 7→5 纯 E2 后，若起始宽度 2.10，完整求和给出零投影占比 0.22802。在自旋 5 态重设宽度 1.50 则为 0.26601。赤道点门与赤道整圈归一化对角元相同，前者非对角元最大绝对值 0.07285。 | model-result | density-matrix calculation | 第 22–24 页图 13、14，propagation |
| IL4 | 5→4→2 在 ±0.50 两个混合比下，按固定极角 26、90 度并均匀平均方位，交换方向比依次为 0.18075（负）与 1.06777（正）。 | model-result | finite sums | 第 25–27 页图 15–17，ring_map |
| IL5 | 第一光子混合角为 −70 度，两台仪器均在 90 度。相对方位从 0 变到 90 度时，第一光子条件偏振由 0.4372 变为 0.3419，第二光子由 0.1736 变为 0.7606。 | model-result | harmonic expansion and tensor check | 第 31 页图 19，map |
| IL6 | 在 5→4→2、宽度 1.50、第一光子在 0 度第二光子在 90 度作角比分子时，0 和 −3.1952147 两个混合比都给 0.40620055。赤道共面分析第一光子的偏振分别为 −0.56041 和 +0.38495。 | model-result | algebraic solution and forward substitution | 第 36 页图 23、第 41 页图 26，roots、droste7 |
| IL7 | 3/2→3/2 的正负 3/2 等布居给二阶取向 1。纯 E2 和发射混合比 −1/√15 的角分布都是常数，垂直束轴偏振分别为 0 与 −0.75。 | model-result | exact angular identities | 第 53 页图 31，green |
| IL8 | 1989 年表 1 的第 10 行单独达到 1.12 的一个相对方位为 50.67452 度。以相同角重算第 3、4、7 行，依次为 0.58243、0.99486、1.03056。 | sensitivity-check | harmonic root and direct substitution | 第 57–58 页图 32，kf_tenth_intersection |
| IL9 | Starosta 表 2 的四组实测偏振为 0.71(8)、0.33(13)、0.50(8)、0.54(8)。固定相对宽度 0.26 后，作者表中 16→14 与 14→14 两个候选在同一组内相差至多 0.03。 | experimental-data and model comparison | original table | 第 34 页图 22，原文第 23 页图 7 及表 2 |
| IL10 | 固定电场平行减垂直，角分布的干涉项取 $+2\delta F_2(12)$。二阶偏振的三项乘数依次为 +1/2、−1/3、+1/2，电磁号只取一次。 | derivation | exact angular identities | 第 15–16 页式 (40)、(41)、(47)，ordered、pure |
| IL11 | 3/2→1/2 只布居正负 3/2 且等权。发射混合比取正、负 √3 时，90 度偏振分别为 0、−1。后一情形只换用原书括号内符号得到 3/2。 | model-result | two field channels and rank expansion | 第 16 页，field_test |

## 2026-12-28 式 (47) 的修订

第 1.3.0 版把 [[book-hamilton-electromagnetic-interaction]] 第 716–717 页式 (15.12)–(15.14) 的印式编为 (47)，其中带波浪号的二阶系数和计算式 (41) 容易混用。第 1.3.1 版将 (47) 用于实际计算，原印式另排在校勘段。按第 12 章式 (12.184)–(12.185) 和 [[krane-steffen-1970-cd110-mixing-ratios]] 式 (9)、(11) 的发射约定，$F_k$ 最后的自旋为取向初态。[[vaillancourt-taras-1974-three-multipole-formulas]] 式 (26)、(32) 给出的偏振代换对两种次序都产生 $-1/6$。混合比换号仅影响一次项。

取 $M_i=3/2$，按 $M_f=1/2,-1/2$ 排列，偶极的两个耦合系数为 $(1,0)$，四极为 $(1,-2)/\sqrt5$。由讲义表 2 的 $q=1,2$ 两列，$90^\circ$ 时第一条路径只给平行分量，第二条路径只给垂直分量。对 $M_i=-3/2$ 两路径的强度相同。直接求得

$$
4\pi(1+\delta^2)(W_\parallel,W_\perp)
=\left(\frac{(\sqrt3+\delta)^2}{4},\,\delta^2\right).
$$

此例 $B_2=1$、$B_4=0$，$(F_2(11),F_2(12),F_2(22))=(1,-\sqrt3,-1)/2$，三个系数均可检验。将 $4\pi(W_\parallel-W_\perp)=3a'_2$ 两边乘以 $1+\delta^2$，比较各次幂的系数即得 IL10。$5\to4$ 的 $F_2(22)=0$，单靠图 10 不能检验末项。公式校核依据原页和代数，出版方勘误状态仍待核实。

## Competing Interpretations and Limitations

图 23 的精确混合根对应 −72.62155 度。原文 −70 度邻域给出的角比约 0.4，在恰好 −70 度的指定几何计算为 0.362034。图 26 换到分析第二个光子时仍沿用第一光子的角比次序。若初态宇称也未知，纯 E1 仍会给出与纯 M1 相同的未分析偏振角比，分析第一光子时的偏振反号。与 [[dco-pdco-ambiguity-worksheet]] 的约定按此映射。

图 11 的实测灵敏度取自 79 度单台 Clover 的标定，原文给的经验中心曲线在 490 keV 约为 0.2343。图 22 的四组共用同一实验数据和标定。探测器接受、选择与响应仍随装置而异。图 33 的区间是共同非负布居的可行集。四个超差值及其原始计算输入缺口均保留。

## Extracted Pages

- 第 3–10 页的级联、方向选择、取向和混合振幅可用于 [[angular-distribution]] 的符号核对。
- 第 19–34 页给出 [[dco-ratio]] 的角序、中间态传播、固定门与积分门。第 36–41 页用同一条级联比较双解、方位干涉与两种偏振分析顺序。
- 第 44–53 页讲解旋转列、9j 耦合次序、分析轴转动、共线相消和各向同性反例。第 56–62 页保留原表、方位扫描和门轴证明。

## Reproducibility

[本版复算清单](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261228/manifest.json)包括 [signs.py](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261228/signs.py) 和 [checks.json](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261228/checks.json)。在 819 个相同输入上，multipoleLM 0.1.0 与 multipolePDM 0.1.2 相对解析偏振的最大绝对差分别为 9.99 × 10⁻¹⁶ 和 2.36 × 10⁻¹⁵。Green 等表 1 中 49 个偶极四极算例的垂直束轴偏振均符合印刷精度，两个中间系数的舍入差仍见第 52 页。两套实现共享部分物理方法，磁子态分量推导提供额外检验。

正算入口为 [lecture_values.py](../../raw/writing/pado/20261224_submitted_v2/material/formula/scripts/lecture_values.py)，绘图入口为 [lecture_figures.py](../../raw/writing/pado/20261224_submitted_v2/material/formula/scripts/lecture_figures.py)。按[清单](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/manifest.json)中的路径和运行约定可重建图件。44 组数值数组经两次计算一致，28 幅新增 PDF 经独立目录重绘后字节相同。整圈强度的对角收缩与逐方位振幅核对，偏振方向图的九点谐波表示又用点方向和独立张量式抽查。将矩阵按迹归一仅用于显示中间态。实际方向比使用未经该归一处理的符合强度。
