---
type: source
title: "上游拉伸 E2 门下的 P-DCO 与 PDCO 双模式虚拟注入"
title_original: "Upstream stretched E2 injection with single-line and conditional polarization"
aliases: [DCO injection 20261225]
created: 2026-12-25
updated: 2026-12-25
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "MultipolePDM upstream E2 synthetic observations 20261225"
year: 2026
citation_key: DCOUpstream20261225
raw_file: "raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection/manifest.json"
raw_sha256: "f73c4d6426cce2f54324a536c13cfbf3eaba316ccdf5e79bb32c5de7839c7755"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [multipolepdm-20261120-v011-validation, pado-rmi-20261219-source]
tags: [dco, pdco, mixing-ratio, likelihood]
---

# 上游 E2 门虚拟注入

## Bibliographic Record

[工作簿](../../raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection/inputs/injection_preview.xlsx)与[输入说明](../../raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection/README.md)。程序版本和源码哈希见 provenance.json，数组文件的导出哈希见 manifest.json 的 grids_hashed_on_export。

## Scope and Reading Depth

级联 7 → 5 → 4 及 15/2 → 11/2 → 9/2。首条纯拉伸 E2，第二条 M1+E2。σ/I 取 0.3、0.6，分母是 7 或 7.5。角比为目标在 A、门在 B 的强度除以交换方向的强度，A 取 125° 或 26°，B 取 90°。偏振取 90°，PDCO 额外指定门方向 A。符合强度先作方位平均。独立绝对高斯误差均取 0.10。

## Summary

每模式 80 个确定中心，共 8 个物理响应网格和 160 个 gaus2d。注入与扫描使用同一个 evaluate_response。比较两种偏振定义时须保留上游参考态和方向门信息。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| UP1 | 80 对条件的 R_DCO 逐对相同。两种偏振最大绝对差在 125° 为 0.00533，在 26° 为 0.08266。 | model-result | direct | 双模式对照表第 2 至 81 行，E 至 H 列 |
| UP2 | 26°、半整数级联、σ/I 为 0.6、混合比为 1，单线偏振 −0.28222，条件偏振 −0.36488。 | model-result | direct | C078 与 C158，observations.csv |

## Competing Interpretations and Limitations

两种模式共享同一符合强度比，虚拟观测中心未叠加随机涨落。偏振变化量仅为本批注入点的正算比较，尚无区间复现或统计覆盖结论。与下游 E2 门试验比较时需要考虑取向参考态的改变。

## Extracted Pages

injection_truth.csv 与 observations.csv 以 case_id 和 response_id 对应。verification.csv 为 160 个注入文件的形状、峰高及每例 65 点的高斯乘积检查。
