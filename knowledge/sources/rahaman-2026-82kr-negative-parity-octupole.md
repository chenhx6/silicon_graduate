---
type: source
title: "Rahaman 等 2026 年的 ⁸²Kr 负宇称带、形状共存和八极关联"
aliases: [82Kr DB1 DB2, Rahaman 2026 Kr]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: experimental-paper
reading_depth: read
title_original: "Coexistence of shapes and octupole correlation in 82Kr"
authors: ["Habibur Rahaman", "S. Rajbanshi", "Abhijit Bisoi", "G. Manna", "R. Biswas", "Saikat Sen", "R. Palit", "Sajad Ali", "F. S. Babra", "R. Banik", "S. Bhattacharya", "S. Bhattacharyya", "P. Dey", "Md. S. R. Laskar", "G. Mukherjee", "S. Nandi", "H. Pai", "Rajkumar Santra", "T. Trivedi"]
journal: Physical Review C
year: 2026
volume: "113"
pages: "014309"
doi: "10.1103/wwpf-ytv4"
canonical_source: "https://doi.org/10.1103/wwpf-ytv4"
citation_key: rahaman_2026_82kr_octupole
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "刊版首页和 APS 题录的作者、标题、卷、文号、短 DOI 及发表日期一致。"
raw_file: raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf
raw_sha256: a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
reaction: "76Ge(9Be,3n)82Kr"
reactions: ["76Ge(9Be,3n)82Kr"]
experiments: [INGA-TIFR]
models: [TRS, PRM, LBSM]
observables: [lifetime, B-E1, B-E2, B-M1, D0]
methods: [DSAM, DCO, ADO, linear-polarization]
tags: [82kr, octupole-correlation, shape-coexistence, negative-parity]
---

# 同一批 ⁸²Kr 事件中的负宇称带

## Bibliographic Record

H. Rahaman 等，*Physical Review C* **113**, 014309 (2026)，1 月 9 日发表。[刊版全文](../../raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf)共 18 页。

## Scope and Reading Depth

- Covered scope 为实验和模型主线、同次采集声明、表 I–III、图 3、6、8–11、15、19–20 和式 (10)，重点在同源性和跨宇称 E1。
- Not covered 包括所有弱线的再拟合、壳模型波函数逐组态复现及文献 [31] 旧数据的逐门重建。旧寿命按本篇的转述处理。

## Summary

作者用 DB1、DB2 的负宇称结构讨论长扁形状共存，以连接正宇称 QB1 的 E1 支路讨论八极关联。两个推断针对不同观测量。数据也能核清低自旋临界点、反磁转动和摆动研究的共同实验来源。

## Method and Design Logic

第 2–4 页、式 (1)–(6) 和图 1–2 描述 ⁷⁶Ge(⁹Be,3n)⁸²Kr、约 31 MeV、INGA 的分选。两组 DCO 分别交换 157° 与 90°、140° 与 90° 的门。表 I 的 776.6 keV 线给 $A=0.11(1)$、$P=0.47(7)$、$Q=0.23(3)$，与 2025 年摆动补表 I 相同。第 7–9 页说明 179.6、209.4、182.9、246.5 keV 等线的角比可与伸展四极相似，作者用角分布进一步区分。五角多普勒线形结合上、下门约束侧馈，只有下门时需外推侧馈时间。

## Key Results

| ID | 证据或解释 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| RH26-1 | 作者明确说明与 [49] 使用同次采集，另见 [50] 摆动和 [51] 反磁转动。两者分别从第一个与第二个 8⁺ 态讨论。 | experimental-fact | direct | 第 4 页右栏，文献 [49–51] | multiple-dependent | high |
| RH26-2 | DB1、DB2 的 8⁻ 平均寿命分别为 0.57(5)、3.11(31) ps。DB2 的 10⁻ 寿命 0.68(6) ps，其 716.0(6) keV 至 10⁺ 支路按 E1 指派，$B(E1)=1.33(20)\times10^{-4}$ W.u.。 | experimental-fact | direct | 表 II 的 5325.1 keV 行，表 III 的本次测量列 b 及注 d | single | medium |
| RH26-3 | 低自旋 DB1 在计算中趋扁，DB2 趋长。所选组态的 TRS 极小分别约为 $(\beta_2,\gamma)=(0.16,-60^\circ)$ 与 $(0.15,-2^\circ)$。 | model-result | direct | 第 14–15 页图 15–18 及讨论 | single | medium |
| RH26-4 | 作者将 E1 增强解释为八极关联。能量位移和转频比偏离稳定八极极限，且各支的内禀矩随自旋而异。 | author-interpretation | direct | 第 15–17 页图 19–20、式 (10) 与结论 | single | medium |

## Analytical Reconstruction

式 (10) 对同自旋、同 $K$ 的 E1 支路给出角动量系数平方 $K^2/[I(I+1)]$。采用作者的 $K=4$、$I=10$ 和向下单粒子单位 $B_W(E1)=1.2166$ e² fm²，得

$$
\lvert D_0\rvert=\sqrt{\frac{4\pi}{3}\,B(E1)\frac{I(I+1)}{K^2}}=0.0683\ e\,\mathrm{fm}.
$$

表 III 注 e 和第 16 页正文给出 0.068(10) e fm。只改变换算所假设的 $K$，取 3 或 5 时分别为 0.0910、0.0546 e fm。两数是敏感性示例。实测分支和寿命固定，几何换算已经足以改变跨核比较。定义见 [[nndc-e2-weisskopf-direction-and-lifetime-ratio]] 的一般式。

## Competing Interpretations and Limitations

第 11 页将部分新旧寿命差归因于延迟馈入与侧馈。[[kemnitz-1984-82kr-collectivity-lifetimes]] 第 503 页明确描述了总体侧馈模型。针对 DB1 的 8⁻ 与 DB2 的 9⁻ 是否遗漏了特定路径，还需旧拟合输入。第 13–15 页的壳模型、粒子转子和总罗斯面计算还涉及 DB2 约 11⁻ 处的组态变化。比较 [[rajbanshi-2021-79se-article]] 时，须保留该文 653.3 keV 的上限与不同的 $K$ 假设。图 20(a) 已使用 ⁷⁹Se 作参照，不能将重复绘出的点再计一次。动态反射不对称、单粒子组态与核芯极化均可贡献 E1。独立的 E3 矩阵元和连续宇称劈裂可提高区分能力。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中的实验依赖关系可由 RH26-1 直接核对。采用负宇称带限定 E1 和形状结论，正宇称带的声子数仍要回到 [[rajbanshi-2025-82kr-two-neutron-wobbling]]。

## 2026-12-20 XUNDL-9 cross-check and target coverage

NNDC XUNDL-9 的逐线编译与本篇表格一致地记录 776.6 keV 的归一强度 1000.0、698.4 keV 为 99.4(57)、1474.8 keV 为 60.7(35)，并给出相应 DCO/偏振量。这些线构成同批反应的下游 1475-keV 控制级联，可用于核对 ⁸²Kr 的低能响应和 698 keV 线身份。

本篇及其 XUNDL-9 编译的目标是 DB1/DB2 负宇称结构。两者都没有 2172 keV、TW2 1269/1271 keV 或 QB2 1662.4 keV 的目标行。因此它们支持同一 INGA 采集的响应和来源谱系，不能为 2172 分支、TW2 选根或 QB2 16⁺寿命增加独立观测。

## Agent Self-Audit Triage

- P0，RH26-1。已回查数据复用声明及共同标定，多篇论文合计为一条采集谱系。
- P1，RH26-2 至 RH26-4。表 III 的旧值、实测值、限值及单位分开使用。式 (10) 依赖固定投影，单支内禀矩不足以裁决静态形变。

## Extracted Pages

第 4 页为谱系入口，第 10 页表 III 为强度与单位入口，第 16 页图 19–20 为竞争解释入口。
