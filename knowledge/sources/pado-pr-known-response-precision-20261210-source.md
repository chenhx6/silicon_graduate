---
type: source
title: "¹³⁵Pr 三条单点在相同已知分环响应下的原精度界"
title_original: "P–ADO repeat-precision bounds for the same known Pr angular response"
aliases: [Pr known angular response, Pr fixed correlation precision]
created: 2026-12-10
updated: 2026-12-10
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Fixed-input continuous Gaussian shift certificates for the published 135Pr spectra"
year: 2026
citation_key: PADOPrKnownResponse20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pr-known-response-20261210/manifest.json"
raw_sha256: "875350a0da83907758de7e265188f048700e9613538285eaf5f08bf1fc147cbe"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, pado-pr-ring-polytope-20261210-source]
tags: [pado, 135pr, mixing-ratio, frequentist-confidence, response-calibration]
---

# ¹³⁵Pr 已知分环响应的单点精度

## Summary

每个目标态和竞争态使用同一确切分环权、同一个已知高斯相关系数和原两项标准误差。只要响应类能精确达到该线原观测中心，可以对所有生成这一中心的目标态证明原 0.10 半宽的重复成功上界。对 747.3 和 450.2 keV，分别至多 53.77632% 和 60.82651%，覆盖所有固定高斯相关系数。813.2 keV 在 $[-0.95,1]$ 至多 65.16578%。原测量和原误差未改。

## Bibliographic Record

本课题 2026-12-10 的方法和复算记录。原数据出处为 Lv 等，Phys. Lett. B 824, 136840 (2022)，图 2、表 1 及补充式 (1)。

## Scope and Reading Depth

实测输入见 Lv 等原文表 1、图 2(a,c,e) 和补充式 (1)。沿用先前有理分环权域及同一分选标定假设。两套证书使用原误差，保持全离散高斯取向域。一套在权重区块内固定竞争态，以高斯距离联合凸性证明整个连续相关区间。另一套允许竞争态取向连续变化，匹配已知噪声方向并包含完全相关端点。独立审计重放两类证书并核查原点筛选和 11,469 个非奇异子块、12 个连续括号。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRKR-1 | 在相同固定响应及已知零相关下，747.3、813.2、450.2 的严格重复上界分别为 53.77632%、57.13453%、58.69866%。 | model-result | direct-computation | `matched.json` `lines/L22_747p3`；`certificate.json` 各线 `scopes/0` |
| PRKR-2 | 747.3、450.2 在全 $[-1,1]$ 有相同响应的窗外竞争态证书。813.2 的两套证书并为 $[-0.95,1]$。上界均小于原 68.27%。 | model-result | direct-computation | `matched.json` 各线 `scope` 与 `power_upper`；`certificate.json` `lines/L22_813p2/scopes/1` |
| PRKR-3 | 已知相关 $\rho$ 时，窗外态标准化位移若能在取向域匹配 $r=\rho p$，马氏分离等于 $\lvert p\rvert$。对退化协方差，位置差仍在一维共同支撑上。 | proof | derived | `matched.py` `verify_tree`；README「精度证明」 |

## Competing Interpretations and Limitations

响应类基于原图与表的共同分组和校正模型。真实符合门可以超出本模型。813.2 的 $\rho<-0.95$ 仍未得到该连续排除证书。即使零相关被判不可达，单次原观测仍可能触发一个窄区间。原报告的覆盖和重复概率是不同指标。这个结果不把角分布图增加为目标混合比的数据，也不将上界当作已知规则的实际成功率。

## Extracted Pages

[复算说明及原输入](../../raw/writing/pado/20261201-research/response-profile-study/pr-known-response-20261210/README.md) · [归档](../../raw/writing/pado/20261201-research/response-profile-study/pr-known-response-20261210/manifest.json)
