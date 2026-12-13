---
type: source
title: "P–ADO 共用规则与全域报告的收紧"
title_original: "Refining full-domain confidence reports under eight fixed P–ADO designs"
aliases: [PADO common rules, PADO fallback projection]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Common reporting rules and projected confidence sets, 2026-12-14"
year: 2026
citation_key: PADOCommonRules20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/manifest.json"
raw_sha256: "af0248d802b8e8b461b6f2489088a62877cd502252e5a12d008b05d6206c31df"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-integer-centres-20261214-source, pado-joint-exposure-frontier-20261212-source]
tags: [pado, confidence, precision]
---

# P–ADO 共用规则与全域报告的收紧

## Bibliographic Record

[单点调用与推导](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/README.md) · [八种设计的观测入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/observe.py) · [幅比角图](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/data/map.png)

## Scope and Reading Depth

两种注入自旋、两角组和两档独立高斯工作误差。按设计选表，同组十个幅比共用。读取旧联合覆盖证据、回放 400 个无噪声中心，并对全域报告增加带误差的投影。

## Summary

只在原报告返回整个参数域时，用全局拟合中心与候选均值相关半径内的幅比并集代替。若某物理态均值在旧窄报区外有方向分离量 g，则旧漏盖率还可用标准正态负尾概率限制。将其与二维正态径向尾相加后仍须低于 0.3173。对原来严格成功的观测，输出完全沿用旧规则。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CR-1 | 既有规则可按实验设计共同保留 17 个严格正例。其余 63 档受 [[pado-integer-centres-20261214-source]] 的两侧界限制。 | model-result | fixed design dispatch and inherited certificates | [按组漏盖界](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/data/budget.json) |
| CR-2 | 原 80 中心上，有限同号的结果从 19 增至 49，判明主导多极的从 15 增至 36。另 320 个偏移中心的有限同号结果从 77 增至 199。 | model-result | deterministic mean replay | [逐点](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/data/results.json) |
| CR-3 | 整数 26 度 P10 的 +0.5 中心给出 [0.3984375,0.6953125]，+5 给 [2,256/41]，−5 给 [−256/29,−17/512]。 | model-result | Bernstein outer envelopes | [细网格](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/data/boxes512.json) |

## Competing Interpretations and Limitations

保留旧规则覆盖证据的条件。仅独立高斯工作律，不能直接套用于三核实际分选。偏移点与原注入共用正向核，不能视为独立实验验证。无噪声中心计数不能替代重复实验成功率。原 80 档严格全过仍受反例排除。两条整数中心的末位变化引起查表端点差异，详见逐点文件 differences。半整数偏移 +0.05 的一项射线集合保守计全域。

## Extracted Pages

[分域投影](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/refine.py) · [既有证据核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/audit.py) · [误差预算](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-rules-20261214/check.py)
