---
type: source
title: "⁸⁰Se 419.1 keV 有符号混合比的原文谱系和独立寿命约束"
title_original: "Independent spectroscopy and lifetime sources for the 80Se 419-keV transition"
aliases: [80Se 419.1 mixing-ratio provenance, 2784-keV selenium level lifetime]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: primary-source-collection
reading_depth: read
canonical_source: "Jones et al. PRC 76 054317 and Litzinger et al. PRC 97 044323"
year: 2026
citation_key: PADOSe419Provenance20261209
raw_file: "raw/papers/gpt/query/20261209-se419-multipole-provenance/manifest.json"
raw_sha256: "186d4a582830e13aaf854fa77db2025ba77831e2c74a7ada3ee5facc70b5753c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-global-geometry-20261209-source]
tags: [80se, mixing-ratio, provenance, lifetime, gamma-cascade]
---

# ⁸⁰Se 419.1 keV 有符号混合比的原文谱系和独立寿命约束

## Summary

Jones 的深非弹性实验确认谱线及级联路径，Litzinger 的 RDDS 实验给出 2784 keV 母态寿命下限。两份实验相互独立，均未给出 419 keV 的有符号混合比。Biswas 的补充表给出该线负小比值，所核方法段没有给这条线的单列定号曲线或取向、门谱的逐线推导。

## Bibliographic Record

G. A. Jones et al., *Phys. Rev. C* **76**, 054317 (2007), DOI `10.1103/PhysRevC.76.054317`。采用 Surrey 仓储版，首张为机构封面。J. Litzinger et al., *Phys. Rev. C* **97**, 044323 (2018), DOI `10.1103/PhysRevC.97.044323`。采用 Ruđer Bošković Institute 仓储中的出版 PDF。

## Scope and Reading Depth

直接核看两份原件涉及 419 与 2784 keV 的正文、能级图、寿命表、跃迁率表及多极讨论。Biswas 刊补仅作数值与步骤的原来源，不把其刊表行与同一文章的方法总述当成独立验证。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PS419-1 | 深非弹性反应观测到 419、339 keV；能级图将 419 keV 放在约 2784 到 2365 keV。作者明确说明统计量不足以进一步用 γ–γ 角关联指认多极。 | experimental-fact | direct | Jones PDF 3，Fig. 2 与相邻正文 |
| PS419-2 | RDDS 在所有距离只看到 419 keV 的减速成分，给 \(\tau(2784~\mathrm{keV})\ge105\) ps。假定纯多极作极端估计时，表 II 的 \(B(E2)\le605~e^2\mathrm{fm}^4\)、\(B(M1)\le0.007~\mu_N^2\)。作者在讨论中保留多种多极与自旋。 | experimental-fact | direct | Litzinger PDF 5、8 Table II、11 |
| PS419-3 | Biswas 刊补表 I 给 \(P=0.20(2)\)、\(R_\theta=1.21(3)\)、\(\delta=-0.08^{+0.06}_{-0.07}\)。第 4 页方法段明确列出的 \(P\) 联合曲线四条能量是 783.5、793.5、1455.3、671.8 keV。复核范围内未定位到 419.1 的同类曲线、取向和实际门。 | task-inference | direct | Biswas 刊补 PDF 4、16 Table I |

## Competing Interpretations and Limitations

若沿用刊补的 \(6^-\to5^-\) 并只考虑 M1/E2，寿命约束给总辐射率上限。在忽略转换给出的宽松外包内，取 \(f=\delta^2/(1+\delta^2)\)，以表 II 在各纯多极极端给的上界作为同一总率标尺，可写 \(B(E2)\lesssim605f\,e^2\mathrm{fm}^4\)、\(B(M1)\lesssim0.007(1-f)\,\mu_N^2\)。\(-0.08\) 与 \(+8.836\) 分别有 \(f\simeq0.00636,0.9874\)，两种份额均可配合较低的未知总率满足上限。只用寿命可约束绝对跃迁强度，干涉符号与两种多极的相对份额仍无独立判据。原 419.1 的点角和条件门结果由 [[pado-global-geometry-20261209-source]] 保留。

## Extracted Pages

[深非弹性原件 Fig. 2](../../raw/papers/gpt/query/20261209-se419-multipole-provenance/jones-surrey.pdf#page=3) · [RDDS 原件 Table II](../../raw/papers/gpt/query/20261209-se419-multipole-provenance/litzinger-irb.pdf#page=8) · [归档与获取记录](../../raw/papers/gpt/query/20261209-se419-multipole-provenance/manifest.json)
