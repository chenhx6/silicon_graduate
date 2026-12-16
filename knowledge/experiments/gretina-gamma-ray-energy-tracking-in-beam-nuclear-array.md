---
type: experiment
title: "美国伽马射线能量跟踪在束核阵列（GRETINA）"
aliases: [GRETINA, GRETA, Gamma-Ray Energy Tracking In-beam Nuclear Array]
created: 2026-11-06
updated: 2026-12-16
status: active
review_status: unreviewed
experiment_id: usa-gretina-collaboration
facility: US Nuclear Physics Facilities (LBNL, ATLAS/ANL, FRIB/MSU)
accelerators: [atlas-linac-anl, frib-superconducting-linac]
beam: experiment-dependent
target: experiment-dependent
beam_energy: experiment-dependent
reaction: multiple
evaporation_channel: experiment-dependent
residual_nuclei: []
detector_array: [gretina-segmented-hpge-quad-modules]
detector_arrays: [gretina-segmented-hpge-quad-modules]
data_status: operational-international-flagship
sources: [atlas-gretina-152dy-ca48-191mev]
tags: [gretina, greta, gamma-tracking, frib, atlas, lbnl]
reaction_scope: "facility"
---

# 美国伽马射线能量跟踪在束核阵列（GRETINA / GRETA）

## Identity

GRETINA 以四晶体模块构成阵列，具体配置按实验站记录。

## Beam, Target and Reaction

ATLAS 的钙束实验及其残核条件见 [[atlas-gretina-152dy-ca48-191mev]]。

## Detector Configuration

### Concept and Module Architecture

GRETINA（Gamma-Ray Energy Tracking In-beam Nuclear Array）是美国核物理大科学设施（劳伦斯伯克利国家实验室 LBNL 主导研发，常设于 ATLAS 与 FRIB）的旗舰级伽马射线跟踪阵列，是实现全 $4\pi$ 完整阵列 GRETA 的先导 $1\pi$ 核心系统：

- **四晶体组合模块（Quad Modules）**：每个模块集成 4 个紧密共形封装的锥形六边形高纯锗晶体；每个晶体被电极切割为 36 个电独立段，并搭载低温冷低噪声电荷灵敏前置放大器；
- **数字化信号处理流水线**：搭载 14-bit 100 MHz 超快闪烁式 ADC，利用自适应网格基底重构算法实时解算微观电荷沉积极小点；
- **在 FRIB 稀有同位素束流中的应用**：配合密歇根州立大学 FRIB 的高流强碎片分离器，在反应截面低至微靶甚至纳靶的极端缺中子与极丰中子边界，精确测定低能跃迁、库仑激发截面与三轴高自旋带结构。

## Known Limitations

组合模块数量和角覆盖随驻站安排变化，效率应使用对应批次的标定。

## Sources

[[atlas-gretina-152dy-ca48-191mev]] 可定位到具体的 ¹⁵²Dy 实验。
