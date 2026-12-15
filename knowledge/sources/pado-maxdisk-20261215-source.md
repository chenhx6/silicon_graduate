---
type: source
title: "P–ADO 连续精度冲突与空集反例"
title_original: "P–ADO precision and coverage"
aliases: [PADO conflict area]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Coverage conflict, 2026-12-15"
year: 2026
citation_key: PADOArea20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/manifest.json"
raw_sha256: "571999533de0eff1e3ec1442e5472292f2ad513a6050f340685da387953d9c74"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-lattice-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 连续精度冲突与空集反例

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/report.pdf) · [逐项证据](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/ledger.csv) · [复核说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/README.md)

## Scope and Reading Depth

沿用 [[pado-alignment-20261215-source]]、[[pado-lattice-20261215-source]] 的单光子名义响应、同一几何和独立正态原标准误。取向比 0 至 1，幅比角绝对值至多 89 度。以 464 个注入和 14 个实测拟合参数为参考态，另对整数自旋 26 度低误差组检验圆形排序及矩形反例。

## Summary

一个参考态下，若某些读数同时是其他幅比的精确中心，而合格区间无法同时包含二者，则这些读数上保留所有生成值且窄报就一定漏掉参考幅比。将冲突读数的高斯质量下界减 0.3173 取正部，得到保持覆盖时放弃某项要求的最小概率下界。用控制点盒包住实际边界，再按穿越奇偶性确定映射像的内包。取并积分避免多根计重。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MA-1 | 固定与放宽中心两种定义下，464 个参考态中分别有 309 和 228 个能证明连续精度冲突。原 80 档为 32 和 20。 | model-result | parity and Gaussian integration | [原组及实测](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/fine-flex.json) · [新增组](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/more-flex.json) |
| MA-2 | 整数 26 度低误差组，以负十为参考，仅统计同号子域，固定中心且放至 27% 时冲突质量仍超过 0.3210。 | mathematical-result | interval lower bound | [首项](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/threshold.json) |
| MA-3 | 考察负十与负 6.6 同取向 0.30，在候选 −7.95 处，连续圆形距离排序的较小得分对应更优概率在一个合法取向下小于 0.67276。 | mathematical-result | Bernstein enclosure and ball integration | [深度 5](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/circle.json) |
| MA-4 | 矩形压力测试 48 个目标中心有 18 个空集，1 个非空漏真值。 | model-result | exact center replay | [回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/scan.json) |

## Competing Interpretations and Limitations

冲突参考态数不能读成某种方法在离散注入上的失败数。实测拟合参数不是实验真值。矩形压力测试专门针对目标区域设计，不能用空集或补回孤立中心宣称高精度。主表维持 78/464。待检验沿连续区域保证非空、保真和稳定性的规则。

## Extracted Pages

[冲突图](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/figure.png) · [空集图](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/circle.png) · [程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-maxdisk-20261215/allarea.py)
