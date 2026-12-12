---
type: source
title: "Se 783.5 keV 的 59 倍曝光全域覆盖续证"
title_original: "Cap-59 exposure certificate for Se 783.5 keV under fixed true pure-control windows"
aliases: [Se 783 cap 59, cap 59 balanced continuous belt]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se cap 59 fixed-true-control continuous coverage, 2026-12-12"
year: 2026
citation_key: PADOSeCap59Coverage20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-cap59/manifest.json"
raw_sha256: "c9282035ca96c4a98eab71ab5707e28b5ee73757f86961beb0017d9afa1ec659"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-noisy-controls-20261212-source, pado-se-cap60-cell-calibration-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, se80, detector-response, confidence-coverage]
---

# Se 783.5 keV 的 59 倍曝光全域覆盖续证

## Summary

沿 58 倍表的分段联合均值证书，固定四条纯线真响应窗和原两项误差，构造 59 倍清洁曝光族中只读取目标的连续报告。两张候选表均通过，全域覆盖和严格重复分别核证。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补表 I 给原两目标读数、原误差、候选角组和四纯控制。主文图 1 给 665.8 keV 的展示门。59 倍物理模型沿 [[pado-joint-noisy-controls-20261212-source]]，真实逐对响应仍待分选。

## Scope and Reading Depth

沿候选清洁门、40/33 个角对、共近臂权和单位相对增益。母态保完整离散高斯取向。符号和纯 E2 射影端均纳入。精确原点中心按候选族的全部联合全局中心解释，格外全射影回退。原实际逐对曝光、纯控真窗和协方差未核。两位小数全域证明仍只在前一轮 58 倍层级有证书。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| C59-1 | 在 59 倍候选族和连续独立高斯原两误差下，9164 格表全域覆盖至少 68.80006%，每个原点生成态严格重复至少 68.82221%。精确原点联合中心外包 $[-2.178,-2.036]$，原点表报 $[-2.420399,-1.779801]$。 | conditional-model-result | directed-continuous-response-coverage-and-cell-mass | [完整正证及重放](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-cap59/README.md) |
| C59-2 | 同一连续表允许每个生成态的原两项高斯相关系数在 $[-0.0162,0.0162]$ 内变化，全域覆盖至少 68.27127%，逐原点严格重复至少 68.78263%。 | conditional-model-result | verified-density-perturbation | [相关闭带](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-cap59/correlation-59-balanced.json) |

## Competing Interpretations and Limitations

该正证以固定四控制真窗为前提。保原控线随机误差时的同点及功效反例仍适用。它没有改变原 40 档主验收 4/36，也没有核定实际实验的响应或现有联合误差。

## Extracted Pages

[技术说明和正式复算命令](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212-cap59/README.md)
