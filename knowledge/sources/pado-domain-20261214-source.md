---
type: source
title: "P–ADO 闭域反演和连续负幅比平均精度上限"
title_original: "Closed-domain inversion and average precision bounds on continuous signed amplitudes"
aliases: [PADO domain 89 degrees, PADO chain]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Updated domain and continuous amplitude test, 2026-12-14"
year: 2026
citation_key: PADODomain20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/manifest.json"
raw_sha256: "79a04ee7626bb559328d5d103b6f1782f0d1c3aa572d59143ed84cfa458e0240"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-integer-centres-20261214-source, pado-arcs-20261214-source, pado-real-arcs-20261214-source]
tags: [pado, bounds, precision]
---

# P–ADO 闭域反演和连续负幅比平均精度上限

## Bibliographic Record

[新域附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/appendix.pdf) · [复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/README.md) · [唯一研究定义](../../raw/writing/pado/20261201-research/01-research-question.md)

## Scope and Reading Depth

主域为 0 ≤ σ/Iᵢ ≤ 1.0、−89° ≤ arctan δ ≤ 89°，包含端点。旧全域只作敏感性材料。可另作有物理理由的截断检验，须单列影响。原 80 档与三核名义混合线重算。原始取向与幅比双离网对照在新域重新投影。

## Summary

O09 原负根越界，改用域内负态的距离界。沿同取向的等比真值链，互斥成功事件的加权概率受相邻正下降密度总量限制。这给出与算法无关的连续区间上限，不将聚合权重作为反演先验。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| DC-1 | O09 仅余 +5 精确根。两档的正号且覆盖上界 37.811%、35.355%。O10 的异号精确根仍在。160 个窗外竞争态均在域内，63 档上界继续排除。 | model-result | interval Gaussian witnesses | [逐态复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/ledger.json) |
| DC-2 | 固定取向 0.25 至 0.35 时，负幅比 −10 至 −5 的等幅和等对数平均上界在八组中最大低于 67.51%。 | mathematical-result | interval integration | [112 项](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/../pado-chain-20261214/bounds.json) |
| DC-3 | Se 338.5 的旧名义中心越界，受限中心约 −0.10166，最优见证在 s=1，重新校准的外包约 [−0.14261,−0.06204]。 | model-result | bounded residual and full projection | [实测台账](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/comparison.json) |
| DC-4 | 新域双侧规则三档原注入的模拟充分事件下界高于门槛。10 档中心区间触及幅比截断。 | model-result | direct scans and binomial checks | [复查](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/review.json) · [统计](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/stat.json) |

## Competing Interpretations and Limitations

旧 17 档可行性未自动转入新域。名义实测中心不能替代门核验证。等比链限制平均精度，不意味着每个连续真值都达到同一上界。实测误差未缩减。旧版题设的哈希及定位见本轮历史快照，活跃主域以唯一研究定义为准。

## Extracted Pages

[连续域证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/../pado-chain-20261214/bound.py) · [历史输入快照](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/historical-question-20261203.md)
