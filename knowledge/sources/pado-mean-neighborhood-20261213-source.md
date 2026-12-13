---
type: source
title: "单点 P–ADO 的真均值邻域和原协方差约束"
title_original: "Latent-mean neighborhoods and original covariance requirements in single-point P–ADO"
aliases: [Se neighborhood strict power, original equal-retention mean neighborhood, event overlap in PADO]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P–ADO latent-mean neighborhood and ordered event audit 2026-12-13"
year: 2026
citation_key: PADOMeanNeighborhood20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-mean-neighborhood-20261213/manifest.json"
raw_sha256: "ceaabdd1043378653c1951de678dc5d58c5bd0610c5a022f84147d7da08a72f3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-closure-aperture-20261213-source, pado-se-gate-retention-20261213-source, pado-se-original-sort-audit-20261212-source]
tags: [pado, se80, calibration, covariance, mixing-ratio]
---

# 单点 P–ADO 的真均值邻域和原协方差约束

## Summary

在 Se 783.5 keV 等保留清洁三门候选中，两项真均值各可偏离原公布值 0.0015，原读数查表给约 $[-2.3160,-1.672784]$。相关绝对值不超过 $1/128$ 时，逐邻域态原 20% 窄报及全物理参数域覆盖均通过。实际分选响应与联合误差尚无本次直接证据。 [研究报告、作者稿与复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-neighborhood-20261213/README.md)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PMN-1 | Se 清洁共分母等保留响应，布居闭合、两取向自由。原两项边缘标准误各 0.03，$\lvert\rho\rvert\le1/128$。真均值在 $[0.1785,0.1815]\times[0.4585,0.4615]$ 的每个物理态严格重复至少 68.86942%，全域覆盖至少 68.27097694%。确定性报告在原点为 $[-2.315999999,-1.672784001]$，原闭观测格的全局拟合外包为 $[-2.07,-1.93]$。 | model-result | interval polygon and frozen coverage replay | [邻域构造及连续核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-neighborhood-20261213/local-se/README.md) |
| PMN-2 | 某真均值能生成原印刷格内点时，等保留布居模型的物理幅比外包收紧至 $[-2.0305,-1.9624]$。12 个有向核证的像外拟合格及两个格内的零残差见证给独立高斯最坏严格功效上界 68.70009059%，独立高斯全格可达性仍未判定。 | model-result | directed geometry and independently reproduced finite dual | [几何证书与上界](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-neighborhood-20261213/off-image/README.md) |
| PMN-3 | 两个合作作者学位记录的可读公开提要显示其他实验。已核原刊、库条目及有限开放分选材料未给 Se 783.5 四估计量的事件权或协方差。清洁、无权、固定校准、远臂与偏振事例分离的 Poisson 一阶条件下，小相关需要核两类近臂共享标记的加权差，其绝对限约 0.07876。置换两类重叠份额，在边缘计数律与总重叠相同的条件下，可呈现 0 或 $+1/24$ 的一阶相关。 | source-audit and model-result | published equations, repository bytes and marked-count calculation | [原始档案、定位和协方差复算](../../raw/papers/gpt/query/20261213-pado-se-ordered-event-audit/README.md) |

## Competing Interpretations and Limitations

小邻域只是说明条件固定表的鲁棒性。原两位小数真均值格的全格结果、物理分选及边缘非高斯效应须分别核验。清洁计数算例中相关为线性传播结果，不能当作已测的 Se 相关或全真均值域的高斯模型。原整数和半整数注入的等律反例、原全部逐行台账及精度条件沿用。
