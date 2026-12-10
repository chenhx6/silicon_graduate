---
type: source
title: "单点 P–ADO：取向曲线校准、中等相关正例与有限弱取向双解"
title_original: "Fixed-input P–ADO curve-calibrated confidence inversion, moderate-correlation precision, and finite weak-alignment aliases"
aliases: [PADO curve confidence tube, PADO weak-alignment finite aliases, PADO moderate correlation strict precision]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Fixed-input December 11 continuation of the P–ADO mixing-ratio investigation"
year: 2026
citation_key: PADOContinuation20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/continuation-20261211/manifest.json"
raw_sha256: "801c6b119bf24ec49cca0767b9334ec8ebd796b729d592e4b588190fe3a1ef85"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-report-evidence-20261211-source, pado-algebraic-inversion-20261210-source, pado-se783-mask-20261210-source, pado-frozen-alias-replay-20261210-source]
tags: [pado, mixing-ratio, coverage, angular-momentum, detector-response]
---

# 取向曲线校准及有限误差下的可达幅比

## Summary

保留同线原偏振、角比和误差。用候选混合比在全离散高斯取向域的响应曲线下界校准一维覆盖，并分别验证原小幅比注入的重复精度、弱取向的精确反号双解及 Se 的两类分选响应。原严格全套仍未通过。

## Bibliographic Record

2026-12-11 续研。原 54 行及三核文献位置保留在上一版逐例表和报告。独立支线提供中等协方差、光子振幅及复合门证明，文件与输入哈希见原归档。

## Scope and Reading Depth

三个已知非奇异高斯相关工作模型各重放 54 行，11 条控制或缺项保留。重复证书对原 O06、N05 两条注入，以及固定原 Se 783.5 名义态分别给出范围。整自旋族的结论是单光子点角模型证明，有限根盒为合成反例。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PDC-01 | 白化的全取向响应曲线邻域概率由一条同起点的短线段下界。反演保留原精确根，固定名义 Se 783.5 在零相关下报约 $[-1.75212,-1.44250]$。 | proof and model-result | derived-and-replayed | `tube/README.md`，`tube/independent.json` |
| PDC-02 | 原 O06 P10、N05 P10 在已知相关 0.50 时，模型冻结的规则给严格重复下界 71.41226%、77.82200%。相关负侧有排除区。 | model-result | direct-computation | `moderate-correlation/O06-model-only-audit.json`，`N05-model-only-audit.json`，两条 `edge-exclusion.json` |
| PDC-03 | 两原角组上，升一阶 $J\ge2$ 与降一阶 $J\ge11/2$ 序列的有限弱取向区有异号且异主导的精确同点。二阶开口来自秩四辐射。 | proof and counterexample | derived-and-replayed | `weak-alias/calculation.md`，`weak-alias/checks.json` |
| PDC-04 | 同套 Se 乘积曝光下，偏振同环分选切换可产生 $-3.204943$ 与 $-2.036980$ 的精确同点。把同一假设响应迁移至 812.8 纯 E2 控制，原控制在声明模型中可排除该迁移。 | model-result | direct-computation | `se-factorized-gate/results.json` `fixed_factor_results` 与 `pure_controls` |

## Competing Interpretations and Limitations

曲线临界值以给定联合高斯误差为条件。其原点区间改善与逐次严格通过是两个判据。模型冻结只指构造程序的输入隔离；选择窗尺度和相关值参考了研究任务。Se 的候选门、因子与方位仍待同次逐对记录。已刊 Pr 与 Au 的实验不确定条件沿前版保留。固定原强制同点和共同误差律排除了原全套严格通过。

## Extracted Pages

[续研报告、期刊稿、逐例表和复算](../../raw/writing/pado/20261201-research/response-profile-study/continuation-20261211/README.md) · [交付回执](../../outputs/plans/20261211-pado-inverse-continuation/acceptance.md)
