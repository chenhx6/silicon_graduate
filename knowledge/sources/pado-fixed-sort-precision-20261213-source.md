---
type: source
title: "单点 P–ADO 固定产额严格通过、去重及同响应限制"
title_original: "Fixed-yield strict P–ADO precision, counting-unit aliases and same-response bounds"
aliases: [Se783 fixed yields strict pass, Se target-hit union, Pr two rivals shared denominator]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Fixed-input PADO fixed-sort precision continuation of 2026-12-13"
year: 2026
citation_key: PADOFixedSortPrecision20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/manifest.json"
raw_sha256: "ac5dda21f7864b1a00ab0949b8ff981bf77115e690938e23bbccd255ffe6e57a"
raw_storage_status: archived-local
archive_required: true
stability_file: "raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-local-stability/manifest.json"
stability_sha256: "e1f96096c73e20d084d2188b62ed05f719c944747d062972910a2697a5bda9da"
rounded_rho_file: "raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-rounded-rho/manifest.json"
rounded_rho_sha256: "16695a81cf625a53415c0beab18ebf34d441e4ec46d6fa58151c88916cd743df"
evidence_sources: [pado-mixed-response-20261213-source, pado-se-gate-window-audit-20261213-source, lv-2022-evidence-against-wobbling-135pr, pado-pr-known-response-precision-20261210-source]
tags: [pado, mixing-ratio, se80, pr135, confidence-coverage, detector-response]
---

# 单点 P–ADO 固定产额严格通过、去重及同响应限制

## Summary

Se 783.5 的三个候选门共用等权槽位与固定产额时，即使原点有连续多个拟合中心，也可通过原 20% 幅比精度。去重分选的另两个固定响应仍有宽间距同点。Pr 747.3、813.2 的同响应候选被两侧对手共同约束，原理论图线在固定取向下排除了一个共分母模型。

## Bibliographic Record

原 Se 读数、设备和门线见 Biswas 等 Phys. Lett. B **881**, 140929 (2026)，刊补 Eq. (2)、Table I。Pr 原读数、图线和门见 Lv 等 Phys. Lett. B **824**, 136840 (2022)，正文 Fig. 2、补充 Eqs. (1),(2)、Figs. 3,4 与 Table 1，以及冻结的 arXiv 作者 EPS 和终版矢量路径。

## Scope and Reading Depth

Se 的固定产额是 \((0.100,0.897,0.003)\)，两项工作标准误均为 0.03。三分量包括先发自旋 4 的纯 E2 门、先发自旋 0 的纯 E2 门与末端门。只读原 \(P,R_{\rm ADO}\)，全取向和射影幅比域遍历。按目标击中去重的候选另用相干三方向交集。Pr 保留两原实验角组和原 \(P,R_{\rm ac}\)，相关系数在各声明模型内变化。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PFS-1 | 固定三门 Se 候选在原两位小数下，确定性报告约 \([-1.793402,-1.366698]\)，独立高斯的全域覆盖至少 68.35097%，每个原点生成态严格重复至少 69.62039%。连续下分别至少 68.7533%、71.1040%，连续 \(\lvert\rho\rvert\le 1/128\) 仍至少 68.36144%、70.67072%。原点所有精确幅比在 \([-1.63884,-1.53039]\)，至少包含 \([-1.638,-1.531]\)。 | conditional-model-result | directed-fit atlas, coverage, all-generator power | [通过原精度及读出](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-positive/README.md) |
| PFS-2 | 任意共同联合高斯相关的方向反演在原两位小数给 \([-1.762,-1.417]\) 的外包，原覆盖至少 68.2962%。原舍入格的 1483 个闭子格各有精确生成态。统计区间结果与原窄报重复通过是不同证明。 | conditional-model-result | directional separation and full quantization-cell roots | [独立几何复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-exact/README.md) |
| PFS-3 | 两套固定去重候选分别有 \(-1.18,-0.92\) 及 \(-2.20,-1.35\) 精确回代原目标点。每对取共同加性误差时原 20% 严格重复至多 31.73%。第一个候选的两态主导多极相反。 | conditional-model-result | coherent three-direction response and interval contraction | [分选计量单位复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-event-union/PROOF.md) |
| PFS-4 | Pr 747.3 和 813.2 的固定候选同响应双对手分别给上界 33.97203%、39.09596%，适用于任意共同高斯相关。原图 Fig. 2(b,d) 的两条理论线均与固定取向的共享强度分母模型不相容，不能据图认定真实环权。 | conditional-model-result and source-analysis | two-rival likelihood inequality and independent vector-source determinant | [Pr 原件、拟合和相同误差界](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/pr/README.md) |
| PFS-5 | 固定 Se 产额、原误差及真幅比仍在 \([-1.63884,-1.53039]\) 时，两位小数确定性表允许真均值在原点的 0.00060 欧氏邻域变化，严格重复至少 68.82252%。这是远小于完整印刷舍入格的真均值稳定性下界。 | conditional-model-result | directed truth-band mass and Gaussian total variation | [局部真均值复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-local-stability/README.md) |
| PFS-6 | 重新校准原两个读数的完整两位小数格，\(\lvert\rho\rvert\le1/128\) 的确定性表在原点仍报 \([-1.793402,-1.366698]\)，全域覆盖至少 68.27454%，每个原点生成态严格重复至少 69.00983%。预校准随机化表分别至少 68.36148% 和 69.79000%。 | conditional-model-result | directed all-fit quantization and Gaussian correlation transfer | [舍入小相关闭带](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/se-rounded-rho/README.md) |

## Competing Interpretations and Limitations

固定产额的正证针对候选响应，不是已核定的 Se 原实验响应。Se 原排序的逐门权、哪些事件在每臂只计一次，以及 Pr 逐对峰的分选和原误差采样仍需证据。O09 的同律反号反例未被改变。原主 40 档 4/36、补充半整数 13/27、三核 25 条原实验记录仍保留。

## Extracted Pages

[更新图文报告和期刊作者稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-fixed-sort-precision-20261213/README.md) · [版本化文档回执](../../outputs/plans/20261213-pado-fixed-sort-precision/acceptance.md)
