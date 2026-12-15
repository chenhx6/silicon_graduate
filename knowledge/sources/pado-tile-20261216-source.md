---
type: source
title: "P–ADO 距离检验的端点限制及达界构造"
title_original: "P–ADO tube threshold"
aliases: [PADO tube threshold]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Tube threshold, 2026-12-16"
year: 2026
citation_key: PADOTile20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/manifest.json"
raw_sha256: "53fac01e919d68e59414e05c2d6d5dd55ce2d0132e7c2e6b62dc3078417049c2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-bent-20261216-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 距离检验的端点限制及达界构造

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/report.pdf) · [478 项证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/README.md)

## Scope and Reading Depth

原自旋与角组、独立正态工作误差、取向比 0 至 1，幅比角绝对值至多 89 度。使用 [[pado-alignment-20261215-source]] 的全局中心，与 [[pado-bent-20261216-source]] 的位置补偿方法对比。研究到整条曲线的绝对标准化距离，一项候选幅比一个固定阈值，原始检验自身需要保证全取向覆盖。

## Summary

从物理端点包围曲线的扇形给出半径必要下界。连续曲线经过全部中间距离，以至少半弦长的直线段校准可给出充分半径。对剩余两项用整条轨迹的竖切积分区分可达与不可达。该限制不适用于减去全局最优残差或依读数沿轨迹位置改变阈值的检验。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| DT-1 | 134 项多中心、282 项有端点扇形越界见证，另 T045 必须保留 1.19999。指定距离规则最多通过 47/464。 | mathematical-result | cone and vertical integration | [扇形](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/cone.json) · [T045](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/upper.json) |
| DT-2 | 对 T007 所在设计验证候选 1.70 至 1.95 采用半径 1.25 达到覆盖，完整规则达到 47 项。14 条实测含保护段时达到 3 项。 | model-result | uniform bound and replay | [T007](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/lower.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/finer.json) |
| DT-3 | 高自旋分段对照中单段 7/268，两段 12/268，24 段 9/268。 | model-result | branch comparison | [对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/segmented.csv) |

## Competing Interpretations and Limitations

T007 参与局部阈值设计，仅用于可达性证明。47 项全在此前通过的 85 项之中。硒 338.5 的距离集合为空，额外保护拟合中心后才计入实测。分段检验允许局部阈值，不服从单半径的普遍限制。后续检查扣除全局最优残差时的端点代价。

## Extracted Pages

[扇形](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/figure.png) · [特殊两例](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/check.png) · [入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-tile-20261216/observe.py)
