---
type: source
title: "P–ADO 双根连续邻域与区间分配"
title_original: "P–ADO double-root certificates"
aliases: [PADO double-root certificates]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Dual roots, 2026-12-16"
year: 2026
citation_key: PADOCoupled20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/manifest.json"
raw_sha256: "c20d221a4e0ca3a50cfa31909a3514fbaf702ceedd8b7170abc21e4a32fc95c6"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 双根连续邻域与区间分配

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/comparison.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-fourway-20261216-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

给定同一理论中心，逐对验证两组区间自映。对指定正十注入再用 Bernstein 面符号验证两个不交的反演框。保留七字段原输入，注入参数只用于核查。未更改研究定义。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| DC-1 | 464 项中 134 项有双根，其中 27 项异号，76 项主导多极不同，123 项精度窗互斥。 | model-result | interval inclusion | [逐对核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/witness.json) |
| DC-2 | 5 到 4、125 度正十注入在两个读数各自正负 0.05670 个标准误内仍有异号根。 | mathematical-result | Bernstein faces | [边界余量](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/faces.json) |
| DC-3 | 分开校准明确与暂缓后四类方案从 26 提至 35，暂缓组平均加宽 34.71 度。主估计保留 85/464、24/80、4/14。 | model-result | paired replay | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/comparison.csv) |

## Competing Interpretations and Limitations

两套证明共用名义响应。结果不确定实际选门，模型内的双解存在性不意味着未知真实响应必有相同根。多个误差设计共享中心，不能将比例解释成总体频率。保留等优根与要求每次唯一在已有双根例上矛盾。后续应查明其余单根的精度损失。

## Extracted Pages

[双根](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/figure.pdf) · [区间对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/extract.py)
