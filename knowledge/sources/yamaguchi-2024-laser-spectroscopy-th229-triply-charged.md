---
type: source
title: "Laser spectroscopy of triply charged 229Th isomer for a nuclear clock"
aliases: ["yamaguchi-2024-laser-spectroscopy-th229-triply-charged", "Atsushi Yamaguchi 2024"]
created: 2026-11-07
updated: 2026-11-27
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
source_type: experiment-article
reading_depth: read
title_original: "Laser spectroscopy of triply charged 229Th isomer for a nuclear clock"
authors: ["Atsushi Yamaguchi", "Yudai Shigekawa", "Hiromitsu Haba", "Hidetoshi Kikunaga", "Kenji Shirasaki", "Michiharu Wada", "Hidetoshi Katori"]
journal: "Nature"
year: 2024
volume: "629"
pages: "62--66"
doi: "10.1038/s41586-024-07296-1"
canonical_source: "doi:10.1038/s41586-024-07296-1"
raw_file: "raw/papers/isomer/isomer_application/nuclear_clock/2024_Yamaguchi et al_Laser spectroscopy of triply charged 229Th isomer for a nuclear clock.pdf"
raw_sha256: "49a2816777cff092857d86556f754750386e6a479f57ffbad6e13ca14bcbc2c8"
archive_required: true
nuclei: ["229th"]
observables: []
methods: []
tags: ["229th", "isomer", "nuclear-clock", "vuv-spectroscopy"]
citation_key: "yamaguchi_2024_laser-triply-charged"
---

# Laser spectroscopy of triply charged 229Th isomer for a nuclear clock

## Bibliographic Record

- **Citation**: Atsushi Yamaguchi, Yudai Shigekawa, Hiromitsu Haba, Hidetoshi Kikunaga, Kenji Shirasaki et al., *Nature* **629**, 62--66 (2024). DOI: `10.1038/s41586-024-07296-1`.
- **Local Raw File**: `raw/papers/isomer/isomer_application/nuclear_clock/2024_Yamaguchi et al_Laser spectroscopy of triply charged 229Th isomer for a nuclear clock.pdf`
- **File SHA-256**: `49a2816777cff092857d86556f754750386e6a479f57ffbad6e13ca14bcbc2c8`
- **Physical Page Count**: 12 pages.

## Scope and Reading Depth

本次对象为frontmatter指定的本地PDF，页数及实际读取范围见本轮clock逐文件台账。关键主张依下表原页定位；未在该PDF中实际检查的独立SI、原始计数和装置文件不自动包含在核验范围。

## Summary

Yamaguchi et al. trapped 229mTh3+ ions supplied continuously by a 233U alpha-decay source in a linear Paul trap. Nuclear-state-selective laser spectroscopy determined the nuclear decay half-life of isolated 229mTh3+ in vacuum to be T1/2 = 1400 (+600/-300) s (tau ≈ 2000 s), establishing the natural linewidth Delta_nu_0 ≈ 80 μHz and natural Q ≈ 2.5 x 10^19. Hyperfine constants A and B were also measured.

## Key Results

| ID | Statement | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| Y24-1 | 用核态选择性电子荧光和源关闭后的离子保持数据，以两种核态的损失率之差估计核衰减率 (5.1±1.5)×10⁻⁴ s⁻¹，T₁/₂=1400 (+600/−300) s。 | observed-fact | direct | PDF 3–4 Fig. 4；PDF 10 Extended Data Fig. 2 | true |
| Y24-2 | 由半衰期及采用频率 2.020 PHz 推自然线宽 80(20) μHz，Q≈2.5×10¹⁹。 | author-analysis | derived parameter | PDF 4 Discussion；PDF 5 Ref. [13] | true |
| Y24-3 | 6d ²D₃/₂ 电子态的异能核超精细拟合给 Aₘ=−267(3)、Bₘ=1288(10) MHz，核矩与半径反演另用基态量及模型。 | observed-fact | direct | PDF 3 Fig. 3；PDF 6–7 Methods Eq. (1)；PDF 12 Extended Data Fig. 4 | true |

## Competing Interpretations and Limitations

Demonstrates spectroscopy and lifetime of 229mTh3+ in an ion trap; closed-loop clock stabilization on this single-ion transition was not performed in this work.

## Extracted Pages

- [[yamaguchi-2024-laser-spectroscopy-th229-triply-charged]]
- [[nuclear-clock-isomer-learning-and-transfer-20261107]]

## 2026-11-27 — 馆藏原件与覆盖核对

- Nature 629, 62–66 (2024) in the cited issue; keep physical PDF 1–5 as local article locators. (PDF 1 online edition; local Zhang thin-film article PDF 6 Ref. [51])
- Using state-selective electronic fluorescence and source-off holds, the analysis subtracts the ground-state trap-loss rate from the isomer-state loss rate, assuming common impurity loss. The weighted nuclear rate is (5.1±1.5)×10⁻⁴ s⁻¹, yielding T₁/₂=1,400(+600/−300) s. The approximately 15 min e-folding trap-loss lifetime in Fig. 1b is a different observable. (PDF 2 Fig. 1b; PDF 3–4 Properties and Fig. 4a–b; PDF 10 Extended Data Fig. 2 with the laser-duty control)
- Natural Δf=80(20) μHz and Q≈2.5×10¹⁹ are derived from the lifetime and adopted f₀=2.020 PHz. Internal conversion is energetically forbidden for the probed Th³⁺ states; radiative dominance is supported by competing-rate calculations and not by detection of the nuclear VUV photons here. (PDF 4 Discussion and outlook; PDF 5 Ref. [13] and competing-rate references)
- Isomer electronic hyperfine fits give A_m=−267(3) MHz and B_m=1,288(10) MHz for 6d ²D₃/₂. Nuclear moments and radius change use external ground-state quantities and electronic/nuclear models. (PDF 3 Fig. 3b–d and Properties; PDF 6–7 Methods Eq. (1) and nuclear moments; PDF 12 Extended Data Fig. 4)
- Electronic isomer shift Δ₁₀₈₈=320(30) MHz; field-shift constant yields Δ⟨r²⟩=0.0097(26) fm². The modeled ΔE_C=0.04(11) MeV and adopted 8.338(24) eV give K=4(13)×10³, with uncertainty spanning zero. (PDF 4 Discussion and outlook, PDF 5 sensitivity discussion, PDF 7 Isomer shift and Sensitivity factor)

## 相关研究与核验线索

- **离子电荷态与光谱读出**　对照二价离子的超精细谱及离子阱精密测量方法，核对电荷态、读出跃迁和场频移的差异。 [[thielking-2018-laser-spectroscopy-229mth|Johannes Thielking（2018）]]、[[liang-2021-precision-measurement-trapped-ions|丁亮宇（2021）]]
