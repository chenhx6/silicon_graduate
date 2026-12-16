---
type: source
title: "贺创业 2006 博士论文：106Ag 磁转动与手征转动"
aliases: [贺创业106Ag论文, He Chuangye 106Ag thesis]
created: 2026-09-10
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
source_type: phd-thesis-experiment
reading_depth: deep-read
title_original: "Magnetic Rotation and Chiral Rotation in 106Ag"
authors: [贺创业]
journal: "中国原子能科学研究院博士学位论文"
year: 2006
pages: 137
language: zh
canonical_source: "贺创业. 106Ag磁转动与手征转动实验研究[D]. 中国原子能科学研究院, 2006."
citation_key: "he_2006_106ag-magnetic-rotation"
raw_file: "raw/theses/degree-dissertation/贺创业.pdf"
raw_sha256: "0C5D72B8760695260223425FA14A8C12F8402F140E697AFADC9C7C5EB9763BDE"
nuclei: [106ag]
experiments: [ciae-hi13-106ag-b11-60mev]
models: [tilted-axis-cranking, particle-rotor-model]
observables: [bm1-be2-ratio, signature-splitting, angular-momentum-alignment]
methods: [in-beam-gamma-spectroscopy, gamma-gamma-coincidence, dco-ratio]
tags: [a100, magnetic-rotation, nuclear-chirality, signature-inversion, phd-thesis]
---

# 贺创业 2006：`106Ag` 磁转动与手征转动

## Bibliographic Record

贺创业，*106Ag磁转动与手征转动实验研究*，中国原子能科学研究院博士学位论文，2006，137 页。原始 PDF SHA-256 为 `0C5D72B8760695260223425FA14A8C12F8402F140E697AFADC9C7C5EB9763BDE`。

## Scope and Reading Depth

- `deep-read`：视觉核对题名页（PDF p.1）和摘要（PDF pp.4–5），读取理论/实验方法、`106Ag` 能级纲图、磁转动/手征章节、旋称反转系统学及总结（PDF pp.130–132）。
- 由于部分扫描页字符编码损坏，组态符号和能量数字以视觉页为准；不把 OCR 乱码补成确定 claim。

## Key Results

实验在 CIAE HI-13 串列加速器，用 `100Mo(11B,5n)`、60 MeV 布居 `106Ag`，15 台 HPGe 记录约 `130×10^6` 两重以上 γγ 事件（摘要 p.4）。

| issue_id | 主张 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| DD-20260910-MP-029 | `106Ag` 新发现 26 条 γ 跃迁、建立一条新转动带，并扩充为约 6 条带的能级图。 | experimental-fact | direct | 摘要 p.4；Ch.4–5 | true |
| DD-20260910-MP-030 | Band 1 的 ΔI=1、较大 `B(M1)/B(E2)` 和近零 signature splitting 被作者用作磁转动判据，并以 TAC 剪刀机制解释。 | experimental-criterion + author-interpretation | indirect | 摘要 p.4；Ch.6 | true |
| DD-20260910-MP-031 | Bands 3/4 具有同宇称、近简并、平滑 `S(I)` 和相位相同的 `B(M1)/B(E2)` 摇摆，作者提出其为手征双重带。 | experimental-criterion + author-interpretation | indirect | 摘要 p.5；Ch.7；总结 | true |
| DD-20260910-MP-032 | `102,104,106,108Ag` 的 `πg9/2⊗νh11/2` 带能量随中子数变化，旋称反转被作者归因于 `p-n` 剩余相互作用竞争。 | synthesis + author-interpretation | indirect | 摘要 p.5；Ch.8–9 | true |

## Summary

论文以 `100Mo(11B,5n)` 的 `106Ag` γγ 数据讨论磁转动和手征双重带候选，并给出 A≈100 Ag 同位素 signature-inversion 系统学；扫描编码损坏使精确轨道符号需视觉复核。

## Competing Interpretations and Limitations

`106Ag` 是既有 DSAM/alignment 配置争议的重要反例入口；本论文的手征和磁转动判据仍依赖组态、混合比、绝对强度和模型。OCR/扫描损坏使精确能量与轨道符号必须人工回看。

- Related: [[106ag]]、[[wang-2013-high-spin-104ag]]、[[nuclear-chirality]]、[[magnetic-rotation]]、[[signature-inversion]]。

### P0

- `DD-20260910-MP-029/030/031`：核对新跃迁、带号、判据、混合比和 106Ag 与后续反方配置解释的实验 lineage。

### P1

- `DD-20260910-MP-032`：核对 Ag 同位素系统学和 `p-n` 相互作用解释；分离论文事实与 synthesis。

`knowledge_increment`: 将 `106Ag` 的磁转动/手征候选与现有 `106Ag` 反例链置于同一来源谱系；`boundary-knowledge`: 不能把作者候选自动升级为已证实手征。

## Extracted Pages

- 题名页：PDF p.1；摘要：pp.4–5；实验/能级与磁转动章节：Chs.4–7；总结：pp.130–132。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 49–55 为 HI-13 的 ¹⁰⁰Mo(¹¹B,5n) 采集、激发函数、DCO 门和矩阵；图 4.3 的实际采集能量取 60 MeV。PDF 89 明写未测正宇称带 1 寿命。PDF 105–108 的带 3/4 近简并与分支强度用于手征候选解释，但 513、677 keV 线受污染，带内/带间 B(M1) 比未给。Rather 2014 本地 PDF 3–5、11 另以 ⁹⁶Zr(¹⁴N,4n) 做独立 DSAM，测的是负宇称双带。

## 后续研究笔记（暂定推理）

- [[chiral-amr-four-blade-3dtac-topological-bifurcation|奇奇核 Chiral-AMR 四叶片 3D-TAC 非共面拓扑分岔]]
- [[mr-to-chiral-topology-odd-odd-106ag-134pr-198bi|奇奇核中平面剪刀到非共面手征：106Ag、134Pr与198Bi的证据边界]]
- [[mr-amr-to-chiral-topological-transition-mechanisms|MR/AMR 到非平面手征转动的拓扑转变微观机制]]
