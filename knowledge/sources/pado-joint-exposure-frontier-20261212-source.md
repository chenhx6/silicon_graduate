---
type: source
title: "单点 P–ADO 的联合曝光前沿与半整数验收"
title_original: "Joint exposure frontier and half-integer validation for signed mixing ratios"
aliases: [Se783 cap55 strict precision, PADO pure-control angular classes, low-spin single-point validation]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se clean-gate joint exposure frontier and half-integer grid closure, 2026-12-12"
year: 2026
citation_key: PADOJointExposure20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/manifest.json"
raw_sha256: "8fd005c38b3a8222923944e99f7de402e67764358a238bde3a594b66dd3adad4"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-four-control-family-next-20261212-source, pado-se-ordered-gate-trace-20261211-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, pado-au462-both-signs-20261212-source]
tags: [pado, mixing-ratio, se80, detector-response, confidence-coverage, identifiability]
---

# 单点 P–ADO 的联合曝光前沿与半整数验收

## Summary

保持 783.5 keV 的原两观测、误差、角组及全取向域。用同一曝光向量对两个标准化均值作联合可行性筛除，将清洁门四控制候选族的原点严格定量通过界推到臂内曝光权比 55。窗外竞争和全局拟合中心宽度的联合限制将排除界推进到 75。建立从纯级联有序角类检验有效曝光的可执行程序。原 40 档整数主验收的 4/36 不变。补充半整数网格完整判定为 13 个正证和 27 个排除。

## Bibliographic Record

原 Se 观测、角组及四条纯控见 Biswas 等刊补 PDF 3–4 的式 (2) 和 PDF 16 表 I。665.8 keV 是主文 PDF 2 Fig. 1(b,c) 的展示门。逐线使用该门及所有探测器事件权仍缺原分选。原 Pr 747.3 偏振用上游 450.2 keV 门见 Lv 等刊补 Fig. 3。限幅试验、逐域证明与图文见[归档入口](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/README.md)。

## Scope and Reading Depth

候选四纯线各自原边缘窗限制真响应。同一权向量用于所有候选核，近臂权共同、两臂分别归一，相对归一取 1。正证以连续目标观察、原标准差和声明的高斯相关界为统计前提。共用表的中心是该曝光族的全部联合全局拟合中心，固定响应的正残差最优中心属于不同对象。纯控计数与读表覆盖预算是固定样本的条件结果。独立审查逐类核对解析强度、二项尾方向、覆盖事件关系及理想计数充分量。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| JEF-1 | Se 783.5 的曝光上限 55 时，全部原点联合中心在 $[-2.165,-2.027]$，表报 $[-2.429999,-1.765601]$，全域覆盖至少 69.00236%，严格重复至少 68.50197%。曝光上限 48 的联合表亦通过。 | conditional-model-result | verified-joint-mean-enclosure-and-probability | [同一曝光向量证书](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/se783/cap55.md) |
| JEF-2 | 允许权比至多 75 时，窗外对手和必违反逐中心宽度的观测矩形使任何全域保覆盖、保联合中心的规则对参考态严格重复至多 67.92469%。权比至多 76 和 77 分别有较少限制的独立反例。 | conditional-model-result | directed-physical-competitors-and-likelihood-ratio-bound | [功效、反例量词及复算](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/se783/README.md) |
| JEF-3 | 现有点槽 40 近和 33 远可并为 21、16 个响应类。纯级联唯一、无权事例的条件二项模型允许对类平均权比作固定样本检验。先定 55 的表，校准未启用时全域回退，组合覆盖至少为 55 的目标覆盖和一减误启用率两者的较小者。 | conditional-model-result | analytic-azimuth-symmetry-and-audited-binomial-test | [角类映射、计数和复算](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/calibration/README.md) |
| JEF-4 | 固定同一张 55 表，原高斯边缘不变、未知逐态相关绝对值至多 0.02 时，全域覆盖至少 68.34574%、严格重复至少 68.40208%。相关绝对值至多 0.005 且纯控漏启用至多 0.002 时，联合严格重复至少 68.28075%。 | conditional-model-result | directed-density-ratio-expansion | [相关扰动和校准损失界](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/se783/cap55-correlation.json) |
| JEF-5 | 补充半整数 40 档全部判定。新 N09、O08、N05 的原点报告分别为 $[4.005,5.995]$、$[0.9005,1.0995]$、$[-0.1995,-0.001]$，共用规则的严格重复下界分别为 76.16859%、70.60599%、69.59741%。总计 13 可达、27 排除。 | conditional-model-result | directed-coverage-and-independent-ellipse-quadrature | [新两档](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/halfspin/README.md) · [最后 N05](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/halfspin-n05/README.md) |

上限 60 的联合原点中心已收至 $[-2.182,-2.034]$。完整候选格池有可行反例，漏盖率至少 39.53483%。这项证据限于已构建的格池，60 倍整个响应族仍未判。 [60 倍复算](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/se783/cap60/README.md)

独立泊松的信号区与旁带还可通过同一方向的条件多项检验纳入校准。单对证据在任意非负背景强度下期望至多 1，已对有理数零假设作有限核对并重放两组合成计数。实际旁带尺度、背景形状和真峰串入仍需原分选。 [旁带扩展](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/calibration/sideband.md)

## Competing Interpretations and Limitations

实际臂内类平均权、真实有序门、能量效率转用和联合误差仍未核定。条件二项和旁带泊松检验适用于原整数计数，并按固定样本解释。对扣本底净面积或反复查看后启用，须另建抽样模型。类平均权比是等价响应的最小可实现权比，实际单个探测器曝光可能跨度更大。原整数 O09 异号精确同点仍独立排除全 40 档通过。Pr 和 Au 的有序门、污染与误差条件沿前一报告保留。

## Extracted Pages

[中文补充报告](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/report.pdf) · [中文期刊作者稿与 LaTeX](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/journal-npr-revision/README.md) · [计数检验独立审查](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212/calibration/independent-review.md) · [双交付验收](../../outputs/plans/20261212-pado-joint-exposure-frontier/acceptance.md)
