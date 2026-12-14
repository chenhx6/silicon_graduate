---
type: source
title: "整数自旋四阶 P–ADO 连续精度与硒读数格对照"
title_original: "Continuous precision with fourth-rank alignment and rounded selenium response tests"
aliases: [PADO integer continuous disk, Se rounded arcs]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Continuous success bounds under fixed integer and selenium gate responses, 2026-12-14"
year: 2026
citation_key: PADOIntegerFour20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/manifest.json"
raw_sha256: "497a24e2b2fb12c5f27203e04c9f0ee12bfc1c4b24391988664f8680b060ac75"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-domain-20261214-source, pado-se-five-ring-20261214-source, pado-real-arcs-20261214-source, pado-sheet-20261214-source]
tags: [pado, confidence, alignment, selenium]
---

# 整数自旋四阶 P–ADO 连续精度与硒读数格对照

## Bibliographic Record

[中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/appendix.pdf) · [输入、条件和复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/observe.py)

## Scope and Reading Depth

原 5→4、26 度 P10 及 Se 783.5 的单光子和两种符合门候选。两项原独立高斯标准误，闭域取向比 0 到 1 与幅比角绝对值不超过 89 度。已知模型的生成真值变化与实际实验响应的不确定性分开。

## Summary

对全取向像做距离检验，按观测小格联合包围检验集合与全部最优中心。真值小盒的联合成功概率从均值矩形四角的高斯积分减二阶导数插值余量得到。硒的条件概率另按原两位小数读数格取并。候选 A 和 B 由同一批控制和五环图筛选，均非已确认运行响应。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| FC-1 | 5→4 原 26 度 P10，δ 0.10 至 0.20、生成取向比 0 至 0.30，逐态严格成功下界 71.152%。δ 0.11 至 0.17 延至取向比 0.35 仍至少 68.685%。 | model-result | Gaussian cell sums and interpolation | [连续盒](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/validation.json) |
| FC-2 | Se 原读数采用候选 A、双侧圆弧并保留两位舍入时，原真均值的成功率至少 70.1365%，候选 B 至多 5.2552%。 | model-result | disjoint rounded observation masses | [九项对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/rounding.json) |
| FC-3 | 已知 A 时，真实 δ 在 [−1.937,−1.857]、s 在 [0.2718,0.2798] 的严格成功下界 68.338%。 | model-result | 3200 closed boxes and Monte Carlo | [交叉检查](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/audit.json) |

## Competing Interpretations and Limitations

两个候选原点同律，不能从原点挑选较有利的 A。若同时容许两者，仍有 31.73% 上界。固定圆盘与双侧弧的比较不等于所有单点统计规则的上限。连续正例不改变 17 档原正例与 63 档排除，实测未知误差相关和门条件尚未消去。

## Extracted Pages

[连续域证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/certify.py) · [原读数输出](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/example.json) · [结果图](../../raw/writing/pado/20261201-research/response-profile-study/pado-four-20261214/comparison.png)
