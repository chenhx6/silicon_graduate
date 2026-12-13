---
type: source
title: "Se 783.5 keV 原符合矩阵、排序程序及偏振刻度的来源核验"
title_original: "Detector-pair and calibration provenance for the original 80Se 783.5-keV sort"
aliases: [original Se INGA sort, Se INGASORT records, Se Compton event provenance]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Se 783.5-keV acquisition and calibration provenance audit, 2026-12-13"
year: 2026
citation_key: PADOSeSortProvenance20261213
raw_file: "raw/papers/gpt/query/20261213-pado-se-sort-provenance/manifest.json"
raw_sha256: "82d3bcad018323297d0664eb91e369fb71790ff80b466b62642392f6e099bdb7"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-compton-mask-20261213-source, pado-se-full-bin-20261213-source]
tags: [pado, se80, compton-polarimetry, coincidence, provenance]
---

# Se 783.5 keV 原符合矩阵、排序程序及偏振刻度的来源核验

## Summary

原刊两组矩阵分别描述全部角度的角比伴随、其它探测器的康普顿伴随。原文支持把同环另一 Clover 作为可能的 Compton 伴随，尚未核定该行实际同环选择和入臂有效权。原 INGASORT 文献和数据记录格式能指认真正判定此问题所需的文件。 [来源审计与重放](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/README.md)

## Bibliographic Record

Biswas 等《Physics Letters B》881, 140929 (2026)，正文及唯一刊补。Bhowmik、Muralithar、Singh 的 INGASORT 原件印刷页 422–423。Palit 等《Nuclear Instruments and Methods A》680, 90–96 (2012)，第 4 节。Rahaman 等《Physical Review C》113, 014309 的刻度图及方程。

## Scope and Reading Depth

核 Se 出版正文、SCOAP3 XML、刊补、公开条目记录和原排序程序操作说明。原件取得 111 项响应文件，其中含成功文件、页面、元数据、错误响应及身份不符的条目。保存实得文件而非把有编号的论文或代码当作可得。另用已刊 Kr 的不对称度刻度作原 Se 条件灵敏度试算。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SSP-1 | Se 刊补第 3 页的原角比将 157° 与 90° 各自对全角度伴随；同页的偏振平行、垂直矩阵使用其它探测器作为伴随。两套矩阵缺 783.5 keV 一行的逐对有效掩码及归一字段。 | source-audit | direct original methods and supplement | [刊补原件](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/se-mmc1.pdf#page=3) |
| SSP-2 | INGASORT 422 页记录校准后 `DOALL` 的多重数、能量、时间与击中图及 `DUMP` 列表文件；MARCOS 原件 §4 保通道到晶体映射和外设时间窗。两类原记录可验证同环伴随准入。标量校正和已汇总能谱本身无法恢复原事件标签。 | source-audit | primary tool manuals and matching analysis references | [公开程序原件及真实可得范围](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/README.md) |
| SSP-3 | 若 Se 实际使用常数不对称度刻度 $a=1.02$，保持峰面积不变，条件替换为同采集 Kr 采用的刻度曲线，在原目标能量令 $P$ 从 0.18 变为约 0.20177。变化约为 0.73 个原偏振标准误。该变化只量化刻度实现，不修改原点，也不等同角比增益。 | model-result | direct calibration sensitivity under explicit alternative | [刻度复算](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/calibration-check.json) |

## Competing Interpretations and Limitations

SCOAP3 的 PDF、XML 及唯一刊补均与原归档一致。NNDC 的 Se DOI 条目未挂 XUNDL 数据而 Kr 阳性对照有记录。访问结论只及所核渠道。Saha 学位论文身份和实验反应对应 Zr，与本 Se 原测量不同；同机构的仪器标称不能证明该次分选。实际输入仍保持原刊的两项测量及误差。

## Extracted Pages

[Se 刊补 3–4 页](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/se-mmc1.pdf#page=3) · [INGASORT 422–423 页](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/iuac-ingasort-2001-422.pdf#page=1) · [原刊第 4 页](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/scoap3-se-main.pdf#page=4)
