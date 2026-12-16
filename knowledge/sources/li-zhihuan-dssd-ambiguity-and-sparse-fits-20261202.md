---
type: source
title: 李智焕实验课 DSSD 多解传播与少计数拟合选窗
aliases: [李智焕 DSSD 能量向量, DSSD 多路径协方差, 少计数峰选窗偏差, Poisson 与 Neyman 课内对照]
created: 2026-12-02
updated: 2026-12-16
status: ai-draft
review_status: unreviewed
source_type: teaching-collection
reading_depth: read
title_original: 核物理实验数据处理 DSSD 案例与核物理实验方法统计拟合教程
year: 2026
canonical_source: 李智焕进阶数据处理第 3 章及实验方法第 2 章和 ROOT 拟合教程
citation_key: null
raw_file: raw/papers/gpt/query/20261202-experimental-data-analysis-course/chapt3/3.6_DSSD_Multiplicity_Analysis.html
raw_sha256: d3eadfd1bc3b986b9b0ffac7f8ecd224bf46576c01c72d47e7da8d3aff6f1e97
collection_file: raw/papers/gpt/query/20261202-experimental-data-analysis-course/manifest.json
collection_sha256: 5543220f398d42aff8f4cad906e5841082500fbcce3420871c7be95d2f4af560
raw_storage_status: archived-local
archive_required: true
tags: [dssd, calibration, covariance, pairing, low-counts, poisson, model-selection, teaching]
---

# 李智焕实验课 DSSD 多解传播与少计数拟合选窗

## Bibliographic Record

本页以清单成员 `C3-07` 为原件入口。各项证据按下文编号对应[完整课程清单](../../raw/papers/gpt/query/20261202-experimental-data-analysis-course/manifest.json)及所列原件。

核读进阶课程第 3 章的 DSSD 跨面相对标定和多粒子重建，以及基础课程第二章、ROOT Fit、RooFit 和作业 3.1 的少计数部分。课程原件总表见 [[experimental-nuclear-data-analysis-course-first-pass-20261202]] 与 [[nuclear-experiment-methods-and-data-analysis-courses-20261201]]。延续 [[li-zhihuan-three-layer-silicon-pid-20261202]] 对处理分支和事例分母的检验。

## Scope and Reading Depth

DSSD 用课程保存的打印表、代码和 JSROOT 统计复算，另设带共享参考的标定协方差和单事例匹配玩具。弱峰用公开 `gamma.root:h0` 的峰位、峰宽和实测旁带建立分箱模型，再做已知注入和零信号模拟。两部分的模拟均能独立复算。原 DSSD 事件树、完整标定协方差和粒子配对真值不在本次证据中。

## Summary

DSSD 的候选路径共享基准时，能量向量应携带协方差。一个事件有多种几何配对时，应该让下游门在每种配对上分别计算。少计数谱的拟合窗与本底事后选择也会改变检验的分布，应将选择步骤纳入验证。三个处理环节都需要记录选择前的分母和失败项。

## Key Results

| 结果与适用范围 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- |
| DSSD 校准对照图每幅 1,839 填充，校准前后横纵能量差 RMS 为 71.04 和 64.30，图使用拟合同批像素 | recomputation | direct | `3.5_DSSD_FB_correlation_II_DSSD1_multi-path.html` `DrawValidation`、`cVal` | false |
| 同样本 21,726 个配对点的一维边缘相同，几何换序后二维图半个绝对 bin 差总和为 5,769。配对 Pearson 系数由 0.498 降至 0.379 | recomputation | direct | `3.7_DSSD_data_analysis.html` cell 23 `cMatched` | false |
| 给共享参考赋予假定误差后，两个 ADC 点的融合能量不确定度增大，路径差的不确定度缩小。有限门的入选贡献随候选取舍变化 | model-recomputation | direct | 第 3 章保存系数和事例，构造及数值在下文 | false |
| 弱峰零信号玩具中，Poisson 同谱择窗 403/4000 越过固定评分阈值，独立先导选择为 193/4000。同谱最大得分规则提高了五计数注入的拟合产额 | model-recomputation | direct | 作业 3.1 `gamma.root:h0`，ROOT Fit §§3、4.3，RooFit §§5.2、8.2、10 | false |

## Extracted Pages

- `chapt3/3.5_DSSD_FB_correlation_II_DSSD1_multi-path.html` 的 `ForwardPropagate`、`ReversePropagate`、`FuseCandidates`、`DrawValidation`、`cVal` 和六个像素拟合打印结果。`3.6_DSSD_Multiplicity_Analysis.html` 行 8927 `Pair23`，`3.7_DSSD_data_analysis.html` 行 8409–8500 的 cells 21、23。
- 基础课 `Chapter2.pdf` 物理页 75、81–82。`root-fit.html` 行 296、440 的零计数和扩展分箱似然。`roofit.html` 行 506、735、913 的分箱期望、带本底参数的剖面及玩具回放。`assignment-3.1.html` 行 7922、7952、8250–8269 和 `gamma.root:h0` 提供局域峰和旁带。

## DSSD 共享能标与离散配对

课程用 X15 作相对参考，通过 Y7、Y12、Y20 三条路径标定 X5。单路径传播保留斜率和截距的协方差，直接融合用路径相互独立近似。根据舍入后打印的斜率和条件误差，Y20 与 Y7 的斜率约差 2.83 个按独立计算的条件标准差。未测量的路径间协方差会改变此量。`cVal` 每幅有 1,839 个填充，横纵幅度差 RMS 由约 71.04 变为 64.30，分别在图各自幅度单位下。`DrawValidation` 使用拟合同一批六个像素。这可以核对校准链的样本内行为。

另设定参考相对变换的斜率和截距标准差为 0.0005 与 0.8，相关系数 −0.4。单边拟合斜率截距的相关系数设为 −0.7。其余局部误差取课程保存的舍入打印值。把一个共同参考同时传播到三条路径，在 ADC 向量 `(500,2000)` 上，融合结果的标准差为 `(0.767,1.043)` 相对单位。只删除路径之间的协方差块、保留各自边缘误差后，变成 `(0.478,0.645)`。在 ADC 2000 上比较 Y20 与 Y7 两条路径，标准差则从保留共享参考的 0.631 变为去掉共享的 1.562。共享误差在求差中能部分抵消，融合时会保留公共误差。20 万次非线性抽样与一阶传播所得融合协方差各元素相差在 0.4% 内。数值依赖上述假定。

跨层比较用课程源 entry 2283。课程原坐标下直连有一个 Y 差三条，超过两条的容差，换序后通过。`cMatched` 在固定同批事例下，两幅各 21,726 点，一维投影逐 bin 相同，二维差分的绝对计数和除以二为 5,769。Pearson 系数由 0.498 降至 0.379，因此优化全图线性相关会倾向原索引。若将同一条原事例的一个下游 strip 从 19 改成 18，构造两序均通过的玩具，DSSD2 的 270.064 可分别与 DSSD3 的 408.581、686.410 配对。门 `DSSD2<350 && DSSD3>550` 仅接受后一解。等权示例的事件贡献为 0.5，先平均配对向量再过门则为 0。另一个 `Pair23` 玩具的两个面配对有完全相同的 X 幅度 `(100,112)`，但 Y 归属不同，因而需保留坐标和构成成员。

课程的 41,702 个待配对事例中，10,863 唯一、623 两解、30,216 无解，一共有 11,486 个至少一解。丢掉全部双解或给每解满权，会让事件等效数相对每事件一次分别减少或增加 5.42%。配对处应保存所有过门候选、事件身份和选取依据。候选权重需要独立物理依据，等权仅作敏感性场景。没有依据时同时报告唯一解子样本、合理分解的范围和全样本通过率。

## 少计数峰的窗口与本底选择

从 867.378 keV 课内强峰取峰位 762.6 channel 和 FWHM 1.93 channel。两侧 2–3 FWHM 的实测连续本底构造直线，再把率缩到原来的万分之一，中央每 bin 期望约 0.591 计数。固定峰形和峰位，使用分箱积分概率注入期望 0 或 5 的 Gaussian 信号，各造 4,000 谱，随机种子 20261202。拟合按 `±1`、`±2`、`±3` FWHM 和常数或线性本底组成六套设置，多个设置共用同一玩具谱。所有信号产额按全峰积分定义，背景在每次剖面时重拟合。基准是固定 `±2 FWHM` 加线性本底。

| 规则 | 零信号越过固定评分 2.706 | 真值 5 的平均拟合产额 | 真值 5 的剖面差值不超过 1 的覆盖 |
| --- | ---: | ---: | ---: |
| 固定 Poisson 全 bin | 165/4000 | 5.28 | 68.35% |
| 固定 Neyman，仅非空 bin | 0/4000 | 2.47 | 94.20% |
| Poisson 在同一谱择最高得分 | 403/4000 | 6.89 | 65.55% |
| Poisson 在独立先导谱择窗 | 193/4000 | 5.39 | 67.97% |
| Poisson on/off，实际 bin 比 1.4 | 219/4000 | 5.78 | 69.80% |

样例的 38 个 bin 有 20 个为空，26 个计数中注入实现值为 7。两种固定窗估计分别为 7.51 `[3.04,12.48]` 和 1.20 `[0,8.60]`，ROOT 都返回状态 0。分箱泊松保留空 bin 的期望积分项，Neyman 法按观测计数作方差，空 bin 被排除。相同评分阈值下的结果用于诊断，不能解读为两估计具有相同假阳性率或名义覆盖。On/off 切片使用同中心的合并旁带，实际 bin 数为 28 对 20，并在两个计数期望都包含小的峰漏入。全部玩具保留三次窄窗 Neyman 秩不足与一次边界上的 Poisson 优化器标记。

同谱择窗相对独立先导的零信号越阈率高 5.25 个百分点，配对 Monte Carlo 标准误差 0.36 个百分点。五计数场景的平均拟合增量为 1.49 ± 0.04 计数。增加一个检验，用前 2,000 个零信号玩具的经验 95% 分位设各自阈值。固定规则、同谱择窗、独立先导的阈值分别为 2.552、3.974、2.671。严格超过阈值时，在后 2,000 个零信号玩具里分别有 83、102、100 例，在 4,000 个五计数注入玩具里分别有 1,308、1,302、1,281 例。同谱择窗经整套程序标定后，需要更高评分才达到近似的零信号错误率。在这个注入条件下，扫描没有显示出清楚的检出优势。

## Competing Interpretations and Limitations

- DSSD 实际路径间协方差需要逐路径复用的源事例、拟合矩阵及公共能标数据。当前只显示量级和误差方向可因分析目标而改变，跨层配对精度要有独立的轨迹或真值检验。
- 弱峰的阈值校准只适用于该已知形状、线性弱本底、预先给定峰位和六套候选。更宽的固定窗在此模型下减少随机误差，遇到近邻污染、不同曝光及带协方差的门谱时须重新验证。对选窗看过数据的结果，在同一零信号生成流程里重复整个选择与拟合过程，或者用独立数据冻结选择。
