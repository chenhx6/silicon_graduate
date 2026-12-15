---
type: source
title: "P–ADO 距离排序与取向端点的定量检验"
title_original: "Rank inversion for P–ADO"
aliases: [PADO rank inversion]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Rank inversion, 2026-12-15"
year: 2026
citation_key: PADORank20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/manifest.json"
raw_sha256: "4cbd76777d453cd1a352fa18bf733de952da36653b91f7667839b7759c491ee0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-print-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 距离排序与取向端点的定量检验

## Bibliographic Record

[六页补充报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/report.pdf) · [复核入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/README.md) · [主表](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/master.csv)

## Scope and Reading Depth

承接 [[pado-neutral-20261215-source]] 和 [[pado-print-20261215-source]]。原全精度 464 档逐项检查越界值，5 到 4 序列 116 档及新增 16 档全域反演。14 条混合线的两位报告情景另算。取向比 0 至 1，幅比角绝对值至多 89 度。两项标准误对称、独立正态。

## Summary

对给定候选幅比，用观测到 513 个取向节点的最小加权距离排序，只有在连续取向域内更小距离的概率下界都达到 68.27% 时才排除。候选值决定方法的分区可以保留各点的覆盖前提。各例看过结果后挑窄段会破坏这一论证。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| LA-1 | H007 估计 −0.20，区间约 [−0.29852,−0.10681]。最宽一侧改善，总宽增加。新增 N01 也改善，N02 未通过。 | model-result | full domain with local checks | [对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/ledger.csv) · [加密](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/checkpoints.json) |
| LA-2 | 常数端点权重共用时，单次通过数上界为 20/80 与 70/464。 | model-result | nested disks and interval overlap | [包络](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/envelope.json) · [权重](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/weights.json) |
| LA-3 | 原整数 26 度低误差组，候选 3.98 在正五与正十中至少一例须保留。允许两端分别加权，内部节点等权。 | model-result | Gaussian upper bound below 0.669 | [末项](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/conflict.json) · [方向试验](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/axis_table.json) |
| LA-4 | 两位情景各有 9/14 同时定号及判占优，3/14 通过单段宽度。 | model-result | numerical projection and witness | [实测](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/lines.csv) · [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/witness.json) |
| LA-5 | 分区后为 78/464。独立于此计数，内部非等权在原整数 26 度低误差十项中通过五项，其中正五与正十均过。取向比改为 0.32，两例均出现必留越界值。 | model-result | fitted design and transfer check | [原组](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/master.csv) · [开发与迁移](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/wave_results.json) · [单因素](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/factors.json) |

## Competing Interpretations and Limitations

分区与方向规则来自已见样本，必须分别评价。单次诊断不代表重复表现。几何依赖和独立误差假设限制外推，端点冲突未排除曲线内部非等权排序。保留原主结果和失败项，内部非等权虽能越过 3.98 冲突，但依赖开发例调参。需检验邻近取向下不针对单点选择的规则。

## Extracted Pages

[比较图](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/figure.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-lattice-20261215/observe.py)
