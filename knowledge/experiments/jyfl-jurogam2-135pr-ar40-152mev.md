---
type: experiment
title: "JYFL JUROGAM II 135Pr 152 MeV 40Ar dataset"
aliases: [Lv 2022 JUROGAM II experiment, JYFL 135Pr polarization dataset]
created: 2026-07-03
updated: 2026-07-03
status: ai-draft
review_status: unreviewed
experiment_id: jyfl-jurogam2-135pr-ar40-152mev
facility: K130 Cyclotron, University of Jyvaskyla
beam: 40Ar
target: 100Mo
beam_energy: 152 MeV
reaction: 100Mo(40Ar,1p4n)135Pr
evaporation_channel: 1p4n
residual_nuclei: [135pr]
detector_array: JUROGAM II
data_status: published
sources: [lv-2022-evidence-against-wobbling-135pr]
tags: [jyfl, jurogam-ii, 135pr, angular-correlation, linear-polarization]
---

# JYFL JUROGAM II `135Pr` Data Set

## Identity

Lv 2022 用于重新测量 `135Pr` 低自旋带 connecting transitions 的独立 JUROGAM II 数据集。

## Beam, Target and Reaction

152 MeV `40Ar` 束流轰击 `0.5 mg/cm²` 自支撑富集 `100Mo` 靶，经 `100Mo(40Ar,1p4n)135Pr` 产生 `135Pr`。

## Detector Configuration

JUROGAM II 包含 24 个 EUROGAM clover 与 15 个 EUROGAM phase-one Compton-suppressed Ge detectors。

## Trigger and Coincidence Conditions

记录约 `5.1×10^10` 个三重及更高重数 γ 符合事件。

## Data Products

建立 γ-γ matrices 与 γ-γ-γ cubes，并用 RADWARE/GASPWARE 分析；以 `R_ac` 和 clover linear polarization 联合提取关键 transitions 的 mixing ratios。

## Nuclei and Bands Studied

研究 [[135pr]] 的 bands 1-5，重点测量 [[135pr-side-band]] 到 [[135pr-yrast-band]] 以及重组后 band 4 到 band 3 的 connecting transitions。

## Known Limitations

755 keV transition 太弱而不能提取 polarization；完整逐跃迁信息位于论文 supplementary material。

## Sources

- [[lv-2022-evidence-against-wobbling-135pr]]

## Evolution Log

- 2026-07-03：由 Lv 2022 建立独立 angular-correlation/polarization 数据集页。

## 相关研究与核验线索

- **¹³⁵Pr 的运行记录与角度定义**　公开提案可追查采集线索，JUROGAM 3 的几何和软件只供对照。JUROGAM II 的逐环权重仍需原运行记录。 [[pado-pr-au-acquisition-20261209-source|¹³⁵Pr 与 ¹⁸⁷Au 单点分析的采集谱系、名义端口与公开档案边界]]、[[pr813-external-geometry-20261211-source|JUROGAM/SAGE 公开几何对 Pr 813.2 原角响应的可转用范围]]
