---
type: source
title: "原 P–ADO 单点的正相关边界与 Se–Au 符合响应"
title_original: "Positive-correlation limits and coincidence response for original single-point P–ADO"
aliases: [PADO positive-correlation frontier, O07 full rho exclusion, Se 895.2 near-perfect positive correlation, Au 462 clean wing]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO positive-correlation frontier and coincidence-response study"
year: 2026
citation_key: PADOPositiveEdge20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/positive-correlation-frontier-20261211/manifest.json"
raw_sha256: "f0bdc3c56393d2531581b97200ebb7679d871ba06bde348d239056b887f59389"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-frozen-repeat-followup-20261211-source, pado-frozen-alias-replay-20261210-source, pado-au-gate-provenance-20261210-source, pado-se-ordered-gate-trace-20261211-source]
tags: [pado, 80se, 187au, mixing-ratio, alignment, coincidence-response]
---

# 原 P–ADO 单点的正相关边界与 Se–Au 符合响应

## Summary

保持原输入和约 68.27% 一维覆盖。O07 P10 补齐全部共同高斯相关的规则无关排除。Se 895.2 的固定名义响应在近完全正相关时有可执行的定量正例。清洁分流的相关必要条件强烈限制其实际应用。Au 462 在清洁 316.50 keV 真门的一类响应中有全取向精度上界。

## Bibliographic Record

2026-12-11 研究续证。Se 原误差和发表幅比取 Biswas 等，Phys. Lett. B 881, 140929 (2026)，主文 PDF 4 表 1 及刊补 PDF 16 表 I。Au 使用 Guo 等，Phys. Lett. B 828, 137010 (2022)，及其刊补图 1。原射影幅比和逐例输入继承 [[pado-frozen-repeat-followup-20261211-source]]。

## Scope and Reading Depth

连续证书使用完整离散高斯取向、两张有号幅比图和纯 $E2$。观测律为声明的共同固定联合高斯。本次重放保留全部原始误差和实测角组，真实响应的判断来自所列原刊、刊补和机读原件。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PPE-1 | 原 O07 P10 的唯一原点根为 $+0.5$。对原共同已知 $\rho\in[-1,1]$，任意覆盖规则的严格重复率至多 65.23126%，原注入全相关规则无关排除为 33/40。 | model-result | independent-replay | `o07/certificate.json` 中 `method_independent_bands`、`endpoint_bounds` |
| PPE-2 | Se 895.2 固定名义角组响应在 $[0.9995,1]$ 给原点中心 $+0.191089$ 及 $[0.1385,0.2680]$，全域覆盖至少 68.49173%，严格重复至少 68.99557%。独立计数模型下，远臂独立方差份额至多约 0.10% 才可能达到该相关带。若清洁 Poisson 计数校正 $k\ge0.216325$，条件相关范围整个落入既有排除区。原刊幅比 $+0.06\pm0.03$ 与该名义条件区间分离。 | model-result | direct-computation | `se895/final-certificate.json` 的 `strict_repeat_lower`、`count_identification_check`，刊补 PDF 16 表 I |
| PPE-3 | Au 462 的清洁 316.50 keV 真门模型中，固定共用近角对权、后角增益 $[0.97,1.03]$ 和已知共同 $\rho\in[-0.8,1]$ 时严格重复至多 54.966%。与原点相容的中心外包 $[-0.388,-0.130]$。 | model-result | independent-replay | `au462/clean-wing.json` 的 `closed_domains`、`strict_repeat_upper`，`au462/gate-counts.json` |
| PPE-4 | Se 783.5 的 A、B 固定响应在清洁自旋零纯控制中，$157^\circ\to90^\circ$ 与反向峰的预测比分别约为 3.157、2.442。需实际同次有序净峰与门窗才能判别。 | model-result | independent-replay | `ordered-calibration/ordered-check.json` 的 `checks/157_to_90_over_reverse` |

## Competing Interpretations and Limitations

完全相关的高斯拟合要正确保留支撑线约束。原刊只给边缘误差，远臂计数与偏振的事例重叠、归一和校准不能从边缘数据恢复。Au 真门排除限于所证物理路径与共享近角权。Se 783.5 尚保留两套精确中心候选。全套原严格验收仍受 O09 共同观测律下的异号同点排除。

## Extracted Pages

[新版中文报告、稿件、逐例账本与运行入口](../../raw/writing/pado/20261201-research/response-profile-study/positive-correlation-frontier-20261211/README.md) · [交付验收](../../outputs/plans/20261211-pado-positive-edge/acceptance.md)
