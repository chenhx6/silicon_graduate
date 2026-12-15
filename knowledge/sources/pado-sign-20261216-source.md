---
type: source
title: "P–ADO 负号与 M1 占优的方向检验"
title_original: "P–ADO directional inference"
aliases: [PADO directional tests]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Directional tests, 2026-12-16"
year: 2026
citation_key: PADOSign20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/manifest.json"
raw_sha256: "0b397c1fd97d4fe3c93e7fc72601c18ab636aeee598d36e933f390ee786595ac"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 负号与 M1 占优的方向检验

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/report.pdf) · [逐线数据](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/summary.csv) · [说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/README.md)

## Scope and Reading Depth

读数来自 [[lv-2022-evidence-against-wobbling-135pr]] 表 1 和 [[guo-2022-low-spin-wobbling-187au]] 图 3 及作者稿表 1。沿用 [[pado-bent-20261216-source]] 的主结果。仅为已见数据上提出的有向假设检验，非新实验定值。误差沿用原台账对称化。

## Summary

若事先指定负混合比且 M1 占优，在负大幅比一侧检验偏振与角比的正系数组合，在非负一侧用角比。拒绝两个域才作判断。每个真值只需保护所在一侧。单侧阈值按联合高斯下最大标准误校准。系数在 0.225 至 0.40 的两端取并，加上末位半格与已列候选门响应。每条线的逐线判断与五线同时推断分开。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| DS-1 | 该方向规则下，镨 747.3 与金 462 的扩展 E2 份额上限为约 42.6% 和 46.4%。 | model-result | interval projection | [联合外包](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/slope_union.json) |
| DS-2 | 金 376.7 在扫描名义响应下两侧均不超过 0.10，但单独加入舍入或改用七门候选均失去这一精度。 | model-result | sensitivity | [扫描](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/sensitivity.json) · [候选](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/finite.json) |
| DS-3 | 方向扫描只通过 3/464 个注入，正号通过 0 项。主方法仍为 85/464。 | model-result | same-input comparison | [总表](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/ledger.csv) |

## Competing Interpretations and Limitations

方向及研究问题均在看过实测值后提出，没有控制跨方法选择。不能用这些结果宣称独立的 68.27% 发现。镨 747.3 与金 462 在 90% 名义方向扫描下重跨等份点。未知真实门响应和非对称误差限制结论。后续需要独立冻结验证。

## Extracted Pages

[对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/figure.png) · [观测平面](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/check.png) · [入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-sign-20261216/observe.py)
