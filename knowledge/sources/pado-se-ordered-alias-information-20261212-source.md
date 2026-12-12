---
type: source
title: "Se 原点同点态的有序控线信息"
title_original: "Ordered pure-control information for three exact target aliases in 80Se"
aliases: [Se ordered calibration information, 90–157 ninety degree mark, finite candidate distinguishability]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Exact near-arm ordered control probabilities for three Se 783.5 aliases, 2026-12-12"
year: 2026
citation_key: PADOOrderedControlAliases20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-ordered-marks/manifest.json"
raw_sha256: "4af553c3f6a8b3ac2edf371397ae41cd829283cb04339fab710d1d76590e2230"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-noisy-controls-20261212-source, pado-joint-exposure-frontier-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, calibration-counts, identifiability, detector-response]
---

# Se 原点同点态的有序控线信息

## Summary

三个候选态的目标 $P,R$ 具有共同高斯数据律。前期精确曝光回代给出不同的洁净纯控有序角类概率。对这三个态和一个预定九次计数设计，单一角类是否出现足以支持原参考态的严格报告。两次计数即使保留全部角类也不足。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补表 I 给目标两项和零自旋纯 E2 控制；主文图 1 的 665.8 keV 是展示门。有序角类及目标同点沿 [[pado-joint-exposure-frontier-20261212-source]]、[[pado-joint-noisy-controls-20261212-source]]。

## Scope and Reading Depth

参考态 $-2.071398$，对手 $-1.65,-2.487$。固定目标两项及原标准误。同一候选清洁门、同一原点、高斯目标抽样。纯控采用独立所得、洁净、唯一、无权标记的 90° 臂事例。全局中心在明确的三态加二值校准的联合有限模型内定义。证明仅描述这些物理态之间的信息，并不参与原目标两量的严格验收。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| OAI-1 | $(90^\circ,157^\circ,\lvert\Delta\phi\rvert=90^\circ)$ 类的单事例概率约为 0.12364843、0.01237471、0.00964808。九次的单类出现事件，在三态加二值控线的联合有限模型，给参考态严格重复至少 69.51365%，两对手覆盖至少 89.39841% 和 91.64439%。 | conditional-model-result | exact-linear-exposure-replay-and-directed-binomial-power | [有序标志证书](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-ordered-marks/README.md) |
| OAI-2 | 固定两条同条件独立洁净控线事例时，保留两对手的覆盖，任一规则的参考态严格重复至多 64.72183%。界使用全部 21 类的所有有序结局，对随机规则也成立。 | conditional-model-result | directed-finite-outcome-dual | [两对手容量](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-ordered-marks/certificate.json) |
| OAI-3 | 扩大至未固定纯控真窗的 40 倍候选族，新的 $-1.65$ 对手在原目标精确同点，且原选择的单角类概率与参考态距不超过 $1.80\times10^{-9}$。九个二值标记下的严格重复在联合全域保覆盖约束下至多 31.73001%。 | conditional-model-result | exact-mean-alias-and-total-variation | [新增物理反例](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-ordered-marks/same-mass.json) |

## Competing Interpretations and Limitations

不外推到整个物理候选族、原 40 档或实际实验计数。旧控制和实际多重符合的有序净峰、效率转用、响应和联合误差仍须原分选证据。数值说明这三套候选的有序控线在特定模型中的信息。

## Extracted Pages

[物理概率、统计界和重放](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-ordered-marks/README.md)
