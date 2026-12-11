---
type: source
title: "单点 P–ADO 的共用多窗口定量及同次响应核查"
title_original: "Shared multi-window P–ADO precision with original detector and response inputs"
aliases: [PADO common selector, PADO N06 N07 common rule, N01 N07 joint selection, Pr726 reference]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO model-grid and conditional response continuation"
year: 2026
citation_key: PADOMultiWindow20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/multi-window-selector-20261211/manifest.json"
raw_sha256: "7ef222139d0d40d0fc33dbc68b3a3092ba0490460fbe89b222b411e21d5b7f4b"
raw_storage_status: archived-local
archive_required: true
archive_query_file: "raw/papers/gpt/query/20261211-pado-se671-controls/manifest.json"
archive_query_sha256: "e8272a99ba0b8bed375d79efe977fdceec3280312046c8ecbcfa817e6ec76ce0"
evidence_sources: [pado-o09-global-fit-20261211-source, pado-n07-edge-20261211-source, pado-angle-threshold-20261211-source, pado-frozen-repeat-followup-20261211-source]
tags: [pado, mixing-ratio, full-domain, joint-calibration, 135pr, 80se]
---

# 单点 P–ADO 的共用多窗口定量及同次响应核查

## Bibliographic Record

2026 年 12 月 11 日原输入连续研究。实验依据为 Biswas 等 \(^{80}\mathrm{Se}\)、Lv 等 \(^{135}\mathrm{Pr}\) 原刊及刊补。补充取得 NNDC 的历史 Coulomb excitation 分项评价 PDF 与已请求的公开条目。历史评价所用反应与本次 Se 在束实验独立，不能替代实际有序门和配对权。

## Scope and Reading Depth

固定唯一原题、原两角组与两档误差。名义 26° P10 规则用同一对读数分流，完整射影幅比和离散高斯取向域保留。同时核查真实 Pr 同母态控制和 Se 原 671.8 清洁门/直达曝光的可能竞争解释。

## Summary

多窗查表由本次观测选区间而不要求先指定取向、真幅比或注入编号。两项共用规则各有两个原例达到原严格重复。另两条真实线的控制和级联提供了新的条件证据，但原实际响应未核定。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MWS-1 | 原 26° P10、\(\rho\in[-0.4375,-0.40625]\)，同一多窗表覆盖至少 68.27001611%。N06、N07 的严格重复至少 82.03285102%、69.12676219%。 | model-result | direct-computation and continuous certification | `certificate.json` 的 `coverage_by_chart`、`global_fit_center_recheck`、`original_N_P10_evaluations` |
| MWS-2 | 强负相关的共同规则在精度带 \([-0.993,-0.9738]\) 给 N01、N07 至少 68.3012350%、84.4994224% 严格重复。额外错门漏报小于 \(10^{-27}\)，含原全域中心。 | model-result | independent-replay | `strong-negative/replay.json`、`exterior.json` 和 `README.md` |
| MWS-3 | Pr 813.2 的同母态 726.0 纯 E2，按 \(\pm4^\circ\) 有效角窗和逐环最多 1% 归一上浮，可条件排除非负精确中心。扩到 \(\pm5^\circ\)，单位转用已可给正 \(+1000\) 精确见证。 | model-result | independent-replay with two angular kernels | `pr813/pr726-transfer.json`，刊补 PDF 5 表 1 |
| MWS-4 | Se 671.8 同一清洁门条件的原点双解为 \(+0.075,+0.178\)。另一条件模型允许 10.8% 直达有效曝光后，在原有利相关带严格成功率至多 68.13781%。 | model-result | independent-replay | `se671/certificate.json` 的 `clean`、`bypass`，原表及 NNDC 分项评价另列 |

## Competing Interpretations and Limitations

多窗口规则的候选窗口和权重依据已知研究条件，编译没有读冻结原 \(P,R\) 或生成取向。强负相关规则的两张底表在开发时使用原例。实际运行均只用当次两项读数及既定设计条件。实测 Pr、Se 的角组有效接受、门转用及联合误差仍需原分选证据。原 O09 共律反号同点继续排除原全部严格通过。

## Extracted Pages

[现行报告、独立期刊稿、40/14/11 台账及统计复算](../../raw/writing/pado/20261201-research/response-profile-study/multi-window-selector-20261211/README.md)
