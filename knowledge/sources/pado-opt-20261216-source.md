---
type: source
title: "P–ADO 金 376.7 的三种响应与分尾校准"
title_original: "P–ADO Au response families and tail optimization"
aliases: [PADO Au response families and tail optimization]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Au response families, 2026-12-16"
year: 2026
citation_key: PADOOpt20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/manifest.json"
raw_sha256: "4f440c4f0032e551f61e6a49ada43c22d11700af074724d0ebdc194baeb1b0cf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 金 376.7 的三种响应与分尾校准

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-skew-20261216-source]]、[[pado-common-calibration-aliases-20261212-source]] 和 [[pado-mean-neighborhood-20261213-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

金 376.7 keV 的单光子、点角七门和有限孔径七门分别反演。响应族内保留精确根，按预设模型规则取置信集合并集。对必须从已有物理解中选一个代表的用途，最小化最大绝对偏差得到名义根。未知实际响应时没有共同唯一根。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AO-1 | 七门的点角权重族逐个权重有唯一物理解，中心外包 [−0.25186,−0.24911]。有限孔径候选中心约 −0.280021。 | mathematical-result | interval root counts | [权重](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/family.json) · [孔径](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/unique.json) |
| AO-2 | 原点、三类响应、相关系数绝对值不超过 0.5 时，集合并集在 8192 格为 [−0.34375,−0.182739]（显示取整），各中心至最远端小于 0.09729。 | model-result | response envelope | [原点](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/robust_result.json) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/span-16384-1.json) |
| AO-3 | 固定形状的拒绝概率上界认证允许尾部 0.35986。新增有限孔径模拟分散 4/64、局部 40/64。直接移到名义样本退至 88/464、4/14。 | model-result | frozen center tests | [证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/certificate.json) · [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/ledger.csv) |

## Competing Interpretations and Limitations

金线已参与探索，32 个扰动不能代表重复覆盖率。更广的门与配对条件以及实际标定未穷尽。多响应代表值依赖损失函数，非单点唯一确定。[[pado-directional-width-20261213-source]] 的重复精度限制仍在。保留原名义主方法 89/464 和 7/14，不能按读数择窄。

## Extracted Pages

[三响应](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/figure.pdf) · [新中心](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/check.pdf) · [原点复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/representative.py) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-opt-20261216/stress.json)
