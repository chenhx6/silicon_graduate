---
type: source
title: "单点 P–ADO 冻结统一剖面规则的严格精度概率积分"
title_original: "Certified strict-repeat upper for original frozen profile inversion"
aliases: [PADO profile-repeat integral, N06 high-error 45.1182 percent]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO fixed-input report precision integration for the frozen known-zero-correlation profile belt"
year: 2026
citation_key: PADOProfileRepeatIntegral20261209
raw_file: "raw/writing/pado/20261201-research/profile-power-extension/manifest.json"
raw_sha256: "8e2f9ff38985f85c2f51d5046b71030b4028087e999eeee3421ca17bc3322bf3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-continuous-profile-20261209-source]
tags: [pado, confidence-set, mixing-ratio]
---

# 单点 P–ADO 冻结统一剖面规则的严格精度概率积分

## Summary

统一剖面表的已知零相关版本，可以对任一个原名义物理状态直接积分全部能同时含真且落在原同号幅值窗内的观测格。逐次所有拟合中心和单分支约束只会降低严格功效。54 个原有限注入或原名义实验态逐一核对。

## Bibliographic Record

2026 年 12 月 9 日继续计算。统计模型与冻结接受表继承 [[pado-continuous-profile-20261209-source]]。候选观测格枚举后使用独立正态的连续积分，没有采用模拟频率替代上界。

## Scope and Reading Depth

仅检验该冻结的确定规则。取向和有符号幅值域均不变，名义实验态用原发表数据的同一拟合。覆盖、原点幅值精度以及固定真值窗的重复率区分报告。用于实际三核仍需要同门响应核验。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRI-1 | 原 N06 P20 的严格重复率上界 45.1182%。原 N06 P10 的对应上界 77.4786%。 | model-result | direct | `results.json` 中 `N06_P20` 与 `N06_P10` |
| PRI-2 | Se 783.5 原名义拟合态的对应上界 72.7311%，Au 376 为 3.7610%。 | model-result | direct | `results.json`，`B26_783p5` 与 `G22_376` |

## Competing Interpretations and Limitations

统计量不要求逐次报告中的拟合中心两侧达标，作为严格功效的上界使用。原样本中个别可接受点可给窄区间，重复积分上界与原点资格不冲突。其它选择规则的可达性和全域无法解决的精确同点分别有独立证据。

## Extracted Pages

[积分方法与复算](../../raw/writing/pado/20261201-research/profile-power-extension/README.md) · [逐例上界](../../raw/writing/pado/20261201-research/profile-power-extension/results.json)
