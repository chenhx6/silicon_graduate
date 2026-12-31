---
type: source
title: "按 wobbling 论文筛选的 P-DCO 实验跃迁与混合比对照"
title_original: "Paper-level selection of P-DCO transitions in wobbling studies"
aliases: [wobbling P-DCO 41 groups]
created: 2026-12-31
updated: 2026-12-31
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-DCO comparisons for eight wobbling papers, 2026-12-31"
year: 2026
citation_key: WobblingPDCOSelection20261231
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/wobbling/manifest.json"
raw_sha256: "e1a17b5d5f9130fa583c38c075ab28ca2300dfed9403c81917930aaa942964c0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [wobbling-delta-selection-20261228-source, p-dco-literature-gate-20261231-source]
tags: [wobbling, p-dco, likelihood, mixing-ratio]
---

# 按正文研究主题选择 P-DCO 论文

## Bibliographic Record

[完整版](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_20261228.xlsx) · [预览版](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_20261228_preview.xlsx) · [逐角组来源](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/wobbling/selection.csv) · [比较图](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/wobbling/)

[英文稿的 wobbling 小节](../../raw/writing/pado/20261224_submitted_v2/main.tex:1097) 关注原文章报告的混合比。以 [[wobbling-delta-selection-20261228-source]] 的 88 条 P-DCO 记录为候选，按论文题名、研究问题、结果与结论选文。入选论文中所有已有反演的跃迁一并展示，包括签名伙伴、校验线和不同自旋差的跃迁。原文取向门沿用 [[p-dco-literature-gate-20261231-source]]，并按同一文献清单过滤。

## Scope and Reading Depth

| 论文 | 同源跃迁组 | 角组记录 | 跃迁数据出处 |
|---|---:|---:|---|
| 82Kr KR25 | 8 | 8 | [[rajbanshi-2025-82kr-two-neutron-wobbling]] 图 1、2，补表 II 第 19–20 页，含 SP 对照 |
| 105Pd T19 | 4 | 4 | [[timar-2019-transverse-wobbling-105pd]] 图 2 和表 I，含 442 keV 校验线 |
| 105Pd K25 | 4 | 8 | [[karmakar-2025-doublet-wobbling-105pd]] 表 I、II，含 603.3 keV 同自旋跃迁 |
| 127Xe C20 | 1 | 1 | [[chakraborty-2020-multiphonon-longitudinal-wobbling-127xe]] 图 3、表 1、补表 1 |
| 133La Biswas2019 | 3 | 3 | [[biswas-2019-longitudinal-wobbling-133la]] 图 4、表 1 |
| 151Eu M23 | 3 | 3 | [[mukherjee-2023-transverse-wobbling-151eu]] 表 I 和图 6、8、10，含 554.5 keV 对照 |
| 183Au N20 | 10 | 10 | [[nandi-2020-multiple-transverse-wobbling-183au]] 图 1、2，含签名伙伴跃迁 |
| 185Au R034 | 8 | 8 | [[pal-2026-au185-transverse-wobbling]] 图 4、表 1，含带 2 到带 1 的对照 |

此前按同实验扩展的 82Kr Kr21 和 Kr26 分别有 6 行和 30 行。[[rajbanshi-2021-82kr-critical-point]] 研究 E(5) 对称性。[[rahaman-2026-82kr-negative-parity-octupole]] 第 4 页仅回指同一批实验的 wobbling 研究，本文讨论形状共存和八极关联。154Tb 的 R033 第 9–12 页讨论可能的 wobbling，并保留竞争解释，题名和主要研究问题为形状演化与三轴形变。依本次主题边界排除其 7 行。[154Tb 原文](../../raw/papers/gpt/query/20261119-polarization-delta-collection/10.1016_j.nuclphysa.2025.123019.pdf)

## Summary

两份工作簿的 Wobbling 页主表分别为 45 条角组记录和 41 组跃迁。K25 的四组各含两个角组，同一跃迁共用 P。105Pd 两次独立实验各自保留。按自旋差 ΔI = 1、0、−1，分别有 39、1、1 组跃迁。所有 RMI 分支按原有阈值保留。

同页下方另列八篇论文在「δ 全表」中有记录、缺少相应 P-DCO 反演的 21 个编号，保留其限值、合峰、校验线和原表行号。共 62 个文献记录编号，对应原表 78 行。105Pd 1158 + 1159 keV 的两个允许区间归在同一个合峰下。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| WP1 | 从 11 篇原 P-DCO 数据来源选出 8 篇，7 个核素，共 45 行、41 组 | data-audit | direct | Wobbling 主表，selection.csv |
| WP2 | 全域和 G(0.3, 0.1) 在每种坐标分别有 66 段和 54 段 RMI | derived | direct | results/branches.csv，以 selection.csv 的 row 与 name 筛选 |
| WP3 | 有可用原文取向的子集为 KR25、K25、Biswas2019、M23，共 22 行、18 组，每个坐标 28 段 | derived | direct | results/literature_gate/branches.csv，selection=literature |

[全域与 G(0.3, 0.1) 混合角](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/wobbling/compare_all_angle.png) · [混合比](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/wobbling/compare_all_delta.png) · [线性混合比](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/wobbling/compare_all_delta_linear.png) · [原文取向门](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/wobbling/compare_literature_gate_angle.png)

## Competing Interpretations and Limitations

论文入选只标明研究主题。用作校验与对照的跃迁仍保留原用途。图中参照中心按工作簿选用，文献的其他解见完整版「δ 全部对照值」。同一 P 的多个角组单列，统计时保留同源编号。按用户要求直接筛选已存分支。原稿第 1119–1134 行还列了 G(0.6, 0.1)，这批实验结果缺少对应分支。原文取向门的中心和宽度取自各文。

## Extracted Pages

[生成工作表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/select_wobbling.py) 从归档版工作簿读取并写到指定的暂存目录。[复绘程序](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/compare_wobbling.py) 从正式工作簿的 Wobbling 页和现有统计表读取，图片输出到 figures/wobbling。两个工作簿的原工作表 XML、绘图关系和媒体文件均逐字节核对。原始网格输入、旧版读取入口及其对应哈希见[输入版本登记](../../system/archives/input-versions.json)。[数据与程序清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/wobbling/manifest.json)
