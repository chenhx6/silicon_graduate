---
type: source
title: "Brüssermann 等 1985 年的 ⁸²Kr 多步库仑激发与外部分支约束"
aliases: ["82Kr Coulex 1985","1985Br18"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: journal-article
reading_depth: skimmed
title_original: "Multiple Coulomb excitation of the transitional nucleus 82Kr"
authors: ["S. Brüssermann","K. P. Lieb","P. Sona","H. Emling","E. Grosse","J. Stachel"]
journal: "Physical Review C"
year: 1985
volume: "32"
issue: "5"
pages: "1521–1533"
doi: "10.1103/PhysRevC.32.1521"
canonical_source: "doi:10.1103/PhysRevC.32.1521"
citation_key: brussermann_1985_82kr_coulomb
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊本首尾、表 II 至 IV、Crossref 的六位作者及 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/coulomb/prc32-1521.pdf"
raw_sha256: "532985eae4338769952f208b9f0afcc4a20e2365b1a9a68f8bbfb83199050d2f"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/coulomb/manifest.json"
manifest_sha256: "84b6f53b5a82bc6136aa244bc98a21c268eeaf3ad3fdaee386354efb90f25d43"
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
methods: ["Coulomb excitation","particle-gamma coincidence"]
observables: ["gamma-ray yield","B(E2)","E2 matrix element"]
tags: ["82kr","coulomb-excitation","branching-ratio","quadrupole-matrix-elements"]
---

# 库仑激发能独立确定 2172 keV 态的分支比吗？

## Summary

**能独立使用的是分角组的 1395 keV 产额。** 作者将 697 与 1395 keV 的分支预先固定为 12.7(4)% 和 87.3(4)%，来自 [[meyer-1983-82kr-spectroscopy]]。若要检验另一套衰变分支，需要用新约束重新拟合激发过程。

## Bibliographic Record

S. Brüssermann 等，*Physical Review C* **32**，1521–1533（1985）。[APS 刊版](<../../raw/papers/gpt/query/20261219-kr82-2172/coulomb/prc32-1521.pdf>)与[身份清单](<../../raw/papers/gpt/query/20261219-kr82-2172/coulomb/manifest.json>)。对应 [[tuli-browne-2019-82kr-ensdf]] 的 1985Br18。

## Scope and Reading Depth

- Covered scope 为第 1521–1525 页实验、图 1–4、表 I–III，第 1526–1529 页去取向、灵敏度、相位与表 IV，第 1530–1533 页表 V、零自旋态解释、结论与参考文献。
- Not covered 包括逐点复原图 5–8、重跑耦合道拟合以及所有模型的参数扫描。下列误差沿用原表，另列的双比为本库计算。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| ID | 性质与定位 | 直接记录和适用条件 |
|---|---|---|
| B85-Y | experimental-fact，1521–1524，图 1–4、表 I–II | 4.6 MeV/核子 ⁸²Kr 照射 ²⁰⁸Pb，反散射粒子与四台 Ge 探测器符合。逐事例多普勒修正后，777 和 2000 keV 处分辨率约 10、17 keV。图 4 将 1395、975 标为观测线，697、1674 仅画入计算纲图。 |
| B85-I | experimental-criterion，1524–1525 §III、表 III、1533 文献 [6] | 2172 态的两支固定如上。2450 态至 1475 和 777 的 975、1674 keV 支固定为 54(4)% 与 46(4)%，同取 Meyer。表 III 的混合比栏带单位，迁移前要核定义。 |
| B85-M | model-result，1527–1529 式 (6)–(8)、表 IV | 对 2172 态，697 和 1395 的矩阵元依次为 0.15(7)、−0.067(33) eb，向下 $B(E2)$ 为 $225^{+258}_{-161}$、$45^{+55}_{-33}$ e²fm⁴。1487 态的 711 为 324(108) e²fm⁴。 |
| B85-P | author-interpretation，1528 和 1532 | 数据无法固定两个高激发零自旋态的干涉环符号。作者将 2172 讨论为双声子三重态成员，2450 可能属三声子群，依赖配态和所取分支。 |

原表和输入出处可直接核实，置信度高。角分组产额来自单次独立采集。对已选分支条件下的绝对强度给中等置信度，外加分支与衰变谱共享输入。表 IV 给 2172 的矩阵元相对统计、系统误差 4%、45%，正文说明相位项线性计入。矩阵元的符号依赖模型，两个分支的边际误差也不能作为独立高斯量相除。

## Analytical Reconstruction

第 1524 页式 (1) 定义同角组内相对 777 的产额。下表按表 II 数字列出，单位为该参照产额的千分之一。每格顺序为实验、拟合。测量误差含解峰和约 10% 的系统项。

| 母态与退激能量，keV | 0° | 63° |
|---|---|---|
| 1488 → 777，711 | 75(12)，69 | 74(12)，72 |
| 2172 → 777，1395 | 4.2(9)，4.2 | 4.6(10)，4.4 |
| 2450 → 1475，975 | 16.2(34)，4.4 | 4.7(12)，4.6 |

对零自旋母态，静止系单光子分布各向同性。若各角组的能量响应、反冲修正和粒子接受度均可比，用两线在 0° 与 63° 的产额比再相除能消去公共 777 标尺。975/1395 的实验双比为 3.775，拟合为 1.002。975/711 给 3.401 和 0.998，1395/711 对照给 0.901 和 0.996。逐项移动一个所报误差，前两组下端仍为 1.531 和 1.546。952 keV 在两个角组也偏高。需回查同一能窗的背景、分辨和峰面积协方差。此处不能将残差换成已排除某种自旋的显著性。

由表 III 百分比和整数能量得 $(12.7/87.3)(1395/697)^5\approx4.67$。表 IV 以刊载中心值相除为 5.00。输出精度和拟合约束的细节待查。两数共享输入，第 1523 页图 4 不支持把 697 当作另测的产额。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中三套实测分支保持分列。[[kr82-2172-lifetime-and-e0]] 只借用给定旧分支的部分宽度，另用 DSAM 核对量级。原刊各角度的全部 15 行与拟合残差在[复算记录](../../outputs/l4/20261219-kr82-peak-balance.json)。

## Agent self-audit triage

- P0，B85-I、M。表 III 第 6 号引文与 Meyer 表 I 归一相符。若把表 IV 再计为独立分支验证，会重复支持旧结果。复验需保留 1395 的两组产额，松开分支、相位和有关矩阵元。
- P1，B85-Y、P。975 的角组差异限制 2450 态的绝对强度解释。先取得逐角 952–975 keV 拟合与效率，再判断异常来源。原表的 0⁺ 标记与后来的 [[nino-2016-82rb-82kr-angular-correlations]] 角关联证据分别引用。

## Extracted Pages

原件第 3–5 页提供观测标志及输入，8–10 页提供系统误差、拟合矩阵元和模型比较，13 页解析文献 [6]。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
