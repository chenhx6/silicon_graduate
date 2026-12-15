---
type: source
title: "P–ADO 四类判断及门响应迁移"
title_original: "P–ADO four-way inference"
aliases: [PADO four-way inference]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Four-way decision, 2026-12-16"
year: 2026
citation_key: PADOFourway20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/manifest.json"
raw_sha256: "a25e9c0dcc3d390a7bc7cca823db3a9d244612c95c586beda79a4d060bc02397"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 四类判断及门响应迁移

## Bibliographic Record

[六页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/final.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-sign-20261216-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。另核对已列门响应，未穷尽真实分选。

## Summary

按设计生成分类图，对超出误判预算的区域改为暂缓。四类和三个分界分别核验。分类器控制全部读数中误判概率，不能解释成给出判断后的条件正确率。联合区间还须支付距离尾部，暂缓分类时在分界窄带另补保护。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| FW-1 | 原注入明确 237/464，联合定量通过 26 项。冻结后新中心明确 49/192，联合定量 0 项。 | model-result | calibrated decision and replay | [终版](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/protected.json) · [设计](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/design.json) |
| FW-2 | 金 376.7 与 462 的候选选门模型在原名义表的两个误判探针分别约 45.46% 与 37.84%。 | model-result | response transfer | [迁移](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/transfer.json) |
| FW-3 | 扩展校准后镨金五条中心均在负 M1 区。若以金 462 原测量值为均值，图上负 M1 质量仅约 24.51%，暂缓约 71.72%。 | model-result | independent Gaussian integration | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/stability.json) · [概率](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/rates.json) |

## Competing Interpretations and Limitations

判据是在看过实测点后探索的，未作跨方案选择调整。扩展模型只校准分类，不能直接用于名义区间。已补上暂缓时分界窄带的保护，保留历史诊断。主方案仍为 85/464、24/80、4/14。后续研究联合校准，减少串联规则的宽度代价。

## Extracted Pages

[分类图](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/figure.png) · [门与重复判别](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/check.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-fourway-20261216/observe.py)
