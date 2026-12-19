---
type: source
title: "Kemnitz 等 1984 年的 ⁸²Kr 独立布居和寿命馈入处理"
aliases: [82Kr Kemnitz 1984, 80Se alpha 2n 82Kr]
created: 2026-12-19
updated: 2026-12-20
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

- Covered scope 为首页反应栏和摘要、印刷第 501–504 页寿命段与表 2、图 3–4 周围文字，按原文段落和页眉定位。另以出版商 XML 的表 2 文本核对 5992.3 和 6011.5 keV 行，并检查 2172/2171 keV、1395 keV 和 697–698 keV 的可检索记录。
- Not covered 包括全篇图表、表 2 原始版面、单个弱支的归属及逐态拟合输入。OCR 对上下标、限号和跨列误差有明显损坏。

## Summary

该组通过 ⁸⁰Se(α,2n) 独立布居 ⁸²Kr。出版商 XML 的正文明确描述了 DSA、RD plunger 和脉冲束 γ-r.f. 三种寿命方法，也明确给出侧馈和级联馈入的处理。它支持“这篇旧实验完全忽略馈入”这一解释不成立。当前 XML 中没有可靠识别的 2172/2171 keV 表 2 行，因此这篇论文不能作为 2172 keV 态的直接旧寿命测量，也不能单独量化 2021 年 0.6(1) ps 与历史评价值的差异。

## Key Results

| ID | 原文记录 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| KM84-1 | α 能量 21–27 MeV，报道 38 个能级、23 个平均寿命。作者将两组 8⁺、10⁺、12⁺ 序列解释为质子和中子双准粒子顺排。 | author-interpretation | direct | 第 493 页摘要和反应栏 | single | high |
| KM84-2 | 表 2 的 OCR 可辨出 5992.3、6011.5 keV 行，平均寿命分别为 0.4(1)、0.56(10) ps。3461.5 keV 行的 adopted 值可辨为 150(15) ps。表 2 OCR 没有可靠识别 2172/2171 keV 行，不能把缺行补成寿命。 | experimental-fact | direct-with-boundary | 第 501 页表 2，列头 Mean lifetimes，XML 识别层 | single | medium |
| KM84-3 | 作者为 DSA/RD 分析设定了侧馈时间。XML 可读为约 6 MeV 时 `0.12+0.03 ps`，随激发能每降低 1 MeV 增加 0.03 ps，最高值一段可读为 `0.204:0.03 ps`。损坏的上标、下标和误差符号不在本轮补全。 | experimental-criterion | direct-with-OCR-boundary | 第 503 页以 As side-feeding time 开始的段落 | single | medium |
| KM84-4 | 侧馈强度由强度平衡得到，部分为使能量和自旋依赖平滑而作调整，级联馈入用母态有效寿命处理。 | experimental-criterion | direct | 第 503 页 side-feeding 段落 | single | high |
| KM84-5 | DSA 用 8 个角度以及 23°/157° 与 90° 的前后向谱，RD plunger 用 12–9840 μm 的 12 个飞行距离。作者说明 DSA 线形统计不足以区分合理激发图样变化，只有少数寿命同时由 DSA 和 plunger 得到。 | experimental-method | direct | 第 501–503 页寿命方法段落 | single | high |

## Competing Interpretations and Limitations

第 504–505 页以 1044 keV 线为例讨论长寿命母态的馈入影响。作者明确说，plunger 结果对长寿命馈入和 plunger 距离更敏感，DSA 结果对侧馈和短寿命级联馈入更敏感。改变馈入强度、母态有效寿命和 plunger 距离后，示例拟合可给出明显不同的寿命。这个例子证明馈入模型能够影响寿命，但不是 2172 keV 线的直接分析。2021 年论文把 Kemnitz 的 $6_1^+$ 历史值写为 $4^{+2}_{-1}$ ps，并将差异归因于长寿命 $8_1^+$ 对 1099.3 keV 衰变函数的影响。该比较涉及另一能级，不能移植为 2172 keV 的旧寿命解释。[[rahaman-2026-82kr-negative-parity-octupole]] 第 11 页的转述也不能替代 Kemnitz 原始表格。

## Knowledge Impact and Learning Decision

[[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中以反应道区分数据谱系。5992.3 与 6011.5 keV 旧态可沿 [[rajbanshi-2025-82kr-two-neutron-wobbling]] 第 2–3 页、[[rajbanshi-2024-82kr-antimagnetic-rotation]] 第 3 页分别追踪。对 2172 keV，Kemnitz 只提供独立布居和馈入处理的实验背景，不能提供可直接对齐的旧寿命数值。新研究扩展了支路，跨实验比对仍须保留各自的门与馈入模型。

## Agent Self-Audit Triage

- P0，KM84-2。表 2 OCR 没有可靠的 2172/2171 keV 行。暂不从破损数字恢复任何缺失寿命或 6⁺ 态误差，也未把后文转述记为影印件复核。
- P0，KM84-3/4。旧文显式使用侧馈时间、强度平衡和平滑调整，并以母态有效寿命处理级联馈入。拟合输入和完整表格缺失时，只能确认方法存在，不能量化它对某个 2172 keV 寿命的贡献。
- P1，KM84-5。DSA、RD 和 γ-r.f. 的适用时间区间与谱线选择已核对。当前没有 2172 keV 线的可复现逐态输入。

## Extracted Pages

第 493 页影印件，第 501、503、504 页 XML 正文。
