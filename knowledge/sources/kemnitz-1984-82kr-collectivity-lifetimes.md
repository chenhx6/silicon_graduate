---
type: source
title: "Kemnitz 等 1984 年的 ⁸²Kr 独立布居和寿命馈入处理"
aliases: [82Kr Kemnitz 1984, 80Se alpha 2n 82Kr]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: experimental-paper
reading_depth: read
title_original: "Collectivity and the role of two-proton and two-neutron excitations in 82Kr"
authors: ["P. Kemnitz", "P. Ojeda", "J. Döring", "L. Funke", "L. K. Kostov", "H. Rotter", "E. Will", "G. Winter"]
journal: Nuclear Physics A
year: 1984
volume: "425"
pages: "493–520"
doi: "10.1016/0375-9474(84)90021-6"
canonical_source: "https://doi.org/10.1016/0375-9474(84)90021-6"
language: en
citation_key: kemnitz_1984_82kr_collectivity
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "出版商首页图像与 XML 的标题、八名作者、卷页和 DOI。"
raw_file: raw/papers/gpt/query/20261219-kr82-lifetime-lineage/kemnitz-1984-publisher-ocr-text.xml
raw_sha256: 11a3f5c05f39934c299f8d2cfd147c16b68debc6fe690817d57d9d14585cf3a1
first_page_file: raw/papers/gpt/query/20261219-kr82-lifetime-lineage/kemnitz-1984-publisher-first-page.pdf
first_page_sha256: 86843fca9a8022a749dbb49e979ce05433584af72a44d440149ebaa0c08693e7
manifest_file: raw/papers/gpt/query/20261219-kr82-lifetime-lineage/manifest.json
manifest_sha256: e0945ee06d91ef95f02920b9cdf4b1842c21bf5ebf090936b4a6b4f66d1bfc59
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
reaction: "80Se(4He,2n)82Kr"
reactions: ["80Se(4He,2n)82Kr"]
methods: [recoil-distance, Doppler-shift, gamma-timing]
observables: [lifetime, side-feeding, B-E2]
tags: [82kr, side-feeding, two-quasiparticle]
---

# ⁸²Kr 旧寿命测量怎样处理馈入？

## Bibliographic Record

P. Kemnitz 等，*Nuclear Physics A* **425**, 493–520 (1984)。[影印件](../../raw/papers/gpt/query/20261219-kr82-lifetime-lineage/kemnitz-1984-publisher-first-page.pdf)只含第 493 页。[出版商 XML](../../raw/papers/gpt/query/20261219-kr82-lifetime-lineage/kemnitz-1984-publisher-ocr-text.xml)的 originalText 下有 rawtext 正文识别层。

## Scope and Reading Depth

- Covered scope 为首页反应栏和摘要、印刷第 501–504 页寿命段与表 2、图 3–4 周围文字，按原文段落和页眉定位。另以出版商 XML 的表 2 文本核对 5992.3 和 6011.5 keV 行。
- Not covered 包括全篇图表、表 2 原始版面、单个弱支的归属及逐态拟合输入。OCR 对上下标、限号和跨列误差有明显损坏。

## Summary

该组通过 ⁸⁰Se(α,2n) 独立布居 ⁸²Kr。出版商 XML 的正文明确描述了 DSA、RD plunger 和脉冲束 γ-r.f. 三种寿命方法，也明确给出侧馈和级联馈入的处理。它支持“旧结果完全忽略馈入”这一解释不成立，但 XML 缺少完整图表影像，不能量化某一具体能级的馈入修正。

## Key Results

| ID | 原文记录 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| KM84-1 | α 能量 21–27 MeV，报道 38 个能级、23 个平均寿命。作者将两组 8⁺、10⁺、12⁺ 序列解释为质子和中子双准粒子顺排。 | author-interpretation | direct | 第 493 页摘要和反应栏 | single | high |
| KM84-2 | 表 2 末两行在 5992.3、6011.5 keV 处可辨平均寿命 0.4(1)、0.56(10) ps。3461.5 keV 行采用值可辨为 150(15) ps。 | experimental-fact | direct | 第 501 页表 2，列头 Mean lifetimes，XML 识别层 | single | medium |
| KM84-3 | 作者在约 6 MeV 取侧馈时间中心值 0.12 ps，激发能每降 1 MeV 增加 0.03 ps。由强度平衡求侧馈，部分作平滑调整，以母态有效寿命计级联馈入。 | experimental-criterion | direct | 第 503 页以 As side-feeding time 开始的段落 | single | high |

## Competing Interpretations and Limitations

第 504 页以 1044 keV 线为例讨论长寿命母态的馈入影响。旧文的 2919.5 keV 行误差上下标已损坏。[[rahaman-2026-82kr-negative-parity-octupole]] 第 11 页转述该旧值为 $4^{+2}_{-1}$ ps，并与新测 0.7(1) ps 比较。引用前一数值时须标为后文转述。该页还认为 DB1 的 8⁻ 和 DB2 的 9⁻ 在旧分析中没有纳入相关馈入。KM84-3 只证明旧方法总体处理了馈入，这两个态的具体输入仍需旧谱、原始拟合表或清晰版面核实。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中以反应道区分数据谱系。5992.3 与 6011.5 keV 旧态可沿 [[rajbanshi-2025-82kr-two-neutron-wobbling]] 第 2–3 页、[[rajbanshi-2024-82kr-antimagnetic-rotation]] 第 3 页分别追踪。新研究扩展了支路，跨实验比对保留各自的门与馈入模型。

## Agent Self-Audit Triage

- P0，KM84-2。暂不从破损数字恢复 6⁺ 态的误差，未把后文转述记为影印件复核。
- P1，KM84-3。旧文以有效寿命和平滑侧馈处理，新旧布居不同。拟合输入缺失时，无法量化每种馈入对寿命差的贡献。

## Extracted Pages

第 493 页影印件，第 501、503、504 页 XML 正文。
