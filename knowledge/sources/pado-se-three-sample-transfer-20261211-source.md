---
type: source
title: "P–ADO 三核续研：名义统计前沿、Se 三样本转用与 Pr/Au 精度"
title_original: "Fixed-input P–ADO validation: scalar precision, three-sample Se transfer, and Pr/Au tests"
aliases: [PADO three-sample transfer, Se 783.5 scalar frontier, Au 462 joint gate]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO three-sample response audit and original precision frontier"
year: 2026
citation_key: PADOThreeSampleTransfer20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/three-sample-transfer-20261211/manifest.json"
raw_sha256: "2531568d9122da5f78fbca76a3d02014d7fbf56afe94b9783fa2e571e79bb876"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-validation-20261211-source, pado-se-dsam-transfer-closure-20261211-source, pado-pr-known-response-precision-20261210-source, pado-au-gate-provenance-20261210-source]
tags: [pado, 80se, 135pr, 187au, mixing-ratio, coincidence-response]
---

# P–ADO 三核续研：名义统计前沿、Se 三样本转用与 Pr/Au 精度

## Summary

在原误差、原极角和全离散高斯取向下，持续核查单点 P–ADO 有符号混合比。Se 783.5 的名义定量正例扩大到标定预算 0.445。同核控制的偏振、角比和寿命各用独立取向，可匹配控制和五环图读，若共用固定槽位的清洁曝光仍与目标原误差域冲突。原 Pr 813.2、Au 462 增加严格重复上界与实际校准判据。

## Bibliographic Record

2026-12-11 归档计算。Se 来自 Biswas 等 Phys. Lett. B 881, 140929 (2026) 主文表 1、PDF 5 图 4(a) 及刊补 PDF 14 图 3(a)、PDF 16 表 I。Pr 来自 Lv 等 Phys. Lett. B 824, 136840 (2022) 主文 PDF 3 图 2、表 1 及刊补式 (1)–(2)。Au 来自 Guo 等 Phys. Lett. B 828, 137010 (2022) 主文 PDF 3 图 3(b)，刊补 PDF 2 图 1(h,i,k,l) 与 PDF 3 误差口径。

## Scope and Reading Depth

原 40 针、14 条名义混合线、11 条对照或缺项的前版记录完整延续。本轮新证书只使用原输入检验 Se 783.5、Pr 813.2、Au 462。控制、图读、原净峰口径和旁路都作为响应校验。原混合注入的共同误差律及窗外根证明继续约束全套科学验收。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PST-1 | 固定名义 Se 与 $\lvert\rho\rvert\le1/8$，0.445 盒的名义中心 $-1.586446$，原点置信区间 $[-1.810001,-1.353183]$，严格重复至少 68.46581%。独立复核 1132 格及所有正定度量的精确拟合中心。 | model-result | independent-replay | `se-statistics/deterministic-445.json`、`metric-audit-445.json` |
| PST-2 | 名义标定预算 0.46347 的严格上界为 68.26987592%。四态共用 $\rho=-1/8$，允许两套盒内标定。三竞争态对偶积分已独立复核。 | proof and model-result | independent-replay | `se-statistics/dual-46347.json`、`rounding-audit-46347.json` |
| PST-3 | 固定点槽、清洁门和共用环曝光中，即使 1035.2 keV 的偏振、角比和寿命取向完全独立，两个自旋零控制及四个逐环显示比仍推出目标 $R_{\mathrm{ADO}}>0.503$，原矩形上沿为 0.5022889。另有同时匹配三条纯控与四个图读范围的曝光实例。 | proof and model-result | direct-computation | `response-audit.json` 的 `profile_exclusion_all_signed_charts`、`controls_and_four_figure_ratios_can_coexist` |
| PST-4 | 若只用寿命三环合计转用条件，有约 25 倍环对比、幅比 $-1.98394$ 的近点竞争态。覆盖同时包括它和名义生成态时，原相关带严格重复至多 61.4835%。 | model-result | direct-computation | `response-audit.json` 的 `response_union_rivals_using_only_three_ring_total` |
| PST-5 | Pr 813.2 刊图相容四环类任一已知权且原点可精确回代时，原固定高斯误差在 $\rho\in[-0.999484,1]$ 的严格重复至多 68.25949%。对 $[-0.95,1]$ 至多 58.89198%。原方差内占比至少 0.1032% 的独立项足以进入排除带。 | model-result | independent-replay | `pr813/pr813-certificate.json` 的 `independent_radiation_implementations` 与 `experimental_thresholds` |
| PST-6 | Au 462 原单位增益点角响应的 68.27% 置信域外包约 $[-7.08345,-0.03303]$。原独立高斯时纯净模型的 0.10 半宽严格重复至多约 40.89%。联动 E1 模型允许原中心的混入份额小于 15.30%，原刊补的 400 keV 双比读图不能核定实际门混入。 | model-result | direct-computation | `au462/replay_462.json`、`control400.json`、`pair_bound.json` |

## Competing Interpretations and Limitations

名义标定盒和候选符合门不代表已验证的实际响应。Se 0.503 界要求固定点槽、清洁级联、同一计数尺度及从寿命到控制、目标的环曝光转用。四个显示范围来自图窗和本底敏感性，未赋予统计覆盖。Pr 和 Au 的上界各自依赖声明响应和联合误差。实际逐门背景、曝光、协方差仍待原采集证据。原全套严格定量受 O09 的有限取向反号同点排除。

## Extracted Pages

[图文报告、独立期刊稿、完整逐例表及复算](../../raw/writing/pado/20261201-research/response-profile-study/three-sample-transfer-20261211/README.md) · [交付验收](../../outputs/plans/20261211-pado-three-sample-transfer/acceptance.md)
