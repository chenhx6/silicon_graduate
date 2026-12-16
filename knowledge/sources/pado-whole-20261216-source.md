---
type: source
title: "P–ADO 完整区间联合校准与选择后覆盖"
title_original: "P–ADO joint calibration and post-selection coverage"
aliases: [PADO joint calibration and post-selection coverage]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Joint calibration, 2026-12-16"
year: 2026
citation_key: PADOWhole20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/manifest.json"
raw_sha256: "8d665dc5c9712d5e0f577de216287dfc86bfbe739738159deccedccd0c8fe153"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 完整区间联合校准与选择后覆盖

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-opponent-20261216-source]]、[[pado-bowflat-20261216-source]]、[[pado-bow-20261216-source]]、[[pado-raylimit-20261216-source]]、[[pado-gaps-20261216-source]]、[[pado-guard-20261216-source]]、[[pado-margin-20261216-source]]、[[pado-taper-20261216-source]]、[[pado-atlas-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

将 5 到 5 两角组、两档误差的观测平面分格。预选部分观测格直接报告窄区间，并对其余读数逐取向块校准回退集合。保留所有拟合中心。第二批新中心的定量通过数增加，但定号和多极判别损失，窄报区内的条件包含率可以很低。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| WH-1 | 四种名义设计共 4096 个幅比格。取向闭域上无条件覆盖的最低认证下界为 0.68270144。初次外包有 106 格未决，细分后全部达标。 | mathematical-result | outward bounds and refinement | [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/summary.json) · [细分](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/refined.json) · [最终核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/finalcheck.py) |
| WH-2 | 464 项由 103 提至 107，新增 5、退步 1。指定 36/80 和实测 7/14 未用这四张表。第二批独立中心由 44 提至 58/384，定号由 165 降到 148，多极由 282 降到 251。 | model-result | frozen second batch | [总表](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/ledger.csv) · [冻结](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/locked.json) · [复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/confirmation.json) |
| WH-3 | H094 窄报概率 0.212095，窄报且包含真值的概率为 0.035531，条件包含率约 0.16752，全表内包含质量至少 0.73249。对六个内部幅比，精确拟合中心回填只改变零测集。 | model-result | ball integration and polynomial check | [积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/audit.json) · [导数](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/stationary.json) · [报告第 3 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/report.pdf#page=3) |
| WH-4 | 208 对同点见证至少 195 对不能由同一合格窄区间包含。若采用同一可测达标事件，两态在事件内的条件覆盖和至多为 1。严格同号闭区间的达标后覆盖在非零幅比趋零时趋零。 | mathematical-result | closed sets and total variation | [见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/obstruction.json) · [证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/report.pdf#page=4) |

## Competing Interpretations and Limitations

预选的窄报观测区域有别于最终定量达标事件。选择后覆盖是补充诊断。全读数逐态覆盖才是原要求。第一批参与了回退修订，最终只用第二批独立确认。未采用联合表替换原法，基准仍为 103/464、36/80、名义 7/14。实际门响应与误差相关性仍不确定。近边界求解失败时保留全局拟合外包，不能称为唯一中心。

## Extracted Pages

[收益和代价](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/figure.pdf) · [选择效应](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/extract_whole.py) · [边界反例](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/edge-result.json) · [原点回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-whole-20261216/replay.json)
