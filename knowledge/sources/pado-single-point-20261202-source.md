---
type: source
title: "单个 P–ADO 点的有符号混合比估计、全套注入与三核复算"
title_original: "从一个 P–ADO 实验点估计有符号的混合比"
aliases: [P–ADO 单点研究 20261202]
created: 2026-12-02
updated: 2026-12-02
status: ai-draft
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Codex Wiki local P-ADO single-point study, 2026-12-02"
raw_file: "raw/writing/pado/20261201-research/data/manifest.json"
raw_sha256: "38a6df2404d73635d6bf97f49bf6c3ba2771525d571ed235469446cedae42496"
prior_art_file: "raw/papers/gpt/query/20261202-pado-identifiability/manifest.json"
prior_art_sha256: "5f0aa3d816d0870fd715d8ceac7426baca7768f580375668d7012a05309591e6"
raw_storage_status: archived-local
archive_required: true
citation_key: PADOSinglePoint20261202
evidence_sources: [pdm-two-geometry-recovery-20261125-source, yamazaki-1967-aligned-angular-coefficients, taras-1971-phase-defined-polarization-formulas, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, spin-alignment, identifiability, reproducible-calculation]
---

# 单个 P–ADO 点的有符号混合比估计

## Bibliographic Record

本地研究报告有 12 页、四幅图。正文、PDF、计算脚本、数值输入和冻结辐射代码均在归档清单内。实验行沿用三个已发表实验的中心值与说明。独立的 $9j$ 复算及注入属于模型核验。

## Scope and Reading Depth

数值反演以已声明的自旋序列、相位和单线响应为条件。每个注入与每条实验线均只输入一对观测。

## Covered scope

报告第 2–3 页建立单线轴对称高斯模型、全宽度域反演和对称误差下的投影区间。第 4–6 页比较精确根、实际误差及映射密度。第 7–8 页给出两个极角消去四阶取向项的条件和比值置信集合。第 9–11 页列全套注入和三核实测边界。

## Extracted Pages

数值主表见报告第 4–6、9–11 页。置信集合与工具的临界边界见第 3、12 页和相应 JSON。

## Summary

直接剖面保留同一观测的所有最优根。对称误差模型下反演绝对 $Q$ 给置信集合。特殊角组提供消去取向宽度的代数条件。

## Key Results

| ID | claim_kind | evidence_level | locator | 事实与范围 |
| --- | --- | --- | --- | --- |
| PS26-1 | model-result | direct | `exact_roots.json/cases/O02, N02`；报告第 4 页 | $5\to4$ 的 125°/90° 中心有 $(-5,0.30)$ 与 $(-11.81448,0.25162)$ 两组 $(\delta,\sigma/I_i)$。26°/90° 的同一注入真值只找到一根。每组只使用一个观测点。 |
| PS26-2 | software-audit | direct | `injection_suite.json/summary` 与 `brief_table`；报告第 9 页 | 两种几何各十个中心，分别赋予两档对称误差，共 40 个场景。在已声明响应下，两个绝对 $Q$ 投影集合均纳入真值。125°/90° 有 5 个双根中心，26°/90° 的十个中心各有一个根。 |
| PS26-3 | model-result | direct | `pdm_suite.json/summary/injections`；报告第 4–5 页 | 同输入全宽度域中，PDM 的 95% 角最高密度集合包含 36/40 个注入真值。相对于均匀紧化宽度的无雅可比积分，加入雅可比在 32/40 例增加了小幅值区的映射质量。注入结果不能据此换成频率覆盖率。 |
| PS26-4 | model-result | direct | `experimental_suite.json/cases` 与 `experimental_suite_inputs.json/cases`；报告第 10–11 页 | 三核登记 25 条，计算 14 个混合点和 10 个固定多极对照，另有一条缺偏振。$^{135}$Pr 747.3 keV 的条件估计为 $-0.5304$，95% 投影集合 $[-2.733,-0.231]$。$^{80}$Se 有 8 个固定多极点在近似响应的 95% 观测域外。 |
| PS26-5 | model-result | direct | `geometry.json`、`prior_art.json`；报告第 7–8 页 | 在 32.3115°、67.7923° 的理想角组，若偏振组等效于比分母组，四阶贡献从强度差和偏振分子消失。$5\to4$ 的秩二纯 $E2$ 系数为零，允许非零信号下的有限代数估计。实测验收、来源优先权和宽度导致的统计分辨限制仍独立。 |
| PS26-6 | software-audit | direct | `boundary_validation.json` 与 `analysis/certified_projection.py`；报告第 3、12 页 | 通用工具用两个有界坐标图投影，分别验纯 $E2$ 和各向同性边界。外向舍入相对于所存二进制多项式系数，数值未决的区段保留在外包络。独立算例检查了窄段、无穷接缝、宽度临界和零分母。 |

## Competing Interpretations and Limitations

本报告不重分析逐事件计数，不据已刊边缘误差推定真实联合协方差或有限接受度，也没有在装置上测量特殊角对。三核数值比较保留了各原文的观测量、几何、选门和相位差别。对历史先例仅在实际取得和核读范围内下判断。

## Not covered

没有测量该角组的真实装置响应；逐事件角组校准与已发表研究的严格同数据复现仍需原始计数。
