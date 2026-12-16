---
type: source
title: 实验数据处理课程的原论文方法对照
aliases: [BigRIPS PPAC 原论文, 氧28不变质量实测, BRIKEN 衰变拟合对照]
created: 2026-12-02
updated: 2026-12-16
status: ai-draft
review_status: unreviewed
source_type: method-literature-collection
reading_depth: read
title_original: "BigRIPS PPAC, First observation of 28O, beta-decay half-lives and BRIKEN fit evaluation"
year: 2026
canonical_source: "Kumagai 2013、Kondo 2023、Nishimura 2011、Phong 2018 的方法读段"
citation_key: null
raw_file: raw/papers/gpt/query/20261202-experimental-data-analysis-course/literature/kondo-2023-28o.pdf
raw_sha256: 9983f2f7c5dccdbf9d526995c62d388805fe49103c722242c263ea0a0632c3db
collection_file: raw/papers/gpt/query/20261202-experimental-data-analysis-course/manifest.json
collection_sha256: 5543220f398d42aff8f4cad906e5841082500fbcce3420871c7be95d2f4af560
raw_storage_status: archived-local
archive_required: true
tags: [ppac, invariant-mass, beta-decay, fit, detector-response]
---

# 实验数据处理课程的原论文方法对照

## Bibliographic Record

本页以清单成员 `L01` 为原件入口。各项证据按下文编号对应[完整课程清单](../../raw/papers/gpt/query/20261202-experimental-data-analysis-course/manifest.json)及所列原件。

| ID | 原件与版本 | 与课程的关系 |
| --- | --- | --- |
| F05 | H. Kumagai et al., NIM B 317, 717–727 (2013)。DOI `10.1016/j.nimb.2013.08.050`。课程引用的刊版 PDF | PPAC 延迟线、mask 与 time-sum 的直接硬件依据 |
| L01 | Y. Kondo et al., *Nature* 620, 965–970 (2023)，DOI `10.1038/s41586-023-06352-6`。出版 PDF 含 Methods 和 Extended Data | 独立的实测不变质量案例 |
| L02 | S. Nishimura et al., *Phys. Rev. Lett.* 106, 052502 (2011)，DOI `10.1103/PhysRevLett.106.052502`。Surrey 机构库文本版带封页 | 独立的 DSSD 植入与 β 衰变关联案例 |
| L03 | V. H. Phong、S. Nishimura、L. H. Khiem, *Communications in Physics* 28, 311–321 (2018)，DOI `10.15625/0868-3166/28/4/13099`。刊版 | 用生成真值检查时间关联、多重数迁移及同时拟合 |

## Scope and Reading Depth

- Covered scope：对照 [[experimental-nuclear-data-analysis-course-first-pass-20261202]] 的第 2、4、6 章。F05 读 delay-line、mask 测试和重离子效率段。L01 读实验主线、Fig. 2、Methods 中不变质量、模拟、拟合、串扰和亚系统，回核替代束流。L02 读仪器、Fig. 1–2 与提取方法。L03 读 §§II–V、式 (3)、(5)–(15) 和 Fig. 4。代表原页图式复查见各项定位。
- Not covered：各文引用文献逐项回核、公开数据全量重分析、Kondo 的许多体计算与核结构解释复算、范围外的丰度推断。

## Summary

对照补足三个判断。一是独立位置基准与效率分母需要硬件条件。二是实测不变质量需用同一处理链折叠接受度和探测串扰，并用其他实验条件区分替代来源。三是衰变时间谱的符合项、本底和衰变链要从事件身份追到联合模型。

## Key Results

| 原文证据 | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- |
| Kumagai 的 TDC 以阳极为开始，阴极两端为停止。位置与端差相关。端和用于识别 δ 电子、多 hit 等异常。5 mm 间距、0.5 mm 宽的狭缝 mask 测得该设置约 0.25 mm RMS | experimental-fact | direct | F05 印 720–721，§§6.1–6.2，式 (3)–(4)，Figs. 8–10 | false |
| Kondo 用 24O 和四中子四动量构造 28O 衰变能，并将生成事件按与实测相同的重建和筛选处理。单中子控制样本和输运模拟分别约束串扰拒绝和剩余串扰，不能把所有多击直接判为多中子 | experimental-criterion | direct | L01 PDF 3 Fig. 2；PDF 7 Methods「Invariant-mass method」「Simulations」「Neutron crosstalk」 | false |
| Kondo 的 24O+3n 低能结构包含漏检一个中子的 28O。另一区域约 1 MeV 的 27O 用 29Ne 束流对照支持。用亚系统阈值结构区分经 26O 的顺序衰变和五体相空间的解释 | experimental-fact | direct | L01 印 967 Fig. 2a–e；Methods「Measurement with a 29Ne beam」「Partial decay energy of subsystems」 | false |
| Nishimura 用 A/Q、Z 逐事例鉴别植入，在同一 DSSSD 层内将相距 3.3 mm 内的 β 候选与植入关联。Fig. 2 显示用植入后 10–5000 ms 的关联、母女孙链、延迟中子分支、效率与背景信息约束半衰期 | experimental-fact | direct | L02 本地 PDF 3，Fig. 2、实验与拟合段 | false |
| Phong 用同一模拟的 β、单中子门和双中子门估计共同参数。延迟发射两个中子的事件会因漏检进入单中子门，随机中子也可改变观察多重数。反向时间用于约束偶然背景 | model-result | direct | L03 印 315–320，§§IV–V，式 (3)、(5)–(15)，Fig. 4 | false |

## Extracted Pages

F05 的 Fig. 10 给装置 mask 下的响应，和课程第 2 章 2B 的独立轨迹残差有不同误差预算。后者包括参考径迹外推误差，不能直接拿两者评判单层分辨改善或变差。

L01 对 28O 报道五体衰变能 0.46 MeV，统计上/下误差 +0.05/−0.04 MeV，系统误差 ±0.02 MeV。宽度给出 0.7 MeV 的 68% 置信上限。实测峰形由响应和内禀线形共同决定。Fig. 2 与 Methods 明确记录串扰选择对该能量和上限的影响。亚系统比较依赖同一实测事件和经响应折叠的候选模型。

L02 的展示谱用 10–500 ms 的可变展示 bin，并归一为每 10 ms 的计数。正文说拟合采用 10 ms bins。读取图形时不能把展示误差棒和展示 bin 代作似然输入。该实验的 β 探测效率与植入深度有关，作者报告约 40%–80%。

L03 Fig. 4 的半衰期和延迟中子分支为模拟输入和恢复。文中解析模型允许真正发射两个中子而只探测到一个，其理想独立同效率项为 `2 ε(1−ε)`。若振幅、阈值、空间分布或时钟将子样本耦合在一起，需另核有效响应。正负时间的随机本底外推也依赖同口径曝光。在本任务的迁移建议中，联合分析应优先用互斥观测类别，或显式用同一事件的联合模型处理重叠类别。

## Competing Interpretations and Limitations

课程中的模拟接受度、实物校准、实际反应验证和拟合注入恢复互相补充。这里的论文给出了示例设置、控制策略和可复核的输出，其数值门限、宽度、效率与半衰期适用于各自装置和样本。L03 与 L02 在作者及方法上有承继关系，实验数据只按来源各自声明。
