---
type: source
title: "原 P–ADO 单点的全局几何阈值与条件重复精度"
title_original: "Critical detector geometry and conditional repeat precision of single-point P–ADO"
aliases: [PADO critical angle, single point geometry onset, Se multinomial score calibration, O05 gap extension]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 original-input P–ADO geometry threshold, finite calibration and Au overlap study"
year: 2026
citation_key: PADOAngleThreshold20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/angle-threshold-20261211/manifest.json"
raw_sha256: "32d8f2d02e7c8a1bc6f580f6bb84ac731c3eca215c5f8a5b8448c1eac40b9db9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-global-geometry-20261209-source, pado-se-retuned-counts-20261211-source, pado-se-b-joint-calibration-20261211-source, pado-response-robustness-20261211-source]
tags: [pado, mixing-ratio, alignment, coincidence-response, interval-certification]
---

# 原 P–ADO 单点的全局几何阈值与条件重复精度

## Bibliographic Record

2026 年 12 月 11 日固定输入的数学响应与统计续研。实验材料来自 Biswas 等（*Phys. Lett. B* 881, 140929）、Lv 等（*Phys. Lett. B* 824, 136840）及 Guo 等（*Phys. Lett. B* 828, 137010）原文和刊补。

## Scope and Reading Depth

在冻结的 \(5\to4\) 名义材料上证明共同 \(90^\circ\) 分母模型的连续几何临界值。实际验收仍用原角组、两项原标准误差、有号幅比、完整取向和纯 \(E2\) 接缝。实验按原 14 条混合线与 11 条纯控或缺项跟踪。

## Summary

全域几何单值存在临界条件。临界点自身保留单值而局部逆退化为三次方根。Se 用联合多项计数有效降低条件充分例，Au 加入原边缘误差与事例交集的独立条件检验。O05 的正侧未决间隔缩短。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PG-1 | 原 \(5\to4\) 的共用偏振/分母点响应在有效极角 \([38.3844194243^\circ,38.3844194245^\circ]\) 的括区内发生全域单值到多值的转变。临界几何仍单值。固定角比时临界态的偏振三次系数在 \([-77.41893,-77.41729]\)。 | model-result | independent-replay | `certificate.json` 的临界点、二阶导数、全图正号及独立辐射核联合凭证 |
| PG-2 | 20 个原中心逐点独立回代、两档原误差齐全。原 O09 的两种异号且异主导幅比同点使严格重复仍至多 31.73%。 | model-result | independent-replay | `certificate.json` 的 `frozen_injection_cases` 与既有 O09 区间证书 |
| PG-3 | 原 Se 783.5 使用同一未知相关带，950 万自由曝光或 820 万因子化曝光，在控制和目标给定态独立时达到 68.41283% 覆盖和 B 的 68.51667% 或 68.43326% 严格重复下界。相同响应条件下零相关的 201 例及以下有规则无关反证。 | model-result | independent-replay | `se-counts/certificate.json`、`review.json`、`negative.json` |
| PG-4 | Au 462.01 keV 的原翼窗在清洁和每近角分选至多 0.6% 连续残留真门条件，分别得 53.37769% 和 55.36022% 的严格重复上界。计数交集与独立的误差方差预算给条件相关界。 | model-result | independent-replay | `au462/certificate.json` 与 `forward-clean.json`、`forward-residual.json` |
| PG-5 | O05 P10 新一张闭格规则保护 \([0.22710,0.22975]\)，原 0.10 逐侧精度严格重复至少 0.68270385328813，全部域覆盖至少 0.68270000287418。未决段宽 0.00078。 | model-result | independent-replay | `o05/o05-positive-certificate.json` |

## Competing Interpretations and Limitations

有限分子角平均的临界判据用 \(\mu_4/\mu_2\)，分母和偏振响应须仍为原公共 \(90^\circ\) 模型。其它自旋和真符合响应不能借用该阈值。Se 的构造计数不是实测统计量，条件独立决定严格重复下界能否使用。Au 原翼窗的误差分解及定量残留未知。原 P–ADO 全套严格验收没有通过。

## Extracted Pages

新版报告第 1–2 页给原点流程、临界推导和误差机制。第 3–4 页给三核和原注入的正反统计界。 [中文报告、独立期刊稿和逐例台账](../../raw/writing/pado/20261201-research/response-profile-study/angle-threshold-20261211/README.md)
