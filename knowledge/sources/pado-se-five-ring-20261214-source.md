---
type: source
title: "硒五环显示谱、分段曝光与目标单点的条件精度"
title_original: "Five-ring yields and fixed-exposure P–ADO inversion for Se 783.5 keV"
aliases: [Se five ring yields, Se 84 observation cells]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO five-ring and reciprocal exposure mixtures, 2026-12-14"
year: 2026
citation_key: PADOSeFiveRing20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/manifest.json"
raw_sha256: "a6c43ac8fbed3427dfeb3d31b9d659861d155d3c8b556f5ced1b7532c3c9a944"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-reciprocal-20261214-source, pado-se-dsam-transfer-closure-20261211-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, reciprocal-exposure, coverage]
---

# 硒五环显示谱、分段曝光与目标单点的条件精度

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，主文图 4(a) 与同源刊补图 3(a)，刊补表 I。1035.2 keV 寿命图黑谱减图示本底，1028–1043 keV 积分。 [刊补图](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=14)

## Scope and Reading Depth

使用原 783.5 keV 的 $(P,R)=(0.18,0.46)$、两个 0.03 标准误和完整有号及取向域。分段累加同一组槽因子的互易乘积权后作臂内归一。按共用洁净 665.8 keV 门、全部其它 Clover、候选 3 度半孔径和方位检验。四条纯线与分环图参与响应候选筛选，目标查表只读两量。

## Summary

若寿命图可转用，前一轮七组具体响应均与原图远近环面积比冲突。新候选同时匹配四条控制线误差窗与同一次积分的四个环比。固定八成分候选可通过原严格宽度。另一套符合相同对照要求的响应给出分离的目标根。 [报告第 9、10 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/report.pdf#page=8)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| FR-1 | 旧双根例即使寿命取向自由，远近面积比仍至少 4.22362，图读上沿取 1.09。共用分选、五环窗和两个自旋零控制窗下，至少一段单槽最大最小权比须超过 30。 | model-result | 92 joint boxes and 16384 vertices | [逐态寿命谱和分离证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/bounds.json) |
| FR-2 | 八成分候选 A 的唯一精确根为约 $-1.897007$，$s=0.276847$，原点报 $[-2.10,-1.70]$。原高斯边缘依赖任意，固定规则全域覆盖至少 68.29888%，完整印刷真均值格严格成功至少 69.25278%。 | model-result | independent rational audit and vector spherical harmonics | [独立全域复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/review/README.md) |
| FR-3 | 候选 B 同样符合四条纯线误差窗及同一幅图四个环比，原点唯一根约 $-2.40000$。两套报告并集为 $[-2.95,-1.70]$。在目标共同加性误差下两根互在对方 20% 窗外，要求逐态覆盖时严格成功率各至多 31.73%。 | model-result | second physical response and common-law bound | [反演与并集](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/README.md) |

## Competing Interpretations and Limitations

主文与刊补的寿命资料来自同一组观测。环间重标、近邻峰或分选门不同都会改变转用条件。A 和 B 的单段槽权比分别为 45 和 120，真实运行段未识别。A 的最小纯线入窗余量约 0.0000363。覆盖与严格重复是冻结后逐态的结论。原全套严格验收仍有 O09 同律反例。

## Extracted Pages

[原表](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16) · [新版中文期刊稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-five-ring-20261214/journal-npr/paper.pdf)
