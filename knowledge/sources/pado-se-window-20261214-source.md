---
type: source
title: "硒 419.1 keV 的局部定量构造和 1455.3 keV 定号界"
title_original: "Local signed mixing ratio precision in selenium"
aliases: [PADO selenium window]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Selenium signed precision, 2026-12-14"
year: 2026
citation_key: PADOSeWindow20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/manifest.json"
raw_sha256: "583e69759cf186273c8f918d0fda80060ecee8a64cb1626f656264e592c9311f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-axis-20261214-source, pado-se419-provenance-20261209-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, confidence, correlation, rounding]
---

# 硒 419.1 keV 的局部定量构造和 1455.3 keV 定号界

## Bibliographic Record

[三页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/appendix.pdf) · [原始材料与复算条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/README.md) · [读数程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/readout.py)

## Scope and Reading Depth

沿用 [[pado-axis-20261214-source]] 的硒响应和 [[pado-se419-provenance-20261209-source]] 的刊补证据。取向比 0 至 1，幅比角绝对值至多 89 度。原误差按独立正态计算。

## Summary

419.1 keV 的名义模型在一块连续真值区域内可同时保证稳定定量和全域覆盖。该模型与刊表负小比值冲突。1455.3 keV 的模拟起点由零态约束排除严格定号。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SW-1 | 419.1 原点参考中心 +8.83597，格表 [7.990,9.690]。刊表幅比带在全取向域到观测的标准化距离大于 15.9。 | model-result | Bernstein subdivision | [中心与冲突](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/observed.json) · [原刊补充表 I](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16) |
| SW-2 | 全域覆盖至少 68.2716%。幅比 8.75 至 9、取向比 0 至 0.08222 的严格成功率至少 68.30%。 | model-result | conditional probability enclosures | [覆盖](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/results.json) · [连续真值](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/uniform.json) |
| SW-3 | 1455.3 的负小比值拟合模拟态，严格成功率上限 41.61%。 | mathematical-result | Gaussian sign test | [零态](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/results.json) |

## Competing Interpretations and Limitations

使用已见点设计格表，仅评价冻结规则。419.1 的真实符合分选响应未核定，不作实验改值。全域覆盖和局部成功率用不同范围验证。原八十档计数不变。

## Extracted Pages

[格表](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/rule.json) · [分割](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/region_check.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-window-20261214/window.png)
