---
type: source
title: "四条纯控制约束下的单点 P–ADO 定量精度"
title_original: "Signed single-point P–ADO inference across admissible detector exposures"
aliases: [Se 783 four-control exposure family, PADO rounded exposure-robust table, Pr 747 upstream mixing gate]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se clean coincidence exposure families, Pr 747 upstream gate, and half-integer PADO, 2026-12-12"
year: 2026
citation_key: PADOExposureFamily20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/manifest.json"
raw_sha256: "5bfc1f7b019c9ef575e6526282f83793af134ba0cbfc818b430bfff2cc1e7443"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-clean-gate-precision-next-20261212-source, pado-se-1035-control-falsification-20261212-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, pado-au462-both-signs-20261212-source]
tags: [pado, mixing-ratio, identifiability, se80, pr135, confidence-coverage]
---

# 四条纯控制约束下的单点 P–ADO 定量精度

## Summary

原目标 $P,R_{\mathrm{ADO}}$、角组、误差与完整离散高斯取向保持。清洁门四控制的 Se 783.5 未知曝光族给出严格正证、原点原误差区间和更宽曝光族的规则无关精度界。Pr 747.3 的上游混合门给原误差精度上界。Se 671.8 分清共点双根与固定误差重复精度。补充半整数新增五档正证，原整数 40 档保留 4 可达、36 排除。

## Bibliographic Record

Biswas 等刊补 PDF 3–4 页、式 (2) 与表 I（PDF 16）给 Se 原角组、两量、误差和四条纯控制，主文图 1 的 665.8 keV 是展示门。Lv 等主文 PDF 2–3 的图 1、表 1 给 450.2 与 747.3 的顺序和原读数。刊补 PDF 3–4 的图 3 与选门段核到 Pr 747.3 真实偏振门。相关报告、原稿、数值与来源身份见 [研究归档](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/README.md)。

## Scope and Reading Depth

Se 的五线共同清洁门、配对点槽、两臂独立归一、共同近臂权与相对归一 1 是候选响应。四条纯线的真响应需落在固定的原边缘误差窗内，原项的覆盖仅针对目标两量。两套 Se 查表规则围绕已发表点设计和冻结，覆盖和重复承诺适用于固定表。额外十读数联合模型仅用于反例，显式保留各线的原标准误及共同高斯协方差条件。Pr 的上游混合门在候选分环曝光下构建，角比实际门、本底和联合误差未获原始记录。所有统计界和外包均沿唯一原题设与两项对称误差工作律。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| EFC-1 | Se 783.5 的臂内正权比各至多 40 时，所有原点中心在 $[-2.078,-2.068]$，原两项误差盘外包 $[-2.45,-1.71]$。连续共用表全域覆盖至少 69.15210%，对每个原点生成态严格重复至少 74.78433%。 | conditional-model-result | closed-physical-fibre-and-verified-continuous-coverage | [原点及全族严格证书](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/se783/uniform40/README.md) |
| EFC-2 | 同一曝光族、完整两位小数舍入格，原点报 $[-2.444399,-1.699401]$。独立时覆盖至少 69.49408%、严格重复至少 70.31815%，允许每态未知高斯相关绝对值至多 0.036 时仍至少 68.28332%、70.25331%。 | conditional-model-result | rounded-observation-belt-and-bounded-density-perturbation | [舍入与相关带](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/se783/uniform40/README.md) |
| EFC-3 | 权比至多 39.50 时四条纯控制无法共用声明的候选响应。权比至多 60 的精确根外包 $[-2.30,-1.92]$，原误差投影外包 $[-2.60,-1.69]$。在上限 80、100 时，原两量规则的严格重复率分别至多 67.43044%、55.26822%。即使纳入四控制测量，原独立高斯联合模型的竞争态仍给 67.61206%、58.02611% 上界。 | conditional-model-result | directed-bernstein-exclusion-and-independent-witness-replay | [曝光可行性及规则无关上界](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/se783/README.md) |
| EFC-4 | Pr 747.3 原偏振用上游 450.2 混合门。在固定候选有序响应中，原点唯一精确中心约 $-0.52639328$，原误差的边缘置信外包 $[-1.938,-0.2708]$。全共同高斯相关下，原半宽 0.10 严格成功至多 44.1291%。同次 Nd 的近窗路径身份与面积限分开核验。 | source-located-plus-conditional-model-result | independent-complex-amplitude-replay-and-window-trace | [拟合、功效界和门轴标记](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/pr747/README.md) |
| EFC-5 | Se 671.8 的固定清洁候选有两个精确根约 $+0.118,+0.2002765$。原零相关两根的严格上界 41.68025%、51.58831%。共同相关在 $[-1,-0.99998]$ 时同一张保根表的严格下界均为 68.59961%。 | conditional-model-result | global-root-isolation-and-common-covariance-band | [完整有向证明](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/se671/README.md) |
| EFC-6 | 半整数补充的 26°/P10 新通过 $+1,-5$，125°/P10 新通过 $+0.1$，26°/P20、125°/P20 分别新通过 $-5,+0.5$。重复下界分别为 76.12384%、75.87037%、70.99747%、69.92974%、70.70147%。补充网格累计 10 正证、27 排除、3 未判。 | conditional-model-result | directed-global-ellipse-projection-and-substate-replay | [逐线与注入总账](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/response-status.json) |

## Competing Interpretations and Limitations

候选曝光约束与实际仪器响应的转用需要原逐对曝光、伙伴窗、污染净峰与协方差。相容的正例和更宽响应族的反例使用不同量词。原 40 档的异号、异主导同律反例仍排除全套原精度。Pr 和 Au 原窗口的定量上界与 Se 的条件正证不互相迁移。当前可复算报告和作者稿为内部研究成果，保留作者信息占位与实验核定边界。

## Extracted Pages

[中文图文报告](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/report.pdf) · [中文作者稿](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/journal-npr-revision/README.md) · [独立数值审查](../../raw/writing/pado/20261201-research/response-profile-study/four-control-family-next-20261212/se783/review/review.md) · [双产物验收](../../outputs/plans/20261212-pado-four-control-family-next/acceptance.md)
