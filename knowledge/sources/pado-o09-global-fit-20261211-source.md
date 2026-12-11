---
type: source
title: "原 P–ADO 的全局拟合精度上界及三核证据续验"
title_original: "Global-fit precision bounds for the original single-point P–ADO problem"
aliases: [PADO O09 global fit, N07 strong negative correlation, O05 smaller gap, Se Kr mirror-ring response]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 original-input fit exclusion, correlation and gate review"
year: 2026
citation_key: PADOGlobalFitO0920261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/o09-global-fit-20261211/manifest.json"
raw_sha256: "725a2c7261605ba20bb140bc1001d02b7966308673760d14a2cea36a5c08d14c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-angle-threshold-20261211-source, pado-o09-forbidden-root-20261210-source, pado-joint-validation-20261211-source, pado-se-ordered-gate-trace-20261211-source]
tags: [pado, mixing-ratio, global-fit, confidence-set, 80se, 82kr]
---

# 原 P–ADO 的全局拟合精度上界及三核证据续验

## Bibliographic Record

2026 年 12 月 11 日固定输入的响应和统计续研。实验核验依赖 Biswas 等主文与刊补，以及同批 \(^{82}\)Kr 的 Rajbanshi 等刊补五环图和 Rahaman 等原采集方法。近邻的既有证书见 [[pado-angle-threshold-20261211-source]]。

## Scope and Reading Depth

完整原 `01-research-question.md`、冻结两几何和两档误差不变。对 O09 重算任一全域最优中心必须在原精度区间内时的失败域。两种图、纯 \(E2\) 以及离散高斯取向全域保持。实测 Se 检验使用原门谱和同批 Kr 的镜向角组，区分显示量与实际计数。三核 40/14/11 逐例证据继承到新版台账。

## Summary

原 O09 即使没有精确原像，也有大量读数只能由原精度窗外的参数取得最优拟合。N07 与 O05 的原输入仍存在条件正证。Se 的独立性和候选响应可用原事件交集与镜向环记录检验。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| GF-1 | 保留全部全域最优中心时，O09 在原两档已知零相关高斯模型的严格重复率上界为 6.32443%、6.64062%。同时认证旧窗外精确根和新窗外锚点比较。 | model-result | independent-replay | `certificate.json`、`independent.json` |
| GF-2 | 固定零相关拟合度量，只给两原正态边缘时，联合依赖任意的严格重复上界为 11.76103%、12.38845%。换拟合度量须回到精确根及共律反例。 | model-result | direct-computation | `certificate.json` 的 `arbitrary_copula_upper_for_zero_correlation_fitting_criterion` |
| GF-3 | N07 P10 在 \([-1,-0.50]\) 共用确定性表，覆盖至少 68.27027%，严格重复至少 68.93787%。原点唯一中心 \(+0.5\)，区间 \([0.40390725,0.59609275]\)。 | model-result | independent-replay | `n07/n07-final-certificate.json` |
| GF-4 | O05 P10 新负界到 0.2265255，新正证从 0.226915 开始。未决间隔宽 0.0003895。 | model-result | independent-replay | `o05/negative-certificate.json`、`o05/positive-certificate.json` |
| GF-5 | Kr 1044.2 keV 刊补的 40°/140° 图读约 1.0114。声明的同尺度原单台产额、镜向接受和命中权转用下，A/B 至多约 0.96514/0.96849，低于图读下沿约 0.9791。目标 783.5 的原窗及旁带需要排查 793.5 馈入与纯控制的逐事例交集。 | task-inference | independently-replayed model and graph audit | `se-response/REPORT.md` 与 `results.json`，Kr 刊补 PDF 12 图 3、Se 刊补 PDF 16 表 I |

## Competing Interpretations and Limitations

新 O09 小上界依赖原逐次保全部中心和规定的拟合度量。完全共律的 31.73% 两态上界独立于中心估计器。N07、O05 的新正证均要求适用的原高斯相关带。公开 Se 材料尚不能裁决目标同次曝光、原联合误差和逐事例分流。因此原全套定量仍无法通过。

## Extracted Pages

报告第 1 页给原 Se 双侧例与方法，第 2 页给 O09 全局失败域，第 3 页给 N07 和 O05 正反证及 Se 分选核查。 [新版研究报告、独立稿和完整台账](../../raw/writing/pado/20261201-research/response-profile-study/o09-global-fit-20261211/README.md)
