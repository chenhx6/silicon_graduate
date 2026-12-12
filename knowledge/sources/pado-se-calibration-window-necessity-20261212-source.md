---
type: source
title: "Se 783.5 keV 配对曝光与纯控制真窗的独立约束"
title_original: "Independent roles of exposure and pure-control windows for Se 783.5 keV"
aliases: [PADO Se 783 calibration window necessity, fixed exposure alias outside pure control windows]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783 shared exposure alias and control-window necessity, 2026-12-12"
year: 2026
citation_key: PADOSeWindowNecessity20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-outside-controls/manifest.json"
raw_sha256: "38dd55652061e904e02f32d3bd7c5ec5222eac5d7183989560079014e8ae0599"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-exposure-frontier-20261212-source, pado-four-control-family-next-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, confidence-coverage, detector-response, identifiability]
---

# Se 783.5 keV 配对曝光与纯控制真窗的独立约束

## Summary

移除未验证的四控制真窗后，存在低于 10 的同一固定配对响应，使有号混合比 $-2.1$ 和 $-5$ 精确生成原目标点，保留共同误差律。核定类平均曝光不能取代核定四条纯线的真窗。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补 PDF 16 表 I 给原 783.5 keV 的 $P,R_{\mathrm{ADO}}$、原误差及纯控制读数。主文 PDF 2 图 1(b,c) 给 665.8 keV 展示门。四控制条件建模与已有正证见 [[pado-joint-exposure-frontier-20261212-source]]。

## Scope and Reading Depth

采用原有 40/33 点槽的清洁有向门、两臂独立归一、相对校正 1 和全离散高斯。两个反例态共用同一固定曝光和同一控制线取向。未核定的真响应窗在第一对反例中放宽。第二项只验证自旋零计数能否校验另一条纯线的真窗，计算中保留原点及其他数据条件。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| WNC-1 | 在移除原纯控真窗的候选族，配对曝光比低于 10 时，$(-2.1,0.34)$ 与 $(-5,0)$ 在同一固定响应下精确生成原点，控制响应、目标测量分布亦可共同。原窗不交，逐态覆盖 68.27% 使任一态的严格重复率至多 31.73%。 | conditional-model-result | directed-linear-solve-and-indistinguishable-laws | [六条等式、权和净窗反例](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-outside-controls/README.md) |
| WNC-2 | 对已有 40 倍四控制相容响应，改变 1035.2 keV 母态的取向后，原目标与零自旋纯线的计数律均保持，1035.2 的 $P$ 从窗内移至约 0.390462848，超出原 0.39 窗沿。 | conditional-model-result | same-detector-response-directed-exact-target | [固定曝光，对纯控状态作替换](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-outside-controls/control-window-witness.json) |

## Competing Interpretations and Limitations

上限 10 的精确同点响应的纯控预测与刊表真窗冲突。它的范围是移除四窗的候选族，对保留四窗的 55 倍正证不构成反例。自旋零角类计数用于候选曝光筛选，其他纯线和能量转用还需实际数据。现行原主验收的整数 4/36 继续适用。

## Extracted Pages

[独立真窗作用，证书和复算](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-outside-controls/README.md) · [补充半整数 40 档逐行台账](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-outside-controls/halfspin-40.csv)
