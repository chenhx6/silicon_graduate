---
type: source
title: "¹⁸⁷Au 各向同性真门的开角界与原 P–ADO 相容性"
title_original: "Angle-independent Au-187 isotropic upstream gate response bounds"
aliases: [Au-187 upstream gate angle bound, Au 376 and 462 isotropic gate check]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Guo Au-187 original summary measurements and Urban upstream cascades, isotropic endpoint"
year: 2026
citation_key: PADOAuOpeningBound20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/au-opening-bound/manifest.json"
raw_sha256: "0a0425a944ce4bd476f0077dc91e75d6544e08431ca5cd872ed62e02e8e01ef2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [guo-2022-low-spin-wobbling-187au, pado-known-correlation-precision-20261209-source, pado-pr-au-acquisition-20261209-source]
tags: [pado, mixing-ratio, detector-response, au187]
---

# ¹⁸⁷Au 各向同性真门的开角界与原 P–ADO 相容性

## Bibliographic Record

Guo Au-187 original summary measurements and Urban upstream cascades, isotropic endpoint。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/au-opening-bound/manifest.json)，共 3 项。

## Summary

在原 154°/90°、单位角组尺度、门前各向同性及给定纯前馈级联的条件下，对任意开角、非负配对以及同一个带号混合比建立角比界。376 keV 的候选真门族全部在原误差盒之外。462 keV 的原中心同样低于该族下界，原误差盒中仍有明确相容的幅比和配对。

## Scope and Reading Depth

原观测及误差取 Guo 2022 主文 Fig. 3 及刊补第 1–3 页，采用原工作数据的对称化误差。取原 376 门中的 316、319、400、565 keV 真门子集，以及 462 的 316、400 keV 清洁路径。纯拉伸级联和 E1 门的定位见 Urban 独立级联数据及已核算的共门文档。范围覆盖所有开角、正负项目幅值、纯 E2 和任意分环非负权，母态取向只在各向同性端点。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AOB-1 | 376 keV 的角比在声明模型内至少为 0.6053320，超过原边缘矩形的上端 0.46050。若只用额外角比乘数，进入矩形需 $k\le0.76074$。 | model-result | direct | `certificate.json`，`cases/376` |
| AOB-2 | 462 keV 的同幅比、任意配对条件角比下界为 0.616。原中心 0.42 在其外，而原误差矩形的上端为 0.62445。 | model-result | direct | `certificate.json`，`cases/462/same_delta_ratio_certificate` |
| AOB-3 | 462 keV 的 316.50 keV 真门模型可在 $\delta=-0.917$ 提供 $(P,R)\simeq(0.02417,0.61604)$，两项都进入原误差构造。 | model-result | direct | `certificate.json`，`462_compatible_marginal_box` |

## Competing Interpretations and Limitations

本文仅排查所列清洁门和各向同性端点。结果与有限取向、其他原门、混峰和相对曝光分选仍可同时成立，不作为固定原输入的全域精度或真实混合比验收。

## Extracted Pages

[开角与真门的区间复算](../../raw/writing/pado/20261201-research/response-profile-study/au-opening-bound/README.md) · [原门实验核证](../../raw/writing/pado/20261201-research/correlation-study/au/README.md)
