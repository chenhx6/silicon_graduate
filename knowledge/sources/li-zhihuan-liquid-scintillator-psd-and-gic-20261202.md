---
type: source
title: 李智焕实验课液闪脉冲甄别复算与栅极电离室对照
aliases: [李智焕液闪作业 5.1, BC501A 积分门实测复算, 液闪 PSD 和 GIC 波形对照]
created: 2026-12-02
updated: 2026-12-02
status: ai-draft
review_status: unreviewed
source_type: teaching-collection
reading_depth: read
title_original: 液体闪烁体的脉冲形状甄别及栅极电离室实验波形分析
year: 2026
canonical_source: 李智焕核物理实验方法课作业 5.1 和栅极电离室案例
citation_key: null
raw_file: raw/papers/gpt/query/20261202-li-course-psd/manifest.json
raw_sha256: aa5bb69fcb45e29eebb4a694656ccd95cefc324582ee0f0d4f7a4fb1a1c0d44a
raw_storage_status: archived-local
archive_required: true
tags: [liquid-scintillator, pulse-shape-discrimination, waveform, gic, event-selection, teaching]
---

# 李智焕实验课液闪脉冲甄别复算与栅极电离室对照

## Bibliographic Record

《核物理实验方法》作业 5.1 和栅极电离室的两篇专题教程。页面已在[[experimental-nuclear-data-analysis-course-first-pass-20261202]]的 F01、F02、F04 登记。续接[[li-zhihuan-experimental-data-analysis-case-followup-20261202]]的刻度与处理检验。

## Scope and Reading Depth

复算 BC501A 的公开 `liquidpsd_tree.root`，逐条处理 10,000 个 250 点实测波形。在固定电荷切片和事件身份后，按 entry 顺序分前后两段选择和检验积分门。GIC 使用原教程代码、保存数值、成型图、形状对照图及数据说明。GIC 数据说明列明两棵实验树在公开仓库之外。

## Summary

同一批液闪波形可用来拆开对齐和尾门的影响。前半批选出的尾门在后半批表现下降，课程默认门保留。GIC 的关键区别是同一波形的成型幅度和前沿时间各自对应不同观测量，因而需要各自的控制图。

## Key Results

| 结果与适用范围 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- |
| 课程电荷切片中复现 855 条波形，按课程两峰中点划分为 267 条 γ 样与 588 条中子样 | recomputation | direct | `psd-assignment.html` 行 8287–8332、8360 附近的保存输出与 `liquidpsd_tree.root:wave/adc` | false |
| 课程示例 FoM 为 2.977。用独立指定的 ROOT 泊松拟合区间得到 3.016，峰位一致到约 0.0002，较宽峰的拟合宽度略小 | recomputation | direct | `psd-assignment.html` 行 8302–8304、`fom_projection.png`、公开实测树 | false |
| 固定课件电荷切片与条带标签，用前半批选出的尾门 `[80,240)` 在后半批上使矩估计 FoM 从 2.812 降到 2.701 | our-inference | direct | `liquidpsd_tree.root:wave/adc`，entry 5000–9999，复算设置见下文 | false |
| GIC 的定时用基线校正后前沿，幅度用极零修正和梯形成型。沿阳极前沿保留电子到达过程的信息 | teaching-example | direct | `gic-waveforms.html` §§2–6、`gic-trapezoid.png` 和 `gic-comparison.png` | false |

## Extracted Pages

- `foundation/psd-assignment.html` 行 7805–7806 为 BC501A 探测器、采样条件及数据树说明，行 8071 附近是最大值对齐，行 8248–8264 是积分门，行 8287–8377 给定 FoM 的切片、平均波形与作业要求。
- `liquidpsd_tree.root` 的 `wave/adc[250]`、`fom_projection.png` 的电荷切片投影、`average_pulses.png` 的两条带平均波形。记录所有零基 entry 编号和电荷口径。
- `foundation/gic-waveforms.html` 行 121、192、264、330、398、431、668 为基线、预滤波、极零、梯形、CFD、逐事件输出和模板比较。`foundation/gic-simulation.html` 行 319 和 394 给出峰高与最终电荷比较及模板保存。原图和 `data-guide.html` 由本轮清单索引。

## BC501A 实测复算

采样周期 2 ns。逐事件取原始前 40 点的平均值为基线，对全波形减基线，再把全局最大值平移到 entry 0 最大值所在的第 61 点。Entry 20 基线为 1666.775 ADC，原最大值位于第 58 点，因此移 3 点即 6 ns。按课程半开区间，总积分为 `[50,240)`，尾积分为 `[72,240)`。以相同采样周期的 ADC 和为电荷代理，PSD 为两者之比。默认总积分非正的 entry 为 8787。最大值位于 173、221 的 entry 3295、4150 对齐后会使默认积分门有零填充，两条均在目标电荷切片外。仅凭波形可以标记门欠覆盖和分母失效，故障成因仍需查原波形、触发及采集状态。

固定总电荷窗口 $40000 \le Q_{\mathrm{total}} < 60000$。按课件保存两峰中心的中点 0.1811 划分条带，计数分别为 267 和 588。独立复算使用 0–0.4 内的 160 个 bin、γ 峰区间 0.04–0.115、中子峰区间 0.23–0.345，分别用 ROOT 的分箱泊松似然拟合 Gaussian 峰。两峰的中心和 FWHM 分别为 `(0.07602, 0.02338)` 和 `(0.28636, 0.04636)`，得到的 FoM 3.016 与课件保存的 2.977 相差 0.039。课件展示了拟合曲线和保存结果，精确拟合选项及数值边界未在归档讲解中给出。这里保留独立设置与差异。

积分门敏感性另用固定标签下的矩估计比较，分母用两组样本标准差之和乘 2.35482，分子用两组均值之差。此量保留组内离群事例的影响。保持总积分窗、原始入选身份和默认 PSD 标签不变，只改尾积分。前半段用 entry 0–4999 的 428 个入选事例，在起点 66–96 每 2 点和终点 100–240 每 20 点的 128 套尾门中选择。后半段在 427 个入选事例上对照。

| 尾门或处理 | 前半段矩估计 FoM | 后半段矩估计 FoM |
| --- | ---: | ---: |
| 课程 `[72,240)` | 2.820 | 2.812 |
| 前半段选出的 `[80,240)` | 2.840 | 2.701 |
| 相同标号窗口放在未对齐波形 | 2.558 | 2.470 |

在后半段，候选相对课程门的差为 −0.111。固定候选和标签，在两个条带内分别成对重抽 2,000 次，差值的 95% 百分位区间为 −0.215 至 −0.023。这个区间描述当前样本条件下的重抽分布。对照电荷切片 15,000–25,000、25,000–40,000、60,000–80,000 时，课程门与候选的矩估计依次为 2.51/2.24、2.51/2.31 和 3.06/3.07，最后一组差别很小。保留课程门作为本数据的工作基线。按记录前后分段可检查同一次数据内的迁移，跨采集条件的验证需要独立 run。

平均波形按各条波形自己的默认总积分归一。对两组平均波形作差，在课程尾门内求和，得到 0.20976，等于两组 PSD 均值之差。其中 `[180,240)` 仍贡献 0.02760，约占 13%。是否截短晚尾需同时看均值分离和宽度。本例网格最优终点碰到总积分右边界，定位不了边界之外的较优窗。若同时改变总积分，需区分对固定事件的配对比较和按新电荷重新分箱的实际选取结果，并报两个口径的流入与流出。

## 与 GIC 的可迁移对照

GIC 的 4096 点记录按 10 ns 一点采样。基线示范前 1500 点，阴极取原值减基线，阳极取基线减原值。另一个预滤波文件使用不同前触发区间及中值和滑动平均，和示范配置分别入账。课程用 27 μs 前放长尾常数做极零修正，再做上升 1 μs、名义平顶 3 μs 的梯形成型。单条教学波形成型阳极幅度为 2705.2 ADC。定时另用校正后平滑前沿，同一教学输入的 10%–90% 上升时间为 0.449 μs，CFD 过零为距记录起点 21.934 μs。

在课程离散式 `q = y + dt/tau*cumsum(y)` 中，残余常数基线经积分成为斜率。梯形的两路滑动均值间隔 400 点，所以一个 +10 ADC 的假定残差，在滤波稳定并且两窗全覆盖时，留下 $10\times400\times0.01/27 \approx 1.48$ ADC 偏置。这是公式核算。保存成型图有平顶斜率，单靠图形无法确定来源。另一个对照图把 20 条低阴极幅度和 27 条高阴极幅度的事件分别与 0°、90° 理想模型作前沿对齐和幅度归一，低阴极组的阳极上升较慢。要分开约束电荷响应与径迹角信息，应分别比较未归一的幅度和已归一的时间形状。

## Competing Interpretations and Limitations

- BC501A 的两条带标签来自原 PSD 门。FoM 和区间由现有样本计算，粒子误判率、效率与纯度需要独立标签或已知成分的样本。ADC 积分区间还需独立能量刻度才可换成 MeVee。
- GIC 的平顶偏差可能涉及基线、时间常数、波形初始条件或成型窗口。现有原件足以追踪处理链和示范参数。对逐事例品质选择、角度重建及去除响应偏差的验收需要相应输入。
- 通用电荷比较与 FoM 约定见 [[digital-pulse-shape-discrimination-and-charge-comparison]]。本案例的尾门按采样索引和对齐点记录，移到不同探测器或不同数字化设置时应重作样本分段检查。

同样本比较在三层硅望远镜上的应用见 [[li-zhihuan-three-layer-silicon-pid-20261202]]。
