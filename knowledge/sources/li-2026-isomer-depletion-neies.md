---
type: source
title: "Li 等 2026：非弹性电子散射诱发异能态耗散的理论研究"
aliases: [Li 2026 NEIES isomer depletion]
created: 2026-11-08
updated: 2026-11-08
status: ai-draft
review_status: unreviewed
source_type: theory-article
reading_depth: skimmed
title_original: "Isomer depletion via nuclear excitation by inelastic electron scattering"
authors: [Ziwen Li, Jingyan Zhao, Xuyang Pu, Yuanbin Wu]
journal: Physical Review C
year: 2026
volume: "113"
pages: "044329"
doi: "10.1103/slrl-9yfr"
arxiv: "2605.05783v1"
citation_key: "li_2026_isomer-depletion-excitation"
canonical_source: "doi:10.1103/slrl-9yfr"
raw_file: "raw/papers/gpt/query/20261108-r3-g55-neec-evidence/li-2026-isomer-depletion-inelastic-electron-scattering-93mmo.pdf"
raw_sha256: "a9f26f8ae3e621e0f8c65688ec54f018044777306165c554d71ffb9a59ef4924"
archive_required: true
nuclei: [93mo, 152eu, 178hf]
tags: [doctoral-foundations, neies, isomer-depletion, electron-scattering]
---

# 连续态到连续态：与 NEEC 不同的电子激发通道

## Bibliographic Record

官方arXiv API给PRC113,044329及DOI `10.1103/slrl-9yfr`；
书目核验材料在R3 bibliography-audit集合。撤回G55所写044607，
保留其原始工作稿作为错误记录。本地实际为11页v1，不冒充期刊排版全文。

## Scope and Reading Depth

G55研学；总控回读PDF1–2、4–5。
覆盖机制、Dirac distorted-wave Born近似、连续态初末电子和参数扫描；
未重算截面，未逐核核所有gateway分支输入。

## Summary

作者理论研究连续态电子散射激发及异能态耗散，分析能量、多极和原子屏蔽；不是NEEC实验确证。

## Key Results

| claim | claim_kind | evidence_level | locator | boundary |
|---|---|---|---|---|
| 研究NEIES的异能态耗散用途 | theoretical-study | located-original | PDF1–2, Secs.I–II | 不是NEEC实验确证 |
| 初末电子均在连续谱，核激发使出射电子损失能量 | model-definition | located-original | PDF2, Eqs.(1)–(9) | 不需捕获到空穴，不等于无阈值 |
| 参数扫描令不同多极B统一为1 W.u.以比较趋势 | declared-model-input | located-original | PDF4, Eq.(14), Figs.1–2 | 不是这些虚构参数组合均对应已知核 |
| 截面对核电荷、能量、多极与电子屏蔽的依赖不同 | model-calculation | located-original | PDF4–5 | 不从图中一个区间给所有NEIES通道普适截面 |

## Competing Interpretations and Limitations

激发截面、经gateway向下分支和可探测净耗散是不同量。
本文没有重现2018停止靶的实际事件或解决所有背景归因。

## Extracted Pages

- [[mo93-neec-evidence-and-depletion-transfer-20261107]]


## 2026-11-22 — 十一页散射理论稿复核

PDF 1–3 给出连续态散射模型；PDF 4–6 扫描比较用的多极强度统一取 1 W.u.。PDF 7 Fig. 4(a) 的 93Mo 能级图来自文献 [69]，PDF 8 的 Fig. 4 讨论采用文献 [70] 的 E2 强度 3.5 W.u.，用于中性与全剥离计算。PDF 9 从评价数据估计级联分支。这个过程把输入能级、计算得到的激发截面和后续分支连起来，未新增机制识别或探测器计数。
