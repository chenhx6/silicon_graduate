---
type: source
title: "Observation of the radiative decay of the 229Th nuclear clock isomer"
aliases: ["kraemer-2023-radiative-decay-229th-isomer", "Sandro Kraemer 2023"]
created: 2026-11-07
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
source_type: experiment-article
reading_depth: deep-read
title_original: "Observation of the radiative decay of the 229Th nuclear clock isomer"
authors: ["Sandro Kraemer", "Janni Moens", "Michail Athanasakis-Kaklamanakis", "Silvia Bara", "Kjeld Beeks", "Premaditya Chhetri", "Katerina Chrysalidis", "Arno Claessens", "Thomas E. Cocolios", "João G. M. Correia", "Hilde De Witte", "Rafael Ferrer", "Sarina Geldhof", "Reinhard Heinke", "Niyusha Hosseini", "Mark Huyse", "Ulli Köster", "Yuri Kudryavtsev", "Mustapha Laatiaoui", "Razvan Lica", "Goele Magchiels", "Vladimir Manea", "Clement Merckling", "Lino M. C. Pereira", "Sebastian Raeder", "Thorsten Schumm", "Simon Sels", "Peter G. Thirolf", "Shandirai Malven Tunhuma", "Paul Van Den Bergh", "Piet Van Duppen", "André Vantomme", "Matthias Verlinde", "Renan Villarreal", "Ulrich Wahl"]
journal: "Nature"
year: 2023
volume: "617"
pages: "706--710"
doi: "10.1038/s41586-023-05894-z"
canonical_source: "doi:10.1038/s41586-023-05894-z"
raw_file: "raw/papers/isomer/isomer_application/nuclear_clock/2023_Kraemer et al_Observation of the radiative decay of the 229Th nuclear clock isomer.pdf"
raw_sha256: "3fe040c7e0325de1f7edc71b52a404b97cb3fa91e47d0c6316bf0920f61e26a7"
archive_required: true
nuclei: ["229th"]
observables: []
methods: []
tags: ["229th", "isomer", "nuclear-clock", "vuv-spectroscopy"]
citation_key: "kraemer_2023_radiative-decay-clock"
---

# Observation of the radiative decay of the 229Th nuclear clock isomer

## Bibliographic Record

- **Citation**: Sandro Kraemer, Janni Moens, Michail Athanasakis-Kaklamanakis, Silvia Bara, Kjeld Beeks et al., *Nature* **617**, 706--710 (2023). DOI: `10.1038/s41586-023-05894-z`.
- **Local Raw File**: `raw/papers/isomer/isomer_application/nuclear_clock/2023_Kraemer et al_Observation of the radiative decay of the 229Th nuclear clock isomer.pdf`
- **File SHA-256**: `3fe040c7e0325de1f7edc71b52a404b97cb3fa91e47d0c6316bf0920f61e26a7`
- **Physical Page Count**: 13 pages.

## Scope and Reading Depth

本次对象为frontmatter指定的本地PDF，页数及实际读取范围见本轮clock逐文件台账。关键主张依下表原页定位；未在该PDF中实际检查的独立SI、原始计数和装置文件不自动包含在核验范围。

## Summary

ISOLDE 经 ²²⁹Ac β 馈入，在 MgF₂ 和 CaF₂ 观测约 148.7 nm 的辐射。小狭缝组合给 148.71±0.06(stat.)±0.41(syst.) nm、8.338±0.003(stat.)±0.023(syst.) eV。MgF₂ 中报告半衰期 670(102) s。

## Key Results

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| K23-1 | A=229 的 MgF₂、CaF₂ 组均有约 148.7 nm 峰，A=230 对照无峰。 | observed-fact | direct | PDF 2–4（印 707–709），Figs. 1–4 | true |
| K23-2 | 合计不确定度的波长为 148.71±0.42 nm，能量 8.338(24) eV。 | observed-fact | direct | PDF 3（印 708）数值段，PDF 4（印 709）Fig. 4，PDF 6–7 Methods | true |
| K23-3 | 所持原件首页及主文明确给出MgF2中229mTh的半衰期670(102)s。早期笔记另写的CaF2中568±142s未在本次原文定位中取得支持，撤下该正向数值，不推断其为同一测量。 | reported-host-half-life-and-source-boundary | direct-original-parent-check | 实际PDF1摘要、PDF3主文半衰期段（printed706/708）；不是平均寿命或真空固有宽度 | false |

## Competing Interpretations and Limitations

Decay observed in solid crystals; crystal local field effects (macroscopic n^3 approximation) modify the decay rate relative to vacuum. Non-radiative quenching by lattice defects cannot be entirely ruled out.

## Extracted Pages

- [[kraemer-2023-radiative-decay-229th-isomer]]
- [[nuclear-clock-isomer-learning-and-transfer-20261107]]

## 2026-11-13 原件增量核对

总控直接回读归档PDF第1、3页，区分MgF2半衰期、CaF2荧光观察和中性原子IC实验。不同宿主、半衰期/平均寿命及介质光场效应须分别登记；本次未据荧光衰减常数宣布所有非辐射通道为零。原PDF字节未改。

## 2026-11-27 — 馆藏原件与覆盖核对

PDF 3 印 708 给小狭缝组合的统计与系统误差：148.71±0.06±0.41 nm，8.338±0.003±0.023 eV。汇总 Fig. 4 实在 PDF 4 印 709。PDF 7 对 MgF₂ 半衰期拟合使用母体半衰期、注入组成和本底。CaF₂ 的 Fig. 5 为 ²³¹Th 占位代理。

## 相关研究与核验线索

- **晶体与薄膜的适用条件**　比较晶体和薄膜中的辐射读出。受激辐射方案另有布居条件，需单独检验。 [[zhang-2024-thf4-thin-films-solid-state-clocks|Chuankun Zhang（2024）]]、[[tkalya-2011-nuclear-gamma-ray-laser|E. V. Tkalya（2011）]]
