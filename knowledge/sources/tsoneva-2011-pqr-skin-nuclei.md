---
type: source
title: "Tsoneva & Lenske 2011 - Pygmy Quadrupole Resonance in skin nuclei"
aliases: [Tsoneva 2011 PQR skin nuclei, Pygmy Quadrupole Resonance, TSO11]
created: 2026-10-30
updated: 2026-11-22
status: active
review_status: unreviewed
source_type: journal-article
reading_depth: deep-read
title_original: "Pygmy Quadrupole Resonance in skin nuclei"
authors: [N. Tsoneva, H. Lenske]
journal: Physics Letters B
year: 2011
volume: 695
issue: "1-4"
pages: "174-180"
doi: "10.1016/j.physletb.2010.11.002"
canonical_source: "https://doi.org/10.1016/j.physletb.2010.11.002"
citation_key: tsoneva2011pqr
raw_file: "raw/papers/gpt/learning-daily/20261031-OPEN-RESEARCH-source-recovery/1-s2.0-S0370269310012761-main.pdf"
raw_sha256: b21e16fbf7690930171dda77aa14fc0a61719328d1607d815db04a18ee57d90e
archive_required: true
nuclei: [104sn, 120sn, 132sn, 134sn]
reactions: []
experiments: []
models: [hartree-fock-bogoliubov, quasiparticle-phonon-model, QRPA]
observables: [B-E2, transition-density, quadrupole-response]
methods: [QPNM-formalism, radial-transition-density-decomposition, isovector-decomposition]
tags: [pygmy-quadrupole-resonance, neutron-skin, proton-skin, ISGQR, IVGQR, Day27]
---

# Pygmy Quadrupole Resonance in skin nuclei

## Bibliographic Record

PLB 695, 174-180 (2011), DOI `10.1016/j.physletb.2010.11.002`.

## Scope and Reading Depth

核定七页刊版，印刷 pp.174–180。PDF 1–2 为问题和 HFB–QPM/QRPA 框架，PDF 3–5 为响应函数、组态与径向跃迁密度，PDF 6–7 为液滴类比、结论与书目。该文的主计算对象为 `104–134Sn`。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| TSO11-1 | 计算在第一集体 `2+` 之上、粒子发射阈附近或阈下得到一簇具有相近性质的四极态。作者以这些态提出矮四极共振（PQR）解释。 | model-result | source-reported | PDF3–4（印刷 pp.176–177），Figs. 2–4 | false |
| TSO11-2 | 所算 `104,120,134Sn` 的质子和中子跃迁密度随能区变化。在候选区，表面振幅常偏重皮层核子，中子分量可在半密度半径附近发展出不同的节点结构。作者讨论表面位置与弥散度变化叠加。 | model-result | source-reported | PDF5–6（印刷 pp.178–179），Fig. 5、Eqs. 3.4–3.5 | false |
| TSO11-3 | Fig. 4 将低能四极成分与锡链至 35 MeV 的等标量、等矢量响应比较。Fig. 1 的实验点约束第一集体 `2+` 的能量及 E2 强度；候选低能态的皮层归属来自跃迁密度计算。 | evidence-boundary | source-reported | PDF2–4（印刷 pp.175–177），Figs. 1、4 | false |
| TSO11-4 | 作者用双幻 `132Sn` 中该分量的消失讨论壳结构与亚壳内重取向的作用，并在低质量端讨论由中子皮转为质子皮时的响应变化。 | author-interpretation | source-reported | PDF3、6（印刷 pp.176、179），Fig. 3 与 Sec. 4 | false |

## Summary

这项理论研究在锡链的低能四极响应中区分候选皮层振动、低能非集体组态和巨四极响应。识别依据包括能区、准粒子组成和分核子种类的径向跃迁密度。

## Competing Interpretations and Limitations

- 能量靠近粒子阈或单独出现 E2 强度仅给出候选信号。正反相、节点和表面主导要根据图示能区和同位素判断。
- 论文讨论了一些低能混合对称态及其 M1/E2 表现，同时强调弱或中等中子过剩时皮层四极振动的可观测性受限。

## Extracted Pages

- PDF3–4 Figs. 2–4，低能组态、强度与等标量/等矢量分解。
- PDF5–6 Fig. 5、Eqs. 3.4–3.5，计算跃迁密度与弥散度解释。

## 后续研究笔记（暂定推理）

- [[pqr-skin-emergence-and-ivgqr-continuum-dissolution|锡链低能四极响应与镍链参数化练习的证据边界]]
