---
type: source
title: "multipoleLM 上游 P-DCO 三角组注入与旧表复核"
title_original: "Deterministic P-DCO injections with an upstream E2 gate at three angle pairs"
aliases: [P-DCO injection 20261229, P-DCO 45/90 注入]
created: 2026-12-29
updated: 2026-12-29
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "multipoleLM 0.1.0 upstream P-DCO injections 20261229"
year: 2026
citation_key: DCOUpstreamLM20261229
raw_file: "raw/code/likelihood/outputs/P-DCO/inject/manifest.json"
raw_sha256: "5c5b24272ef2d385bc66296a9acb9ea14a598ebfe43c8ac92cf5bb103a9764b0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pdm-upstream-injection-20261225-source, multipolelm-formula-20261226-source, dco-rmi-injection-20261225-source]
tags: [dco, polarization, likelihood, mixing-ratio, alignment]
---

# 上游 P-DCO 的三个角组

## Bibliographic Record

2026-12-29 以 multipoleLM 0.1.0 重新正算。文件名中的 20261225 对应比较基准日期。[注入与核验工作簿](../../raw/code/likelihood/outputs/P-DCO/inject/20261225_P-DCO_inject.xlsx) · [正算及核验代码](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/generate_injections.py) · [原工作簿](../../raw/code/PDM/analysis/benchmarks/20261225_PDCO_P-DCO.xlsx)

## Scope and Reading Depth

核过 120 个确定中心、旧表上游 P_DCO 的 80 行和对应四份输入的哈希。只取 7 → 5 → 4 与 15/2 → 11/2 → 9/2，首条为纯拉伸 E2 门，第二条为 M1 + E2。高斯磁子态布居从级联首态传播，σ/I_ref 为 0.3、0.6，I_ref 为 7、7.5。δ 取 ±0.1、±0.5、±1、±5、±10。直接在 arctan δ 和绝对宽度 σ 处求值。

单线 P 取 90°，对上游门方向完整求和。R_DCO 的分子取目标在 A、门在 90°，分母交换方向，各自先作方位平均。A 为 26°、45°、125°。P 和 R_DCO 的独立对称标准误差各 0.10。注入中心未叠加随机涨落。本次范围到正算、输入重载及对应中心的似然值核验。

## Summary

每个角组 40 个观测。对固定自旋、取向和 δ 的 40 组三联记录，单线 P 在三个角组间逐点相等。角组变化进入 R_DCO。以 5 → 4、σ/I_ref = 0.6、δ = +5 为例，P 约为 −0.055476，三个角比依次为 0.949118、0.948218、0.957669。对应新编号 L006、L022、L101。L006 可与 [[dco-rmi-injection-20261225-source]] 中 C039 的全域剖面贯穿扫描域现象配对。见工作簿「三角组对照」第 22 行和「旧表比对」第 40 行。

## Key Results

下表为本次双精度正算值分别减去各对照值后的最大绝对差。采用原有程序核验的 5 × 10⁻¹² 绝对容差，每项超差点数均为零。差值在写入 Excel 前计算。

| ID | 对照 | 例数 | P 最大绝对差 | R_DCO 最大绝对差 | claim_kind | evidence_level | locator |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| LM1 | 旧 Excel 上游 P_DCO | 80 | 9.02 × 10⁻¹⁶ | 2.44 × 10⁻¹⁵ | model-result | direct | 旧表比对，第 2–81 行，J、M 列 |
| LM2 | 旧 observations.csv | 80 | 9.02 × 10⁻¹⁶ | 2.22 × 10⁻¹⁵ | model-result | direct | 旧表比对，N、O 列 |
| LM3 | 重耦合计算，全部角组 | 120 | 5.55 × 10⁻¹⁶ | 1.11 × 10⁻¹⁵ | model-result | direct | 重耦合复核，第 2–121 行，H、K 列 |
| LM4 | 其中新增 45°/90° | 40 | 5.55 × 10⁻¹⁶ | 5.55 × 10⁻¹⁶ | model-result | direct | 重耦合复核，C 列取 45 |

## Competing Interpretations and Limitations

旧表和原 CSV 共享 [[pdm-upstream-injection-20261225-source]] 的正算。主实现用振幅和 9 个方位节点，参考实现用 6j、9j 重耦合和 17 个错位方位节点，两者共用发射相位、布居和几何假设（source_independence 为 multiple-dependent）。全量逐点复算及输入回读支持在给定条件下对数值一致性的高置信度。45°/90° 只有新算和重耦合对照。中心注入尚不能给出真实装置的模型偏差、反演精度或重复抽样覆盖率。

## Extracted Pages

「注入明细」A–S 列沿用原表字段，K 列的偏振门方向留空，T 列为原编号。复算时读取 [observations.csv](../../raw/code/likelihood/outputs/P-DCO/inject/observations.csv) 或 [jobs.json](../../raw/code/likelihood/outputs/P-DCO/inject/jobs.json)，待拟合结果固定后再以 case_id 对照 [injection_truth.csv](../../raw/code/likelihood/outputs/P-DCO/inject/injection_truth.csv)。[归档清单](../../raw/code/likelihood/outputs/P-DCO/inject/manifest.json) 指向本次输入、输出、正算脚本和已逐字节核对的源码发行包。
