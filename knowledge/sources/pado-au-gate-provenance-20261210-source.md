---
type: source
title: "¹⁸⁷Au 原七门、313 keV 翼窗和公开档案核验"
title_original: "Original 187Au gate and acquisition provenance audit"
aliases: [Au 313 keV wing, Au original gates]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: primary-source-and-repository-snapshot-collection
reading_depth: read
canonical_source: "Guo et al. paper, supplemental gate spectra, campaign documents and NNDC XUNDL"
year: 2026
citation_key: PADOAuGateProvenance20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/au-provenance-20261210/manifest.json"
raw_sha256: "57f87523d33eaf4a2aecd74151174203be6b95c7b5421eb0f239c9d47e245a7b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [guo-2022-low-spin-wobbling-187au, pado-au-finite-gates-20261210-source]
tags: [pado, au187, coincidence, data-provenance]
---

# Au 376 与 462 keV 的原分选档案

## Summary

原文及同组采集档案核实 376 的七门合谱、462 的 313 keV 翼窗和 316+400 合谱。462 的原中心与下侧来自翼窗，合谱提供上侧。已核公开原件无 HIRFL 逐门、逐环净峰或有序探测器对平坦曝光。有限取向门的两套正权回代仍待原分选核证。

## Bibliographic Record

Guo 等，Phys. Lett. B 828, 137010 (2022)，图 3 及刊补图 1。另核对 HIRFL 年报 §3-3、XUNDL `2022GU04` 及独立 AFRODITE 谱。[17 件新增来源与哈希](../../raw/papers/gpt/query/20261210-pado-au-evidence-reopen/manifest.json)

## Scope and Reading Depth

直接读取刊图矢量数据、补充门谱、正式 XUNDL 成员的原条目和同次采集候选目录。重放读数与分支身份。公开附件受限者保留实际访问记录。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AUGP-1 | 462 的两原谱中心角比分别为 0.48、0.42，按印刷端点比较的差异容许零。 | published-observable-identity | direct | Guo 刊补 PDF 第 2 页图 1(h,i)；`numbers.json` |
| AUGP-2 | XUNDL-3 转录两幅比，原记录 38 条 γ 的相对强度栏均空。 | data-provenance | direct | `xundl.187` 行 6462–6559；`xundl-readback.json` |
| AUGP-3 | 316.50 与 464.68 keV 共同母态的竞争路径由独立谱的单门及同时门支持。实际 HIRFL 313 左翼净峰混入份额仍未知。 | experimental-path | bounded-inference | Urban PDF pp. 57–62、68、70；Guo 刊补图 1 |

## Competing Interpretations and Limitations

图像差值未有覆盖率与跨门协方差。另一仪器的真实 400 和 316 门只能核对级联关系，不能直接作为原捕获效率权。公开访问范围不足以消除门权歧义。

## Extracted Pages

[原刊读数、已查馆藏及重放](../../raw/writing/pado/20261201-research/response-profile-study/au-provenance-20261210/README.md)
