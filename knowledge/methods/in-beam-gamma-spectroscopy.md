---
type: method
title: 束流在线 γ 射线谱学
aliases: [in-beam gamma spectroscopy, in-beam γ-ray spectroscopy, in-beam spectroscopy]
created: 2026-07-02
updated: 2026-07-02
status: active
review_status: unreviewed
method_type: experimental-gamma-ray-spectroscopy
tags: [in-beam-spectroscopy, fusion-evaporation, gamma-rays, high-spin]
---

# 束流在线 γ 射线谱学（In-Beam Gamma-Ray Spectroscopy）

## Purpose

在核反应布居激发态期间测量退激 γ 射线，用于建立高自旋能级纲图、分支与谱学性质。

## Inputs and Assumptions

需要明确束流、靶、反应道、束流能量、探测阵列、触发/符合条件、能量与效率刻度，以及残余核和污染道的归属依据。

## Procedure

常与 [[gamma-gamma-coincidence]]、multiplicity filtering、角关联、偏振和寿命方法组合。[[de-voigt-dudek-szymanski-1983-high-spin-phenomena]] 的 pp.950-951 与 pp.1015-1017 提供历史性实验背景；现代结论应使用对应实验论文的具体设置。

[[ali-2014-au177-recoil-tagging-thesis]] 用两条特征 α 线分别标记通向基态与异能态的谱带退激，同时以重复植入修正同像素时间分布。用两类门的谱作路径比较时，应保留峰重叠、时间窗与低能线探测效率。两条平行支路可以用精确能量差约束未直接看到的能级间隔。见学位 PDF 61–84、87–93 和 PLB PDF 4–5。

## What It Can Establish

可建立 γ 级联、能级放置、相对强度，并在组合多极性和寿命测量后约束自旋宇称及带结构。

## What It Cannot Establish Alone

单条 in-beam γ 线或单一符合关系不能独立证明 wobbling、chirality、γ-soft/γ-rigid 或具体准粒子组态，也不能自动排除其他反应道。

## Sources

- [[de-voigt-dudek-szymanski-1983-high-spin-phenomena]]
- [[ayangeakaa-2016-133ce-in-beam]]
- [[petrache-2020-137nd-multiple-chiral-bands]]
- [[ding-2021-131ba-133ce-signature-splitting]]
- [[chakraborty-2023-131xe-wobbling-origin]]

## 相关研究与核验线索

- **俘获谱的装置记录**　德黑兰项目的单页摘要只说明 Ge(Li) 采谱配置，逐线强度分析还缺刻度表和误差记录。 [[soltanieh-et-al-1979-capture-spectroscopy-program|A. A. Soltanieh（1979）]]
- **按待测量选择反应**　测定低激发态的 E2 矩阵元可利用库仑激发的角度和多步产额，寻找高自旋带则要评估熔合蒸发的自旋布居与符合选择。两种实验的缺级原因也随之不同。 [[casten-ch10-experimental-design-and-observable-mapping|Casten 第十章：实验技术、反应选择与结构问题映射]]
- **在束谱学中的误差传递**　沿着反应道选择、多普勒校正、角分布拟合和寿命测量，可以追踪混合比的不同解如何改变跃迁强度。示例计算中的分支须用实际门谱和探测器标定检验。 [[in-beam-experimental-spectroscopy-analysis-pipeline|In-beam experimental nuclear spectroscopy master data analysis pipeline]]
- **俘获与重离子谱的自旋互补**　慢中子俘获补充低自旋弱级联，重离子反应偏向给定高自旋下的低能态。对照两套谱时须核对各自的布居范围。 [[schult-1979-capture-heavy-ion-complementarity|O. W. B. Schult（1979）]]
- **照射期间的叠加光子谱**　照射谱同时含俘获、瞬发裂变和裂变产物的光子。区分各项贡献须核对氢俘获参照峰、积分能窗及冷却时间。 [[bendt-jurney-1979-irradiation-gamma-spectra|Philip J. Bendt（1979）]]
