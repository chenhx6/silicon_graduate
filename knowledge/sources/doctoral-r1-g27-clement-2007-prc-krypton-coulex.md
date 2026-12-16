---
type: source
title: doctoral-r1-g27-clement-2007-prc-krypton-coulex
aliases: [clement-2007-74kr-76kr-coulex, clement-2007-prc, hal-in2p3-00141102]
created: 2026-11-08
updated: 2026-11-08
status: ai-draft
review_status: unreviewed
source_type: journal-paper
reading_depth: read
title_original: Shape coexistence in neutron-deficient krypton isotopes
authors: [E. Clément, A. Görgen, W. Korten, E. Bouchez, A. Chatillon, J.-P. Delaroche, M. Girod, H. Goutte, A. Hürstel, Y. Le Coz, A. Obertelli, S. Péru, Ch. Theisen, J. N. Wilson, M. Zielińska, C. Andreoiu, F. Becker, P. A. Butler, J. M. Casandjian, W. N. Catford, T. Czosnyka, G. de France, J. Gerl, R.-D. Herzberg, J. Iwanicki, D. G. Jenkins, G. D. Jones, P. J. Napiorkowski, G. Sletten, C. Timis]
journal: Physical Review C
year: 2007
volume: '75'
pages: '054313'
doi: 10.1103/PhysRevC.75.054313
arxiv: ''
language: en
canonical_source: 'HAL Id: in2p3-00141102; DOI: 10.1103/PhysRevC.75.054313'
zotero_item_key: ''
citation_key: "clement_2007_shape-coexistence-neutron"
zotero_uri: ''
library_file: ''
raw_file: raw/papers/gpt/query/20261108-foundations-G27/clement-2007-74kr-76kr-coulex-prc.pdf
raw_sha256: 2ee6c7be8a2fbb72a9f647a0c284181b2fc197e167381be67685f3a15018c0e8
nuclei: [74Kr, 76Kr, 72Kr]
reactions: ['208Pb(74Kr,74Kr*)', '208Pb(76Kr,76Kr*)']
experiments: [GANIL-SPIRAL EXOGAM DSSSD Coulomb Excitation]
models: [GOSIA Coulomb excitation least-squares fit, Phenomenological two-band mixing model, Kumar-Cline quadrupole sum-rule invariants, Gogny D1S 5D collective Hamiltonian (5DCH), Skyrme SLy6 GCM axial configuration mixing]
observables: [Reduced transition probabilities B(E2), Transitional E2 matrix elements, Diagonal E2 matrix elements, Spectroscopic quadrupole moments Qs, Intrinsic quadrupole moments Q0, Quadrupole invariants Q^2 and cos(3delta)]
methods: [Multistep safe-energy Coulomb excitation, Reorientation effect, GOSIA chi-square minimization, Doppler reconstruction with annular segmented silicon detector, Recoil-distance Doppler-shift lifetime integration]
tags: [shape-coexistence, A80, 74Kr, 76Kr, Coulomb-excitation, GOSIA, quadrupole-invariants, reorientation-effect]
archive_required: true
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "来源页题名、作者与 Crossref 的 DOI、卷页或文章号比对。"
---

# Clément2007：74,76Kr带符号E2网络

## Bibliographic Record

E. Clément等，*Shape coexistence in neutron-deficient krypton isotopes*，PRC75,054313(2007)，
DOI `10.1103/PhysRevC.75.054313`。实际HAL `in2p3-00141102v1`，22物理页含HAL封页；正文印刷页1对应PDF2。
哈希与路径见frontmatter；不把该作者稿称期刊排版副本。

## Scope and Reading Depth

G27读取正文；总控独立核首页/摘要，并视觉检查PDF11/printed10 TableV–VII、PDF15/printed14 TableX–XI及讨论。
本页只逐字保留以下关键行，不声称全部矩阵元、方程、误差和实验输入都已独立复核。
未重跑GOSIA，没有联合似然、原事件或全部未测路径。

## Summary

两次74/76Kr低能多步CoulEx给转动带和非yrast态的矩阵元，重取向效应约束对角项。
同一个E2强度之外的符号、对角项及跨态连接使形状混合分析更有辨别力；
但内禀K/形状解释与高阶闭合仍有条件。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| CL07-1 | 74Kr的⟨0₁‖E2‖2₁⟩=.782(7)eb，向下B=.122(2)e²b²；⟨2₁‖E2‖4₁⟩=1.60(3)eb | reported-matrix-elements | direct-original-visual | PDF15 Table X | false |
| CL07-2 | 74Kr的⟨2₁‖E2‖0₂⟩=.68⁺·⁰⁴₋·₀₃eb；B(0₂→2₁)=.47(5)e²b²，反向B须除5 | reported-and-direction-control | direct-original-plus-angular-momentum | PDF15 Table X | false |
| CL07-3 | 74Kr2₁对角RME=−.70⁺·³³₋·₃₀eb，对应Qs=−.53⁺·²⁴₋·₂₃eb | reported-diagonal-moment | direct-original-visual | PDF15 Table XI | false |
| CL07-4 | 76Kr⟨0₁‖E2‖2₁⟩=.849(6)eb；⟨2₁‖E2‖0₂⟩字面−.490⁺·⁰¹⁶₋·₀₀₈eb | reported-signed-network | direct-original-visual | PDF11 Table V | false |
| CL07-5 | 76Kr2₁对角RME=−.9(3)eb、Qs=−.7(2)eb；−.78是Skyrme理论Qs而非实测RME | reported-and-column-control | direct-original-visual | PDF11 Table VI | false |

74Kr TableXI脚注说明某些内禀Q符号取决于K=0或K=2；正文讨论2₂与2₃角色不清楚及强混合。
因此不能只由一个激发2⁺对角符号给整条纯K=0带的无条件形状指认。

## Competing Interpretations and Limitations

矩阵元符号依态规范，相位不变闭合环才是物理干涉信息；不能静默只翻一条边。
负Qs在K=0轴向近似支持长椭倾向，不是直接测了0⁺固定朝向。
作者还比较两带混合及微观构型混合；简单长/扁双带图像本身有局限。
GOSIA不普遍必须由RDDS归一，具体采用的寿命/分支与拟合矩阵元有共同依赖。

## Extracted Pages

[[doctoral-r1-g27-a80-shape-coexistence-20261108]]保存符号/方向/迁移推理。
不从Kr低自旋数据推出78Br高自旋的固定γ或配对淬灭比例。

## Agent Self-audit Triage

P0：表V/VI/X/XI关键列已从图像核查；旧理论列错置和B方向混淆已撤回。
P1：完整Cov、所有符号分支及高阶闭合尚未复算，学位/期刊共享数据不算独立采集。


## 2026-11-22 — HAL 22 页底本复核

PDF 1 是 HAL 封面，PDF 2–22 覆盖实验、GOSIA 拟合及形状讨论。74Kr 采用 4.7 MeV/u 与 1.0 mg/cm² 的 208Pb 靶（PDF 6 Fig. 7），76Kr 采用 4.4 MeV/u 与 0.9 mg/cm² 的 208Pb 靶（PDF 4 Fig. 2）。PDF 15 Table X 的 74Kr 下行 \(B(E2)\) 为 \(2_1^+\to0_1^+\) 的 0.122(2) 及 \(0_2^+\to2_1^+\) 的 0.47(5) \(e^2\mathrm b^2\)。这些由含既有寿命和分支约束的耦合拟合给出。比较 74Kr/76Kr 形状解释时，保留两态混合假定、重取向约束及额外带组态的影响。
