---
type: source
title: "P–ADO 同自旋候选误收与完整区间精度"
title_original: "P–ADO false inclusion and full-set precision"
aliases: [PADO false inclusion and full-set precision]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "False inclusion, 2026-12-16"
year: 2026
citation_key: PADOOpponent20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/manifest.json"
raw_sha256: "e9e1431c3bbfed89de9fd1896080981d8ff8077f50f2e44d69aade0f2b7da70f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 同自旋候选误收与完整区间精度

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-bowflat-20261216-source]]、[[pado-bow-20261216-source]]、[[pado-raylimit-20261216-source]]、[[pado-gaps-20261216-source]]、[[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

对同自旋跃迁，用两侧竞争轨迹构造边缘加权、平均代价及平滑最大值三种接受域。按固定候选积分上界校准。另以整格都在目标窗外的同号及异号竞争态比较单格接受概率，再对照完整反演的通过数。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| OP-1 | 严格窗外共同 1603 格。平均代价令同号平均接受质量从等宽 55.85% 降到 55.24%，但样点最大值的均值升至 72.37%。 | model-result | finite alternative panel | [诊断](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/outside.json) |
| OP-2 | 原组 103/464，实测 7/14，三法定量均未增加。第一批 384 基准 39、前两法各 40。第二批 288 基准 30，三法 29、29、26。 | model-result | frozen tables | [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/ledger.csv) · [第二批](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/second-test.json) |
| OP-3 | 平滑最大值方案第二批的三个退步例在 1.64854 出现断口，填平仍超宽。原有越界竞争点的格退回基准后，定量计数不变。 | model-result | seam and cutoff | [断口](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/edges.json) · [回退](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/restricted.json) |

## Competing Interpretations and Limitations

各表按固定名义响应单独保证覆盖，优化只用有限对手，设计峰值并非全局最优。实际门权与协方差仍不确定。降低裁剪前单格误纳不能保证完整区间同时排除所有远支。保留基准 103/464、36/80、7/14。

## Extracted Pages

[竞争态](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/figure.pdf) · [失效例](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/check.pdf) · [冻结摘要](../../raw/writing/pado/20261201-research/response-profile-study/pado-opponent-20261216/second-lock.json)
