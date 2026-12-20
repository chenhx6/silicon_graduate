---
type: source
title: "Palit 等 2012：Digital INGA 的高速数字数据采集与 MARCOS 事件构建"
aliases: [Palit 2012 Digital INGA DAQ, MARCOS INGA, TIFR digital DAQ]
created: "2026-12-20"
updated: "2026-12-20"
status: active
source_type: journal-article-instrumentation
reading_depth: read
title_original: "A high speed digital data acquisition system for the Indian National Gamma Array at Tata Institute of Fundamental Research"
authors: ["R. Palit", "S. Saha", "J. Sethi", "T. Trivedi", "S. Sharma", "B. S. Naidu", "S. Jadhav", "R. Donthi", "P. B. Chavan", "H. Tan", "W. Hennig"]
journal: "Nuclear Instruments and Methods in Physics Research A"
year: 2012
volume: "680"
pages: "90–96"
doi: "10.1016/j.nima.2012.03.046"
canonical_source: "https://doi.org/10.1016/j.nima.2012.03.046"
citation_key: palit_2012_digital_inga_daq
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF 首页题名、作者、卷页、DOI 与归档 manifest 一致。"
raw_file: "raw/papers/gpt/query/20261208-pado-coupling-agent-experiment/palit-2012-tifr-inga-digital-daq.pdf"
raw_sha256: "c5c5811e5e36bf2ead8b75b01727d2dc950a14f9ad08c45ccefb1da9c3b723dd"
manifest_file: "raw/papers/gpt/query/20261208-pado-coupling-agent-experiment/manifest.json"
manifest_sha256: "180f30d4aeeae9cceb3989614b190245966dd1c9c60d9b6f5b0c3a79145f3dfb"
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
experiments: [Digital INGA, TIFR BARC-Pelletron]
methods: [digital DAQ, MARCOS event building, HPGe Clover, Compton suppression, add-back, timing]
observables: [energy resolution, timing, coincidence window, veto, multiplicity, efficiency]
tags: [inga, digital-daq, marcos, response, add-back, coincidence, 82kr]
---

# MARCOS 和数字时间窗如何进入 ⁸²Kr 门谱？

## Summary

这篇仪器原始论文给出 Digital INGA 的实际事件构建链。它直接记录 96 个 HPGe 通道、Pixie-16 数字化、12-bit 100 MHz 采样、模块时钟同步、48-bit 时间戳、MARCOS 事件排序、prompt/random/delayed 时间差结构、BGO veto、add-back 和高计数率性能。它是同台装置的原始 DAQ 方法证据，不能当作 ⁸²Kr TW2/QB2 的第二次物理测量。

## Bibliographic Record

R. Palit 等，*Nuclear Instruments and Methods in Physics Research A* **680**, 90–96（2012）。[归档原件](../../raw/papers/gpt/query/20261208-pado-coupling-agent-experiment/palit-2012-tifr-inga-digital-daq.pdf)和[清单](../../raw/papers/gpt/query/20261208-pado-coupling-agent-experiment/manifest.json)已核对。

## Scope and Reading Depth

本轮核读印刷 pp.91–95，覆盖 Clover/BGO 结构、数字 DAQ 配置、触发与 veto、时间戳事件构建、MARCOS 排序、add-back、Compton suppression、能量分辨率和时间性能。其余未来应用只作背景。

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| DAQ12-1 | experimental-method | direct | printed p.91, §§2–3 |
| DAQ12-2 | experimental-method | direct | printed p.92, §4 |
| DAQ12-3 | experimental-method | direct | printed p.92, §5.1 |
| DAQ12-4 | experimental-method | direct | printed pp.92–94, §5.2 |

- 24 台 Compton-suppressed Clover 分布在 90°、23°、40°、65°、115°、140° 和 157°，探测器距靶约 25 cm，约 1 MeV 处总峰效率约 5%。
- 六个 Pixie-16 模块处理 96 个 HPGe 晶体通道。数字化使用 12-bit、100 MHz FADC，模块通过 PXI 背板进行触发和 multiplicity 计算。
- BGO 信号经 TFA、CFD 和 LVDS 送入 Pixie-16 作为 Clover veto。论文报告约 100 ns 的 BGO CFD 信号和约 40 keV 的阈值设置，具体实验仍需以实际 run 配置为准。
- 各模块同步时钟，事件头保存 48-bit、100 MHz 时间戳和事件号。MARCOS 将多模块流按时间戳和晶体映射合并为 γ–γ 事件。
- 时间差谱中可区分 prompt、random 和 delayed 成分。MARCOS 能通过外部时间窗生成 prompt–prompt 与 prompt–delayed 相关谱。
- 60Co 测试中，典型晶体 1332 keV 分辨率约为 0.16%，add-back 后约为 0.18%。add-back 峰计数约为单晶对应值的 1.44 倍。高计数率下分辨率变化和 BGO suppression 也被单独测试。

## 对 TW2 的直接方法增益

这篇原始 DAQ 论文把 1269/1271 keV 的门响应问题具体化。若要重建 TW2 的邻线混合，至少需要知道：

- MARCOS 使用的 prompt、random 和 delayed 时间窗
- 事件按单晶还是 Clover add-back 构建
- BGO veto 是否作用于目标线和门线
- 157°/90° DCO 的交换谱是否来自同一时间窗和同一事件样本
- 近能峰的随机符合与 add-back 贡献如何进入局部峰拟合

论文给出的时间戳和事件构建能力可以支持这些变量进入响应合同，但原文没有提供 2025 ⁸²Kr 运行的具体配置、门宽、随机窗或逐门计数。

## 对 QB2 的直接方法增益

QB2 的四条高能上馈线、1662.4 keV 线形和 GTT/GTB 比较需要区分事件构建层与物理线形层。该论文支持以下记录要求：

- 保存模块同步和时间差门定义
- 区分 BGO veto 前后的效率与峰到总比
- 逐线记录 Clover add-back 规则
- 以同一事件构建合同处理五个角度的 DSAM 谱
- 记录 prompt、random 和 delayed 投影的独立净峰

它没有提供 2024 QB2 的 LINESHAPE 输入、原始谱、逐门事件数或 sidefeeding profile，因此仍不能补足 16⁺独立寿命。

## Competing Interpretations and Limitations

时间差谱中的 prompt、random 和 delayed 成分能说明事件构建具有区分能力，但不能证明 2025 ⁸²Kr 论文实际使用了哪一组时间窗。典型分辨率和 add-back 测试也不能替代 1269/1271 keV 局部峰的实际响应。

## Extracted Pages

印刷 pp.91–95，重点为 §§2–5.2、Fig.1–3。
