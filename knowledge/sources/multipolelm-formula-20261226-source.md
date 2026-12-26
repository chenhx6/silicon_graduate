---
type: source
title: "取向核三种观测的公式核对与 multipoleLM 0.1.0 复算"
title_original: "Angular distributions, directional correlations and linear polarization of oriented nuclei"
aliases: [multipoleLM 0.1.0, P-ADO P-DCO PDCO 公式综述]
created: 2026-12-26
updated: 2026-12-27
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Three-mode forward-response review and independent angular-momentum checks 20261226"
year: 2026
citation_key: MultipoleLMFormula20261226
raw_file: "raw/code/likelihood/validation/20261226/manifest.json"
raw_sha256: "8d5bf4cad5ebfc0f4e3278aa23ac169971fb8910ef8d0dc5cf777375fd830faa"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [droste-1996-pdco-formalism, starosta-1999-pdco-experimental-test, book-hamilton-electromagnetic-interaction, krane-1973-directional-correlations-oriented-states, krane-steffen-1970-cd110-mixing-ratios, yamazaki-1967-aligned-angular-coefficients, der-mateosian-sunyar-1974-attenuation-coefficients, kramer-flecken-1989-use-dco-ratios, pdm-upstream-injection-20261225-source, pdm-downstream-injection-20261225-source]
tags: [dco, pdco, angular-distribution, polarization, multipole-mixing-ratio, likelihood]
---

# 取向核三种观测的公式核对与复算

## Bibliographic Record

[第 1.1.0 版中文综述](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261226/previous-1.1.0/main.pdf)及[原始复算记录](../../raw/code/likelihood/validation/20261226/physics_test.json)按同一[归档清单](../../raw/code/likelihood/validation/20261226/manifest.json)定位。清单包括旧版源码发行包、两组历史注入清单、新版公开源码包及 wheel。理论章节由八项文献和本地正算支撑。

本页所有页码与公式号均指上述 25 页快照。2026-12-27 的 [[multipolelm-physical-response-20261227]] 补全了物理量终式与相位换算，逐行给出共同布居界和门线正性约束。[第 1.2.0 版](../../raw/writing/pado/20261224_submitted_v2/material/formula/verification/20261227/previous-1.2.0/main.pdf)已固定。现行图解讲义见 [[multipolelm-illustrated-20261227]]。

## Scope and Reading Depth

核对了 [[droste-1996-pdco-formalism]] 第519–524页的方向、偏振及积分关系，按 [[starosta-1999-pdco-experimental-test]] 第17页脚注1取第二振幅的磁项相位。该实验第21–23页和表2区分宽门与四个方向组。核对 [[book-hamilton-electromagnetic-interaction]] 第12章第521、539、552–553页，[[krane-1973-directional-correlations-oriented-states]] 第361–362页与 [[krane-steffen-1970-cd110-mixing-ratios]] 第727页的相位及辐射系数。布居和衰减约定见 [[yamazaki-1967-aligned-angular-coefficients]] 第1–2页与 [[der-mateosian-sunyar-1974-attenuation-coefficients]] 第392页。

## Summary

对门方向和门光子偏振作完整求和，门在下游时由保迹性恢复原目标单线响应，门在上游时各阶取向须先乘相应的去取向系数。指定门方向的 PDCO 要保留中间核的磁子态相干。P-DCO 和 PDCO 在同样级联和角组下共用交换方向的符合强度比。两种偏振的差异随几何和取向变化。三模式的理论式见综述第3–7节及附录 B、C。

## Key Results

| ID | 结果及条件 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| LM1 | 双电偶极 0→1→0，两方向均为90度，以束轴规定分析面。按强度环平均的条件偏振为 1/3，逐方位偏振等权平均为 0.414214，单线偏振为 0。 | mathematical-result | analytic | 综述第23页附录 C.1，physics_test.json 的 azimuth |
| LM2 | 上游纯 E2 的 15/2→11/2→9/2，首态宽度 4.50，目标混合比为 1，26/90 角组。单线与条件偏振分别为 −0.28222、−0.36488，角比均为 1.15772。 | model-result | direct | 第18页式(68)，[[pdm-upstream-injection-20261225-source]] C078、C158 |
| LM3 | 69 组 600 点正算中，multipoleLM 0.1.0 与独立张量展开的 P、R 最大绝对差分别约 7.77e−16、1.78e−15。含 [[pdm-downstream-injection-20261225-source]] 和上游门共 320 个历史观测。 | model-result | numerical | [PyPI 回装对照](../../raw/code/likelihood/validation/20261226/replay.txt)，physics_test.json 的 grids 和 summary |
| LM4 | 共线 1→1→0 与逆序的纯 M1 伴随线，混合目标分别在 −1 和 +1 相消。8 个零点和 16 个邻近对照的定义域判断均与解析式相符。 | model-result | analytic and numerical | 附录 D.1，physics_test.json 的 mixed_nodes，replay.txt |
| LM5 | [[kramer-flecken-1989-use-dco-ratios]] 第334页表1的十个点方向算例中，六项在 0.005 内，另四项差值为 −0.02266、−0.04072、+0.05070、+0.06866。 | model-result | original table and independent recoupling | 综述第24页表6，physics_test.json 的 KF1989_table1 |

## Competing Interpretations and Limitations

光子振幅与张量展开共享角动量函数、初始条件和探测器几何。四行刊表值的完整原计算输入仍缺，未确定差异原因。表2中的取向传递未计内转换。三模式的算例检验给定物理响应及数值实现，覆盖率、实际阵列效率与侧馈需要另行研究。非对称观测核沿用各侧半质量的测量模型，中位数处可跳变，RMI 只给网格支持段，初版各断口独立保留。

## Corrections and remaining uncertainty

multipolePDM 0.1.2 的二次形式在共线强度精确相消时受舍入影响，旧版把 8 个无定义点中的 5 个判为有效。纯 E2 的 2→0 跃迁在绝对宽度 0.07、90度时，旧版得到偏振约 0.87710，解析值在双精度下为 1。新包在相消方向换到沿目标光子方向量子化的基底，在四分之一周转角使用解析旋转，六个宽度的角比最大相对差为 9.55e−15。核查范围见附录 A.3、D.1 和 [回放程序](../../raw/code/likelihood/validation/20261226/replay.py)。相邻弱强度点均参与检查。本条修正适用于新包，既有数据仍按所用版本解释。

## Extracted Pages

第2页图1和表1给出级联和三模式定义。第10页表2给出上游布居传递。第15页图4演示非等权的门方位积分。第18–19页给出有符号混合比、不同偏振分析对象及点方向正算。第20–24页给出弱强度、广义辐射系数、联合强度与刊表核对。
