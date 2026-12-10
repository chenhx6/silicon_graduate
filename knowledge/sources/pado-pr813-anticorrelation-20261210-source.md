---
type: source
title: "¹³⁵Pr 813.2 keV 近完全反相关时的原精度条件正例"
title_original: "Pr-135 813.2-keV attainable single-point precision near exact anticorrelation"
aliases: [Pr 813.2 anticorrelation, Pr 813.2 conditional attainable precision]
created: 2026-12-10
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Pr 813.2-keV certificate with the original point and original marginal errors"
year: 2026
citation_key: PADOPr813Anticorrelation20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pr813-anticorrelation-20261210/manifest.json"
raw_sha256: "35fb22f8b73d0ca957358190ed455baaa8ea1753a8099974e70d72d5cf1c20f2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, pado-pr-ring-polytope-20261210-source, pado-pr-known-response-precision-20261210-source]
tags: [pado, 135pr, mixing-ratio, gaussian-correlation, attainable-precision]
---

# Pr 813.2 keV 的已知近完全反相关正例

## Summary

原 $(-0.03,0.48)$、原标准误差 $(0.085,0.060)$ 及原四环极角。在构造的一套刊图相容固定响应中，已知 $\rho\in[-1,-0.99999915]$ 时，原点全域拟合包括 $\hat\delta\simeq-0.370916$，约一倍标准差置信投影的外包为 $[-0.423,-0.324]$。覆盖与严格重复下界均为 68.27007677%。使用同一残差阈值时，完全反相关端点的严格重复下界为 87.027%。原件未给足以证实这种响应和误差律的记录。

## Bibliographic Record

本课题复算证书。输入取自 Lv 等，Phys. Lett. B 824, 136840 (2022)，图 2(c)、表 1 及刊补式 (1)。

## Scope and Reading Depth

保留同一原点、原对称化边缘误差、已知固定协方差及同一核响应，遍历完整离散高斯取向。以小 $d$ 光子振幅和统计张量两种计算认证正、负两幅比图上的响应分离。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRA-1 | 该条件响应的原中心唯一精确幅比 $\delta\simeq-0.370916$。原点置信投影外包为 $[-0.423,-0.324]$。 | model-result | direct-computation | `certificate.json` `fixed_weight_construction`、`central_full_domain_fiber_check` 和 `original_observation_report` |
| PRA-2 | 窗外正向均值的标准化两观测之和严格大于 0.00405。满足触发和残差条件时，全局最优中心与精确根全部在窗内。若原生成态的联合残差也通过，真实幅比被覆盖。 | proof | derived | README「去取向及上限检查」，`certify.py` `check_kernel`、`choose_report` |
| PRA-3 | 认证相关域内最坏严格重复至少 68.27007677%，在 $\rho=-1$ 使用同一阈值时至少 87.027%。两个界均使用真态联合残差事件。 | model-result | direct-computation | `certificate.json` `uniform_strict_repeat_lower_among_listed_correlations`，`strict_repeat_at_rho_minus_one_lower`；`review/audit.json` |
| PRA-4 | 在 $\rho=-0.99999915$，原点的约一倍标准差外投影为 $[-0.40472754,-0.34400061]$，外集与内集的对应端差均约 $6.1\times10^{-6}$。恰好 $\rho=-1$ 的一维投影外包为 $[-0.37691401,-0.37091381]$，区间内集未认证。 | model-result | direct-computation | `certificate.json` `central_calibrated_projection` |
| PRA-5 | 只要求整个集合在真值窗内、含真并逐次保根时，相关条件可放宽到 $[-1,-0.999983]$。这条证书未覆盖每次拟合中心的两侧半宽。 | model-result | direct-computation | `certificate.json` `whole_amplitude_target_window_guard_wider_rho_domain` |

## Competing Interpretations and Limitations

构造使用原图相容四环响应。取向 $s=0$ 只用于构造原点真态，运行时保持完整取向域。截止相关系数远离已证中等相关的精度上界，两者合起来表明协方差实质改变条件可辨识性。真实相关和清洁门权待原采集核查，原全套定量验收仍未通过。

## Extracted Pages

[LaTeX 主报告后续算例与重放](../../raw/writing/pado/20261201-research/response-profile-study/pr813-anticorrelation-20261210/README.md)
