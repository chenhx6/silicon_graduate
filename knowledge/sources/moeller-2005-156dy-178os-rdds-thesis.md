---
type: source
title: "Möller 2005 博士论文：156Dy 和 178Os 的 RDDS 寿命与 X(5) 检验"
aliases: [Möller Köln thesis, 156Dy 178Os RDDS, X5 KUPS 1882]
created: 2026-11-22
updated: 2026-11-22
status: ai-draft
review_status: unreviewed
source_type: doctoral-thesis
reading_depth: deep-read
title_original: "Test der X(5)-Symmetrie in 156Dy und 178Os durch Messung elektromagnetischer Übergangswahrscheinlichkeiten"
authors: [Oliver Möller]
year: 2005
language: de
pages: "124 archive PDF pages"
canonical_source: "https://kups.ub.uni-koeln.de/1882/"
source_url: "https://kups.ub.uni-koeln.de/1882/1/promo.pdf"
raw_file: "raw/papers/gpt/query/20261106-ba129-lifetime-primary-check/cologne-stuch-thesis-citation-promo.pdf"
raw_sha256: "207020e2a7cdb762eafc207002d6049e09402f1f2ebdd804757878c2fce5b758"
archive_required: true
source_independence: thesis-contains-two-distinct-measurements
nuclei: [156dy, 178os]
methods: [rdds, ddcm, gamma-gamma-coincidence]
observables: [mean-lifetime, be2, transition-quadrupole-moment]
tags: [plunger, gasp, x5, shape-phase-transition]
school: "Universität zu Köln"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF 第1页图像列 Oliver Möller、156Dy 与 178Os 德文题名、科隆大学博士学位及 Köln 2005，第2页另记口试日期。"
citation_key: "moller_2005_test-der-symmetrie"
---

# 156Dy 和 178Os 的基态带寿命与 X(5) 检验

## Bibliographic Record

科隆大学 Oliver Möller 博士论文。题名页记 Köln 2005，PDF 2 记答辩日期 2006-02-15。Stuch 是论文引用的前人工作，见 PDF 80 和 88。Stuch 论文的获取情况见 [[stuch-2000-ba-lifetime-access-audit]]。[归档原件](../../raw/papers/gpt/query/20261106-ba129-lifetime-primary-check/cologne-stuch-thesis-citation-promo.pdf) · [获取清单](../../raw/papers/gpt/query/20261106-ba129-lifetime-primary-check/manifest.json)

## Scope and Reading Depth

所读文件共 124 个物理页。正文从 PDF 11 起，印刷页号比物理页号少 10。

| PDF 页码 | 内容 |
| --- | --- |
| 1–10 | 扉页、答辩日期、摘要和目录 |
| 11–18 | RDDS、阻止箔和符合 DDCM |
| 19–26 | Cologne plunger、GASP 与两套采集 |
| 27–42 | 距离标定、归一化、谱峰与符合门处理、分支估计 |
| 43–56 | Dy、Os 的寿命和跃迁强度 |
| 57–84 | 集体模型、X(5) 比较和适用边界 |
| 85–124 | 引文、论文清单、表格、能级图、距离曲线及后置页 |

## Summary

两套 RDDS 实验给出 156Dy 与 178Os 的平均寿命及由寿命导出的退激强度。178Os 的基态带数据用于检验 X(5)。作者指出第一激发带仍需要寿命检验。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MOE-SET | GASP 对应两套采集。156Dy 用 \(^{124}\mathrm{Sn}(^{36}\mathrm S,4n)\)，束流 155 MeV，靶中心 142 MeV。178Os 用 \(^{154}\mathrm{Sm}(^{29}\mathrm{Si},5n)\)，束流 158 MeV，靶中心 143 MeV。两套装置的反冲速度分别为 \(1.83(2)\%\) 与 \(1.49(2)\%\) 的光速。 | experimental-setup | direct-original | PDF 22，印 12，Table 3.2 |
| MOE-DY | 156Dy 基态带 \(2^+,4^+,6^+,8^+\) 的修正后平均寿命分别为 1060(150)、45.6(5)、9.04(15)、3.31(10) ps。附录给出 \(B(E2;2_1^+\to0_1^+)=8340^{+1370}_{-1030}\) 和 \(B(E2;4_1^+\to2_1^+)=12200(130)\ e^2\mathrm{fm}^4\)，两项均为退激强度。 | measured-lifetime-and-derived-strength | direct-original | PDF 48（印 38）Table 5.1、PDF 94（印 84）Table A.1 |
| MOE-OS | 178Os 基态带 \(2^+\) 和 \(4^+\) 的平均寿命为 990(70) 与 39.6(8) ps，对应下行 \(B(E2)\) 为 \(8200^{+630}_{-550}\) 和 \(13490(330)\ e^2\mathrm{fm}^4\)。 | measured-lifetime-and-derived-strength | direct-original | PDF 54，印 44，Table 5.5 |
| MOE-X5 | 作者报告 178Os 基态带强度与按实测 \(2_1^+\to0_1^+\) 归一的 X(5) 曲线接近，第一激发带 S2 的资料来自此前的 178Ir 电子俘获。低位 S2 寿命仍需独立测量。 | author-interpretation-and-limitation | direct-original | PDF 76–77，印 66–67，Sec. 7.2.2 与 Fig. 7.8 |

## Competing Interpretations and Limitations

DDCM 依赖可区分的飞行与停止谱峰以及馈入条件。156Dy 第一激发带 \(4^+\) 的 684 keV 退激线需处理重叠跃迁。论文在 PDF 48 的同一段给出飞行峰约 65% 来自污染的估计及扣除方法。该处理范围与 Table 5.1 的基态带平均寿命是两组记录。

156Dy 的能量与跃迁强度约束应一起使用。作者在 PDF 67–72 将其置于接近 X(5)、向 O(6) 偏移的位置，讨论高自旋 \(Q_t\) 与简单集体曲线的差别。178Os 的实测主约束来自基态带。基态带归一后的吻合度与 S2 带的实验缺口应同时保留。

## Extracted Pages

- PDF 1–2 定位题名、署名、年份和答辩日期。
- PDF 22、48、54 和 94 定位采集参数、寿命及下行 \(B(E2)\)。
- PDF 76–77 定位 178Os 的模型比较和 S2 带边界。
