---
type: source
title: "P-ADO 三角组 144 例注入反演与混合比正负 0.3 的竞争解"
title_original: "P-ADO injection study at three detector angles with delta = ±0.3"
aliases: [PADO 144 20261230]
created: 2026-12-30
updated: 2026-12-30
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-ADO 144 deterministic injections 20261230"
year: 2026
citation_key: PADO14420261230
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261230/manifest.json"
raw_sha256: "0c076ea9100919619f7b1b12ea91028ed3e9ecd766c6a20c667ff9bb27aadcab"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-45-injection-20261226-source, pado-rmi-20261219-source]
tags: [pado, likelihood, mixing-ratio, uncertainty]
---

# P-ADO 三角组 144 例注入反演

## Bibliographic Record

[统计工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/PADO_144.xlsx) · [离线图册](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/slide_figure/20261230_sigma_i_2/index.html) · [分析 Notebook](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/study_20261230/study.ipynb) · [新增注入中心](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/cal_p_ado/inject_20261230/) · [新增网格](../../raw/writing/pado/Upload/outputs/inject_virtual/grid_20261230/) · [校验清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261230/manifest.json)

2026-12-30 在 [[pado-45-injection-20261226-source]] 的 120 例中补入 δ = ±0.3，填补 ±0.1 与 ±0.5 之间的间隔。原研究包含 [[pado-rmi-20261219-source]] 的两组角度。每次反演只使用一个 P(90°) 和一个 R_ADO。三个角组各 48 例，分别评估。

## Scope and Reading Depth

用 cal_p_ado.py 对 5 → 4、5.5 → 4.5 两种跃迁，s = σ/I 取 0.3 和 0.6，θS 取 125°、45°、26°，θL 与 θP 均取 90°。新增 24 个中心直接代入 δ = ±0.3，混合角为 ±0.09277358π。P 与 R_ADO = ADO(θS)/ADO(90°) 的独立对称高斯标准差取 0.10 和 0.05。

Upload/p_ado 对新增中心输出混合角 −89° 至 89°、步长 0.01°，s 下限依初态分别为 0.036、0.040，上限 2.000、步长 0.002 的网格。中央差分后每例有 17,798 个混合角，整数与半整数初态分别有 981 和 979 个取向内点。24 份完整压缩表共 418,608,960 行。逐点核验 gaus2d 及两列乘绝对雅可比后的密度。另存 detJ_singular 子表，其中的近零筛选与严格等于零的计数有不同定义。12 个固定取向截面与原研究的符号诊断一致。

全域直接取原密度。加门时先乘 G(0.3, 0.1) 或 G(0.6, 0.1)，门中心等于注入 s 时称为匹配，另一种为错配。Likelihood 沿 s 取最大值，RMI 保留相对全局峰高至少 exp(−1/2) 的全部区间，混合角端点取正切得到混合比端点。PDM 分别对两个坐标下的密度沿 s 梯形积分、面积归一化，按密度排序求总质量 0.68 的 HDI，按 16%、50%、84% 分位数给出 ETI 和中位数。各段的相对峰高或质量见分支表。图中分块取峰和相对高度缩放只用于显示。

## Summary

### 新增 24 例

下表各项分母均为 24。区间含真值要求混合角与混合比两个坐标各有至少一段包含其注入值。单段另要求两个坐标均只有一段，未触及扫描边界且含真值。

| 取向处理 | RMI 含真值 | HDI 含真值 | ETI 含真值 | RMI 单段 | HDI 单段 | ETI 单段 |
|---|---:|---:|---:|---:|---:|---:|
| 全域 | 24 | 24 | 24 | 20 | 20 | 24 |
| 匹配门 | 24 | 24 | 24 | 24 | 24 | 24 |
| 错配门 | 0 | 9 | 6 | 0 | 9 | 6 |

全域 RMI 在注入值附近均有峰，另有 4 例出现第二段。它们集中在 125/90、s = 0.6，两个自旋和两种符号全部出现。下表按 δ 从小到大列出两段各自的网格峰。第二段的相对高度均超过 0.999，仅凭峰高很难辨别这两组解。[新增分支表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/new_branches.csv) · [5 → 4 的全域剖面](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/slide_figure/20261230_sigma_i_2/Ii5_If4_s0.6/pdf_mix_angle_L_global_profile.svg)

| 初态自旋 | 注入 δ | 含真值段峰 | 竞争段峰 | 竞争段相对峰高 |
|---|---:|---:|---:|---:|
| 5 | −0.3 | −0.300014 | 2.668940 | 0.999307 |
| 5 | +0.3 | +0.300014 | 2.002188 | 0.999990 |
| 5.5 | −0.3 | −0.300014 | 3.023721 | 0.999999 |
| 5.5 | +0.3 | +0.300014 | 2.168172 | 0.999999 |

以 5 → 4、125/90、s = 0.6、δ = −0.3 为例，全域 RMI 有两段 [−0.81124, −0.12871] 和 [2.38816, 4.92033]。匹配门后仅余 [−0.58018, −0.13650]。错配门 G(0.3, 0.1) 也只剩一段，却落到 [3.15541, 17.81045]，峰位为 4.85870。两种门都减少了分支，只有与注入取向相符的门保留了真值。

同一例的全域 PDM 在混合角坐标下给出两段 HDI，质量分别为 0.45423、0.22577，在混合比坐标下为 0.60862、0.07138。两种坐标的密度排序选出了不同区域。混合比 ETI 从 −0.50804 延伸到 3.42122，跨过两个 HDI 分支之间的低密度区。ETI 的连续性由分位数定义决定。

### 合并后 144 例

每个角组分母均为 48。下表继续使用上述双坐标判据。[总表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/overview.csv) · [逐例坐标配对](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/paired.csv)

| 角组 | 全域 RMI 含真值 | 全域 RMI 单段 | 匹配 RMI 单段 | 全域 HDI 含真值 | 全域 ETI 含真值 |
|---|---:|---:|---:|---:|---:|
| 125/90 | 48 | 14 | 38 | 27 | 32 |
| 45/90 | 48 | 32 | 40 | 32 | 34 |
| 26/90 | 48 | 46 | 48 | 44 | 48 |

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| P144-1 | 新增全域与匹配门 RMI 均含真值 24/24，错配门 0/24 | model-result | direct | new_overview.csv，method=RMI |
| P144-2 | 新增全域 RMI 的四个双段案例均为 125/90、s=0.6 | model-result | direct | new_summary.csv、new_branches.csv，role=global，coord=delta |
| P144-3 | 新增错配门 HDI 有两例在双坐标间改变纳入判断，均为 125/90、s=0.6、δ=−0.3 | model-result | direct | paired.csv，role=mismatch，method=HDI，diff_membership |
| P144-4 | 全域 RMI 的 144 例中有 92 例单段、未触边且包含真值 | model-result | direct | overview.csv，role=global，method=RMI，single_hit |

## Competing Interpretations and Limitations

本研究固定观测中心，统计的是指定网格和误差下的真值纳入例数。评估抽样覆盖率还需要重复抽样。两种 RMI 坐标来自同一剖面的单调变换。峰高极接近时，离散网格上的最大值可能受步长影响。匹配门使用已知的注入取向，实验应用时需要另有取向依据。

## Extracted Pages

原 120 例复用 20261226 的统计与逐例曲线，按原清单核对 480 份逐例文件的 SHA-256 和历史网格回执。合并后逐行回读旧汇总、分支、坐标配对和核验表。新增 24 例逐份核对全网格 SHA-256，汇总 432 行、分支 462 行。合计 2,592 行统计、3,033 行分支、1,296 行配对，工作簿 12 张表。每组自旋与取向有 42 幅 SVG，共 168 幅。

暂存目录迁移时，5.5 → 4.5、s = 0.6 的六例利用已完成的完整物理数组，逐块检查有限性、雅可比绝对值和观测似然后，用 Upload 原写出器再次导出。对应 JSON 回执含 export_note。最终统计逐例读取正式压缩表。新增中心对照和数值误差见 [new_inputs.csv](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/new_inputs.csv)，落盘哈希及行数见 [new_grid_check.csv](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261230/new_grid_check.csv)。
