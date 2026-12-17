---
type: source
title: "单点 P–ADO 的曲线带与端点割线界"
title_original: "Confidence bands for a P–ADO response graph and secant bounds for its end caps"
aliases: [PADO Lipschitz calibration 20261217]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Orientation slopes and caps, 2026-12-17"
year: 2026
citation_key: PADOLipschitz20261217
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/manifest.json"
raw_sha256: "427aa1e209bd417c5d314cf753424306e2a2a3b93c91b1633bb07f2773c2cdac"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-pieces-20261217-source, pado-transfer-20261217-source, pado-reading-20261217-source, guo-2022-low-spin-wobbling-187au]
tags: [pado, alignment, confidence, mixing-ratio]
---

# 取向轨迹的斜率如何约束混合比

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/report.pdf) · [计算包](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/calculation.zip) · [814 项台账](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/ledger.csv) · [新点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/wide_cli.py)

## Scope and Reading Depth

沿用 [[pado-pieces-20261217-source]] 的取向分段、[[pado-transfer-20261217-source]] 的白化坐标与 [[pado-reading-20261217-source]] 的固定读数。实验对照定位在 [[guo-2022-low-spin-wobbling-187au]] 图 3 和补充资料图 7、[[lv-2022-evidence-against-wobbling-135pr]] 表 1 和 [[biswas-2026-o6-like-80se-polarization-mixing]] 补充资料表 I。近能污染和实际门与模型的偏离仍须核对。审稿中的包络构造另回读 [Whitney 1934，原刊第 63 页脚注](../../raw/papers/gpt/query/20261217-pado-whitney/whitney-1934.pdf#page=2)，只作数学背景。

## Summary

在已知独立高斯误差与正分母响应下固定候选幅比，在取向上逐态控制 68.27% 覆盖。曲线带沿真实响应图形设置横向窗口，两个端点各接外半圆。另一种方法沿用原水平带和分段，只在证实两端割线界时取消端内保护距离，接受域包含于旧域。两种方法按理论几何分别确定，不能读到观测后择短或取交。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| LS-1 | 曲线带所用半宽公式及端帽给出通用临界斜率 1.13829498。斜率 2 的有限直线反例覆盖仅 67.663%。 | mathematical-result | analytic comparison | [证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/review.md) · [积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/replay.log) |
| LS-2 | 横宽不超过 0.5 时，单个端帽的通用割线界在 1.49090373 和 1.49090374 之间。整段的最优界未定。取 1.6 的梯形反例整段覆盖 68.2403%。 | mathematical-result | directed quadrature | [证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/flat.md) · [复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/flat_replay.log) |
| LS-3 | 原 464 项中 1.49 修正收短 23 项，无变宽。定号 316、主导明确 224、原宽度比较 73。原 80 项收短 3 项。原 478 加第一批 144 的新增 11947 个删格均通过。 | model-result | fixed inputs | [统计](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/summary.json) · [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/wide-check.json) |
| LS-4 | 曲线带在原 464 项中缩短 45、变宽 40。金 462 的区间由 [−4.5188,−0.0490] 收至 [−1.6235,−0.0490]，仍跨 −1。1.49 端点修正对三核仅略收短硒 419.1，仍受取向边界影响。 | model-result | nominal response | [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/combined.json) · [有向核对](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/graph-safe.json) |
| LS-5 | 曲线带在第一批 144 个新中心中 21 项缩短、18 项变宽，原标尺通过数从 11 降到 10。1.49 另取 144 个分散中心与 48 个正五附近中心，分别缩短 2、14 项，无变宽，均找回生成根。 | model-result | separate designs | [第一批](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/verified.json) · [第二批](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/wide-new.json) |

## Competing Interpretations and Limitations

曲线带的横宽、斜率开关使用开发组选择。新组中出现上侧误差由约 0.072 增至 0.107 的反例，故保留为探索结果。正半注入的一项宽度在粗细格上分处 0.10 两侧。所有计数均为每个参数仅注入一次中心的比较，不能解释为加噪后的成功概率。原专用校准仍按原报告解释。取向边界的中心和两个真实等优根须分开。原来的全面精度要求未通过。

首次加速未恢复整块格边，按原冻结参数修正后重算。倒数轴在接缝处的孤点经额外 14 格认证后消除。未能证明可删除的格保留。各个候选取向段均须排除才删除。覆盖保证取决于正向模型、固定误差及预先确定的程序。

## Extracted Pages

[复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/README.md) · [冻结的第一批](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/paired.json) · [冻结的第二批](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/wide-lock.json) · [端点整数复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/broader.py) · [曲线带整数复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-lipschitz-20261217/graph_safe.py)
