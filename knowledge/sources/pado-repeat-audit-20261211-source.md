---
type: source
title: "单点 P–ADO 的严格重复精度、条件可达性与有序环标定"
title_original: "Strict repeat precision and ordered-ring response calibration for single-point P–ADO"
aliases: [PADO repeat audit, ordered-ring calibration, N06 center inclusion, Se 671.8 moderate correlation]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 original-input P–ADO repeat audit and response study"
year: 2026
citation_key: PADORepeatAudit20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/frozen-rule-audit-20261211/manifest.json"
raw_sha256: "d2e99fcf44d2bd3a051b9f03f2b5c269faba43593a4f686c9962b266d0f026ad"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-gaussian-sweep-20261211-source, pado-se-exact-contrast-20261211-source, pado-global-geometry-20261209-source, pado-joint-validation-20261211-source]
tags: [pado, 80se, mixing-ratio, alignment, coincidence-response, frequentist-coverage]
---

# 单点 P–ADO 的严格重复精度、条件可达性与有序环标定

## Summary

遍历完整离散高斯取向，保留原两项读数、误差、几何和带符号分支。原 54 行在已知零相关下复核冻结规则。52 行的严格重复上界低于 68.27%，其中 4 行在原点达到宽度要求。N06 P10 的数学规则单列严格通过，有限深度程序外包仍需重复验证。N01、O06 与 N05 的条件子带在原误差下分别核证。Se 671.8 的中等负相关正例与刊值及计数重叠约束并列。Se 783.5 的纯级联控制设计给出两个固定响应的有限样本区分和五环相对权重的识别条件。

## Bibliographic Record

2026-12-11 续研。Se 原表和图取自 Biswas 等（Phys. Lett. B 881, 140929），主文 PDF 4 表 1，刊补 PDF 4 式 (3)–(6) 和 PDF 16 表 I。Pr、Au 实验原表及原误差继承 [[pado-gaussian-sweep-20261211-source]] 的逐例表，各自的实验适用边界保留。

## Scope and Reading Depth

查对 Se 原刊两项读数、偏振分析本领和发表混合比的定位。重放冻结通用规则的原逐例计算、闭格正反界和稳定路径上的有序控制。完整原取向域、纯 $E2$ 及两原误差档均进入反演。原三核各项测量条件的证据沿各源定位。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRA-1 | 冻结规则原点宽度有 6 行通过。已知零相关时，闭失败格的原噪声质量排除 52/54 行的严格重复达标。O09 P10 的规则专项上界为约 3.5303%，原同点的规则无关上界为 31.73%。 | model-result | independent-replay | `repeat-upper.json` 中 `rows`，`acceptance-matrix.json` 中 `frozen_rule_repeat_audit_20261211` |
| PRA-2 | N06 P10 的数学扫掠置信集合以全部相容分段和总体端点报告时，严格重复至少 69.97761%。将全域拟合中心明确并入报告外包，新增可用格后下界为 70.39177%。固定深度数值输出需另作重复精度核验。 | model-result | independent-replay | `repeat-lower.json`，`center-inclusion.json` 的 `closed_counterexample` 与 `conservative_lower_with_center_inclusion` |
| PRA-3 | N01 P10 的 $-10$ 注入，四张分别冻结的相关子带规则条件可达至 $-0.9735$，排除证书至 $-0.9695$。奇异端点的严格重复夹在 75.43932% 与 75.44203% 之间。O06 P10 和 N05 P10 另有四个中等负相关闭带正例。 | model-result | independent-replay | `n01/certificate.json`，`n01/frontier/certificate.json`，`margins/*-certificate.json` |
| PRA-4 | 名义 Se 671.8 原点有 $\hat\delta=+0.22254$ 与 $[0.134375,0.313867]$。正例最右相关子带的严格重复至少 68.28019%，近邻排除从 $-0.357421875$ 开始。原刊的 $+0.52\pm0.05$ 由不同的分析口径给出。原角比校正取 1、清洁一阶泊松计数近似时，进入该正例带需两类偏振事例与 90° 角比分母的重叠率相差至少约 0.6331。 | model-result and published comparison | direct-computation | `se671/closest-certificate.json`，`se671/upper-certificate.json`，`se671/overlap.json`，刊补 PDF 16 表 I |
| PRA-5 | 对 Se 783.5 的两个固定候选响应，选定自旋零纯级联的两类有序计数，85 个清洁唯一入选事件可使两个方向的判错均低于 5%。已知正角核并假设因子化时，五个命中环和五个门环的相对因子可由九格生成树确定，20 个异环格提供 11 个追加闭合检验。 | model-result and derivation | independent-replay | `ordered-control/results.json` 中 `two_cell`、`graph`，研究报告第四节 |

## Competing Interpretations and Limitations

反号同点与已知共同观测律使任何原窗内的严格成功在竞争态下成为遗漏事件。统一覆盖给出与估计器无关的界。规则专项闭格上界只需证明接纳窗外试验幅比，可在有限取向见证下成立；下界还需核验真值、完整接受集合和全局拟合中心。两方向证书各自对完整的物理取向和幅比域陈述。

将有序净期望除以纯级联角核，得到公共尺度乘命中端和门端因子。取对数变成两类环节点之间的线性差分，连通控制图可以识别全部相对因子。空间响应转用、同分选协方差、控制强度与共有事件仍需要真实观测核验。所有控制仅用于标定响应。真实目标的推断仍使用单个 $P,R_{\mathrm{ADO}}$ 及原误差。

## Extracted Pages

[中文研究报告、独立期刊稿、逐例表与重放入口](../../raw/writing/pado/20261201-research/response-profile-study/frozen-rule-audit-20261211/README.md) · [交付验收](../../outputs/plans/20261211-pado-repeat-audit/acceptance.md)
