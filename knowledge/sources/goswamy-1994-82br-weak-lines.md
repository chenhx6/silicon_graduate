---
type: source
title: "Goswamy 等 1994 年对 ⁸²Br 衰变 215 与 1395 keV 弱线的配态"
aliases: ["1994Go12","82Br coincidence 214.8"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: journal-article
reading_depth: skimmed
title_original: "Study of 82Br decay"
authors: ["J. Goswamy","A. Sharma","D. Mehta","B. Chand","N. Singh","P. N. Trehan"]
journal: "Applied Radiation and Isotopes"
year: 1994
volume: "45"
issue: "3"
pages: "309–315"
doi: "10.1016/0969-8043(94)90044-2"
canonical_source: "doi:10.1016/0969-8043(94)90044-2"
citation_key: goswamy_1994_82br_decay
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "期刊第 309 页与出版商 XML 交叉核对题名、作者、卷期、页码、DOI，NNDC 历史发行包第 225 行给出 1994GO12。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.xml"
raw_sha256: "87938696ffe54bf43a64d5a1b4355701261cc53aae642afab0a01504adcc032e"
first_page_file: "raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.pdf"
first_page_sha256: "64875b3ff00c80a91f9b8bce47ca2af60f77fdc78c26d3e807577bf8e80c1ecc"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/history/manifest.json"
manifest_sha256: bb3a0784820cf59262d6c62c51241a3bf031cffc108d28fd7f0e021832d52bf6
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr","82Br"]
methods: ["gamma-gamma coincidence","conversion-electron spectroscopy"]
observables: ["gamma-ray intensity"]
tags: ["82kr","82br","weak-branch","summing","gamma-coincidence"]
---

# 776.5 keV 符合对 215 与 1395 的安放约束有多强？

## Bibliographic Record

J. Goswamy 等，*Applied Radiation and Isotopes* **45**，309–315（1994）。[原刊首页](<../../raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.pdf>)、[出版商文字](<../../raw/papers/gpt/query/20261219-kr82-2172/history/goswamy.xml>)与[清单](<../../raw/papers/gpt/query/20261219-kr82-2172/history/manifest.json>)。本篇处理 ⁸²Br 衰变的子核布居。

## Scope and Reading Depth

- Covered scope 为第 309 页摘要和实验、§§2.1–2.2、表 1 强度列、§3.3.1 和图 2–3 的正文说明。另核 [[krane-2011-82br-summing]] 表 2 的旧值及 [[tuli-2003-82kr-ensdf]] 第 3523、3582–3583 行。
- Not covered 包括图 2–3 的原版谱图、门宽和净峰拟合。出版商 PDF 仅第 309 页。OCR 表列使用能量和两份转录交叉定位。

## Summary

Goswamy 等将 214.8 与 1395.2 keV 两条弱线放在 2172 态下方。实测支持来自两台探测器和 776.5 符合。原文对 215 经 1180 的路径用括号表示中间线。要确认三步级联，仍需核对 215 与 1180 的直接符合。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


- G94-I，experimental-fact，direct，single。§2.1 和表 1 给出两台同轴 HPGe 在 1332 keV 的分辨率 1.8 keV。按 776.5 取 100，214.8 和 1395.2 的强度为 0.013(5)、0.014(2)，中心比 0.929。表列求和修正引起的误差项小于 1%，这与峰中求和事件的比例是两个量。
- G94-G，experimental-criterion。§2.2 给符合装置为 90、96 cm³ 两台 HPGe，源距均为 13.5 cm，⁶⁰Co 标定时间分辨为 7 ns。作者对不同角度的谱作随机和康普顿修正。§3.3.1 称两线与 776.5 符合，在 554、619、698、1044 门下未见。§2.2 所列角关联门中缺 619，待查独立分选记录。
- G94-P，author-interpretation。作者据此提出 $1395\to776$ 与 $215\to(1180)\to776$，将 2172 纳入此母核衰变纲图。原谱缺失使安放置信度受限。该结论与 ⁸²Kr 中是否存在对应能级是不同问题。

## Competing Interpretations and Limitations

[[krane-2011-82br-summing]] 的变距离实验对 1395 给出更低上限，并指出 619 与 776 的同晶求和。理想真符合中，已在一个晶体全能沉积的 776 光子，不能在另一台探测器再给出相同的全能门。因而这个机制能影响单谱，对 G94-G 还须检查随机、混门、散射和其他级联。特别是 $214.8+1180.2=1395.0$ keV，若这对光子共同沉积，下游 776 仍能入门。该路径以 214.8 真实存在为前提。以上为本库的可检验反例。

## Knowledge Impact and Learning Decision

[[kr82-2172-lifetime-and-e0]] 用 ⁸²Rb 衰变中同一末态的强度平衡限制 G94-P。相同 0⁺ 态的本征分支应与产生方式相容。最应重查的是 214.8 的安放和峰面积，保留 1994 的符合陈述作为反证。

## Agent self-audit triage

P0，G94-I、G、P。原表强度的交叉转录可信，绝对安放置信度低。复查 776 门中的 1395 净面积随源距的变化，以及 1180 和 1957 两门内的 215 分量。缺逐门灵敏度时不把未见峰记为零。

## Extracted Pages

按 XML 中 §3.3.1 的 2172 keV 小节定位。表 1 所引旧值和本文列须分开。
