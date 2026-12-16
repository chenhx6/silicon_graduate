---
type: source
title: "Identification of a millisecond isomeric state in 129Cd81 via the detection of internal conversion and Compton electrons"
aliases: [Taprogge2014, Taprogge 2014 PLB, 129Cd isomer discovery]
created: 2026-11-07
updated: 2026-11-27
status: active
review_status: unreviewed
source_type: journal-article-experiment
reading_depth: read
title_original: "Identification of a millisecond isomeric state in 129Cd81 via the detection of internal conversion and Compton electrons"
authors: [J. Taprogge, A. Jungclaus, H. Grawe, S. Nishimura, Z. Y. Xu, P. Doornenbal, G. Lorusso, E. Nácher, G. S. Simpson, P.-A. Söderström, T. Sumikama, H. Baba, F. Browne, N. Fukuda, R. Gernhäuser, G. Gey, N. Inabe, T. Isobe, H. S. Jung, D. Kameda, G. D. Kim, Y.-K. Kim, I. Kojouharov, T. Kubo, N. Kurz, Y. K. Kwon, Z. Li, H. Sakurai, H. Schaffner, K. Steiger, H. Suzuki, H. Takeda, Zs. Vajta, H. Watanabe, J. Wu, A. Yagi, K. Yoshinaga, G. Benzoni, S. Bönig, K. Y. Chae, L. Coraggio, A. Covello, J.-M. Daugas, F. Drouet, A. Gadea, A. Gargano, S. Ilieva, F. G. Kondev, T. Kröll, G. J. Lane, A. Montaner-Pizá, K. Moschner, D. Mücher, F. Naqvi, M. Niikura, H. Nishibata, A. Odahara, R. Orlandi, Z. Patel, Zs. Podolyák, A. Wendt]
journal: "Physics Letters B"
year: 2014
volume: 738
pages: "223-227"
doi: "10.1016/j.physletb.2014.09.047"
language: en
canonical_source: "doi:10.1016/j.physletb.2014.09.047"
citation_key: "taprogge_2014_identification-millisecond-isomeric"
raw_file: "raw/papers/gpt/query/20261107-continuation-G19/Taprogge_2014_PLB_738_223_129Cd_isomer.pdf"
raw_sha256: 4924f40ddbdde659aa364f001e1286bf748227f25a2fa331d685d5fce47b2607
archive_required: true
nuclei: [129cd, 130cd, 132sn]
reactions: [238u-projectile-fission]
experiments: [riken-ribf-bigrips-was3abi-eurica]
models: [shell-model, cd-bonn, v-low-k]
observables: [isomer-half-life, level-scheme, internal-conversion-electrons, single-particle-ordering]
methods: [active-stopper-dsssd, compton-electron-tagging, isomer-delayed-spectroscopy]
tags: [cadmium-isotopes, isomeric-states, seniority, spin-gap, shell-model-interaction]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "来源页题名、作者与 Crossref 的 DOI、卷页或文章号比对。"
---

# Taprogge2014：129Cd电子探测的毫秒异能态

## Bibliographic Record

J.Taprogge等，Identification of a millisecond isomeric state in129Cd81 via the detection of internal conversion and Compton electrons，
PLB738,223–227(2014)，DOI10.1016/j.physletb.2014.09.047。实际出版PDF5页，原件/hash见frontmatter。

## Scope and Reading Depth

G19取得原件，G22复核模型身份。总控回读PDF2摘要、PDF3时间/电子讨论、PDF4模型和PDF5表，
核查异能态、多极性和能序，不声称重现电子响应模拟或全部实验事件。
原草案的359/1423-keV级联与17/2+末态不受本原件支持，已撤回。

## Summary

本文通过电子信息识别129Cd毫秒异能态，对E3及21/2+作模型支持的候选指定。
它提供能序与电磁异能态约束，并不是129Cd到129In的全部GT/FF率计算。

## Key Results

| ID | 实际内容 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| TP14-1 | 新态半衰期T1/2=3.6(2)ms | experimental-fact | direct | PDF2摘要、PDF3时间分布讨论 | false |
| TP14-2 | 作者由电子强度/能谱分析对异能态跃迁作tentative E3指定 | author-assignment | direct | PDF2摘要、PDF3–4 | false |
| TP14-3 | 新态(21/2+)指定以壳模型比较为依据，不是无条件直接测得Jπ | author-assignment | direct | PDF2摘要、PDF4 | false |
| TP14-4 | 在采用的能量/多极性方案下给21/2+→15/2−的B(E3)=.50(3)W.u. | conditional-derived-observable | direct | PDF4、PDF5 TableI | false |
| TP14-5 | 所用计算提出11/2−基态在3/2+之下287keV | model-result | direct | PDF4能序讨论 | false |

## Competing Interpretations and Limitations

电子响应、多极性与能量方案是强度提取的条件；不把tentative指定写成独立完全确认。
模型能序不替代后续直接质量测量，287keV也不与343(8)keV数值严格相等。
此文没有闭合本任务GT+FF共同模型，其与后续EURICA/GRIFFIN来源关系分别追踪。

## Extracted Pages

实际5页PDF；总控重点PDF2–5的摘要、时间/电子讨论、模型及TableI；未重跑响应代码。

## 2026-11-27 — 馆藏原件与覆盖核对

- PDF 第1–2页，作者与版本信息、摘要、RIBF 实验与电子–γ 符合筛选。
- PDF 第3–4页，图1 Si 能谱、图2门控 γ 谱、图3拟议能级方案、图4 Geant4 对照的图注及对应正文，含半衰期、多极性和壳模型讨论。图4在第4页。
- PDF 第5页，表1的跨同位素 E3 比较、结构解释、结论、致谢及参考文献 [1]–[29]。
- 本次获取的具体覆盖：读完所供物理 PDF 第1–5页的页标文本，包括实验方法、门控与半衰期、响应模拟、能级归属、壳模型比较、表文、结论和参考文献条目。未目检图表版面。

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
| --- | --- | --- | --- | --- | --- |
| A18-1 | 电子门控 γ 谱观察到 353、406、1181、1587 keV 四条线。406 和 1181 keV γ 线的植入至衰变时间差合并分布给出新异能态半衰期 3.6(2) ms。 | 本文实验报告 | source-reported | PDF 第2页末至第3页正文。第3页图1、图2为能谱和门控图证，待目检。半衰期来自第3页正文的时间分析段。 | true |
| A18-2 | 作者由电子–γ 强度推得 353 keV 线的内转换系数约为 406 keV 线的六倍，初步容许前者为 M2 或 E3。结合壳模型，作者采用 353 keV E3 和 (21/2⁺)→(15/2⁻) 的暂定方案。406–1181 keV 级联与 1587 keV 跃迁构成平行支路，现有实验信息无法单独确定两步级联的先后。 | 作者暂定指认 | source-reported | PDF 第3页正文、图2与图3，第4页图4及指认段。图3能级和连线待目检第3页，图4为第4页的电子响应对照。 | true |
| A18-3 | 采用 353 keV E3 及上述能级归属时，3.6(2) ms 半衰期导出 B(E3; 21/2⁺→15/2⁻)=0.50(3) W.u.。 | 有条件的实验导出量 | source-reported | PDF 第4页右栏 B(E3) 段和第5页表1的 ¹²⁹Cd 实验栏。表1对应行待目检第5页。 | true |
| A18-4 | 修正后的壳模型提出 11/2⁻ 基态位于 β 衰变的 3/2⁺ 态下方 287 keV。计算的 21/2⁺→15/2⁻ E3 强度对质子 1p₃⁄₂ 单粒子能量和有效电荷取值敏感，正文另报一套单粒子能量输入得到 0.31 W.u.。 | 壳模型结果 | source-reported | PDF 第3页图3和第4页右栏能序及敏感性讨论。图3的实验与计算列待目检第3页。 | true |

本文实验使用 RIBF 裂变碎片、WAS3ABi 和 EURICA。内转换比较使用 [21]，Geant4 响应计算按拟议级联生成事件。结构计算使用 ¹³²Sn 闭核芯和 CD-Bonn 经 V_low-k 导出的修正相互作用，在 OXBASH 中将质子配对取为原值的 88%，并在指定组态中将中子–中子、质子–中子多极项分别放大 1.6 和 1.5 倍。单粒子能量与模型细节依赖 [24]–[26]。

- 保留旧稿对 359/1423 keV 级联及 17/2⁺ 末态的撤回。替换为 353、406、1181、1587 keV 四条观测线及作者暂定的两条平行支路，保留两步级联顺序未由实验确定的限定。
- TP14-1 将主定位改为 PDF 第3页合并时间差正文，明确采用 406 和 1181 keV 两线。TP14-2 补记 M2 曾为候选，E3 的采用结合了后续结构比较。
- TP14-4 将强度写为 0.50(3) W.u.，表号按原刊写作 PDF 第5页表1。若增补同一跃迁的理论值，保留第4页正文 0.48 W.u. 与第5页表1 0.47 W.u. 的差异，待核原页后再引用。
- TP14-5 保持 287 keV 的模型属性。现有原文不支持将它与比较笔记所引 343(8) keV 合并为同一测量值。
