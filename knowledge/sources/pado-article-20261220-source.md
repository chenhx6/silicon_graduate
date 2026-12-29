---
type: source
title: "P–ADO 混合比反演方法可行性分析文章初稿"
title_original: "基于偏振度与取向角分布比的电磁跃迁混合比反演方法可行性分析"
aliases: [PADO feasibility draft 20261220]
created: 2026-12-20
updated: 2026-12-29
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO feasibility article draft, 2026-12-20"
year: 2026
citation_key: PADOArticle20261220
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/article_20261220/article.pdf"
raw_sha256: "bb8edd4f25bbc770830139191321792ec4ce4a6147ba5d230ac8ad84906e6da8"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-rmi-20261219-source, pado-probability-density-mapping-mixing-ratios]
tags: [pado, mixing-ratio, likelihood, pdm, feasibility]
---

# P–ADO 混合比反演方法可行性分析

## Bibliographic Record

2026-12-20 本地研究报告草稿，原题见 PDF 第 1 页。承接 [[pado-rmi-20261219-source]] 的同批确定中心计算。2026-12-29 对照原稿、结果 CSV 与检查记录，补登记原来缺少的 PDF 哈希与逐项定位。

## Scope and Reading Depth

文章只研究当前四组确定中心注入。比较 Likelihood/Profile-RMI 和 PDM/Integral-HDI/ETI。条件为 125/90、26/90 两种几何，5→4 与 11/2→9/2 两种自旋，sigma/I=0.3、0.6，delta=±0.1、±0.5、±1、±5、±10。

## Summary

这批确定中心可用来检验分支恢复和不同坐标下的投影。区间相交与重复抽样覆盖率需要分别评价。

## Key Results

| ID | claim_kind | evidence_level | locator | 核查对象 |
| --- | --- | --- | --- | --- |
| PA20-1 | numerical-validation | direct-local-computation | PDF 第 3、7 页，article_checks.json 的两项最大偏差 | 峰位与注入值 |
| PA20-2 | model-result | direct-local-computation | PDF 第 3 页，结果段 | 竞争原像与多段 RMI |
| PA20-3 | model-result | direct-local-computation | PDF 第 3、5 页，ETI 双坐标比较 | 两个角组的误差中位数 |
| PA20-4 | model-result | direct-local-computation | PDF 第 6–7 页，取向比较 | 两个取向宽度下的退化案例 |

- Likelihood Profile 的峰值在无随机涨落中心注入中同时回到 arctan(delta) 和 delta 的注入值附近。
- 125/90 的 40 个案例中找到 28 个竞争精确中心，Likelihood RMI 多段例数为 26/40。Likelihood 的主要可行性是保留相容分支，不能把单一峰作为唯一物理解。
- PDM Integral-ETI 的双坐标误差中位数在 26/90 为 0.017，在 125/90 为 0.470。该结果是当前四组条件下的可行性证据。
- sigma/I 从 0.3 增至 0.6 后，125/90 每个自旋条件下找到竞争中心的案例由 5/10 增至 9/10。两种自旋的结果趋势相近，不能据此建立普遍自旋规律。

## Competing Interpretations and Limitations

没有随机蒙特卡洛重复，不能给出实际统计覆盖率。只有两个 sigma/I 值，不能推出连续规律。文章不讨论探测角优化、多角组联合消歧或普遍最优方法。

## Extracted Pages

PDF 第 1–3 页为问题、方法与注入设计，第 3–7 页为结果、局限及结论。查询几何依赖还可对照 [[pado-45-injection-20261226-source]]，保留两轮输入条件。

## Reproducibility

`reports/article_20261220/build_article_data.py` 从 `analysis/results/study_20261219/centers.csv` 生成 `article_results.csv` 和 `article_checks.json`。图来自既有报告的程序生成 PDF 图，不人工修改数据。
