---
type: source
title: "Tuli 2003 年的 ⁸²Kr 推荐分支与约 2 ps 半衰期来源"
aliases: ["Tuli 2003 A=82","ENSDF.082 200305"]
created: "2026-12-19"
updated: "2026-12-20"
status: active
source_type: evaluated-nuclear-data
reading_depth: read
title_original: "Nuclear Data Sheets for A = 82"
authors: ["J. K. Tuli"]
journal: "Nuclear Data Sheets"
year: 2003
volume: "98"
pages: "209–334"
doi: "10.1006/ndsh.2003.0002"
canonical_source: "doi:10.1006/ndsh.2003.0002"
citation_key: tuli_2003_a82_ensdf
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NNDC 历史发行包 ENSDF.082 第 2954–2955 行的作者、题名和刊载位置，出版商元数据及 Crossref 首项核卷页和 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/history/ensdf.082"
raw_sha256: "7a7b46cf6c894b007e858a5a4a41fb3cb4e96a608493b7612448d9dec30ef256"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/history/manifest.json"
manifest_sha256: bb3a0784820cf59262d6c62c51241a3bf031cffc108d28fd7f0e021832d52bf6
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr","82Br","82Rb"]
tags: ["82kr","ensdf","evaluated-data","branching-ratio","lifetime"]
---

# 约 2 ps 的来历和旧 214.8 keV 支路

## Bibliographic Record

J. K. Tuli，*Nuclear Data Sheets* **98**，209–334（2003）。[NNDC 原始记录](<../../raw/papers/gpt/query/20261219-kr82-2172/history/ensdf.082>)为[历史发行包](<../../raw/papers/gpt/query/20261219-kr82-2172/history/ENSDF_0410_099.zip>)的 ENSDF.082 成员，已逐字节比对。第 2954–2955 行标明 200305，文献截止 2003-01-15。[清单](<../../raw/papers/gpt/query/20261219-kr82-2172/history/manifest.json>)记录发行包、成员和来源。[出版题录](<../../raw/papers/gpt/query/20261219-kr82-2172/ensdf/tuli03.json>)为第一项。

## Scope and Reading Depth

- Covered scope 为 ⁸²Kr 推荐表的 2171.67 态、两个 ⁸²Br 衰变、⁸²Rb 基态衰变和库仑激发的相关记录，行号从 1 开始。
- Not covered 包括其他等质量核、作者的计算工作表和期刊版面。原始固定列数据中的 AP 表示近似。

## Summary

推荐表明确说约 2 ps 来自库仑激发的 $B(E2)$。同一表还将来自 ⁸²Br 的 214.8 keV 和来自 ⁸²Rb 的 696.86 keV 按 1395 线归一到同一母态。后续实验改变了第一项的证据等级。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| 记录 | 原文定位 | 证据和依赖 |
|---|---|---|
| T03-T | 第 3068–3078 行 | $2171.67(3)$ keV，$0^+$，$T_{1/2}\approx2$ ps。第 3071 行指定库仑激发。214.8、696.86、1395.14 三支依次为 9E+1(4)、14.5(6)、100.0(5)，1395 另标约 1.2 W.u.，到基态的 E0 总强度列 0.011(2)。 |
| T03-B | 第 3497、3517、3523–3524、3579–3583 行 | 35.282 h 衰变的两条弱线 0.013(5)、0.014(2)，比值中心为 0.929。评价者提醒其他工作未见这两条线。出处为 [[goswamy-1994-82br-weak-lines]]。 |
| T03-R | 第 3684–3687、3780–3784 行 | 6.13 min 的 ⁸²Br 另列 1395.1，在 ⁸²Rb 基态衰变中 696.86、1395.14 的光子率为 0.51、3.51。后者之比乘 100 得 14.53。见 [[meyer-1983-82kr-spectroscopy]]。 |
| T03-C | 第 4369–4371 行 | 库仑激发的 2172 → 777 支列 $B(E2)=0.005(4)$ e²b²。这个序列的原表和分支输入见 [[brussermann-1985-82kr-coulomb]]。 |

直接核读评价表，对行号、时间单位和取值置信度高。跨反应恢复分支标度属于本库推断，各分表与各自引用的原文为 multiple-dependent。

## Analytical Reconstruction

在 $T_{1/2}=2$ ps 条件下，用旧表强度和 2019 版转换系数，计入 214.8 支给出 1395 支约 1.207 W.u.，把该支设为零的反事实对照给 2.208 W.u.。这说明约 1.2 可能沿用了旧分支组合。评价工作表缺失，无法认定评价者采取了完全相同的算法。

## Knowledge Impact and Learning Decision

[[kibedi-spear-2005-e0-evaluation]] 引用了该版。[[krane-2011-82br-summing]] 重新测量后改报上限。[[tuli-browne-2019-82kr-ensdf]] 将 214.8 的安放标疑，未给推荐强度。旧组合的强度平衡见 [[kr82-2172-lifetime-and-e0]]。

## Agent self-audit triage

P0，T03-T、B、C。旧值限制在 2003 版本内。若把 214.8 当作当前主支，会同时影响 1957 态布居、1395 的绝对 E2 和单极强度。复核时需要同母态分支和完整的 1957 退激清单。

## Extracted Pages

NNDC 历史记录按原始行号定位。第 3072 行的科学计数法按末位误差解析为 90(40)，未将数值 9 当作相对光子强度。

## 2026-12-20 direct row replay

本轮逐行回读了 2003 发行包中的三个相关反应表，而不是只使用 source 页的转录。

- 2171.67(3) keV 的推荐表把 $214.8$、$696.86(15)$ 和 $1395.14(3)$ keV 作为同一 $0^+$ 态的退激分支，表列相对强度为 $90(40)$、$14.5(6)$ 和 $100.0(5)$。该表同时列出约 $2$ ps、约 $1.2$ W.u. 以及 $0.011(2)$ 的 E0 总强度。`T` 注释明确把寿命归于库仑激发的 $B(E2)$，因此约 $2$ ps 不是 ⁸²Br 或 ⁸²Rb 衰变中直接测得的时间。
- 35.282 h 的 ⁸²Br 表在记录说明中写明，Eγ 来自 1983Me08，Iγ 来自 Goswamy 1994。214.8 和 1395.2 keV 两条线带有 `C` 标记，评价者明确记录“未被其他工作看到”，并注明其不确定度由评价者假定。该行不能作为跨实验独立分支平均。
- 6.13 min 的 ⁸²Br 表列出 1180.1 keV 的相对强度 0.129(5)，以及 214.8 和 1395.1 keV 的弱支。它和 35.282 h 表属于不同母态，不能用于直接替换 2172 keV 态的 ⁸²Rb 分支。
- 1.273 min 的 ⁸²Rb 基态衰变表列出 696.86 keV 为 0.51(2)、1395.14 keV 为 3.51(2)，并给出 2172 keV K 转换电子每百次衰变 $1.4(3)\times10^{-5}$。该表的 `TI` 注释说明支化强度由 1985Ze03 的转换电子谱推得，且 1395.14 keV 的相对分支仍采用 1983Me08 的数据。

这些行把“评价推荐值”“原始衰变表列”和“转换电子导出的支化”分开了。2003 版本内部可以重放旧的约 2 ps 和 1395 支，但它本身不能解决 214.8/1395 的真符合求和、峰面积混合或 2021 在束分支冲突。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
