---
type: source
title: "Hauschild1996：133Ce三轴带、组态候选与缺失link"
aliases: [Hauschild 1996 133Ce triaxial bands, 133Ce PRC54 613]
created: 2026-10-27
updated: "2026-11-07"
status: ai-draft
review_status: unreviewed
source_type: experimental-paper-with-model-comparison
reading_depth: deep-read
title_original: Triaxial bands in 133Ce
authors: [K. Hauschild, R. Wadsworth, R. M. Clark, I. M. Hibbert, P. Fallon, A. O. Macchiavelli, D. B. Fossan, H. Schnare, I. Thorslund, P. J. Nolan, A. T. Semple, L. Walker]
year: 1996
journal: Physical Review C
volume: 54
pages: 613–619
doi: 10.1103/PhysRevC.54.613
canonical_source: https://doi.org/10.1103/PhysRevC.54.613
citation_key: "hauschild_1996_133ce-triaxial-bands"
raw_file: "raw/papers/1996_Hauschild_133Ce_triaxial_bands.pdf"
raw_sha256: 560215bbff5898a3e304f4219f35f628b3a4bd03c87ed1745dc25ae147162872
raw_storage_status: "archived-local"
actual_body_file: tmp/day24-ce133-independent-primary-079/1996Ha20-aps.pdf
nuclei: [133Ce]
reactions: [116Cd-22Ne-5n-133Ce]
experiments: [gammasphere-133Ce-triaxial-bands-1996]
models: [triaxial-rotor, cranked-shell, signature-partner]
methods: [gamma-gamma-coincidence, DCO, alignment, dynamic-moment]
observables: [band-energy, alignment, J2, relative-intensity]
tags: [133Ce-analysis-blueprint, high-spin-configuration, missing-link]
archive_required: true
---

# 三轴带和组态候选清楚，缺失link也清楚


## Local archive reconciliation — 2026-11-07

Recovered/located original bytes at `raw/papers/1996_Hauschild_133Ce_triaxial_bands.pdf`; SHA-256 matches the previously recorded identity. Recovery manifest: `raw/reports/gpt/20261107-local-literature-recovery/manifest.json`. Local recovery time: 2026-11-07T06:49:26.680862+00:00. Earlier statements that raw was an unfilled slot describe the historical acquisition stage; the current frontmatter records the completed local archive. Reading scope, version attribution, claims and citation key are unchanged. The main-file recovery does not certify every supplementary artifact is present.

## Bibliographic Record

K. Hauschild等，*Physical Review C*54(1996)613–619，DOI10.1103/PhysRevC.54.613；079取得APS正式7页、229413bytes、SHA见frontmatter。

## Scope and Reading Depth

079完整读7页正文与Figs1–9（原文无独立编号数据表）；未运行作者模型/producer，SI入口未识别。

## Summary

1996 Hauschild 原件复用1995同一Gammasphere数据集，报告133Ce六条新约100keV序列及三条SD带，提供能级间距、alignment 和构型候选；DCO/低能 linking 不足，所有构型和自旋范围保持 tentative。它补充 1995 SD 谱学和 1998 DSAM 寿命，不替代两者的观测合同。

## Key Results

全部 claims needs_review:true。

| ID | 陈述 | locator | boundary | claim_kind | evidence_level |
|---|---|---|---| --- | --- |
| HA96-D24-001 | `116Cd(22Ne,5n)` 120MeV、早期Gammasphere31大HPGe、约1.5×10^9 fold>3事件，识别6条新约100keV间距序列、已知带1和3条SD带。 | PDF1–3/613–615 Figs1–3 | 相对群体与能级观测，不给绝对截面 | experimental-fact | direct |
| HA96-D24-002 | 带1约10%、带2/4约2/1.5%、带3/5/6/7各约0.5%相对133Ce布居；DCO统计不足，ΔI2 stretched-E2为假设。 | PDF2–3 | multipolarity未独立闭合 | experimental-fact | direct |
| HA96-D24-003 | 缺SD/低带link，Band1可能同质异能带头；高spin Jπ/带头需要假设，不能把能级排列直接给现代配置。 | PDF3–4 | linking transitions缺失 | author-interpretation | direct |
| HA96-D24-004 | tentative configs：Band1 νh11^3；Band2/4 νh11^3πh11^2；Band3/5加πg7^2；Band6跨越后为7qp，Band7为5qp variants。 | PDF4–6/Figs5–9 | author/model interpretation，不是直接3qp观测 | author-interpretation | direct |
| HA96-D24-005 | alignment/Harris/γ≈−30或−80参数依赖假设的bandhead spin/K；邻核比较为作者约束。 | PDF4–6 | 不迁WK22实际输入 | author-interpretation | direct |

## Competing Interpretations and Limitations

Printed pp. 614–615 report 832, 847, 934 and 1177 keV lines in coincidence with Band 1 and the low-lying \(h_{11/2}\) band B1. The authors leave their positions unresolved. The prior angular ratio \(I(136^\circ,57^\circ)/I(57^\circ,136^\circ)\) for Band 1 comes from Ref. [7]. Their own spectra did not support a new DCO analysis because of the \(90^\circ\) statistics. The assignment of the other new bands as stretched-E2 sequences inherits that assumption.

116Cd(22Ne,5n)与Joss1998的100Mo(36S,xn)实验独立，但本篇与1995Ha34复用同一116Cd+22Ne/早期Gammasphere campaign；1996明确说新增六条序列是在[11]已报告三条SD带之上，1995原文也说明三条SD带来自同一数据。因此1996是新增带和重分析扩展，不是第二份独立事件票（1996正文 lines 55–67、84–110；1995正文 lines 97–133）。作者/模型谱系也有重叠。本文没有τ、Qt、absolute B、低能link或完整DCO；不能把组态候选升级为高spin三qp事实、静态γ或手征伙伴证据。1991Pa04仍是明确正文获取缺口。

## Extracted Pages

- [[133ce-thesis-analysis-blueprint]]
- [[hauschild-1995-133ce-superdeformed-bands]]
- [[joss-1998-133ce-triaxial-band-lifetimes]]


Day24 1996 primary link: [[hauschild-1996-133ce-triaxial-bands]]
