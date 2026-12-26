---
type: source
title: "三种取向核响应的计算终式与方向比原表检验"
title_original: "Physical response functions and consistency of tabulated DCO ratios"
aliases: [multipoleLM 角比复核, KF1989 十行复算, P-ADO P-DCO PDCO 计算终式]
created: 2026-12-27
updated: 2026-12-27
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Local physical review, edition 1.2.0, December 2026"
year: 2026
citation_key: MultipoleLMPhysical20261227
raw_file: "raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/manifest.json"
raw_sha256: "19ba6e231671411e53fbc4a3da1e69161570ff4cb5d8fd36510b51342baf4f08"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [multipolelm-formula-20261226-source, kramer-flecken-1989-use-dco-ratios, kramer-flecken-1989-juelich-dco, starosta-1999-pdco-experimental-test, gorgen-1999-hg200-dco, smith-2019-griffin-angular-correlation-analysis, book-hamilton-electromagnetic-interaction, krane-steffen-1970-cd110-mixing-ratios, vaillancourt-taras-1974-three-multipole-formulas, green-1971-polarization-isotropic-angular-distributions, krane-1973-directional-correlations-oriented-states, der-mateosian-sunyar-1974-attenuation-coefficients, droste-1996-pdco-formalism]
methods: [angular-distribution, dco-ratio, angular-correlation, linear-polarization]
tags: [pdco, dco, ado, mixing-ratio, polarization]
---

# 取向核响应的计算终式与方向比原表检验

## Bibliographic Record

[第 1.2.0 版中文单栏综述](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/previous-1.2.0/main.pdf)共 47 页。本页页码及图号均以该快照为准。初稿和 0.1.0 软件发布链见 [[multipolelm-formula-20261226-source]]。本版的[原始数表输入](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/tables.json)、[逐项结果](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/results.json)及[归档清单](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/manifest.json)按原路径保存。

[[multipolelm-illustrated-20261227]] 为第 1.3.0 版，增补 28 幅图与读图算例。[图解讲义](../../raw/writing/pado/20261224_submitted_v2/material/formula/main.pdf)的第 1 页按公式定位，第 2 页按物理问题找图。

## Scope and Reading Depth

研究问题是从磁子态布居出发，如何算出单线角分布比、单线偏振、两光子方向关联比和保留门方向的偏振。另检验 1989 年表 1 的差异能否由角序、取向、近似或共同门几何解释。本文对阳性与反例用同一组几何、宽度和误差界。原文给定的理论值、实际测量、文献条件重建、辅助舍入检验和图形读数分别保存。

角分布和偏振按 [[book-hamilton-electromagnetic-interaction]] 第 539、544–545、716–718 页与 [[vaillancourt-taras-1974-three-multipole-formulas]] 第 336–337 页核验。[[krane-steffen-1970-cd110-mixing-ratios]] 第 727 页式 (4)–(12) 确定约化矩阵元次序。[[droste-1996-pdco-formalism]] 第 519–524 页使用 [[starosta-1999-pdco-experimental-test]] 第 17 页脚注 1 的偏振相位。康普顿计数与能量强度换算核对 [[klein-nishina-1929-compton-scattering]] 第 867 页。

[[kramer-flecken-1989-use-dco-ratios]] 采用第 334 页扫描原表、图 4 和第 336 页正文。[[kramer-flecken-1989-juelich-dco]] 和 [[gorgen-1999-hg200-dco]] 回读在线原文数表。本地摘录和访问边界见[外部资料清单](../../raw/papers/gpt/query/20261226-dco-benchmarks/manifest.json)。另核对 Chiara 等 Phys. Rev. C 75, 054305 (2007) 第 3–4 页表 I。该表给出 Gammasphere 的近似分类值与混合比范围，未指定各行唯一自旋路径，故只用于筛选，未计入精确复算数目。

## Summary

固定分析轴和发射相位以后，单线偏振的两项可由方向系数直接计算。符合方向与偏振分量可由实数路径乘积按投影差分组。原表十例有四行超差，保留其余行时，共同初态的非负布居与共同角组都无法将整表恢复到印刷精度。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PR1 | 本文发射约定中二阶偏振系数对四个有序项 11、12、21、22 的乘数依次为 1/2、−1/6、−1/6、1/2，四阶 22 为 −1/12。 | derivation | helicity and moment checks | 第 11–12 页式 (40)–(47)，results.json 的 elementary、single_grid |
| PR2 | 按 $M_1$ 相差的整数阶收集两路径干涉，得到最高四阶的实余弦级数。两门序共 20 组、每组有固定方位和整圈平均两种，四个缩放强度与软件最大绝对差 1.00e−15。 | derivation | numerical | 第 15–19、22–23 页式 (62)–(65)、(81)、(95)–(101)，paths |
| PR3 | 对 13 种自旋组合、三组极角、三个相对宽度及七个混合角，819 点的单线偏振与角比最大绝对差约 9.99e−16 和 1.24e−14。 | model-result | numerical | single_grid，正文第 9–11 页 |
| PR4 | [[der-mateosian-sunyar-1974-attenuation-coefficients]] 的 6 项取向衰减及 40 项普通系数，[[krane-1973-directional-correlations-oriented-states]] 的 24 项广义系数，全部符合原表末位。含由三角条件给出的零。代用已刊精度后 10 个比值最大变化约 1.16e−5。 | calculation | tabular | 第 37–38 页表 9–10，coefficients、kf.rows |
| PR5 | [[green-1971-polarization-isotropic-angular-distributions]] 表 1 全部 49 个偶极与四极混合的零二阶系数算例，按精确零点和相位映射重现 P(90°)。另有两个中间系数超出半末位。 | calculation | tabular | 第 38 页，green 数组。原表第 330 页 |
| PR6 | [[smith-2019-griffin-angular-correlation-analysis]] 预印本表 2 的 ⁶⁶Zn 五组中心输入给出 10 个方向关联系数，均在刊值末位精度内。 | calculation | tabular | 第 39 页表 12，zinc |
| PR7 | [[starosta-1999-pdco-experimental-test]] 表 2–4 的 13 行为同一实验的候选理论量。统一代表方向下 DCO 13/13、偏振 50/52 在 0.005 以内。 | calculation | stated geometry reconstruction | 第 40–41 页表 14 和式 (D8)，starosta |
| PR8 | [[gorgen-1999-hg200-dco]] 表 2 按相对宽度 0.35 和理想环平均，交换角组 3/3，同角组 1/3 相符。0.3473 作为共同未显示位的试算可使六项同时相容。 | calculation | conditional comparison | 第 39 页表 13，gorgen、mercury_rounding |
| PR9 | 1989 年的 10 行中 6 行吻合，4 行超差。两软件与独立 60 位磁子态和的角比最大绝对差分别为 4.44e−16 与 8.88e−16。 | calculation | independent arithmetic | 第 41–42 页表 15，kf.rows、kf.max_abs_vs_magnetic |
| PR10 | 原点方向下，同自旋组共用任意非负轴对称布居时，四行的允许区间与刊值范围均分离。后五行仅靠门的非负性即可导出矛盾。 | mathematical-result | constrained extrema and exact rational inequality | 第 44–46 页式 (E2)–(E9)，kf.population_constraints、kf.gate_test |

## Analytical Reconstruction

### 与教材的偏振符号对照

将电场沿发射平面定义为正，采用发射振幅比。对 $M1+E2$ 有

$$
a'_2=\frac{a_2}{2}-\frac{4B_2\delta F_2(12)}{3(1+\delta^2)},\qquad a'_4=-\frac{a_4}{12}.
$$

第 15 章的作者是 P. J. Twin。其式 (15.12) 四极项的原印符号若套用同一第 12 章方向系数，与式 (15.15) 的纯极限矛盾。取 $2\to0$ 纯 $E2$、只布居 $M=\pm1$，两分量的相对强度为 5/4 和 0，给出 P(90°)=1。将二阶四极项反号会得到 1/7。只改混合比符号对纯项没有影响。此结论来自公式与算例的一致性检查，正式勘误状态仍待核实。

### 对十行的逐例判断

Krämer-Flecken 等表 1 将第二条设为门。表中 6 行属于非伸展门，其中第 5、9 行与复算相符。固定 90、38、18 度，初态标准差参数取自旋的 0.30 倍，四行结果如下。允许区间放开初态布居的形状，同时约束 10 自旋组的第 2、5 行，9 自旋组的第 6、9 行，界限向外舍入。

| 行 | 两步和阶次 | 刊值 | 复算 | 共同布居可行范围 |
| --- | --- | ---: | ---: | --- |
| 3 | 10→8→7，2、2 | 0.66 | 0.637341 | 0.61452–0.65052 |
| 4 | 10→8→8，2、1 | 1.07 | 1.029280 | 1.00817–1.03354 |
| 7 | 9→8→7，1、2 | 0.92 | 0.970704 | 0.95674–0.99542 |
| 10 | 9→8→8，1、2 | 1.12 | 1.188657 | 1.15981–1.20494 |

沿第二条光子的方向取量子化轴，第 6 至 10 行的第一步都是 9→8 纯偶极。任一配对下门只读取中间态沿该轴的对角布居。若各门共享同一组配对和制备，则分子与分母分别是门函数的非负加权和。用 26、48、86、14、51 乘五行相应舍入不等式后相加，得到非正上界。但对投影绝对值 0 至 8，分子和分母权重前的系数最小值分别为 17/304 和 79/912，均严格为正。只要有计数，两者矛盾。门轴证明不要求第一光子取向为高斯，也不要求探测器是点方向。相同配对要求在各门之间成立，允许两种角序使用不同的权重。

## Competing Interpretations and Limitations

1989 年同组年报重复全部十行。期刊图 4(a) 的 8 末态在零混合角处约为 1.06 至 1.08，取决于刻度标定和横向三个像素的读图变化。图形只用于限制单个表格误植的解释。第 3、4、7 行在固定极角与原始高斯下，改变相对方位仍无法进入刊值范围。第 10 行单独可进入。取倒数、半高半宽、换参考态、圆环、截去高秩和圆锥接受三种示例均未使全表复现。历史程序版本、逐行输入、额外修正和制表环节仍缺，故不能锁定哪一步导致差异。

第 40 页的代表方向由实验环角和配对形式重建。A、B 探测极角为 75.5 度，方位差为 0、90 度，C、D 门取 22.4、46.4 度，相对方位为零。角比分子取目标 22.4 度，门 75.5 度，方位差零。自旋为整数且表列宽度 0.00 的两项按 M=0 极限。表 4 的 E1/M2 组合用螺旋度互换关系计算，软件本身只提供纯 E1、纯 M2 和 M1/E2 等已实现分量。第 2 表 15→14 的 C 格原文 −0.51，理论 −0.148621。固定环心时所有方位的偏振均在约 −0.149 至 −0.139 之间。数字互换只是可能解释。表 3 的 14→14 D 格差 −0.0052125，输入末位足以解释。

## Extracted Pages

- 公式索引与记号在第 1 页。实振幅角因子在第 15 页表 2。交换角组、条件偏振和方位平均分别见第 19、22、23 页。
- 第 27–29 页含 5→4 目标和两种门序的代数代入。第 30–36 页给出角动量、传播和偏振分子的求和式。第 37–46 页可与 [[dco-ratio]] 和 [[angular-correlation]] 的约定逐项对应。

## Reproducibility

[复算入口](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/verify.py)核对 0.1.0 wheel 内全部 23 个 Python 文件。旧版 0.1.2 的八个相关文件及新版 9j 参考实现与两份发行源码包逐字节核对。[纯多极高精度求和](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/magnetic_sum.py)直接使用阶乘与旋转列。程序之间共享初态、方向、级联与模型边界。旧图 721 个混合角和 181 个方位角均复核。表的末位一致性与核结构实验结论属于不同检验。
