---
type: source
title: "P–ADO 混合比反演方法可行性分析文章初稿"
created: 2026-12-20
updated: 2026-12-20
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO feasibility article draft, 2026-12-20"
year: 2026
citation_key: PADOArticle20261220
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/article_20261220/article.pdf"
archive_required: true
evidence_sources: [pado-rmi-20261219-source, pado-probability-density-mapping-mixing-ratios]
tags: [pado, mixing-ratio, likelihood, pdm, feasibility]
---

# P–ADO 混合比反演方法可行性分析

## Scope

文章只研究当前四组确定中心注入。比较 Likelihood/Profile-RMI 和 PDM/Integral-HDI/ETI。条件为 125/90、26/90 两种几何，5→4 与 11/2→9/2 两种自旋，sigma/I=0.3、0.6，delta=±0.1、±0.5、±1、±5、±10。

## Findings

- Likelihood Profile 的峰值在无随机涨落中心注入中同时回到 arctan(delta) 和 delta 的注入值附近。
- 125/90 的 40 个案例中找到 28 个竞争精确中心，Likelihood RMI 多段例数为 26/40。Likelihood 的主要可行性是保留相容分支，不能把单一峰作为唯一物理解。
- PDM Integral-ETI 的双坐标误差中位数在 26/90 为 0.017，在 125/90 为 0.470。该结果是当前四组条件下的可行性证据。
- sigma/I 从 0.3 增至 0.6 后，125/90 每个自旋条件下找到竞争中心的案例由 5/10 增至 9/10。两种自旋的结果趋势相近，不能据此建立普遍自旋规律。

## Boundaries

没有随机蒙特卡洛重复，不能给出实际统计覆盖率。只有两个 sigma/I 值，不能推出连续规律。文章不讨论探测角优化、多角组联合消歧或普遍最优方法。

## Reproducibility

`reports/article_20261220/build_article_data.py` 从 `analysis/results/study_20261219/centers.csv` 生成 `article_results.csv` 和 `article_checks.json`。图来自既有报告的程序生成 PDF 图，不人工修改数据。
