---
type: source
title: "Se 783.5 keV 曝光上限 60 的切格容量和局部覆盖"
title_original: "Observation-cell capacity and local coverage for Se 783.5 at exposure cap 60"
aliases: [PADO Se cap60 constrained cell capacity, Se cap60 exterior rivals]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783 exposure-cap 60 finite rival cell capacity and local coverage, 2026-12-12"
year: 2026
citation_key: PADOSeCap60Cells20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-cap60-capacity/manifest.json"
raw_sha256: "20ef1aeacca8ef713dc4e4cec27b5db174fd89dd28dc8b49a84472b174f80b68"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-exposure-frontier-20261212-source, pado-se-calibration-window-necessity-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, confidence-coverage, identifiability, mixing-ratio]
---

# Se 783.5 keV 曝光上限 60 的切格容量和局部覆盖

## Summary

上限 60 的四控制候选全族按原目标误差继续检验。对既定格池，有限物理对手的线性约束容量允许原点共同成功超过 68.27%。同一曝光联合均值约束封住一处未决闭盒，整个取向与幅比域仍需覆盖证明。逐态方法无关界单独核算。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，刊补表 I 给该点的两原观测、误差与纯线读数，主文图 1 给候选 665.8 keV 展示门。四控制、原误差及候选曝光前沿的前次验证见 [[pado-joint-exposure-frontier-20261212-source]]。

## Scope and Reading Depth

同一清洁有向门的正归一有序配对权，目标近臂共权，保留原两项标准误 0.03、零相关高斯工作律及所有离散高斯取向。容量约束固定格池内同时满足所有原点生成态精度条件的共同事件。逐态概率上下界需对各原点真窗分别证实。原分选逐线响应与联合误差仍缺。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CSC-1 | 10047 个共同严格几何格和 26 个窗外对手下，整格共同容量至少 68.86812%，允许任意子格时至多 68.93129%。使用两条精确原点真窗交的十二个窗外对手时，相应界为 69.26152% 与 69.32692%。 | conditional-model-result | directed-probability-linear-program-dual | [格池、共同容量和对偶证明](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-cap60-capacity/README.md) |
| CSC-2 | 取各自真实原窗，精确原点 $-2.0370$、$-2.1773$ 的逐态方法无关严格上界为 81.70846%、90.54976%。这些界均未排除 68.27% 验收。 | conditional-model-result | directed-competitor-and-fit-centre-obstruction | [逐原点态证书](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-cap60-capacity/per-origin-power.json) |
| CSC-3 | 80 个物理态的联合约束给 9057、9032 格的候选表。共同严格几何质量下界分别为 68.43991%、68.30242%。对已列物理态的漏盖上界分别为 31.09372%、30.89367%。原卡点闭盒两表均局部核证。 | conditional-model-result | directed-finite-rivals-and-one-continuous-box | [候选表和局部闭盒](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-cap60-capacity/README.md#功效约束的切格表) |

## Competing Interpretations and Limitations

有限对手及局部闭域不提供全族覆盖。共同成功容量不同于各原点生成态单独的严格成功量词。原整数主验收及实际响应缺项沿现行项目。

## Extracted Pages

[技术报告与逐项重放](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-frontier-20261212-cap60-capacity/README.md)
