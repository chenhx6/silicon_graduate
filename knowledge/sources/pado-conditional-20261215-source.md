---
type: source
title: "P–ADO 四阶消元后的条件检验"
title_original: "P–ADO conditional inference"
aliases: [PADO conditional inference]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Conditional coverage, 2026-12-15"
year: 2026
citation_key: PADOConditional20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/manifest.json"
raw_sha256: "83158a08efb6c04a301aeb389151763a16b5b57a3437e05151ac4b4ea7bd68ff"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 四阶消元后的条件检验

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/report.pdf) · [478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/results.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/README.md)

## Scope and Reading Depth

承接 [[pado-null-20261215-source]] 的消元量和 [[pado-endcap-20261215-source]] 的全域中心。保持原观测和角组，双闭域，协方差按独立对称高斯工作模型处理。新增 96 个注入另列。

## Summary

将两量标准化后旋转至消元量方向及其正交方向。给定前者后，后者的分布仍依赖取向。若在第一轴有限窗口内要求各取向条件覆盖，则固定读数下，包含所有横向均值的最短共同接受区间由均值跨度确定。优化的是读数区间而非幅比区间。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CI-1 | 严格逐读数条件覆盖且横截面为单区间时，330 个中心唯一注入和 14 个名义实测均有越界见证。 | mathematical-result | interval verification | [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/witness.json) |
| CI-2 | 所有候选共用窗口且按规定补偿条件覆盖时，最多有 48/464 项可能达标。 | mathematical-result | overlapping exclusions | [连续窗口](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/window.json) |
| CI-3 | 等概率窗口通过 34 档，方向窗口 37 档，旧矩形 23 档，原端点 79 档。方向法在 96 个新增中心上通过 6 档，原端点 8 档。 | model-result | independent replay | [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/results.csv) · [冻结后回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/replay.json) |

## Competing Interpretations and Limitations

上限不适用于方向法、逐取向改变误拒分配或仅要求总覆盖的其他规则。投影外包短段不保证是真分支。实测仍有门与误差模型边界。主方案保持原校准，下一步检验随第一轴变化的条件误拒分配。

## Extracted Pages

[横向区间](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/figure.png) · [窗口上限](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/bounds.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-conditional-20261215/observe.py)
