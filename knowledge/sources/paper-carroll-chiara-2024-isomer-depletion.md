---
type: source
title: "Carroll & Chiara 2024 - Isomer Depletion"
aliases: [CarrollChiara2024, Isomer Depletion EPJ 2024, 异能态耗尽综述]
created: 2026-11-07
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: review
reading_depth: read
title_original: "Isomer depletion"
authors: [J. J. Carroll, C. J. Chiara]
journal: "The European Physical Journal Special Topics"
year: 2024
citation_key: "carroll_2024_isomer-depletion"
volume: 233
pages: "1151-1160"
doi: "10.1140/epjs/s11734-024-01149-8"
canonical_source: "J. J. Carroll and C. J. Chiara, Eur. Phys. J. Spec. Top. 233, 1151-1160 (2024)"
library_file: "raw/papers/isomer/isomer_review/2024_Carroll_Chiara_Isomer depletion.pdf"
raw_file: "raw/papers/isomer/isomer_review/2024_Carroll_Chiara_Isomer depletion.pdf"
raw_sha256: "d56deaa1c5f273d063e225d8bfd23292695442486282a0b5cc28e0f14a534f44"
archive_required: true
nuclei: [180ta, 178hf, 108ag, 93mo, 177lu, 242am, 229th, 197au]
reactions: [photo-excitation, inelastic-scattering, neec, neet, neutron-induced-depletion]
experiments: []
models: [isomer-depletion, intermediate-gateway-state, breit-wigner-resonance, neec-theory, electron-bridge]
observables: [depletion-cross-section, resonance-strength, branch-ratio, isomer-half-life]
methods: [bremsstrahlung-irradiation, beam-based-neec, fast-neutron-detection, clover-arrays]
tags: [review, nuclear-isomers, isomer-depletion, neec, neet, photon-induced, energy-storage, epj-special-topics]
---

# Carroll & Chiara 2024 - Isomer Depletion

## Bibliographic Record

- **标题**：Isomer depletion
- **著者**：J. J. Carroll, C. J. Chiara (U.S. Army Combat Capabilities Development Command Army Research Laboratory)
- **期刊与出版**：*The European Physical Journal Special Topics* **233**, 1151–1160 (Published online 2 April 2024).
- **DOI**：[10.1140/epjs/s11734-024-01149-8](https://doi.org/10.1140/epjs/s11734-024-01149-8)
- **规模**：10 印刷页；包含 6 幅示意图与能级图、98 条权威参考文献。
- **本地原件**：`raw/papers/isomer/isomer_review/2024_Carroll_Chiara_Isomer depletion.pdf`
- **原件 SHA-256**：`d56deaa1c5f273d063e225d8bfd23292695442486282a0b5cc28e0f14a534f44`（1,127,628 字节）

## Scope and Reading Depth

本来源登记状态定为 `read`（有界综述真实性审计）。全文共 10 物理页（对应 Eur. Phys. J. Spec. Top. 233 (2024) 1151–1160），通过 PyMuPDF 分 2 个顺次块完成了全篇有界结构性阅读与关键争议核验（台账块 `CC24-CHUNK-1` 与 `CC24-CHUNK-2`）：
- **分块顺次阅读范围**：
  - **Chunk 1（PDF pp. 1–5，印刷 pp. 1151–1155）**：Section 1 引言、异能态受激耗尽拓扑原理（基态 $\vert 0 \rangle$、异能态 $\vert m \rangle$ 与门道中间态 $\vert d \rangle$，Fig. 1）；Section 2 光致耗尽机制（Breit-Wigner 积分共振截面公式 $I_\sigma$；$^{180\text{m}}\text{Ta}$ 标杆门道态与衰变级联，Fig. 2, 3；$^{108\text{m}}\text{Ag}$ 门道能级，Fig. 4；系统梳理 1999 年以来 Collins et al. 宣称的 $^{178\text{m2}}\text{Hf}$ 低能 X 射线诱发衰变，总结 SPring-8、Argonne、LANL、LLNL 等多国实验室高精度复核的否定性结论）。
  - **Chunk 2（PDF pp. 6–10，印刷 pp. 1156–1160）**：Section 3 粒子诱发耗尽（热中子与快中子俘获/非弹性散射；库仑激发）；Section 4 原子-核耦合机制（逆电子桥、NEET 与 NEEC，Fig. 5；$^{93\text{m}}\text{Mo}$ 能级与 4.85 keV 门道态退激，Fig. 6）；评述 $^{93\text{m}}\text{Mo}$ NEEC 国际争端：综述作者 Chiara 与 Carroll 回顾自身 2018 年 Nature 论文（报道约 1% 耗尽信号）、评述 Guo et al. 2021 Nature 质疑与 Chiara et al. 2021 Nature 回应、述及 Guo et al. 2022 PRL 纯异能态束流实验给出的零上限（$P_{\text{exc}} < 2 \times 10^{-5}$），并指出理论孤立离子微扰论（$10^{-10}\sim 10^{-8}$）与真实固体慢化靶电子俘获环境的物理差异；Section 5 门道态寻找与核结构约束；Section 6 总结与展望；文末 98 条引文。
- **作者依赖关系与潜在利益冲突声明（Author Dependency & Disclosure）**：
  - 本综述著者 C. J. Chiara 为 2018 年 Nature $^{93\text{m}}\text{Mo}$ NEEC 实验的第一作者，J. J. Carroll 亦为该 Nature 论文的共同作者；
  - 因此本综述第 4 节述及 $^{93\text{m}}\text{Mo}$ NEEC 争端时，体现的是发现方实验团队的立场与辩护视角（主张固态介质慢化中靶电子动量分布与激发态电子组态可能超出真空中孤立离子微扰模型）；
  - 本库客观记录此学术争端链条，不将作者综述辩护升级为客观终局定论，明确保留独立实验组（Guo et al. 2022 PRL）未能观测到该效应的相反证据。
- **未核验范围（Unverified Scope）**：
  - 未重新调取 ATLAS 加速器 2018 年在束实验原始探测器脉冲事例记录；
  - 未重算 GOSIA 库仑激发与 FRESCO 反应道微观截面输入文件；
  - 未对 98 条参考文献逐一核验原始期刊档案。

## Summary

本篇是同核异能态受激耗尽（Isomer Depletion）领域最新、最系统的综述专论。由美国陆军研究实验室（ARL）两位领军实验核物理学家 J. J. Carroll（180mTa 光致耗尽开拓者）与 C. J. Chiara（2018 年 Nature 93mMo NEEC 实验第一作者）联合撰写。文章全面评述了利用光子、中子及原子电子壳层耦合（NEEC、NEET、电子桥）将长寿命异能态可控去激发的物理机制与实验进展。不仅对早期 178Hf 低能 X 射线诱发衰变的学术争议做出了权威判定，更对当前国际上关于 93mMo NEEC 实验证据与理论严重失配的前沿争端给出了客观、详尽的第一线剖析。

## Key Results

| ID | 陈述与物理内容 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| CC24-1 | 异能态受激耗尽的三能级拓扑与共振强度判据：受激耗尽通过外场跃迁将长寿命异能态 $\vert m \rangle$ 泵浦到邻近的中间共振态（即门道态 $\vert d \rangle$），再经高分支比电磁级联自发退激至基态 $\vert 0 \rangle$；共振积分吸收截面满足 $I_\sigma = \int \sigma(E)dE = \frac{(\pi \bar{\lambda})^2}{2} g \frac{\Gamma_m \Gamma_0}{\Gamma_{\text{tot}}}$，要求门道态同时具备可观的向上吸收几率（$\Gamma_m$）和向下释放几率（$\Gamma_0$）。 | model-result | direct | pp. 1151–1152, Fig. 1 | false |
| CC24-2 | 光致耗尽的实验证实与 $^{180\text{m}}\text{Ta}$ 标杆：利用轫致辐射光子束，$^{180\text{m}}\text{Ta}$（$9^-, 75\text{ keV}$）成为首个在实验室无可争议证实受激耗尽的核素；实验确定其第一去激发门道态位于约 1.0 MeV，在 2.8 MeV 附近存在主共振峰；$^{108\text{m}}\text{Ag}$（$6^+, 109\text{ keV}, 438\text{ yr}$）通过 1.28 MeV 门道态同样观测到明确的光致耗尽。 | experimental-criterion | direct | pp. 1152–1154, Fig. 2–4 | false |
| CC24-3 | $^{178\text{m2}}\text{Hf}$ 低能 X 射线耗尽争议的彻底清算：系统梳理了 1999 年 Collins et al. 宣称利用数十 keV 牙科 X 射线机诱发 $^{178\text{m2}}\text{Hf}$ 发生巨截面耗尽的历史；总结了全球多个国家实验室（包括 Argonne、LLNL、LANL、SPring-8）高精度复核的否定结果，确证早期所谓“加速衰变”源于探测器假符合与低底本底伪峰；在 100 keV 以下不存在可连接 16+ 异能态与低自旋基态带的混合门道态。 | experimental-criterion | direct | pp. 1154–1155 | false |
| CC24-4 | 原子-核强耦合机制分类（NEEC 与 NEET）：利用原子电子云大有效尺寸强化外部核耦合；NEET 要求原子束缚态跃迁能与核能级差高度严格匹配；NEEC（核激发电子俘获）通过连续态自由电子或运动离子捕获靶电子，能量匹配条件可通过电子动能连续调节，因而在动力学上具备更广阔的相空间。 | author-interpretation | direct | pp. 1156–1158, Sec. 4 | false |
| CC24-5 | $^{93\text{m}}\text{Mo}$ 束流 NEEC 争端综述评述（原作者立场）：综述作者系统回顾了争端脉络：（1）Chiara et al. (2018 Nature) 报道慢化靶穿行中观测到约 1% 耗尽信号并归因于 NEEC；（2）Guo et al. (2021 Nature) 质疑瞬发产物污染与偶然符合，Chiara 团队回应以符合时间门分析；（3）Guo et al. (2022 PRL) 在高纯异能态束流实验中测得零上限（$P_{\text{exc}} < 2 \times 10^{-5}$）；（4）真空孤立离子理论计算耗尽率仅为 $10^{-10} \sim 10^{-8}$。综述作者坚持认为两种实验物理环境不同，主张固体靶慢化中的束缚电子动量分布与激发原子组态不应等同于孤立离子真空微扰论；争端处于未决持续检验中。 | author-interpretation | direct | p. 1158, Sec. 4 | false |
| CC24-6 | 高效受激耗尽候选核素的物理选择准则：未来能量存储与核电池应用要求候选核素满足：（1）异能态寿命长（月至年量级）以便宏观积累；（2）异能态能量高（数百 keV 至 MeV）以保障能量密度；（3）去激发门道态能量低（最好在数十 keV 以内）以减小触发能耗；（4）核波函数具备一定的形状软性或 $K$-混合以保障门道态跃迁矩阵元。 | author-interpretation | direct | pp. 1158–1159, Sec. 5–6 | false |

## Competing Interpretations and Limitations

- **NEEC 理论模型与固态介质物理失配**：作者指出，理论界基于孤立、静止高电荷态离子在真空中俘获自由电子的简单微扰论模型，根本无法描述实际束流在固体靶减速过程中极其复杂的瞬态非平衡电荷态分布、高密度电子气极化、以及电子涡旋波动力学。理论预测与实验的巨大脱节提示传统原子-核微扰论在稠密凝聚介质中可能存在严重盲区。
- **门道态能量与激发源技术的匹配瓶颈**：除少数特殊核素外，绝大多数已知长寿命异能态的门道态均位于 1 MeV 以上的高激发区；这导致受激耗尽所需的输入光子能量偏高，在现有激光技术下难以实现能量正增益核电池。未来突破寄希望于具有超低门道态核素的实验发现或高亮度硬 X 射线自由电子激光（XFEL）的发展。

### Review vs Original Distinction

- **综述性集成**：系统总结了过去 40 年间国际上关于异能态受激去激发（光子、中子、带电粒子及原子机制）的全部关键实验数据与理论模型，全面收录 98 篇原始文献。
- **著者第一手实验权威性**：著者 J. J. Carroll 亲自领导了早期 180mTa 轫致辐射受激耗尽与 178m2Hf 独立复核实验；著者 C. J. Chiara 是 2018 年 Nature 93mMo NEEC 实验的第一作者。综述中的数据剖析直接来自原始实验一线，对实验误差、假象与理论争议的剖析具有最高级别的第一手可信度。

## Extracted Pages

- 印刷 pp. 1151–1160（PDF pp. 1–10，台账块 `CC24-CHUNK-1` 与 `CC24-CHUNK-2`）：完成全文 6 个大节与 6 幅图表的有界结构性阅读核验；重点提取 Section 1 三能级拓扑与共振吸收积分（pp. 1151–1152, Fig. 1）、Section 2 光致耗尽与 $^{180\text{m}}\text{Ta}$ 标杆门道态（pp. 1152–1154, Fig. 2–4）、Section 2 $^{178\text{m2}}\text{Hf}$ 早期低能 X 射线伪耗尽复核（pp. 1154–1155）、以及 Section 4 原子-核机制与 $^{93\text{m}}\text{Mo}$ NEEC 国际争端之作者辩护分析（pp. 1156–1158, Fig. 5, 6）。未核验项见上节清单。

## 2026-11-27 — 馆藏原件与覆盖核对

- {"pdf_pages": "1–2", "sections": "首页、§1 引言与异能态耗尽定义。第 2 页图 1 为耗尽与从基态激发到异能态的概念示意。"}
- {"pdf_pages": "3–6", "sections": "§1 收尾及 §2 光致耗尽，涉及 Ta、Ag、Hf 和库仑激发。第 4 页图 2 为激发函数示意、图 3 为 Ta 耗尽的谱学信号，第 5 页图 4 为 Ag 候选能级，第 6 页图 5 为 ⁶⁸ᵐCu 库仑激发耗尽级联。"}
- {"pdf_pages": "7–8", "sections": "§2 收尾、§3 粒子诱发耗尽、§4 原子–核机制及 §5 耗尽路径。第 7 页图 6 为 ¹⁷⁷ᵐLu 的 INNA 信号与本底。第 8 页为 ⁹³ᵐMo NEEC 争议和候选路径正文。"}
- {"pdf_pages": "9–10", "sections": "§6 总结、数据可用性声明和参考文献。第 9 页为 [1]–[44]，第 10 页为 [45]–[100]。"}
- 本次获取的具体覆盖：顺读物理第 1–10 页，对应印刷页 1151–1160，涵盖六节、六幅图的图注、脚注、数据声明及完整参考文献表。建议接受既有同版的 1–10 页文本覆盖。既有逐图定位及争议证据摘要须勘误后验收。本次无视觉核验。

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A18-1 | 综述转述 ¹⁸⁰ᵐTa 光致耗尽研究辨认出八个耗尽能级并由激发函数求积分截面，最低已报告激发光子能量约 1 MeV，具体能级与独立谱学方案的对应尚待确认。¹⁰⁸ᵐAg 的实验报告基态衰变略有增强，随后谱学给出四个候选能级，仍待逐个检验。 | 综述转述的实验结果 | source-reported | 物理第 3 页 §2、文献 [34]–[40]，第 4 页图 2–3，第 5 页图 4 及文献 [42]–[43]。谱线和候选能级标注待查第 4–5 页相应图形。 | true |
| A18-2 | 对 ¹⁷⁸ᵐ²Hf 的低能光致耗尽，综述对照早期谱线增强报告和后续零结果。其中一次高灵敏度复核给出的积分截面上限比相应主张低八个数量级。 | 综述转述的相互冲突实验结果 | source-reported | 物理第 5–6 页 §2，正文文献 [49]–[56] 与脚注 8。 | true |
| A18-3 | 2018 年研究报告约 1% 的 ⁹³ᵐMo 耗尽信号并归因于 NEEC。2021 年有关于随机符合的质疑和回应，2022 年在不同条件下的实验未观测到该效应。 | 综述转述的实验报告与争议 | source-reported | 物理第 8 页 §4 正文，第 10 页文献 [83]–[87]。 | true |
| A18-4 | 综述作者认为，应区分孤立离子俘获自由电子与运动离子俘获靶中束缚电子。纳入束缚电子动量分布和激发原子组态可使理论估计向报告值靠近，文中仍认为存在显著差距。 | 原作者的理论解释 | source-reported | 物理第 8 页 §4 理论讨论，第 10 页文献 [86]、[88]–[92]。 | true |

本篇为综述，文末声明无关联数据。第 10 页文献 [83]、[84] 均列 C. J. Chiara 为首作者，可确认综述作者参与 2018 年报告和 2021 年回应。Wiki 对照条目也记载 Carroll 参与 [83]，本 PDF 书目以 et al. 省列共同作者。Carroll 在 [55] 列首作者。记录 ⁹³ᵐMo 归因时应同时保留报告方、质疑方和异条件实验的证据出处。

- 将参考文献数量由 98 改为 100 个编号条目。将库仑激发归入 §2，图 5 改为物理第 6 页 ⁶⁸ᵐCu 级联，图 6 改为物理第 7 页 ¹⁷⁷ᵐLu 的 INNA 信号。§4 位于第 7–8 页，⁹³ᵐMo 争议在第 8 页正文，现有提取未见其 4.85 keV 能级图或电子机制图注。
- 改写 CC24-1。图 1(a) 显示激发后有绕过异能态的衰变支路，图 1(b) 是从基态激发并馈入异能态。物理第 3 页 §2 讨论共振主导、积分截面及其单位，并指向 [30]。删除归于本文的 Breit–Wigner 公式、宽度乘积和保证高分支比的表述。
- 改写 CC24-2。¹⁸⁰ᵐTa 采用约 1 MeV 的最低已报告激发光子能量及八个耗尽能级的表述，保留能级对应尚未确认的限制。2.8 MeV 主峰及该证据条目的 75 keV、9⁻ 数值缺少所列正文或图注支撑，相关图形查物理第 4 页。¹⁰⁸ᵐAg 的 1.28 MeV 单一门道归因改为四个候选，能级和箭头查物理第 5 页图 4。
- 改写 CC24-3。物理第 5–6 页支持约 10 keV 主张受到零结果挑战。统计涨落、谱归一化和某一峰的符合相加均是可能解释，具体成因仍未解决。将“100 keV 以下不存在门道态”改为现有谱学未识别出高于异能态不足 17 keV 的能级。正文第 5 页称 [55] 实验报告于 2008 年，书目第 10 页印为 2009 年，分别记录。
- 改写 CC24-5、CC24-6 及综述定位。物理第 8 页只给出异条件未观测和理论低若干数量级，删除归于本文的 Pₑₓ꜀ < 2×10⁻⁵、10⁻¹⁰–10⁻⁸ 和未给出的时间门细节。涡旋电子束是被引提案。物理第 5、8–9 页仅以一年为任意讨论门槛并列举候选路径，删除固定应用筛选阈值及“最新”“穷尽全部”“最高可信度”等表述。
- 核查物理第 1 页 105–108、第 2 页 1017 的指数上标，以及第 7 页散射反应撇号乱码。物理第 10 页文献 [53] 的文章号提取为 0725031，暂按待核记录。
