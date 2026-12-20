---
type: source
title: "Gerst（2017）⁹⁵Kr 的瞬发与延迟符合、分反应道门谱和 DALI2 响应"
aliases: ["Gerst 2017 95Kr", "In-Beam and Decay Spectroscopy of 95Kr"]
created: 2026-12-19
updated: 2026-12-20
status: ai-draft
source_type: masters-thesis-experiment
reading_depth: read
title_original: "In-Beam and Decay Spectroscopy of 95Kr"
authors: ["Rosa-Belle Gerst"]
school: "University of Cologne"
year: 2017
language: en
canonical_source: "https://www.nishina.riken.jp/collaboration/SUNFLOWER/experiment/seastar/theses/Master_Gerst.pdf"
citation_key: gerst_2017_95kr-in-beam-decay
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF 第 1 页核对作者、题名、硕士学位、科隆大学核物理研究所和日期，原件来自归档清单所列 RIKEN SEASTAR 公开论文目录。"
raw_file: "raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf"
raw_sha256: "4088a96752da4c72bcfd05cdc20902175fde335ca2d109fa245381aca56c434c"
raw_storage_status: archived-local
archive_required: true
nuclei: ["95Kr", "96Kr", "97Rb"]
reaction_channels: ["95Kr(p,p')95Kr", "96Kr(p,pn)95Kr", "97Rb(p,2pn)95Kr"]
residual_nuclei: ["95Kr"]
experiments: ["RIKEN RIBF", "SEASTAR 2", "DALI2", "MINOS", "EURICA"]
models: ["Geant4"]
methods: [prompt-delayed-coincidence, gamma-gamma-coincidence, doppler-correction]
observables: [gamma-ray-energy, relative-intensity]
tags: [95kr, isomer, dali2, eurica, knockout]
---

# ⁹⁵Kr 的哪些瞬发跃迁与已知异能态符合？

## Bibliographic Record

Rosa-Belle Gerst，*In-Beam and Decay Spectroscopy of ⁹⁵Kr*，University of Cologne，Institute for Nuclear Physics，硕士论文，2017 年 1 月 23 日。[原件](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf)共 65 页，9,029,396 字节，实算 SHA-256 与[清单第 4 项](../../raw/papers/gpt/query/20261202-li-course-timing/manifest.json)一致。

## Scope and Reading Depth

- **Covered scope**　PDF 7–59 主文本已核读，覆盖第 2 章 A≈100 质量区背景、第 3 章装置、第 4 章 PID/触发/DAQ 合并、第 5 章 EURICA、prompt-delayed 分析、分反应道门谱、DALI2 Geant4 响应和 γγ 符合，以及第 6 章总结。重点回看图 3.5、3.7–3.10、4.8–4.9、5.1–5.21。
- **Not covered**　未取得逐事件数据、完整 DALI2/EURICA 响应库、原始 LUPO 匹配输出、Geant4 job 和拟合协方差。图表中的若干数值仍按作者报告或图表转录使用，未重建完整 likelihood。

## Summary

在 $N=59$ 的 ⁹⁵Kr，Gerst 以早先 ILL 实验的 195.5(3) keV $(7/2^+)$ 异能态为标记，寻找其上方的激发和与它并行的衰变路径（第 9 页，引文 [8] 见第 62 页）。**⁹⁷Rb 敲出道的 520–580 keV 瞬发门清楚显示两条延迟线，220–280 keV 门缺少同样的成对信号。** 作者将前者与异能态联系，判断后者以旁路为主。图 5.13 的宽门只能约束整个能区，逐条归属仍需分峰。

## 2026-12-20 full main-text coverage

原文方法段进一步确认了四项可迁移边界。

- SEASTAR 与 EURICA 使用不同 DAQ。LUPO 时间戳用于事件匹配，但原文记录了时钟重置和运行中断造成的 timestamp jump。合并算法先定位重置后的 EURICA 事件，再在定义的时间窗内寻找 DALI2 事件（PDF pp.37–38）。
- EURICA 背景谱由植入前的能量–时间区域构造并按比例扣除，随后从植入后 100 ns 开始取时间窗以压低 prompt flash（PDF pp.39–40）。延迟门使用 112.5–115.1 和 80.4–83.0 keV 的已知异能态跃迁（PDF p.40）。
- 反应道先按 PID 分为 (^{95}\mathrm{Kr}(p,p'))、(^{96}\mathrm{Kr}(p,pn)) 和 (^{97}\mathrm{Rb}(p,2pn))，各自建立 DALI2 谱和门谱（PDF pp.36–37、41–47）。不同反应道的相对强度和伙伴线不能直接混入同一分析量。
- DALI2 全谱以 Geant4 响应分量和双指数本底拟合。γγ 门谱显示了部分未进入全谱拟合模型的弱符合线，作者将这些线保留为后续分析问题（PDF pp.48–57）。

这些边界可迁移到 ⁸²Kr 门谱审计的记录结构，但不能迁移装置效率、分辨率或时间窗数值。

## Key Results

2015 年 5 月第二次 SEASTAR 实验用 BigRIPS 识别入射离子，MINOS 的 100 mm 液氢靶周围设 DALI2，ZeroDegree 选出 ⁹⁵Kr，植入后由 EURICA 测延迟 γ。图 4.8 按入射粒子分三道。DALI2 的 186 个 NaI(Tl) 探测器经多普勒修正与相邻晶体能量相加，总能量分辨率约 10%（第 9、21、27–30、38 页）。以下能量单位均为 keV。

| ID | 观测或判断 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| G1 | 植入后 100 ns 起，EURICA 选 112.5–115.1 或 80.4–83.0，分别对应 113.8、81.7。反向选 ⁹⁷Rb(p,2pn) 的 DALI2 宽门，两个能区表现见上。 | experimental-criterion | direct | 第 41–43、50–52 页，图 5.1–5.3、5.13 | single | medium |
| G2 | ⁹⁷Rb(p,2pn) 的 1405 门有弱 540、910 结构。⁹⁵Kr(p,p′) 在异能态门下见 565 与 960 互门信号，单独瞬发谱受原子本底限制。⁹⁶Kr(p,pn) 的延迟标记谱在 540 附近有峰，符合矩阵不足以排级。 | experimental-fact | direct | 第 43–50 页，图 5.3–5.11 | single | medium |
| G3 | 单独的瞬发 γ–γ 谱中，两敲出道均见 255(15) 与 290(30)、780(30) 分别符合。(p,2pn) 另见 970(15) 与 290 符合，(p,pn) 另见 1995(30) 与 255 符合。 | experimental-fact | direct | 第 55–56 页，图 5.18、5.19 各四幅门谱 | single | medium |
| G4 | Geant4 用 13 和 10 个响应分量分别拟合 (p,2pn) 和 (p,pn)，后者优先沿用前者的能量，撤去 235、432、978、1093，加 360(10)。 | model-result | direct | 第 52–55、60 页，图 5.14–5.17 及右表 | single | medium |
| G5 | 作者推测暂排的 565 能级可能是第二异能态，条件为 $1\ \mathrm{ns}\lesssim T_{1/2}\lesssim100\ \mathrm{ns}$。 | author-interpretation | indirect | 第 44–45、49–50、60 页，图 5.5、5.11 | single | low |
| G6 | 两道拟合的 254 与 536 强度之比不同。两谱均有拟合分量的跃迁，在各道可有不同的符合伙伴。 | our-inference | indirect | 第 53–58 页，图 5.15、5.17、5.20–5.21，见下文复算 | single | medium |

### 响应拟合与符合反例

图 5.12、5.15、5.17 取多重性不超过 5。图 5.14 的瞬发 540 响应包含峰下方的低能连续区。模拟依次处理厚靶内发射、探测器响应、多普勒修正与晶体相加。作者从约 200 keV 起拟合双指数本底与响应之和，固定其他参数，逐线以 1 keV 步长扫描 $\chi^2$。图 5.16 将初值 780 优化到 788。表列能量误差取扫描的 $1\sigma$ 水平与 1 keV 刻度误差，寿命优化尚未完成。符合峰则按约 1.5 倍道宽粗估误差（第 45、52–55 页）。

取图 5.15、5.17 右表的 $I_{\mathrm{rel}}$，依次为 254(4)、536(3) 两分量。同道相除消去各表的归一化。

| 反应道 | 254 分量 | 536 分量 | 本页复算 $I_{254}/I_{536}$ |
|---|---:|---:|---:|
| ⁹⁷Rb(p,2pn)⁹⁵Kr | 44(4) | 100(5) | 0.440 |
| ⁹⁶Kr(p,pn)⁹⁵Kr | 100(2) | 69(2) | 1.449 |

## Competing Interpretations and Limitations

**Analytical reconstruction**　按 (p,pn) 除以 (p,2pn) 得 3.29，限于拟合相对强度。作者据 (p,pn) 中 250 区相对较强推测中子激发，也指出两种入射核形变有别（第 50 页）。选择性布居、未分辨成分和不同馈入都能改变此比，缺联合误差，无法据此提取组态概率。

图 5.20 提供反例，两表均有 400(6)、657(16) 分量，405(15) 与 670(15) 互门只在 (p,pn) 报告。反过来，图 5.21(b) 的 740(15) 与 1540(30) 符合，后者未入图 5.15 右表。门谱和全谱拟合复用同次采集，级联顺序还依赖模拟强度。第 60 页总结的十条暂定跃迁来自延迟标记分析，与两套瞬发响应分量分别计数。

第 59 页特别指出，图 5.21(a,c) 的 560(15)、390(15) 虽与部分延迟标记线能量相容，其伙伴 235(15)、800(15) 却未在延迟标记分析中建立。核对同一条级联时应保留伙伴条件和反应道。图 5.3 选 TPC 两条质子径迹，图 5.6 选零条且只用 92 个晶体，比较弱支前还需核对两种选择的接受度（第 43、45 页）。

## Agent self-audit triage

- **P0 · G1、G2、G5**　图 5.11 的 (p,p′) **565 光子**对应 $760-195.5=564.5$，(p,2pn) 的 **565 能级**由 $1105-540=565$ 暂排。后者到异能态应有 $565-195.5=369.5$ 的连接线，作者在该道未见。另道 355(15)、375(15) 能量相容，图 5.8–5.11 按强度将它们置于别处。低统计、布居差异或排级歧义仍可解释缺线。待核同道延迟时间谱、效率和侧窗前，只保留候选及假设寿命区间。
- **P1 · G3、G4**　图 5.19 右图写 785，门标、图注和正文用 780(30)。第 57 页末段将拟合值写作 235(15)、987(21)，图 5.15 右表为 235(10)、978(21)，第 55 页也作 978。引用门谱和拟合分别从各自图表取值，保留差异，精确匹配需核原始响应输入。
- **P1 · G4、G6**　第 54 页设 50 ps 时模拟峰向低能移动 6、12、20，分别达 254(4)、536(3)、903(11) 所列误差的 1.50、4.00、1.82 倍。此为寿命敏感性算例。跨道配线前需联合变动寿命、能量和本底。

## Knowledge Impact and Learning Decision

既有多设备时序专题覆盖 LUPO 清零和延迟门。本次补足同一批数据中异能态标记、独立处理的瞬发谱与响应拟合各能支持的判断。第 60–61 页把奇质量 Kr 结构计算列为后续计划。本页按定向任务保留来源级结论，第二异能态和单粒子性质均待检验。

## Extracted Pages

直达[延迟标记纲图](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf#page=49)、[两道响应拟合与寿命测试](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf#page=53)、[瞬发互门谱](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf#page=56)和[总结](../../raw/papers/gpt/query/20261202-li-course-timing/gerst-2017-95Kr-thesis.pdf#page=60)。
