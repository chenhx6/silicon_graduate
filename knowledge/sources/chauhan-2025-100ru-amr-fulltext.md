---
type: source
title: "Chauhan 等 2025 年 ¹⁰⁰Ru 反磁转动理论的全文边界"
aliases: [Chauhan 2025 100Ru AMR full text]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article-theoretical
reading_depth: read
title_original: "Study of possible antimagnetic rotation in 100Ru"
authors: ["Pooja Chauhan", "S. Sihotra", "Renu Joshi", "Dalip Singh Verma", "R. P. Singh", "R. Palit", "D. Mehta"]
journal: "Nuclear Physics A"
year: 2025
volume: 1055
pages: "123016"
doi: "10.1016/j.nuclphysa.2025.123016"
canonical_source: "doi:10.1016/j.nuclphysa.2025.123016"
citation_key: chauhan_2025_100ru_amr_fulltext
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "Elsevier publisher full PDF/XML coredata and Crossref DOI."
raw_file: raw/papers/gpt/query/20261219-ru100-amr/ru100-amr.pdf
raw_sha256: 4504edc1c6914a4fd334ea1dfc906b3bec1786b56f6851756ec10544cf2c2949
manifest_file: raw/papers/gpt/query/20261219-ru100-amr/manifest.json
manifest_sha256: 4f357be6f4bdb835c59721fcb146b97f994d0730a305bf402e991b746f523a3c
raw_storage_status: archived-local
archive_required: true
nuclei: [100Ru]
models: [semiclassical-particle-rotor-model]
observables: [dynamic-moment-of-inertia, B-E2, spin-frequency]
methods: [SCM]
tags: [100ru, antimagnetic-rotation, theory, B-E2, shears]
---

# ¹⁰⁰Ru 2025 AMR 全文到底提供了什么实验约束？

## Summary

该论文是 SCM 理论研究，使用实验能级和动态转动惯量作比较，计算 `B(E2)` 随自旋的下降及 `J(2)/B(E2)` 上升。正文的 Data availability 明确写出本研究没有使用数据。它不能提供新的寿命、绝对 `B(E2)` 或独立实验 AMR 证据。

## Bibliographic Record

P. Chauhan 等，*Nuclear Physics A* **1055**, 123016 (2025)。完整出版 PDF 和 Elsevier XML 已归档在 `raw/papers/gpt/query/20261219-ru100-amr/`。

## Scope and Reading Depth

Covered scope 为出版全文单页、摘要、SCM 公式、100Ru 正宇称带的能级/频率比较、计算 `B(E2)` 和剪刀几何。未覆盖作者计算源码和输入能级数据的独立重建。

## Key Results

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| RU100-1 | model-result | direct | Abstract and SCM results | Calculated `B(E2)` decreases with spin and calculated `J(2)/B(E2)` rises. |
| RU100-2 | model-result | direct | SCM Eq. (6), Fig. 5–6 | Configuration `pi(g9/2)^-2 ⊗ nu[h11/2^2(g7/2)^2]` is used to reproduce the high-spin spin-frequency behavior. |
| RU100-3 | evidence-boundary | direct | Data availability and conclusion | No experimental data were used in this paper, and experimental B(E2) from lifetime measurements is explicitly required to confirm the prediction. |

## Competing Interpretations and Limitations

The same decreasing calculated B(E2) and rising J(2)/B(E2) can resemble smooth termination. The SCM calculation does not supply the missing DSAM lifetimes or absolute transition rates. The paper's `possible AMR` conclusion remains a model prediction pending the 100Ru experimental lifetime data already documented in [[karmakar-2024-100ru-enhanced-e1-lifetimes]].

## Knowledge Impact and Learning Decision

[[karmakar-2024-100ru-enhanced-e1-lifetimes]] provides the absolute E1 and lifetime experiment. This full theory paper does not add independent data, but it sharpens the distinction between a calculated AMR pattern and an experimentally verified AMR band. The source should not be counted as a second experiment.

## Extracted Pages

Publisher PDF front page and full text returned by Elsevier API. Key statements are in the abstract, Introduction and SCM results, with Eq. (6) and Figs. 4–6.
