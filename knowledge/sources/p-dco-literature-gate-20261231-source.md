---
type: source
title: "四核素 P-DCO 取向门的原文核对与混合比反演"
title_original: "P-DCO mixing ratios with literature-specific alignment gates"
aliases: [P-DCO literature gate 20261231]
created: 2026-12-31
updated: 2026-12-31
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Experimental P-DCO orientation constraints, 2026-12-31"
year: 2026
citation_key: PDCOLiteratureGate20261231
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/manifest.json"
raw_sha256: "581ec9c58d3dbc323711e54ac8c7b74f14e7e1dda513fa7035c6522bb141b444"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [wobbling-delta-selection-20261228-source, rajbanshi-2021-82kr-critical-point, rajbanshi-2025-82kr-two-neutron-wobbling, rahaman-2026-82kr-negative-parity-octupole, karmakar-2025-doublet-wobbling-105pd, timar-2019-transverse-wobbling-105pd, biswas-2019-longitudinal-wobbling-133la, mukherjee-2023-transverse-wobbling-151eu]
tags: [p-dco, likelihood, mixing-ratio, orientation, wobbling]
---

# 四核素 P-DCO 取向门与文献混合比的对照

## Bibliographic Record

[开窗结果和图册索引](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/P_DCO_literature_gate.xlsx) · [混合角直接对照](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/compare_literature_gate_angle.png) · [混合比直接对照](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/compare_literature_gate_delta.png) · [逐篇原文定位及哈希](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/sources.csv)

实验输入来自 [[wobbling-delta-selection-20261228-source]] 的 [wobbling_20261228.xlsx](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_20261228.xlsx)。LikelihoodLM 表 AA、AB 列分别记录 σ/I 和误差，M–O 列给文献参照混合比及下、上误差。沿用 [原始 P-DCO 网格](../../raw/code/likelihood/outputs/P-DCO/) 中同一实验行的 P、R_DCO、级联、门能与方向。

## Scope and Reading Depth

四核素共 62 条角组记录。逐一比对工作簿和本地原页，58 条具有数值，50 条采用硬门，8 条采用高斯门。各篇的数值和误差栏与原件相符。

| 核素与来源 | σ/I | 角组行 | 原文位置及适用范围 |
|---|---:|---:|---|
| 82Kr Kr21 | 0.35 | 6 | [[rajbanshi-2021-82kr-critical-point]] 补件第 2 页，用 1007.6 keV E1 标定 DCO |
| 82Kr KR25 | 0.35 | 8 | [[rajbanshi-2025-82kr-two-neutron-wobbling]] 补件第 3、5 页，用 1007.4 keV E1 标定 DCO |
| 82Kr Kr26 | 0.35 | 30 | [[rahaman-2026-82kr-negative-parity-octupole]] 第 8 页用于角分布。第 4 页和第 17 页文献 49、50 确认同一采集，DCO 沿用同实验取向 |
| 105Pd K25 | 0.31 ± 0.03 | 8 | [[karmakar-2025-doublet-wobbling-105pd]] 第 3、5 页，1100 keV E2 和 1331 keV E1 标定，原值 0.31(3) |
| 105Pd T19 | 未给出 | 4 | [[timar-2019-transverse-wobbling-105pd]] 第 2 页，EUROBALL 实验拟合不完全取向的衰减系数。四行保留在输入页，缺少开窗参数 |
| 133La Biswas2019 | 0.30 | 3 | [[biswas-2019-longitudinal-wobbling-133la]] 第 3 页，作者在 DCO 计算中假定该值 |
| 151Eu M23 | 约 0.35 | 3 | [[mukherjee-2023-transverse-wobbling-151eu]] 第 4 页，用纯 E1 标定平均值，硬门固定为 0.35 |

## Summary

令 s = σ/I_ref。上游门取门初态自旋，下游门取目标初态自旋。硬门只读取 s 等于指定值的网格行，所有中心均有对应节点。K25 对每个混合角先从对数似然减去 0.5 × [(s − 0.31)/0.03]²，再沿 s 取最大。每条所得曲线以自身峰值为 1，保留相对峰高至少 exp(−1/2) 的全部 RMI 分支。混合角端点取正切得到混合比端点。

下表按角组行计数。含中心指任一分支包含文献参照中心。重叠指至少一段与文献误差区间有交集。多段表示该行存在两个或更多分支。

| 核素 | 角组行 | 同源组 | 含中心 | 重叠 | 多段 |
|---|---:|---:|---:|---:|---:|
| 82Kr | 44 | 27 | 26 | 36 | 4 |
| 105Pd K25 | 8 | 4 | 3 | 6 | 4 |
| 133La | 3 | 3 | 3 | 3 | 0 |
| 151Eu | 3 | 3 | 3 | 3 | 1 |
| 开窗合计 | 58 | 37 | 35 | 48 | 9 |
| 同行全域对照 | 58 | 37 | 45 | 54 | 12 |

以最高峰作中心，取其与文献参照值之差的绝对值。开窗后 34 行更接近，21 行更远，3 行相同。58 行的混合比绝对偏差中位数从 0.09657 降到 0.06750，混合角从 0.05601 rad 降到 0.03108 rad。与此同时，包含文献中心的 RMI 减少了 10 行。峰位与区间回答不同的问题。[双坐标逐行结果](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/summary.csv) · [全部分支](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/branches.csv)

多个角组可能共用同一 P。依工作簿的同源组标识计一次，Kr21 和 Kr26 的 698.4、735.7 keV 也各合并为一组。37 组中有 25 组至少一行含文献中心，18 组全部角组都含文献中心。按与文献误差范围重叠统计，分别为 33 和 28 组。[同源组统计](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/groups.csv)

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| G1 | 133La 的 758、874、982 keV 硬门单段峰分别为 −2.120、−2.574、−3.010，文献参照为 −2.05、−2.60、−3.07 | model-result | direct | branches.csv，原表第 11、36、37 行 |
| G2 | 151Eu 的 554.5 keV 有两段，峰位 −0.087 与 −8.411，后一峰相对高度 0.986 | model-result | direct | branches.csv，第 25 行 |
| G3 | 105Pd 的 603.3 keV 为 ΔI=0，157/90 与合环角组分别得 +1.528 和 +1.731，均与文献 −0.6 的符号相反 | model-result | direct | 第 24、53 行，K25 第 4 页表 I |
| G4 | 所有角组都与文献误差区间分离的四组为 105Pd 603.3 和 82Kr 618.7、629.8、1349.0 keV | model-result | direct | groups.csv，selection=literature，overlap_any=False |

[105Pd、133La 和 151Eu 并列对照](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/paired_literature_gate_105Pd_133La_151Eu_delta.png) · [82Kr Kr21 与 KR25](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/paired_literature_gate_82Kr_Kr21_KR25_delta.png) · [82Kr Kr26 双角组](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/paired_literature_gate_82Kr_Kr26_delta.png)

## Competing Interpretations and Limitations

文献中心与误差范围作为对照，通常与本轮反演共享实验输入。纳入次数只描述这批观测的相容情况。固定取向的区间以该取向为条件，原刊未报的取向误差没有传播进区间。Kr26 的 30 行共用同实验的取向依据。151Eu 415.0 keV 沿用上游 429.1 keV 替代 E2 门。105Pd 的两套实验分别处理，同名标定线不足以把 K25 的取向误差套入 T19。

## Extracted Pages

在 [实验分析目录](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/) 依次运行 `python3 literature_gate.py`、`python3 plot_literature_gate.py`、`python3 check_literature_gate.py`。58 个原网格共 1,022,097,818 个节点，均已核对快照、工作簿与 SHA-256。全域统计和分支逐例对照历史结果。每种来源和方向组合取一条，共 8 条，从 P、R_DCO 和观测误差重新构造整条相对曲线，最大绝对差为 1.45 × 10⁻¹⁵ 以内。[抽查记录](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/response_check.csv)

58 条记录各生成混合角、混合比 asinh 和线性坐标的开窗图，另有 12 张对照图。全部以 450 dpi PNG 存放。坐标显示缩放只作用于绘图。开窗结果在每个坐标各有 67 个分支。[归档清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/literature_gate/manifest.json)
