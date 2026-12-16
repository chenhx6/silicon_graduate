---
type: observable
title: Nuclear excited-state lifetime
aliases: [lifetime, nuclear level lifetime, 激发态寿命]
created: 2026-09-05
updated: 2026-09-05
status: ai-draft
review_status: unreviewed
tags: [lifetime, gamma-spectroscopy, fast-timing, dsam, rdds]
observable_kind: temporal-decay-scale
symbol: tau / T1/2
units: ps, ns, ms, s
---

# Nuclear excited-state lifetime

## Definition

激发态寿命 `τ` 或半衰期 `T1/2` 描述核态衰变时间尺度。由寿命进一步得到 `B(Eλ)`、`B(Mλ)` 或 `Q_t` 时，必须同时记录 feeding、branching、conversion、stopping-power、prompt-response 和模型假设。

## Measurement Routes in This Batch

- LaBr₃(Ce) fast timing / MSCD：[[regis-2011-fast-timing-labr3]]。
- β-γ delayed coincidence / MLH：[[hinke-2010-100sn-decay-spectroscopy]]、[[lubos-2016-100sn-neighboring-nuclei-decay-spectroscopy]]。
- `87Zr` β-γ lifetime：[[qiang-2019-high-spin-130-131ba-87zr]]。
- `237Pu` fission-isomer timing：[[morgan-2008-237pu-nilsson-orbitals]]。

## Evidence Boundary

寿命是电磁强度和集体性的重要约束，但单个寿命值不能独立决定组态、γ 形变、wobbling 或 chirality。不同方法的系统误差和 source independence 必须分开记录。

## How It Is Obtained

可由 fast timing/centroid shift/MSCD、β-γ delayed coincidence、MLH decay-chain fit、RDDS/DDCM、DSAM 或 fission-isomer timing 获得；具体方法和 response/feeding model 必须随数值记录。

## Diagnostic Use

寿命结合 branching、multipolarity 和 transition energy 可约束 `B(Eλ)`、`B(Mλ)`、`Q_t`、集体性和组态变化。

## Model Dependence

由寿命派生的 `B(E2)/B(M1)/Q_t` 依赖 multipolarity、mixing ratio、conversion、feeding、stopping power、prompt response、efficiency 和几何校准。

## Failure Modes and Ambiguities

长 feeding、daughter/background contamination、time walk、deorientation、stopping-power uncertainty、未解析分支和 upper-limit semantics 都可能改变结果；不同实验的寿命不能无条件合并。

## Human Review Triage

### P0

- 使用具体寿命或由其派生的 `B(E2)/Q_t` 前，回到原始 source 核对 locator、feeding 和误差。

### P1

- 区分 fast timing、MLH、RDDS/DSAM 和 fission-isomer timing 的适用条件。

## Sources

- [[regis-2011-fast-timing-labr3]]
- [[hinke-2010-100sn-decay-spectroscopy]]
- [[lubos-2016-100sn-neighboring-nuclei-decay-spectroscopy]]
- [[qiang-2019-high-spin-130-131ba-87zr]]
- [[morgan-2008-237pu-nilsson-orbitals]]
## Day21 Checkpoint093 推断阶梯边界：寿命发散与电磁对称性的解耦

099修订：1/τ为全部部分率之和。[[mukhopadhyay-2007-135nd-chiral-vibration-static]] MU07-D21-R43-1/4的总τ差约两倍与B(E2)中心接近可以共存，但未绑定全部线成分/分支时，不声称已实验证明由哪一项补偿。[[petrache-2006-near-degenerate-chiral-misinterpretation]] PE06-D21-R45-1给条件解混合Q比1.6–2.4，不是本任务直接测得的普适形变比。寿命相等或不同均不单独决定模式；绝对强度也要与模型条件及其它观测合用。


## Day21 checkpoint124：条件证据与量词纠正

[[mukhopadhyay-2007-135nd-chiral-vibration-static]] MU07-D21-R43-1/4：1/τ为全部部分率和；寿命与已派生B的恒等式不识别真实分支或能量补偿机制。[[petrache-2006-near-degenerate-chiral-misinterpretation]] PE06-D21-R45-1给条件矩比，不是无模型形变测量。

## 相关研究与核验线索

- **快定时的质心差与时间谱拟合**　交换馈入线和退激线的起止门，用标定的瞬发响应修正质心差。若还保留完整时间谱，可将指数衰变与时间分辨函数卷积拟合，对照两种方法的寿命结果。 [[in-beam-fast-timing-generalized-centroid-difference-method|In-beam electronic fast-timing generalized centroid difference (GCD) method and picosecond lifetimes]]、[[in-beam-time-spectrum-gaussian-exponential-convolution-fitting|In-beam electronic time-difference spectrum analytical Gaussian-exponential convolution lineshape fitting and lifetime deconvolution]]
- **脉冲束下的植入与衰变关联**　植入后的可观测时长随束流周期和采集终点而变。可将脉冲束 β 衰变的正反时间关联方法与 α 衰变课例对照，检验本底假设和拟合起点对半衰期的影响。 [[kurtukian-nieto-2008-pulsed-beam-half-life|Kurtukian-Nieto 等 2008 脉冲束下的植入–β 衰变半衰期]]、[[li-zhihuan-implant-decay-exposure-20261203|李智焕课程植入–衰变关联、活时间和半衰期拟合]]
- **⁴⁵Sc 共振扫描与自然线宽**　⁴⁵Sc 共振的自然线宽由已有寿命换算。硬 X 射线扫描的观测峰宽主要反映入射束带宽，不能直接用来反推核态寿命。 [[shvydko-2023-resonant-xray-excitation-45sc|Yuri Shvyd’ko（2023）]]
