---
type: source
title: "P–ADO 指定幅比交点与有限读数反演"
title_original: "P–ADO intersections and rounded observations"
aliases: [PADO display cells]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Rounded data, 2026-12-15"
year: 2026
citation_key: PADOPrint20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/manifest.json"
raw_sha256: "32ff30c3439860577a589b17aac4813a4480450acddec663a02c75217111e0af"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-integer-centres-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 指定幅比交点与有限读数反演

## Bibliographic Record

[研究附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/README.md) · [实测表](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/lines.md) · [程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/observe.py)

## Scope and Reading Depth

沿用 [[pado-alignment-20261215-source]] 的 464 档单次注入和 14 条名义混合线，另构造指定幅比交点。高斯取向比 0 至 1，幅比角绝对值至多 89 度，原标准误独立正态。

## Summary

同一显示点可能因舍入失去精确原像，也可能在全精度下已有严格双解。前者按舍入矩形恢复可能中心，后者须保留两支。将读数矩形与误差椭圆的和分解为两条矩形和四个椭圆，作保守联合域投影。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PC-1 | 5 到 4、125 度对 90 度，幅比 −1、+5 分别配取向比 0.656758 和 0.198323 时有严格交点，附近两支共存。 | mathematical-result | interval inclusion | [首项](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/certificates.json) · [回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/replay.json) |
| PC-2 | 两位显示有 45/464 档无精确原像，计入舍入格后 1392 个显示情景的内包均含生成幅比。 | model-result | interval projection | [账本](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/ledger.csv) · [检查](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/audit.py) |
| PC-3 | 两位情景中 8/14 条同时定号和判占优。硒 1294.0 keV 的联合投影上端从圆形外包的 1.0174 收至 0.9701。 | model-result | joint projection | [实测表](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/lines.md) · [内外包](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/rounded.json) |

## Competing Interpretations and Limitations

取向交点是模型存在性证据，不是原实测真值。统一两位情景不代表逐篇原文精度。联合投影可能过覆盖，不能替代 [[pado-neutral-20261215-source]] 的一维名义段。单次宽度仍为 77/464。待检验一维校准法在整个显示格上的并集。

## Extracted Pages

[交点与负五分支](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/figure.png) · [全局拟合核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-print-20261215/support.json)
