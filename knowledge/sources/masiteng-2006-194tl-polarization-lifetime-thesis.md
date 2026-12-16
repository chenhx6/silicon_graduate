---
aliases: []
status: "ai-draft"
review_status: "unreviewed"
title_original: "Linear polarization and lifetime measurements in 194Tl"
canonical_source: "Masiteng, MSc thesis, University of the Western Cape, 2006"
type: source
title: "Masiteng 2006 - Linear polarization and lifetime measurements in 194Tl"
created: 2026-11-19
updated: 2026-11-20
source_type: masters-thesis
reading_depth: read
authors: [Lukisi Paulus Masiteng]
year: 2006
institution: University of the Western Cape
country: South Africa
raw_file: raw/theses/gpt/query/20261119-international-nuclear-structure/2006-linear-polarization-lifetime-194Tl.pdf
raw_sha256: 174210079e5c0bf43d4d9f97e9d9a0ef86e75febf658765026a508ed87fb8e07
archive_required: true
url: https://hdl.handle.net/10566/16595
tags: [194Tl, thesis, polarization, lifetime, AFRODITE]
school: "University of the Western Cape"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF 第1页扫描图确认题名核素为 194Tl，署 Lukisi Paulus Masiteng，西开普大学硕士论文，2006 年11月。"
citation_key: "masiteng_2006_linear-polarization-lifetime"
---

# Masiteng 2006: 194Tl polarization and lifetime thesis

## Bibliographic Record

Lukisi Paulus Masiteng, *Linear polarization and lifetime measurements in
194Tl*. MSc thesis, University of the Western Cape, November 2006.
Supervisor E. A. Lawrie, co-supervisor D. G. Roux. Title and degree
information on PDF 1.

## Scope and Reading Depth

Gemini 主读原件 PDF 1–69。Codex 核对 §§3.2.7–3.2.9 的公式与门定义、
Table 4.1 和 Fig. 4.6 的数值与标记、以及 §4.1 的 RSAM 能门与寿命标尺。
正文印刷页 = PDF 页 − 10。参考文献逐页定位，所引原件的实读范围另计。

## Summary

作者用 AFRODITE 的线偏振计数不对称支持 $^{194}$Tl 跃迁电磁性质和能级
宇称指认。经符合门选出的谱峰决定所比较的跃迁。
RSAM 用同一实验的反冲遮蔽计数约束 293 keV 延迟退激的母态半衰期。

## Key Results

| ID | Claim | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MAS-1 | 用 $^{181}$Ta($^{18}$O,5n)$^{194}$Tl 在 91 和 93 MeV 两段机时取得 AFRODITE 数据。论文说明部分预处理由作者完成，偏振与 RSAM 使用两段数据。 | experimental-context | direct-original-pages | PDF 36, 64 |
| MAS-2 | $R_{\mathrm{DCO}}=A(135^\circ)/A(90^\circ)$。同一 135° 门分别用于 135°–135° 与 90°–135° 矩阵，邻近本底扣除后取峰面积。已知伸展偶极和四极的参考平均值约 0.5、0.8。表中的能量与 DCO 加星号并归于 [Ram06]，依赖第二段机时分析。 | experimental-observable-and-dependency | direct-original-pages | PDF 43–44 §§3.2.7, PDF 50–52 Table 4.1 |
| MAS-3 | Eq. (3.5) 给出 $P=A_p/Q(E_\gamma)$。Eq. (3.6) 以垂直、平行散射计数构造 $A_p=(N_V-\alpha N_H)/(N_V+\alpha N_H)$，本测量取 $\alpha=1.0$。表与图给的是 $A_p$，未给用于逐线计算 $P$ 的 $Q(E_\gamma)$ 标定数据。 | polarization-definition-and-reporting | direct-original-pages | PDF 44–45, 50–52, 54–55 |
| MAS-4 | Table 4.1 的 293.4 keV 行给出 $R_{\mathrm{DCO}}=0.61(7)$、$A_p=+0.06(1)$ 和 E1 指认。作者结合该线的电性质支持 band 1 的负宇称。带间 876.4 keV 线报告 $0.88(7)$、$+0.07(1)$ 及 E2。 | tabulated-observables-and-assignment | direct-original-pages | PDF 51–52 Table 4.1, 55, 59 |
| MAS-5 | 293 keV 延迟线的 RSAM 不对称在 278 keV 门下为 $32(2)\%$，在 876 keV 门下为 $34(2)\%$。作者用后者减轻邻近 291 keV prompt 线的影响，再经 [Gue03] 的 AFRODITE 标尺与反冲速度得 $t_{1/2}=6.9(1.0)$ ns。原先 15–40 ns 为强度平衡估计。时间谱尾支持延迟性质，独立时间差提取在本章仍列为计划。 | measurement-and-calibrated-inference | direct-original-pages | PDF 60–64, Figs. 4.11–4.14 |

## Competing Interpretations and Limitations

- Table 4.1 与 Fig. 4.6 联用 $A_p$ 和 $R_{\mathrm{DCO}}$ 作跃迁分类。原件未报告以 $P$ 和角量联合反演的带符号 $\delta(E2/M1)$，也未给该反演的 $\sigma/I$。因此保留为有实测线偏振不对称的方法来源，P–δ 数值表排除。
- PDF 68 所引 [Ram06] 回链 [[ramashidzha-2006-194tl-dco-level-scheme-thesis]]。DCO 与 Masiteng 的偏振使用重叠机时。293.4 keV 的表值与 Ramashidzha 的 187 keV 门一致，但其 `DCO Final` 另有值。876.4 keV 的比值和多极标签存在未决差异，详见两篇原表。
- 探测器相对效率 $\alpha$ 的两种写法随观测量而异。偏振分析取 1.0。PDF 60 的实际 RSAM 分析取 0.64，Eq. (4.1) 将 $\alpha$ 乘在无遮挡计数上。PDF 46 的方法式写法将校正乘在遮蔽计数上。只按当前公式和对应设置读取数值。

## Extracted Pages

- PDF 1–10：题名、声明、摘要、目录及图表索引。
- PDF 11–35：反应与探测原理、AFRODITE、电子学和数据获取。
- PDF 36–47：机时、校准、DCO/偏振矩阵和 RSAM 读出。
- PDF 48–64：能级、Table 4.1、Figs. 4.1–4.14 和半衰期。
- PDF 65–69：参考文献及方法出典。
