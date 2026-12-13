---
type: source
title: "硒原单点的连续曝光、共用置信区间和点估计界"
title_original: "Continuous calibration and relative point-estimation limits in single-point Se P–ADO inversion"
aliases: [Se calibration path, Se continuous exposure]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Single-point P–ADO continuous exposure, 2026-12-14"
year: 2026
citation_key: PADOSeCalibrationPath20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/manifest.json"
raw_sha256: "8f2895852b1a764d1e259b1d23246d3317d2a779b51a3c8e3c320a2df37045dd"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-five-ring-20261214-source, pado-se-reciprocal-20261214-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, calibration, point-estimation]
---

# 硒原单点的连续曝光、共用置信区间和点估计界

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补第 4 页校准式、第 14 页图 3(a)、第 16 页表 I。计算端点为前次五环审计的八段和九段互易曝光。 [原表](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=16)

## Scope and Reading Depth

保留目标 783.5 keV 的原两数 $(0.18,0.46)$ 和两个 0.03，固定原角组和前次候选末级门、3 度半孔径、分环图和纯线条件。以近臂平坦曝光份额 $w$ 混合 A、B。曝光和模型仍需真实分选核定。

## Summary

同一原点的精确根随 $w$ 变化构成连续区间。有限校准带可在指定误差律下使用同一张表达到原严格宽度。全路径下两端同律限制和有限噪声点估计界分别成立。 [新版报告第 11、12 节](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/report.pdf#page=10)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CP-1 | 每个固定 $w$ 的精确根唯一，整路径根连续覆盖约 $[-2.40000,-1.89701]$。最小最大相对误差中心约 $-2.11906$，最坏相对偏差 11.71%。固定单轴检验在原点给约 $[-2.70027,-1.77015]$，覆盖至少 68.27134%。 | model-result | full chart regularity, monotone inverse, fixed one-sided direction | [推导及证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/README.md) |
| CP-2 | $0\le w\le0.075$ 且联合高斯相关绝对值至多 0.08 时，共同报告在原点为 $[-2.10,-1.70]$，覆盖至少 68.27698%，整格严格重复至少 69.25278%。仅给高斯边缘和零协方差时该表存在至多 67.94939% 的覆盖反例。 | model-result | integer probability grid and explicit dependent law | [独立概率核定](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/review/probability-audit.json) |
| CP-3 | $0\le w\le0.002$ 的另一张表在任意高斯边缘依赖下覆盖至少 68.33461%，整格严格重复至少 69.25278%。 | model-result | marginal row and column union bounds | [连续全域证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/marginal.json) |
| CP-4 | 原独立高斯下，校准范围覆盖 $[0,0.41]$ 时，一格内态严格重复至多 67.950%。全路径上即使只检查 20% 点估计误差，两轴各两原标准误内存在一对态，至少其一的成功率至多 68.178%。 | model-result | two-state Gaussian power bound | [格内竞争态](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/limit.json) · [点估计界](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/point.json) |

## Competing Interpretations and Limitations

四条纯线和五环约束容许整段。短路径条件尚无直接标定证据。有限表在矩形之外返回全域。公布点参与了设计，程序的覆盖结论限于冻结规则。假设清洁泊松一阶传播与共同子样本，偏振等效总数约 23461，角比近臂仅约 924，存在无法直接相容的条件。原 O09 和三核实际分选缺项仍在。

## Extracted Pages

[独立逆证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/review/inverse-audit.json) · [作者稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-calibration-path-20261214/journal-npr/paper.pdf)
