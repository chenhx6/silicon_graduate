---
type: source
title: "P–ADO 单次注入的取向端点误差带"
title_original: "Endpoint correction of single reading confidence sets"
aliases: [PADO strip]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Endpoint-corrected inversion, 2026-12-14"
year: 2026
citation_key: PADOStrip20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/manifest.json"
raw_sha256: "7da02ea4256a2d874561068dd8c3daab9ebcc03a8f432712e96abb52d8ac9d00"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-single-20261214-source, pado-domain-20261214-source, pado-arcs-20261214-source]
tags: [pado, injection, profile, INGA]
---

# 单次反演的取向端点修正

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/README.md) · [逐支宽度](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-single-20261214-source]] 的一次理论中心及实测台账，取向比 0 至 1、幅比角绝对值至多 89 度。误差按独立高斯工作模型。高斜率处采用 [[pado-domain-20261214-source]] 重校准的双侧圆弧。

## Summary

白化后沿取向方向分离纵向和横向误差。直线段内保留一维正态宽度，段外放宽横向并限制纵向。可证明斜率有限时由正态质量二阶导数界控制弯曲损失。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| ST-1 | 直线横向半宽 1.000022，段外纵向距离上限 1.37，横向上限 1.50。斜率上限 0.075 和 0.10 时内部半宽分别为 1.003 和 1.006。 | mathematical-result | normal integral and Taylor bound | [直线](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/exact.json) · [斜率](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/verified.json) |
| ST-2 | 原单次 80 档宽度要求有 21 档达到，原圆弧 18 档。半整数负五、26 度、偏振标准误 0.10 时外包约 [−5.626,−4.381]。 | model-result | interval inversion | [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/ledger.csv) |
| ST-3 | 镨 747.3 在 −0.31 处不接受而 −0.28 重入，额外置信段并无第二个零残差解。 | model-result | endpoint coordinates | [坐标](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/summary.json) |

## Competing Interpretations and Limitations

宽度为开发集比较，曲线格为有浮点余量的外包。实际门响应未核定，不能由名义拟合判断 INGA 文献幅比正误。单次结果不等同于重复达标概率。

## Extracted Pages

[入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/observe.py) · [示意图](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/method.png) · [全结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-strip-20261214/combined.json)
