---
type: source
title: "NNDC 2006：¹³¹Xe Adopted Levels and Gammas 评估表"
aliases: [131Xe ENSDF adopted, NNDC 131Xe adopted, 131Xe 794.6 evaluation]
created: "2026-12-20"
updated: "2026-12-20"
status: active
source_type: evaluated-nuclear-data
reading_depth: read
title_original: "131Xe Adopted Levels, Gammas"
authors: ["J. K. Tuli", "E. Browne"]
journal: "Nuclear Data Sheets"
year: 2006
volume: "107"
pages: "2715–2930"
doi: "10.1016/j.nds.2006.10.001"
canonical_source: "https://www.nndc.bnl.gov/ensnds/131/Xe/adopted.pdf"
citation_key: nndc_2006_131xe_adopted
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NNDC official adopted PDF header and source-page identity, cross-checked with DOI."
raw_file: "raw/papers/gpt/query/20261220-131xe-ensdf/131xe-adopted.pdf"
raw_sha256: "109065deffd9d0ba6ffb1f53b01562c1370b87e7961d3c0e0bb28b5dcdb5e301"
manifest_file: "raw/papers/gpt/query/20261220-131xe-ensdf/manifest.json"
manifest_sha256: "4fad5148dd0bb1ef192d9e4112cc85618f0bdf6a57cc0338aafd6d2f139b0064"
raw_storage_status: archived-local
archive_required: true
nuclei: [131Xe]
methods: [evaluated nuclear data, angular distribution, linear polarization, internal conversion]
observables: [level-energy, spin-parity, gamma intensity, multipolarity, mixing ratio, conversion coefficient]
tags: [131xe, ensdf, adopted-levels, conversion-electron, parity, evaluation]
---

# 官方评价如何记录 ¹³¹Xe 的 794.6 keV 版本？

## Summary

NNDC 官方 adopted PDF 将 1600.6 keV 态列为 (17/2^-)，并把 794.6 keV 跃迁列为 (17/2^-	o15/2^-)、M1,E2。该评估记录与 Lönnroth 1983 的原始 M1/负宇称路径一致，形成了独立的评价谱系控制。它属于评价表，不替代 Lönnroth 原始转换电子和角分布表，也不能消除 Banik 2020 的 E1/正宇称版本。

## Bibliographic Record

NNDC *131Xe Adopted Levels, Gammas*，2006 年 A=131 评价副本，DOI `10.1016/j.nds.2006.10.001`。[本地归档原件](../../raw/papers/gpt/query/20261220-131xe-ensdf/131xe-adopted.pdf)和[归档清单](../../raw/papers/gpt/query/20261220-131xe-ensdf/manifest.json)已核对。

## Scope and Reading Depth

本轮逐页回读 131Xe 低能和高自旋能级表、γ 表以及 footnote 语义，重点为打印 PDF 第 2–4 页的 1600.6/794.6 行、来源符号、(J^pi) 注释和多极性列。

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| ENS31-1 | evaluated-data | direct | PDF p.2, levels table |
| ENS31-2 | evaluated-data | direct | PDF p.3, gamma table |
| ENS31-3 | evaluation-criterion | direct | PDF p.2 footnotes and comments |

- PDF p.2 将 1600.6(3) keV 列为 (17/2^-)，注释写明其通过 (Delta J=1) M1,E2 γ 跃迁连接到 15/2−。
- PDF p.4 γ 表将 794.6(2) keV 列为强度 100，母态 1600.6 keV (17/2^-)，末态 805.93 keV (15/2^-)，多极性 M1,E2。
- 评价表的 `#` 注释说明相关自旋宇称来自 (gamma(	heta))、(alpha(K)_{mathrm{exp}}) 和衰变模式的综合判断。
- 该 PDF 没有把 2020 Banik E1/17/2+ 版本纳入同一评估行，不能由此推断后来的版本冲突已经被正式修订解决。

## Relation to the primary 1983 source

评价表的 M1,E2 行与 Lönnroth 1983 Table IV 的 M1、(A_2/A_0)、(A_4/A_0) 和 (alpha_K) 记录相容。评价表可以确认负宇称/M1,E2 路径进入官方 adopted 谱系，但没有给出独立转换电子计数，也没有提供新的实验协方差。

## Competing Interpretations and Limitations

ENSDF adopted 表是评价层汇合物。它可能继承早期来源的能量、强度、角分布和转换系数，重复列出同一实验不能增加独立性。它也没有解释 2020 版本为何把同一约 795 keV 线用于 E1/17/2+。因此它提高负宇称/M1,E2 版本的来源稳定性，但不能单独完成宇称裁决。

2026-12-20 的 NNDC A=131 ENSDF index 仍将 131Xe adopted levels/gammas 数据集标为 2006-12，未发现新的 2020/2023 ¹³¹Xe adopted 评价条目。这个索引状态支持“公开评价层尚未吸收后续版本冲突”的访问判断，不能被解读为后续私人修订不存在。

## Knowledge Impact and Learning Decision

`supports`: 794.6 keV 的负宇称/M1,E2 版本在官方 adopted 表中已有明确记录，且与 Lönnroth 原始表一致。

`limits`: 评价表不是新的测量，不能与 Lönnroth、Banik 或 Chakraborty 作为独立实验相加，也没有关闭 2020–2023 版本冲突。

## Extracted Pages

PDF p.2 的 levels table 和 footnotes，PDF p.4 的 794.6 keV γ 行。
