---
type: source
title: "P–ADO 四组中心注入的反演与区间检验"
title_original: "极化与角分布比联合反演中的坐标、取向和多解"
aliases: [PADO RMI 20261219]
created: 2026-12-19
updated: 2026-12-29
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO four-group injection study, 2026-12-19"
year: 2026
citation_key: PADORmi20261219
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261219/manifest.json"
raw_sha256: "1436a7c64ad7c4cf08df22a4d76ccea6ed9c71a5bbf0fad1bb157228db8f509a"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-inject-virtual-20261216-source, pdg-2025-statistics]
tags: [pado, mixing-ratio, likelihood, uncertainty]
---

# P–ADO 中心注入的反演与区间检验

## Bibliographic Record

[报告](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261219/report.pdf) · [分组计数](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261219/counts.csv) · [独立正算核对](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261219/solutions.csv) · [分析入口](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/study_20261219/study.ipynb)

2026-12-29 原件对账。清单中的 `report-v1.1.pdf` 与当前 `report.pdf` 字节一致。旧版实验工作簿在 `analysis/experiment/before_20261224/`。执行计划后来追加文章段落，原版恰为 `20261219-plan.md` 起始 3974 字节。三件均核对原清单大小和 SHA-256，后两件还核对现行文件完整哈希。定位见[输入版本登记](../../system/archives/input-versions.json)。

## Scope and Reading Depth

本地确定中心模拟。5 到 4 与 5.5 到 4.5 各取 0.30 和 0.60 的相对取向宽度。十个有符号混合比，125 度与 26 度各相对 90 度独立反演。两项观测的绝对标准差分别为 0.10、0.05，假设独立。基准中心来自 [[pado-inject-virtual-20261216-source]]，网格重新计算，取向上界扩展到 2。区间解释参照 [[pdg-2025-statistics]] 第 29–30 页表 40.1。

## Summary

全域剖面似然以相对峰高 exp(-0.5) 的全部连通段保留观测相容解。沿取向积分的 PDM 用 ETI 传递分位点，以 HDI 观察给定坐标的高密度分支。准确的外部取向信息能排除部分竞争解，错误约束会改变定号。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| RMI1 | 全域混合比剖面 RMI 含全部真值，单段且未触边的例数分别为 125 度 10/40 和 26 度 38/40。错配门仅含 6/40。 | model-result | direct | 报告第 1、6 页，counts.csv |
| RMI2 | 125 度 28/40 例找到第二中心，26 度未检出。半整数 26 度的变号在网格上从 1.166 出现，两个注入切片均未变号。 | model-result | direct | 第 5、8 页，geometry.csv、solutions.csv |
| RMI3 | 更换混合坐标时，似然剖面和积分的 RMI 纳入判断在 400 对中一致，PDM 的 ETI 也在 400 对中一致。PDM 积分 HDI 有 32/200 对改变。 | model-result | direct | 第 7 页，paired.csv |
| RMI4 | 半整数 125 度、取向 0.30、混合比负一，沿混合比积分后低于 0.1 的取向段占归一化似然曲线面积的 33.96%。 | model-result | direct | 第 9 页，summary.csv 的 below_01 列 |
| RMI5 | 全域似然剖面网格峰的绝对误差均低于 0.000087 rad 和 0.0011。125 度组 28 个竞争中心中 8 个与注入取向相差不超过 0.10，匹配门下仍满足 RMI 阈值。 | model-result | direct | 第 14–16 页，centers.csv、solutions.csv |
| RMI6 | 将角估计转回混合比，与直接混合比估计各算绝对误差再取较大值。全域 PDM 积分中位数在 26、125 度组的该误差中位数分别为 0.017 和 0.470。半整数 26 度、取向 0.60、负十注入时两种中位数均折合约负 1.07。 | model-result | direct | 第 14–16 页，centers.csv 的 worst_d、d_from_x、d 列 |

## Competing Interpretations and Limitations

同一模拟中心的多种投影共享数据。纳入数不估计抽样覆盖率。连续求根以网格局部峰为起点，不能保证穷尽。几何变号、相容区间分段及精确原像数分属不同判据。门中心等于注入值时使用了额外信息。尚待实测点核验实际探测角、门和误差相关性。

## Extracted Pages

第 10–13 页分别核对异号解、高取向尾部、近简并根与雅可比抑制。第 14–16 页比较双坐标复现。第 18–165 页为四组完整图册。原始全网格在本地 grid_20261219，清单内 full_grids_verified_on_read 存 80 份压缩表在生成与回读时核对的哈希。全部一维统计均保留原始案例键。
