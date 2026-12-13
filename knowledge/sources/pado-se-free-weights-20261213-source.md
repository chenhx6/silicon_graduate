---
type: source
title: "硒 783.5 keV 在放开纯线真值约束后的单点精度"
title_original: "Target-only Se 783.5 keV inversion without a pure-ratio qualification window"
aliases: [Se free pair weights, target only Se inversion]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO free exposure and held-out calibration, 2026-12-13"
year: 2026
citation_key: PADOSeFreeWeights20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/manifest.json"
raw_sha256: "cb9311e900db8c573148a32550332f22f1812328e33ac41e229cc7a7cc3ea2c5"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-marginal-belt-20261213-source, pado-directional-width-20261213-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, exposure, confidence-coverage]
---

# 硒 783.5 keV 在放开纯线真值约束后的单点精度

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补第 3 页式 (2) 和第 16 页 Table I。全取向反演与曝光阈值是本次计算。 [刊补原表](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16)

## Scope and Reading Depth

以目标原点 $(0.18,0.46)$ 和两项 0.03 为输入，保留原发射角组。采用候选洁净 665.8 keV 末级门、固定偏振核、3 度半孔径和跨环角比，增益 $[0.975,1.165]$。臂内每对归一曝光至少为名义值的 $h$ 倍。逐对权和取向共同遍历。纯线仅用于回代后的独立响应检验。

## Summary

去掉纯线真角比限制后，原点有此前窄区间以外的精确根。配对曝光能约束到何种程度会改变主导多极判断。 [新版报告第 5 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/report.pdf#page=4)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SW-1 | $h=0.40$ 时原点精确根外包 $[-1.36112,-1.20646]$，代表精确根 $-1.28379$。原误差下置信外包 $[-1.480,-1.005]$。$h=0$ 时置信外包 $[-1.480,-0.600]$。两高斯边缘依赖任意，全域覆盖至少 68.27378%。 | model-result | directed domain exclusion | [两图、全域和概率](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/precise.json) |
| SW-2 | 精确原点排除 M1 占优的临界下限在 10.79%–10.82%。固定单侧检验含两位小数舍入及原误差时为 36.66%–36.70%。$h=0.40$ 的原点生成态 $-1.20651$ 在共同高斯任意相关下，任意逐态覆盖合格规则的严格成功至多 66.425%。 | model-result | interval witnesses and Gaussian two-state bound | [上界与阈值推导](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/README.md) |
| SW-3 | 若纯线与目标共享掩码及增益，$h=0.40$ 时，所有能以 $-1.20651$ 精确生成原两数的配对权都要求纯线真角比小于 1.00381。 | model-result | concavity and vertex inequality | [全部顶点回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/transfer.json) |

## Competing Interpretations and Limitations

纯线刊值为 1.72(13)，实际共掩码、同门与增益转用仍待核验。最坏严格率上界允许两态取不同配对权。固定检验对每个候选态选择一个偏振尾，分界 0.20 是本例的设计常数。原 O09 的异号同律上界仍约束全套。

## Extracted Pages

[图文报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/report.pdf) · [精确根与共掩码复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-free-weights-20261213/README.md)
