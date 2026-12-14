---
type: source
title: "镨 813.2 keV 的单点混合比重复精度"
title_original: "Repeated precision of signed mixing ratios in Pr 813.2"
aliases: [PADO Pr repeat]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Pr 813.2 repeat precision, 2026-12-14"
year: 2026
citation_key: PADOPrRepeat20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/manifest.json"
raw_sha256: "82a67701f37943e34592e13e3686c5f14054b0ff464de59d41942dd4c2df6f0d"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-split-20261214-source, pado-real-arcs-20261214-source, pado-fixed-sort-precision-20261213-source]
tags: [pado, confidence, correlation, rounding]
---

# 镨 813.2 keV 的单点混合比重复精度

## Bibliographic Record

[五页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/appendix.pdf) · [原始材料与复算条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/README.md) · [Pr 原点输出](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/readout.py)

## Scope and Reading Depth

延用 [[pado-split-20261214-source]] 的 796.4 门响应候选和 [[pado-sym-20261214-source]] 的舍入格。取向比 0 至 1，幅比角绝对值至多 89 度。固定两项标准误 0.085 和 0.060。

## Summary

同一个窄报告可以有很低的重复成功率。分段改善了稳定性，连续读数的两竞争态积分仍排除全套严格达标。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PR-1 | 任意正态边缘耦合下，确定性舍入规则整格重复覆盖且定负并判 M1 的最优最坏概率介于 67.48221% 和 67.48787%。 | mathematical-result | discrete dual and constructive bound | [上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/discrete.json) · [下界](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/lower.json) |
| PR-2 | 原中心独立误差下严格成功率由 24.444% 提至 26.778%，任意依赖整格下界从 14.900% 提至 21.198%。 | model-result | segmented parameter enclosure | [原表](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/rates.json) · [新表](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/expanded.json) |
| PR-3 | 真值 −0.3672171 处，独立高斯下连续读数严格成功至多 36.91742%，舍入后至多 36.90001%。 | mathematical-result | two equal-R rivals | [积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/continuous.json) · [离散](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/precision.json) |

## Competing Interpretations and Limitations

两表使用已知发表点设计，未核定真实门权。原点返回 [−0.419,−0.320]，不能直接赋予事后选择的报告预先校准的覆盖解释。未改变原 80 档结果。

## Extracted Pages

[连续上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/continuous.py) · [分段记录](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/extend.json) · [核对](../../raw/writing/pado/20261201-research/response-profile-study/pado-pr-repeat-20261214/verification.json)
