---
type: source
title: "P–ADO 负小幅比条件分尾与响应敏感性"
title_original: "P–ADO conditional tail allocation for negative amplitudes"
aliases: [PADO conditional tail allocation for negative amplitudes]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Skew allocation, 2026-12-16"
year: 2026
citation_key: PADOSkew20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/manifest.json"
raw_sha256: "d4edaa67888ce8e82a47ef388038f2195e625ae75ea3371202dd02427155a8fa"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 负小幅比条件分尾与响应敏感性

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-cross-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

在负小幅比候选的狭长取向轨迹上，按观测沿轨迹的位置分配横向两尾概率。对所有允许的高斯取向均值，用条件正态积分及弱端补偿证明固定规则的覆盖。原测量参与方法选择，不能把名义区间当成独立验证的实验新定值。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SK-1 | 原注入 89/464，指定 25/80，名义实测 7/14。新增镨 813.2、450.2 与金 376.7 keV，24 次扰动各保持 18、12、24 次。 | model-result | paired replay | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/ledger.csv) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/stress.json) |
| SK-2 | 冻结后分散组从 4 至 5/90，局部从 1 至 24/90。两例退步在细格上仍保留。 | model-result | frozen central tests | [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/extra.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/refinement.json) |
| SK-3 | 金线在名义响应下相关系数绝对值不超过 0.5 的并集仍达标，七门候选重算约为 [−0.447,−0.221]，超出精度窗。 | model-result | response sensitivity | [相关性](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/robust.json) · [有限孔径](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/finite_check.json) |

## Competing Interpretations and Limitations

分尾向特定纵向位置倾斜。原注入 21 项角宽增加，镨 747.3 的远支和金 462 的宽区间保留。将名义候选检验照搬到另一响应可能严重欠覆盖。七门候选不是已测得的唯一响应，未获取实验两轴相关性。后续检验纵向选择效应与候选段接缝。

## Extracted Pages

[分尾](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/figure.pdf) · [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/extract.py) · [接受概率](../../raw/writing/pado/20261201-research/response-profile-study/pado-skew-20261216/sensitivity.json)
