---
type: source
title: "单点 P–ADO 共用规则的整组精度界与纯级联门响应"
title_original: "单点 P–ADO 的整组精度界：逐点可达性、共同规则和实际门响应"
aliases: [PADO common-rule precision, 原 40 注入的整组最差精度]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO common-rule precision and pure-cascade response, 2026-12-09"
citation_key: PADOCommonRule20261209
raw_file: "raw/writing/pado/20261201-research/uniform-study/manifest.json"
raw_sha256: "6b5e0946d321eb29f7378c7ca6938dc060ef2592d849a9ed1261c9a21c4fc968"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-fitted-center-20261209-source, pado-branch-coupling-20261208-source, pado-frontier-20261208-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, confidence-set, mixing-ratio, shared-rule, detector-response]
---

# 单点 P–ADO 共用规则的整组精度界与纯级联门响应

## Summary

各原几何与误差档分别共用单线算法时，即使原噪声已知零相关且允许统计随机化，诚实覆盖下的整组最差严格重复达标率也远低于 68.27%。两个预定原低误差点在零相关单独设计时，通过同时限于真值窗与逐次中心两侧 0.10 的检验。仅按模型编译的一组候选保根但未解决 P20 的原 \(+0.1\) 生成态。Se/Kr 控制排除一类门无关响应，仍无法由两项刊值判定同环掩码。

## Bibliographic Record

2026 年 12 月 9 日，原始 P–ADO 问题之共同规则续研。归档含中文报告、中文期刊稿、LaTeX 源文件、统计上界和实验模型数值复算。

## Scope and Reading Depth

原问题、原两几何与两档误差、40 个原注入、14 条有成对观测的名义拟合及 11 条纯多极或缺项完整保留。整组最差重复功效、逐项预定功效与一维覆盖分别计算。响应实测使用其它纯级联和同批控制检验仪器模型，不把其它线纳入目标线的单点反演。

## Key Results

| ID | 证据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PUR-1 | 同一规则对各组原 10 项都有效时，已知零相关并要求全域一维覆盖约 68.27%，各组最差重复达标率上限依次为 21.9247%、19.7541%、29.6276%、25.3401%。对应原 125° 低、高档和原 26° 低、高档。 | model-result | direct | `group-upper.json` 的四条 `independent_honest` |
| PUR-2 | 撤去覆盖约束后同顺序的分类界为 60.6748%、53.4123%、82.0799%、72.1559%。上界由非负注入权和竞争态覆盖乘子形成。对能获正收益的有限同号区间，其最外侧已评分混合比可枚举，插值及尾数值误差经独立振幅和 Gaussian 界核对。 | model-result | direct | `suite_game.py`、`game-witnesses.json`、`group-upper.json` |
| PUR-3 | 已知零相关的两个低误差预定设计点 O06 与 N05，同时满足含真、真值窗、逐次宽度和保根的概率分别在 70.0320%–70.9023%、72.4152%–72.9029%。构造规则的覆盖至少为 68.2711%、68.2708%。未知相关的已有上界低于 68.27%。 | model-result | direct | `rho0/README.md`、两组 coverage 和 upper |
| PUR-4 | 无真值输入的模型编译在原高误差 \(26^\circ/90^\circ\) 的 \(+0.1\) 观测回退全域。三个候选最坏精度上界分别为 5.84902%、38.17845%、15.62501%，只约束冻结的自动带、滑动逐点、剖面逐点。四组均在原 40 个注入评测。 | model-result | direct | `model-only/audit.json`、`replay-40.json`、`RESULTS.md` |
| PUR-5 | 同批 Kr 的两条控制对门无关正曝光模型给 \(\eta\le1.327155\)，Se 给 \(\eta\ge1.380700\)，指定原正态边缘同时覆盖至少 95.02%。在示例方位、原台数与共用干净下游门下，固定互易配对权重使两类同环掩码都可得到 \((R,P)=(1.65,0.32)\)。 | task-inference | direct | `response/results.json` 的 `kr_marginal_transfer` 和 `structural_alias`，Rahaman 2026 表 I、II，Biswas 补充表 I |

## Competing Interpretations and Limitations

连续证书使用名义单线响应及原误差，真实逐线符合与校准仍待原记录。整组上界约束同一规则的最差项，不能逐项套用。未知相关口径下的逐点可达性保留既有 N06 两档证据。两类实验响应在 Se 控制中分别受排除和可行见证约束，示例方位不是实装方位。冻结全套严格目标仍未通过。

## Extracted Pages

[中文报告](../../raw/writing/pado/20261201-research/uniform-study/report.pdf) · [中文期刊稿](../../raw/writing/pado/20261201-research/uniform-study/paper.pdf) · [逐例矩阵](../../raw/writing/pado/20261201-research/uniform-study/acceptance-matrix.json) · [复算说明](../../raw/writing/pado/20261201-research/uniform-study/README.md)
