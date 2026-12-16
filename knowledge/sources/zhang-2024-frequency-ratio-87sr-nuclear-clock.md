---
type: source
title: "Frequency ratio of the 229mTh nuclear isomeric transition and the 87Sr atomic clock"
aliases: ["zhang-2024-frequency-ratio-87sr-nuclear-clock", "Chuankun Zhang 2024 frequency ratio"]
created: 2026-11-07
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
source_type: experiment-article
reading_depth: read
title_original: "Frequency ratio of the 229mTh nuclear isomeric transition and the 87Sr atomic clock"
authors: ["Chuankun Zhang", "Tian Ooi", "Jacob S. Higgins", "Jack F. Doyle", "Lars von der Wense", "Kjeld Beeks", "Adrian Leitner", "Georgy Kazakov", "Peng Li", "Peter G. Thirolf", "Thorsten Schumm", "Jun Ye"]
journal: "Nature"
arxiv: "2406.18719v2"
actual_version: "arXiv v2, frozen by local SHA-256"
year: 2024
volume: "633"
pages: "63--70"
doi: "10.1038/s41586-024-07839-6"
canonical_source: "doi:10.1038/s41586-024-07839-6"
raw_file: "raw/papers/gpt/query/20261107-nuclear-clock/2024_Zhang_Frequency_ratio_of_the_229mTh_nuclear_isomeric_transition_and_the_87Sr_atomic_clock.pdf"
raw_sha256: "157be36ee7fb6658dc1ed52fa5ab02c7e685a36ce5e912b2f2ea799f10a41e72"
archive_required: true
nuclei: ["229th"]
observables: []
methods: []
tags: ["229th", "isomer", "nuclear-clock", "vuv-spectroscopy"]
citation_key: "zhang_2024_frequency-ratio-mth"
---

# Frequency ratio of the 229mTh nuclear isomeric transition and the 87Sr atomic clock

## Bibliographic Record

- **Citation**: Chuankun Zhang, Tian Ooi, Jacob S. Higgins, Jack F. Doyle, Lars von der Wense et al., *Nature* **633**, 63--70 (2024). DOI: `10.1038/s41586-024-07839-6`.
- **Local Raw File**: `raw/papers/gpt/query/20261107-nuclear-clock/2024_Zhang_Frequency_ratio_of_the_229mTh_nuclear_isomeric_transition_and_the_87Sr_atomic_clock.pdf`
- **File SHA-256**: `157be36ee7fb6658dc1ed52fa5ab02c7e685a36ce5e912b2f2ea799f10a41e72`
- **Physical Page Count**: 22 pages.

## Scope and Reading Depth

本地底本为 arXiv:2406.18719v2，PDF 1–10 上段正文，10–12 引文，13–17 Figs. 1–5，18–19 Methods，20–22 致谢与 Extended Data。承接同版旧读段，本次回查正文、方法、图表及关键引文，目视 PDF 15–17。6 页 [[zhang-2024-nature-peer-review-file-nuclear-clock]] 单列附件；Nature 排印版未对读。

## Summary

以 ⁸⁷Sr 为参考锁定 VUV 七次谐波频梳，直接激发 150(1) K 的 ²²⁹Th:CaF₂ 样品并计关光后荧光。

## Key Results

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| Z24-1 | 四条强四极谱线加权消去一阶电四极分裂，得 νₜₕ=2,020,407,384,335(2) kHz。 | author-analysis | direct | 作者稿 PDF 8、17 Fig. 5 | true |
| Z24-2 | 频率比 νₜₕ/νₛᵣ=4.707 072 615 078(5)；原作者将系统误差留待后续评估。 | author-analysis | direct | 作者稿 PDF 8、16–17 Figs. 4–5 | true |
| Z24-3 | 测量并归属五条核四极谱线。Qᵢₛ/Qg=0.57003(1) 的误差为该谱拟合统计误差。采用外部 Qg=3.11(2) eb 得 Vzz=109.1(7) V/Å²。 | author-analysis | model-conditioned | 作者稿 PDF 6–8、16–17 Figs. 4–5 | true |

## Competing Interpretations and Limitations

三种重复频率用于梳齿编号判别；弱第五线按预期编号和一次扫描确认。PDF 5 与 15 Fig. 3a 的 641(4) s 是指数时间常数，换算半衰期约 444(3) s。光谱数据和 ⁸⁷Sr 频率传递是本实验，早期 Tiedau、Elwell 用于估计梳齿候选，Thielking 核矩比仅用于比较。

## Extracted Pages

- [[zhang-2024-frequency-ratio-87sr-nuclear-clock]]
- [[nuclear-clock-isomer-learning-and-transfer-20261107]]

Canonical集合清单：`raw/papers/gpt/query/20261107-nuclear-clock/archive-v1/manifest.json`；父目录的初始获取回执原字节保留。

## 相关研究与核验线索

- **从频率梳到时钟反馈**　频率梳综述提供光源和频率传递的技术背景。闭环时钟工作可用于对照频率比测量与反馈运行的稳定度判据。 [[pupeza-2021-euv-frequency-combs|Ioachim Pupeza（2021）]]、[[toscani-de-col-2026-thorium-229-optical-nuclear-clock-feedback|L. Toscani De Col（2026）]]
