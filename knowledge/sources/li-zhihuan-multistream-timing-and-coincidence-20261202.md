---
type: source
title: 李智焕实验课多设备时钟、符合窗与有效曝光
aliases: [EURICA 符合窗复算, DSSD–MWPC 定时复算, 多设备时标对齐]
created: 2026-12-02
updated: 2026-12-16
status: ai-draft
review_status: unreviewed
source_type: teaching-collection
reading_depth: read
title_original: γ-γ 符合与基于 timestamp 的衰变事件重构
year: 2026
canonical_source: 李智焕核物理实验数据处理 5.0–5.2 和 6.1–6.2 定时案例
citation_key: null
raw_file: raw/papers/gpt/query/20261202-li-course-timing/manifest.json
raw_sha256: 463a3af10dbaf6c32545e2645bbeded7bf9e51614e0a23a1d21f94e8e4225956
raw_storage_status: archived-local
archive_required: true
tags: [EURICA, timestamp, event-building, coincidence, DSSD, lifetime, teaching]
---

# 李智焕实验课多设备时钟、符合窗与有效曝光

## Bibliographic Record

进阶《核物理实验数据处理》5.0–5.2、6.1–6.2。本阶段补齐两份 time-walk 网页、addback 源码、Gerst 的 2017 年科隆大学硕士论文和 Baba 等的 RIBF 时间戳系统报告。各原件的 URL 与哈希见[本阶段清单](../../raw/papers/gpt/query/20261202-li-course-timing/manifest.json)。先前刻度与峰拟合见 [[li-zhihuan-experimental-data-analysis-case-followup-20261202]]，DSSD 能量配对见 [[li-zhihuan-dssd-ambiguity-and-sparse-fits-20261202]]。

## Scope and Reading Depth

逐段核对示范代码、配套笔记、保存谱和两个跨设备采集案例。复算对象为保存直方图。时钟的因果对照来自带已知真值的回放。

## Summary

候选计数取决于上游保留的时间支持。组帧、对齐、addback、prompt 和衰变关联分别保存输入身份、符号、分母与有效时间，才能追查一次门宽变化如何影响下游计数。

## Extracted Pages

| 证据 | 证据说明 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| EURICA 组帧、校正、addback、prompt 和 random | 课程配置与代码 | experimental-criterion | direct | 归档 `20261201-nuclear-experiment-courses` 中 `advanced-5.0.html` 第 8009、8877、8959–9001 行，`advanced-5.1.html` 第 8170 行附近。另见补充清单 `make_addback.C` 第 139–193 行 |
| EURICA 时间门与对称矩阵闭合 | 解码实测保存谱 | experimental-fact | direct | `advanced-5.1.html` 第 8158、8253 行，`advanced-5.2.html` 第 8038、8108 行 |
| DSSD 双面、MWPC–DSSD 和植入—衰变 | 解码实测保存谱 | experimental-fact | direct | 归档 `20261202-experimental-data-analysis-course/chapt5` 中 `5.1_Decay_analysis_I.html` 第 8379、9509、9727 行，`5.2_Decay_analysis_II.html` 第 8660、8741、8815 行 |
| 跨 DAQ 清零、停束和联合有效时间 | 独立实验与装置报告 | experimental-fact | direct | [Gerst 论文](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf) §4.2–4.3、图 4.9、§5.1–5.2，[Baba 等](../../raw/papers/gpt/query/20261202-li-course-timing/baba-2015-ribf-timestamp-apr.pdf) 印刷页 25、表 1 |
| 回绕误判、漂移和收窗损失 | 已知真值的数值回放 | experimental-criterion | direct | 本页参数与[运行入口](../../outputs/plans/20261202-li-course-timing.md) |

## Key Results

### EURICA 从读出到符合矩阵

1. 原树一条 entry 是 1 kHz 触发下的一段 100 μs 读出帧。对每帧在标定时间 `gt` 上排序，按最早未使用 hit 开始的 **3 μs** 固定窗组装。保留帧号和 hit 身份，核对总数、排序、重数及距帧边缘的位置。校正时间后继续使用原组装的事件身份，已经切开的候选需要回到帧级复查。
2. 高能参考先建立晶体对的常数差，再拟合能量依赖的 time walk。保存 `tw_ok`。经过中间晶体传递时，可以用多条路径差检查闭合。跨 cluster 用固定 ID 顺序画有符号时间差。课程的 cluster 内合并谱高能核心宽度为 26.57 ns，全能区为 50.17 ns，两者均为高斯标准差。修正后的高能跨 cluster 图 `hcross` 共填 3,921 个候选，996 落在 ±180 ns 的分箱区，2,214 在显示的 ±800 ns 之外。跨 cluster 的真配对效率需要额外的信号和有效曝光约束。见 `4.0_check_corrected_timewalk.html` 第 8629、8819、8893 行。
3. Addback 在同 cluster 的邻晶体间用 **400 ns** 作为连边条件。能量求和，时间和晶体号取最大能量沉积 hit。相邻链的 0、350、700 ns 三击可归到一组，总跨度 700 ns。验收时保存组跨度和未修正标志，并在邻晶体与非邻晶体、prompt 与 random 对照中检查能量和脊线。
4. 枚举不同代表晶体、两条能量均达到 30 keV 的 addback 无序对，用 **±180 ns** 的 prompt 门。每对填矩阵两个方向。分别报填充次数、无序候选对和至少留下一个对的事件。正向门和反向门由同一对生成，证据相关。

#### 同样本复算

5.1 版时间谱在 −1000 至 1000 ns 按 5 ns 分箱，5.2 版在 −4000 至 4000 ns 按 10 ns 分箱。重分箱后共有区间逐 bin 相等，5.1 两端的 flow 也与 5.2 相应区间一致。两个课节的 prompt 能量矩阵逐单元一致，包括 flow。

| EURICA 筛选 | 对称填充 | 无序候选对 |
| --- | ---: | ---: |
| 应用时间门前，时间直方图全程 | 7,135,608 | 3,567,804 |
| prompt 半宽 180 ns，含能量 flow | 5,228,310 | 2,614,155 |
| prompt 半宽 180 ns，能量普通 bin | 5,194,554 | 2,597,277 |
| random 绝对时差 400–3000 ns，含能量 flow | 1,543,966 | 771,983 |

在同一保存时间谱上，120、180、240 ns 半宽分别留下 **2,333,454、2,614,155、2,716,338** 个无序候选。从 180 放宽到 240 ns 增加 **102,183** 个。180 ns 的分箱积分和实际矩阵一致。考察真级联保留率或单峰净产额，需要联合的能量、时间、路对和信号标记。

400–500 ns 壳层有 63,076 次对称填充，2900–3000 ns 壳层有 38,264 次，后者低约 39.3%。5.2 保存谱中还有 16,516 次填充落在至少 3000 ns 的分箱。按总门宽给出的随机系数 $360/5200=0.06923$ 依赖两窗的有效背景密度相同。若两路时间在一个固定 3 μs 区间内各自独立均匀，时差接受度随绝对时差线性下降，同样两门的比例为 0.15497。这个解析反例也偏离课程的近平台形状，因为课程从最早 hit 开窗且有时间校正。实际可在同一 run、路对、能区和触发结构内，用移时或混合事例经同一组装和筛选复现侧窗谱，再检查两侧和各率段。能量侧门或 Radware 处理能量本底，随机时间窗另查偶然同现。

### 跨 DAQ 时钟与留出测试

Gerst 图 4.9 中，run 3017 之前两套时钟不同步，之后 LUPO 清零。run 3037 附近停束约一天，时标继续增长，按事例号显示为向上跳。其离线程序从清零后的首个 EURICA 事件查找对应 DALI2 记录，论文未报告配对半宽和多候选规则。植入后 100 ns 起的 EURICA 延迟门用于降低低能瞬发闪光，并配合异能跃迁能门提取 DALI2 瞬发谱。Baba 等报告 10 ns 时间戳，以 full-event monitor 作分母，实测 BeamDAQ 与 SiDAQ 的联合有效比例为束流事件 94.0%、硅阵列 β 衰变事件 95.3%。数值均属于各自的实际采集配置。

实际开工先核对计数器位宽、tick、同步标记、复位和忙闲记录。按共同标记分段，分别画原始计数器对事例序号，以及有符号残差对 run 时间、能量和探测器号。按模数恢复回绕需要给相邻锚点间隙设边界，跨越未知数量整周期时保留未定标记。每段分别估常数差与相对斜率，用留出标记逐时段对账，统计缺失、唯一、多候选和拒配，最后改变物理窗。移时对照应保留停束、复位、坏通道和联合有效时间的结构。

回放假定 16 位、10 ns/tick、两段漂移分别为 +35 和 −42 ppm，有一次真实清零，标记随机丢失约 17%。半量程下降规则标出 53 次，其中 52 次是真回绕，另一次模拟清零下降 54,651 tick。8,293 个可见标记训练，另有 8,280 个已知真值标记验收。固定 ±180 ns 时，盲展开并用单参考常数、按段只校正常数、按段同时纠漂分别保留 **2,483、4,551、8,280** 个。纠漂后收至 ±120 ns，保留 **8,269** 个真标记，10,040 个另行生成的随机对中落门数从 1,150 降到 785。漂移模型、真值和随机分布均属数值回放。

### DSSD–MWPC 与植入—衰变

| 第 6.1 节保存谱 | 候选分母 | 零中心 | 移至课例峰位后 |
| --- | ---: | ---: | ---: |
| DSSD 正面减背面，半宽 100 ns，峰约 −550 ns | 127,661 | 0 | 126,713 |
| MWPC 减 DSSD，半宽 200 ns，峰约 +650 ns | 77,751 | 7 | 77,672 |

结果为同一保存谱的半开分箱积分。课程在相邻条电荷共享处理及 DSSD 正背面匹配后，为每条 DSSD 事件选择时间窗内最近的 MWPC hit。107,133 条 DSSD 重构事件中，有 MWPC 符合 77,672 条，无符合 29,461 条。MWPC 标签仍受探测效率和其他粒子本底影响。改变候选取法时按事件 ID 重做纯度和效率检查。

第 6.2 节在每次植入的 −10 至 +20 s 内保存全部附近候选，包括零候选植入。同一衰变可以被多次引用。复算 $^{211}\mathrm{Ac}$ 的 7400–7510 keV 组时差谱，同像素、对角相邻、边相邻在 0–0.5 s 分别有 1665、26、70 个配对。边相邻在 5–20 s 存有 852 个，按等有效曝光和平台假设折算到 0.5 s 为 28.4 个。可用条边界共享、像素率变化与局部曝光进一步检查这组富集。窄能门使用远正和负时间平台得到半衰期 256.36 ± 7.19 ms 和 258.15 ± 7.22 ms，两个拟合共用正时间计数。5000–8000 keV 宽能门的等宽远正（5.00–6.25 s）和负时间（−1.55 至 −0.30 s）对照分别有 829 与 180 个配对，分别估曝光、真衰变尾部和率变化后才能用于定量扣除。见 6.2 关联代码第 8343 行、窄能门拟合第 8953、9435 行、宽能门扣本底第 9124、9591 行。

对时差 bin $I_k$，把每个植入时间 $t_i$ 平移后的区间 $t_i+I_k$ 与相关像素的可观测时间段求交，再累计时长。随机关联期望按这段曝光累加，真实衰变项对同一交集积分指数密度。run 首尾、停采和缺测都进入交集。若改为最近植入、首个候选或选定母女链的先后顺序，需要重新验证候选选择、窗截尾和分布模型。重复使用候选造成统计相关，可按 run 或保留相关结构的时间块估不确定度。

## Competing Interpretations and Limitations

植入–衰变部分的能区分解、窄门起点敏感性、相位匹配混合和运行末端影响见 [[li-zhihuan-implant-decay-exposure-20261203]]。

- 保存谱足以验收分箱、计数闭合和同样本门扫描。课程群分发的 `eurica.root`、衰变用的 `alpha.root`、`mwpc.root` 及派生树均未获得。真符合保留率、真实回绕率、重复配对率和逐像素共同曝光超出本轮数据范围。
- 跨 cluster 的 `hcross` 已经过课程修正。若残差同时随 run 时间、能量或探测器号变化，需以独立标记分辨局部 time walk、时钟漂移、门截尾和率变化。Gerst 的延迟门、Baba 的联合有效时间均只用于对照方法。

## 后续研究笔记（暂定推理）

- [[li-zhihuan-conditional-coincidence-20261203|李智焕 EURICA 条件符合效率、同级联双比与角组核验]]
