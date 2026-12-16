---
type: source
title: "Microscopic description of quadrupole-octupole coupling in Sm and Gd isotopes with the Gogny Energy Density Functional"
aliases: [rodriguez-guzman-2012-sm-gd-quadrupole-octupole]
created: 2026-10-29
updated: 2026-11-22
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: deep-read
title_original: "Microscopic description of quadrupole-octupole coupling in Sm and Gd isotopes with the Gogny Energy Density Functional"
authors: ["R. Rodríguez-Guzmán", "L. M. Robledo", "P. Sarriguren"]
year: 2012
journal: "Phys. Rev. C"
volume: "86"
pages: "034336"
doi: "10.1103/PhysRevC.86.034336"
citation_key: "rodriguezguzman_2012_ra-microscopic-description"
canonical_source: "Phys. Rev. C 86, 034336 (2012); arXiv:1209.2518v1"
source_url: "https://arxiv.org/abs/1209.2518v1"
raw_file: "raw/papers/gpt/learning-daily/20261028-DAY26-octupole-correlation-e1-e3-magnetic-rotation/2012-rodriguez-guzman-sm-gd.pdf"
raw_storage_status: raw-pdf-archived
raw_sha256: "9f782b344bfd02b6fc3fcd224f3d14235fd9857339a524ae0802859549663642"
nuclei: [Ra, Th, Ba, Sm]
observables: [potential-energy-surface, octupole-deformation, excitation-energy]
methods: [Gogny-HFB, collective-dynamics]
tags: [octupole, double-well, mean-field, model-boundary]
---

# Microscopic description of quadrupole-octupole coupling in Sm and Gd isotopes with the Gogny Energy Density Functional

## Bibliographic Record

arXiv API提供的题名、作者和DOI与实际PDF首页相符；期刊卷页由API记录或DOI字段所指书目信息记录。取得1209.2518v1预印本，31页、631428 bytes，已归档至 `raw/papers/gpt/learning-daily/20261028-DAY26-octupole-correlation-e1-e3-magnetic-rotation/2012-rodriguez-guzman-sm-gd.pdf`。

## Summary

本工作利用 Gogny D1S 与 D1M 泛函微观研究了 Sm 与 Gd 同位素的四极-八极自由度耦合。计算发现 146Sm 为八极球形，而 150Sm 具备破缺反射对称性的浅极小（能量增益 105–204 keV），阐明了稀土区中子数增加诱发的八极软化与相界演化。

## Scope and Reading Depth

核定本地 arXiv v1 全文 PDF1–31。阅读范围含静态 HFB 与势能曲线、宇称投影的 2D-GCM、动力学矩、跃迁对比、1D 与 2D 关联能比较及结论、参考文献。未复现求解。

## Key Results

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| RG12-1 | 146Sm 在 D1S 与 D1M 泛函下均保持八极球形 Q30=0，而 148,150Sm 发展出有限八极形变极小。 | model-result | derived | PDF p.4, Table I | true |
| RG12-2 | 150Sm 自发破缺反射对称性的平均场能量增益仅为 204 keV (D1S) 与 105 keV (D1M)，呈现典型浅八极软阱。 | model-result | derived | PDF p.12 | true |
| RG12-3 | 文中用费米面附近具有适当角动量差的轨道解释 150Sm 的八极关联。这个解释依赖所算单粒子结构。 | model-analysis | derived | PDF pp.14–15 | true |
| RG12-4 | Tables III–IV 的动力学 \(\bar Q_{30}\) 是宇称投影后从集体波函数构造的量。静态 HFB 极小在 \(Q_{30}=0\) 的若干核仍有有限的动力学八极幅度。对于本文所算 Sm/Gd 核，Fig. 11 中两项一维关联能之和接近二维 GCM 关联能。作者将近似可加性限于所算核与模型。 | model-result | derived | PDF14 Tables III–IV; PDF24 Fig. 11; PDF pp.27–28 | true |

## Competing Interpretations and Limitations

PES及极小值深度均为给定EDF与变分约束下的模型输出；既不是实验测得势垒，也不等于宇称劈裂。惯性、零点修正、投影与组态混合共同影响动力学；不能把坐标相同误认为不同模型结果已可逐点等价比较。

## Knowledge Impact and Learning Decision

提供有locator的跨区势能面量级与直接反例，限制固定“锕系深/稀土浅”阈值及势垒到劈裂的直接反演。

## Extracted Pages

- [[actinide-lanthanide-doublewell-schiff-boundary]]

## Sources

- arXiv 1209.2518v1; DOI 10.1103/PhysRevC.86.034336。

## 后续研究笔记（暂定推理）

- [[beta2-beta3-octupole-topology-boundary|四极—八极势能面拓扑的适用边界：轨道近简并、配对与八极响应]]
