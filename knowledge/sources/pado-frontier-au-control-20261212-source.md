---
type: source
title: "原 P–ADO 的 N07 临界精度、O09 多取向长度和 Au 双线控制"
title_original: "N07 precision frontier, O09 simultaneous-orientation length, and Au doublet calibration"
aliases: [PADO N07 precision frontier, O09 simultaneous endpoints, Au doublet response]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 12 P–ADO strict precision continuation"
year: 2026
citation_key: PADOFrontierAu20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/frontier-and-au-control-20261212/manifest.json"
raw_sha256: "db89961104b1e9691919d5945f2ed686a4bd69937988b3b0a61e7f8fe00c72e8"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-curve-fallback-continuation-20261211-source, pado-n07-edge-20261211-source, pado-frozen-alias-replay-20261210-source, pado-au-gate-provenance-20261210-source]
tags: [pado, mixing-ratio, weak-identification, 187au, coverage]
---

# 原 P–ADO 的 N07 临界精度、O09 多取向长度和 Au 双线控制

## Summary

原观测及误差固定，保留离散高斯完整取向和有号幅比两图。N07 原 P10 与 N05/N06 的共同严格可达闭段到 \(\rho=-0.3125\)。右侧方法无关排除从 \(-0.311845\) 开始。O09 的不同取向对同一个幅比纳入统计量提供额外覆盖约束。Au 原 313 翼窗纯 E2 双线可条件区分两个原点同解的固定响应。完整科学验收仍受原 O09 的异号等律排除。

## Bibliographic Record

2026 年 12 月 12 日固定原输入复算。Au 查核 Guo 等原刊及原刊补图 1、Urban 的 AFRODITE 谱及表 3.1。Guo 派生机读级联条目与原刊属同一来源。独立原件确认 469.85/471.77 的级联身份，实验转用与数值正例使用原响应假设。

## Scope and Reading Depth

原研究定义、两套角组、两档误差、原 40/14/11 全保留。针对 N07 用共同 Gaussian 相关闭段重放上下界。针对 O09 使用两档原误差的零相关 Gaussian 工作模型，分别作闭域计算与独立振幅诊断。实验控制只用于探测器响应核验。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| FAC-1 | 原 \(26^\circ\) P10 三例共用表可达区延至 \(-0.3125\)，N07 在最末段的原点区间为 \([0.40390625,0.59902344]\)，严格重复率下界 68.27025%。 | model-result | closed-domain-replay | `n07/certificate-repair.json` 的 `original_CI`、`subdomains` |
| FAC-2 | 原 N07 在 \([-0.311845,-0.31170654296875]\) 的任一规则严格成功率至多 68.26986608%，保留未知开段宽 0.000655。 | model-result | adaptive-dual-certification | `n07/negative-certificate.json` 的 `closed_slabs` |
| FAC-3 | 在原 O09 两档零相关 Gaussian 工作模型下，以多个取向同时保证覆盖的平均射影角长度至少 76.07897° 和 84.44316°。相对于理想最强单取向积分的改进至少 0.39781° 和 0.18103°。 | model-result | interval-and-independent-replay | `o09/certificate.json`、`o09/independent.json` |
| FAC-4 | 469.85/471.77 keV 纯 E2 双线的 \(R_{\mathrm{ac}}-P\) 对原两个同点响应分别要求至少 1.16486 或至多 0.89772。单列 ±3% 相对角比增益时，逐对曝光变化约至 3.41% 仍可区分。 | model-result | conditional-control-replay | `au462/results.json`，Guo 刊补图 1 与 Urban 表 3.1 |

## Competing Interpretations and Limitations

原点窄区间、全域覆盖及其重复功效各自核定。N07 末段认证余量很小。右段排除允许知道准确相关的规则，原真实实验的联合误差另待核实。Au 刊图敏感性、双线同次净峰及权转用尚不能决定哪套响应成立。O09 多取向长度界不是所报角点的逐次宽度，单点等律反例仍独立成立。

## Extracted Pages

[中文报告、独立中文期刊稿、逐例账本与各证书](../../raw/writing/pado/20261201-research/response-profile-study/frontier-and-au-control-20261212/README.md)
