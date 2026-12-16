---
type: experiment
title: "兰州重离子研究装置与冷却储存环（HIRFL-CSR）"
aliases: [HIRFL, HIRFL-CSR, 兰州重离子加速器, 近物所重离子束流装置]
created: 2026-11-06
updated: 2026-12-16
status: active
review_status: unreviewed
experiment_id: imp-hirfl-csr-facility
facility: Institute of Modern Physics, Chinese Academy of Sciences (Lanzhou)
accelerators: [SFC-cyclotron, SSC-separated-sector-cyclotron, CSRm-main-ring, CSRe-experimental-ring]
beam: experiment-dependent
target: experiment-dependent
beam_energy: experiment-dependent
reaction: multiple
evaporation_channel: experiment-dependent
residual_nuclei: []
detector_array: [in-beam-gamma-array, csI-scintillator-wall, etf-external-target-facility]
detector_arrays: [in-beam-gamma-array, csI-scintillator-wall, etf-external-target-facility]
data_status: operational-facility-baseline
sources: [ding-2012-phd-thesis-127-128i-high-spin, qiang-2019-high-spin-130-131ba-87zr]
tags: [imp, hirfl, csr, heavy-ion-accelerator, in-beam-spectroscopy, mass-spectrometry]
reaction_scope: "facility"
---

# 兰州重离子研究装置与冷却储存环（HIRFL-CSR）

## Identity

兰州重离子加速器国家实验室（HIRFL）是中国科学院近代物理研究所（IMP）运行的国家重大科技基础设施。该装置由扇聚焦回旋加速器（SFC，主加速器）、分离扇回旋加速器（SSC，能量增强器）、重离子冷却储存环主环（CSRm）与实验环（CSRe）组成。它是中国开展低能核结构、在束 $\gamma$ 谱学、短寿命放射性核素精确质量测量以及超重核合成前沿研究的核心基地。

## Beam, Target and Reaction

在束谱学案例可按碘核与钡核分别查阅下列学位论文。每次反应的能量和靶条件以论文的实验章为准。

### Accelerators and Beam Capabilities

- **SFC（$K=69$ 扇聚焦回旋加速器）**：提供从碳到铀的低能重离子束流，能量范围 $E/A \sim 2 \sim 10\text{ MeV/u}$，是开展重离子熔合蒸发反应合成过渡区高自旋核素的主力装置；
- **SSC（$K=450$ 分离扇回旋加速器）**：作为后级增强器，将中重离子能量提升至数十至百 $\text{MeV/u}$；
- **CSRm（冷却储存环主环，周长 161 m）**：实现重离子的积累、电子冷却（Electron Cooling）与同步加速；
- **CSRe（实验环，周长 128 m）**：搭载基于飞行时间与等时性（Isochronous）模式的高精度质谱术，实现微秒量级极短寿命丰质子/丰中子核素质量测量（相对精度达 $10^{-6} \sim 10^{-7}$）。

## Detector Configuration

### In-Beam Gamma Spectrometer Configurations

在束 $\gamma$ 谱学终端配置了多套探测阵列：
1. 高纯锗（HPGe）Clover 探测器与同轴 HPGe 阵列，配备大体积 BGO 反康普顿屏蔽探测器；
2. 数字化脉冲获取系统（DDAQ），支持高达数十 kHz 的瞬态符合计数采集与无死时间平顶梯形滤波；
3. 配合多层闪烁体壁与带电粒子带探测器，实现高灵敏度轻离子通道蒸发道反冲鉴别。

## Known Limitations

在束谱仪的阵列角度、效率和触发设置依赖实验批次。

## Sources

[[ding-2012-phd-thesis-127-128i-high-spin]]、[[qiang-2019-high-spin-130-131ba-87zr]]。装置案例之间的束流和探测器条件需逐项核实。

## 相关研究与核验线索

- **CSRm 的电子–离子复合谱**　氩离子和镍离子的合并束实验分别展示共振能标与复合速率归一，调机束数据须与目标离子谱分开。 [[huang-zhongkui-2017-csrm-argon-recombination-thesis|黄忠魁（2017）]]、[[meng-2012-csrm-dielectronic-recombination-thesis|孟令杰（2012）]]
