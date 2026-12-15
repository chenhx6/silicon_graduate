---
type: source
title: "P–ADO 有限误差下共同取向的异主导配对"
title_original: "Opposing multipolarity fractions under common alignment"
aliases: [PADO chord]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Au 462 keV, 2026-12-15"
year: 2026
citation_key: PADOChord20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/manifest.json"
raw_sha256: "92fb157b08e1446251a135efb9cbdfa92ccf4e9f1018c8363866e390130511bf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [guo-2022-low-spin-wobbling-187au, pado-pencil-20261215-source, pado-real-arcs-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 共同取向的主导多极配对

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/ledger.csv)

## Scope and Reading Depth

原 464 档单次注入及 14 条名义混合线，另查 6 个门候选。核对 [[guo-2022-low-spin-wobbling-187au]] 原刊图 3(b)、补充材料第 1 至 4 页与台账矢量坐标。对应 [[pado-pencil-20261215-source]] 的固定取向退化问题。主域、误差与原几何均保留。

## Summary

以测量标准误为单位检查完整响应椭圆的半轴。把小幅比与大幅比区域分别投影到取向，求两个投影相交的最低残差半径和共同主导份额。用原误差棒矩形另做敏感性复核。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CH-1 | 464 档中 142 档在单位距离下同时允许 M1 和 E2 各占至少 80% 的解释，127 档可共用取向。 | model-result | interval projections and replay | [分组](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/grid.json) · [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/witness.json) |
| CH-2 | 金 462 在对称工作模型中共同主导份额上限约 81.48%，镨 747.3 约 54.93%。14 条线中只有金 462 的双侧 80% 最小半径小于 1。 | model-result | continuous domain inversion | [份额](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/frontier.json) · [半径](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/radius.json) |
| CH-3 | 金 462 单光子模型按原图矩形回读约 [−0.9853,−0.0762]。候选 1 / 1 在等份附近对末位敏感。名义固定角下 −2.98 的最小距离约 1.1748。 | task-inference | Guo Fig. 3(b) and SI pp. 1–4 | [矩形](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/printed.json) · [回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/literature.json) |

## Competing Interpretations and Limitations

单位距离与原图矩形的接受含义不同。门和增益仅为候选。原刊上限含选门信息，强 E2 竞争态不能作为实测确认。共同取向存在不等于生成取向已知。名义校准区间和原 80 档宽度计数保持不变。

## Extracted Pages

[入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/observe.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/figure.png) · [门候选](../../raw/writing/pado/20261201-research/response-profile-study/pado-chord-20261215/gates.json)
