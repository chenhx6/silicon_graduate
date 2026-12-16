---
type: source
title: 核物理实验方法与实验数据处理课程选读
aliases: [核物理与粒子物理实验方法, 核物理实验数据处理, EURICA 教学数据]
created: 2026-12-01
updated: 2026-12-02
status: ai-draft
review_status: unreviewed
source_type: teaching-collection
reading_depth: skimmed
title_original: "核物理与粒子物理实验方法 / 核物理实验数据处理"
year: 2026
canonical_source: "用户提供的 Chapter0–9 PDF 与课程站点的 2026-12-01 快照"
citation_key: null
raw_file: raw/papers/gpt/query/20261201-nuclear-experiment-courses/manifest.json
raw_sha256: 139896eb3c9d925085272a4562bfb2f13238c96f7df5cbb7129f973b9714d04e
raw_storage_status: archived-local
archive_required: true
tags: [teaching, hpge, gamma-gamma-coincidence, digital-daq, experimental-statistics]
---

# 核物理实验方法与实验数据处理课程选读

## Bibliographic Record

《核物理与粒子物理实验方法》课件 Chapter0–9 共 10 份、766 个 PDF 页。《核物理实验数据处理》及两门课站点的相关页面取自 2026 年 12 月 1 日快照。集合清单逐件给出原路径、网页 URL、字节数和哈希。

## Scope and Reading Depth

- Covered scope：逐章浏览课件页题和内容范围。定向选读第 1 章 γ 能谱及在束应用、第 2 章参数估计和少计数、第 3 章分辨率与效率、第 6 章复合 Ge、第 7 章定时与符合、第 9 章数字成形。核读两门课目录、学习资料页、作业页、作业 2.1／3.1／4.1、ROOT Fit／RooFit 和进阶 1.2／5.0–5.2 的相关正文。Radford 刊版核对题名、二维公式原页和多反应道修正段。
- Not covered：十份 PDF 全页图、式复核，网页引用文献逐篇阅读，完整 notebook 复现。方法课主页另列第 10 章加速器，本地课件止于第 9 章。
- 作业谱 `gamma.root` 已用 PyROOT 打开，`h0` 为 `TH1F`，每 bin 宽 0.2 channel。拟合练习包通过 ZIP 完整性检查，含固定 600 事件 CSV、参考 JSON、notebook 和 C++ 宏。据用户补充，进阶 5.0 的 `eurica.root` 通过课程群分发，当前没有本地副本。该案例的走读依据为课程文字、代码和展示结果。

## Summary

作业 3.1 和进阶第 5 章均使用 EURICA 的 Eu-152、Ba-133 标准源场景，采集身份尚未对账。ROOT Fit 与 RooFit 的 signal + background 示例共用 600 个模拟事件。这些教程分别提供标准源标定、稀疏计数拟合和逐事件符合的练习入口。

六章进阶教学原件的逐项读段和处理判据见课程笔记《核物理实验数据处理课程六章逐课核读》。基础十章的处理对应与实验扩展入口见该笔记「基础课的实验处理对应」。

## Extracted Pages

| PDF 章 | 主题 | 本轮定位 |
| --- | --- | --- |
| 0–1 | 探测量与放射源，射线与物质相互作用 | 第 0 章 PDF 8–11 为能谱和时间差示例，第 1 章 PDF 65–75 关联 γ 谱形与在束应用 |
| 2–3 | 计数统计与拟合，探测器信号和性能 | 第 2 章 PDF 60–82 为似然、最小二乘和少计数示例，第 3 章 PDF 18–28、34–39 为分辨率、效率、堆积与死时间 |
| 4–5 | 气体与闪烁探测器 | PPAC／GIC 与 PSD 为装置扩展入口 |
| 6–7 | 半导体探测器与核电子学 | 第 6 章 PDF 43–54 为 HPGe、反康与复合 Ge，第 7 章 PDF 83–93、98–107 为时间甄别和符合 |
| 8–9 | 数据获取与数字脉冲处理 | 第 8 章 PDF 3、6–15 对照帧、触发与忙逻辑，第 9 章 PDF 34–49 回查成形与定时 |

## Key Results

| 判据与适用条件 | claim_kind | evidence_level | source_independence | confidence | locator | needs_review |
| --- | --- | --- | --- | --- | --- | --- |
| 用峰位、峰宽和净面积分别约束能量、FWHM 和全能峰效率。该例报告表观效率。同源活度误差构成共同归一化项，活时间、真实符合求和及测量几何影响外推 | experimental-criterion | direct | single | high | `assignment-3.1.html`「峰位、峰宽与局部本底」「Full-energy peak efficiency」 | false |
| 弱峰拟合按原始计数的逐 bin 期望保留空 bin，检查区间和残差。定量处理扣本底谱时，回到原始峰窗／旁窗联合计数或传播扣除后的协方差。HESSE 与 MINOS 的差异要回到 profile 和参数边界 | experimental-criterion | direct | multiple-dependent | high | `root-fit.html` §§3–6、`roofit.html` §§5–8、10 | false |
| 读出帧经 hit 排序、组装和定时修正形成物理事件候选。对照事件窗跨界损失、time walk 残差和错误 addback 的和峰。样例阈值、组装窗和 prompt 窗需按装置重测 | experimental-criterion | direct | single | high | `advanced-5.0.html`「Data」「Event building」「偶然符合」「addback 注意事项」 | false |
| 随机时间窗约束偶然符合，峰旁能量窗约束门下本底，Radware 基本公式估计全局连续本底。时间窗宽比依赖有效接受度，峰旁窗要求局部代表性。由同一事件集估计矩阵及其本底时，弱峰误差要计入二者的协方差 | experimental-criterion | direct | multiple-dependent | high | `advanced-5.1.html` 峰旁窗示例、`advanced-5.2.html`「Radware 方法的局限性」「关于偶然符合」，Radford 1995 PDF 3（印 308）式 (3)、§4 | false |

## Competing Interpretations and Limitations

Radford 1995（NIM A 361, 306–316）式 (3) 是全局平均近似。多反应道混合会使全局分布失去局部代表性，具体修正见原刊 §4。Wiki 既有 [[gamma-gamma-coincidence-matrix-and-radford-subtraction]] 中「彻底剥离」的表述超出该式适用范围。EURICA 标准源练习提供已知级联对照，迁移到在束数据时还要检查反应道、角度接受度、重叠峰和随机符合。

## EURICA 实例走读

### 合并标准源谱的标定

作业 3.1 从 Eu-152 和 Ba-133 的实测混合标准源谱 `h0` 出发。输入谱已在每个 Cluster 内做 addback，再合并各 Cluster。教程先由两条已知强峰建立粗刻度，定位其余参考线。在 867.378 keV 例峰，先用旁带估计线性本底初值，再联合拟合 Gaussian 峰与本底，检查 residual。参考峰的峰位和宽度进入全局能量刻度与 FWHM 曲线，再用这两条曲线反定 ROI 的中心和宽度。

教程对孤立峰在峰中心两侧各取 1.5 FWHM 作为 ROI，并用左右旁带估计本底。实际 bin 数不同，用每 bin 计数归一后外推到 ROI。重叠峰需要联合拟合各成分，旁带受邻峰污染时应重选。效率用净计数除以衰变修正后的活度、发射概率和活时间。该题暂用记录时长 7442 s 作为活时间。同源活度误差是共同归一化项。课程结果属于此几何和 addback 设置下的表观全能峰效率。定位 `assignment-3.1.html`「标准源与测量能谱」「峰位、峰宽与局部本底」「孤立峰的面积」「Full-energy peak efficiency」。

### 从读出帧到矩阵

进阶 5.0 的 `ghit/gid/ge/gt` 记录每帧的命中数、晶体 ID、能量和时间。一次触发读出 100 μs 的帧，课件先在帧内按时间排序，再用 3 μs 固定窗组装候选事件。用高能参考分段对齐时间基准，比较修正前后的能量—时间差图，核对低能 time walk。时间窗边缘损失及高重数尾部是组装诊断。

该例在同一 Cluster 内，以相邻晶体和小于 400 ns 的成对时间差连边，再对连通组作 addback。组的时间与 ID 取能量最大 hit，晶体级信息继续保存。400 ns 约束的是单条连边。成链时，一个组的最大跨度可超过 400 ns，值得用相邻晶体关联和异常和峰检查误并。进阶 5.1–5.2 再用 30 keV 能阈、不同代表晶体及 180 ns prompt 半宽筛选矩阵对。三种窗作用在不同处理步骤，迁移时分别从实际时间结构与邻接关系确定。定位 `advanced-5.0.html`「Event building」「Pair time-walk correction」「addback 规则」，`advanced-5.1.html` 矩阵构建段，`advanced-5.2.html`「构建二维对称矩阵」。

纸面反例采用教程窗宽。若同一帧的首 hit 在 0 μs，另两个 hit 在 2.96 和 3.04 μs，它们相差 80 ns，却已被事件组装分开，后续 prompt 配对无法补回。若相邻晶体 A–B、B–C 的时间分别相差 300 ns，三条 hit 可连成同一 addback 组，首尾跨度达 600 ns。两个例子分别指向组装边界损失与连通加和的误并检查。

### 真级联与伪结构的对照

进阶 5.2 在同一混合源矩阵比较约 (80,80) keV 和 (80,121) keV 结构。前者用 Ba-133 的 79.6、81.0 keV 已知级联检查近能量符合，后者作为不同核素交叉结构检查残余本底。160.6 keV 附近可能同时有直接跃迁和上述两条低能线的和峰，要看 addback 前后与级联门的变化。随机窗归一需验证有效时间接受度，峰旁窗需检查局部代表性。全局扣除后交叉结构减弱，仍须用独立的时间窗检查偶然符合。定位 `advanced-5.2.html`「用 Ba-133 检查符合关系」「关于偶然符合」。

迁移检查是本轮的推断。对称矩阵的正反门共享符合对，门条件变化用于查门污染和归属稳定性。弱线应结合时间对照、能量闭合和其他可能的级联路径。迁移到角关联与线偏振时，先记录门、有效角组、效率、时间接受度、原始计数及协方差，再讨论多极性或混合比。方法入口见 [[in-beam-coincidence-matrix-and-level-scheme-construction]]、[[event-mixing-statistics]]、[[pdco-pdm-response-contract-20261118]]。

## 后续研究笔记（暂定推理）

- [[li-zhihuan-changepoint-20261205|李智焕课程迁移中的运行变点、曝光与短块寿命拟合]]
- [[li-zhihuan-decay-block-holdout-20261205|李智焕课程植入–衰变半衰期的整块留出]]
- [[li-zhihuan-double-alpha-controls-20261205|李智焕课程双 α 链的错像素、反向时间和同能长寿命本底]]
- [[li-zhihuan-drift-response-20261206|李智焕课程迁移中的缓漂、短脉冲与重标定周期]]
- [[li-zhihuan-reimplant-competition-20261205|李智焕课程同像素重植入的候选归属与半衰期]]
- [[li-zhihuan-spatial-ownership-20261205|李智焕 ²¹⁰Ra 课例的 DSSD 邻位迁移与植入竞争]]
