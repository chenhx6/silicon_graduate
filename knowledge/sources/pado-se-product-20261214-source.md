---
type: source
title: "硒单点的乘积曝光、共享环效率和严格重复率"
title_original: "Se P–ADO inversion with product exposure and a shared ring-efficiency family"
aliases: [Se product exposure, Se 95 cell inversion]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO product response and precision, 2026-12-14"
year: 2026
citation_key: PADOSeProduct20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/manifest.json"
raw_sha256: "d52731bd8e37aa4c5016bd0a1d73d3a8e9f1baf3055ceee04448c79bfecd9e7e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-free-weights-20261213-source, pado-marginal-belt-20261213-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, product-exposure, gaussian-marginals]
---

# 硒单点的乘积曝光、共享环效率和严格重复率

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补式 (2) 和表 I。原 783.5 keV 目标两数为 $(0.18,0.46)$，两个工作误差均为 0.03。812.8 keV 纯线角比为 $1.72(13)$。 [原表](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16)

## Scope and Reading Depth

沿用洁净 665.8 keV 末级门候选、固定偏振响应、3 度半孔径、跨环角比、增益 $[0.975,1.165]$ 及各臂逐对 40% 归一曝光下限。取向与幅比遍历全域。只以目标两数反演，事后用纯线核查转用条件。研究在两臂分别因式分解之外，另取两光子共用的单参数环效率路径。

## Summary

共同环模型的 95 格报告在小相关联合高斯律和原真均值中心达到严格精度，印刷真均值格内另有未通过的状态。纯线数据对环效率路径转用给出反证。 [报告第 6 节及图 3](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/report.pdf#page=5)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SP-1 | 任意高斯边缘依赖的固定单侧检验给一般乘积权下的原点置信外包 $[-1.480,-1.085]$。共用环参数路径给 $[-1.480,-1.098]$，精确根外包 $[-1.36112,-1.27035]$。 | model-result | directed full-domain exclusion | [几何与逐段核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/limits.json) |
| SP-2 | 固定 95 格、联合高斯相关绝对值至多 0.04，环路径下原点报 $[-1.4927,-1.1252]$，代表根 $-1.31574$。全域覆盖至少 68.2751%，原中心所有生成态严格成功至少 69.0866%，真均值各偏离至多 0.00018 时至少 68.6536%。格内真均值 $(0.1848,0.4648)$ 在独立高斯下该表至多 66.7793%。 | model-result | Hermite remainder and mean interpolation over 62 arcs | [相关闭段与严格重复](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/correlation.json) |
| SP-3 | 有连续的零协方差高斯边缘耦合。在原点真值 $-1.36107$，任何保留整个读数格全部可能拟合并要求相对每个拟合根两侧 20% 的规则严格成功至多 63.164%。 | model-result | forced exact roots and rational coupling | [失败格、连续耦合及适用范围](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/README.md) |
| SP-4 | 812.8 纯线若适用相同响应条件，其真角比在一般乘积权及环路径下分别至多 1.583394、1.312195，计入舍入的单侧高斯尾概率至多 0.155684、0.000973。 | model-result | product extrema and conditional control audit | [逐臂极值及原刊对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/limits.json) |

## Competing Interpretations and Limitations

所取环路径来自槽数和 40% 下限的构造，实际门、曝光和偏振核尚未核定。联合高斯律的有限邻域正证与任意高斯边缘下的反例条件各异。全套严格验收仍受原 O09 同律反例限制。

## Extracted Pages

[图文报告和源码入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/README.md) · [95 个闭格的全根与图像见证](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-product-20261214/cells.json)
