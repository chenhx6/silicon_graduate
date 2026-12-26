---
type: source
title: "单线偏振联合 ADO、DCO 反演的首次折叠和选角"
title_original: "First fold and detector choice in P–ADO and P–DCO"
aliases: [PADO multipara, PADO first fold]
created: 2026-12-27
updated: 2026-12-27
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "PADO multipara first-fold study 20261227"
year: 2026
citation_key: PADOMultipara20261227
raw_file: "raw/writing/pado/20261224_submitted_v2/material/multipara/manifest.json"
raw_sha256: "9e4e1b0219c044e1b22fe7328b8eda555b10c366bb624a785dd12e96c8693aa4"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-angle-threshold-20261211-source, dco-rmi-injection-20261225-source, multipolelm-physical-response-20261227, yamazaki-1967-aligned-angular-coefficients, droste-1996-pdco-formalism]
tags: [pado, dco, mixing-ratio, polarization, identifiability]
---

# 单线偏振与角比的首次折叠

## Bibliographic Record

[中文报告](../../raw/writing/pado/20261224_submitted_v2/material/multipara/report.pdf)共九页。[数值表](../../raw/writing/pado/20261224_submitted_v2/material/multipara/comparison.csv)、[分类上界](../../raw/writing/pado/20261224_submitted_v2/material/multipara/types_bounds.csv)、[临界证书](../../raw/writing/pado/20261224_submitted_v2/material/multipara/proof.json)和[复算包](../../raw/writing/pado/20261224_submitted_v2/material/multipara/reproduce.zip)均按清单登记。包中含本次 PDM 0.1.2 核心快照。

## Scope and Reading Depth

2026-12-27 回读 [[yamazaki-1967-aligned-angular-coefficients]] 式 (1)–(5)、(9)–(15)，[[droste-1996-pdco-formalism]] 图 5 和第 5、6 点，[[multipolelm-physical-response-20261227]] 的三种响应定义及 [[pado-angle-threshold-20261211-source]] 的共同分母判据。单线偏振的伴随方向积分，DCO 先方位平均强度再取交换比。目标同宇称 M1+E2，自旋差 0、1。取向宽度以级联首态归一，上游门为目标初态加 2。只讨论从零起、上限至 2 的开区间，幅比角在正负 90 度之间，纯 E2 接缝用作极限检查。

## Summary

MP27 以发生不同幅比同点时两取向宽度较大者的下确界定义临界上限。二次响应通道对高斯布居变量为多项式。雅可比去正分母后对幅比至多六次。先看最小两层磁子态的极限与一阶变化，再用 Bernstein 同号排除、普通折叠横截和固定取向曲线单纯性检查决定先后。条件见报告第 2–3 页。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MP1 | 单线 P–ADO 11/2→9/2，26°/90° 的临界上限在 1.16396530427183681227 与 1.16396530427183681228 之间。临界截面仍单射，临界幅比约 +74.71645。 | model-result | analytic | 第 1、7–9 页，proof.json 的 s_open_decimal 和符号证书 |
| MP2 | 16 个自旋、14 个短臂角和六类响应的 1344 组，加上 5 与 11/2 的四个扩展共同角共 2016 组。1571 组下确界为零，235 组有正有限折叠界，210 组检查至 2 未见折叠。 | model-result | numerical | 图 2–3，checks.json，comparison.csv |
| MP3 | 固定 26° 短臂和上限 1，对 11/2 的两类目标线，70° 到 90° 的五个候选共同角里，80° 同时通过两个 P–ADO 判据。 | model-result | numerical | 第 4 页表，comparison.csv 中 A 与 theta_S=26 |
| MP4 | 24 组对照中异号与跨占优见证分别为 18、17 组。55°/90° 的 12 组均有异号解。 | model-result | sufficient-test | 图 4，types_tests.csv 与 types_bounds.csv |
| MP5 | 11/2→9/2、s=0.3、幅比 +1、独立标准差各 0.10 时，单线 P–ADO 的局部剖面灵敏度从 26°/90° 的 8.08 降到 55°/90° 的约 0.010 每弧度。 | model-result | numerical | 图 5，info_plus1 |

## Competing Interpretations and Limitations

修正强取向椭圆包含各向同性点即足以排除折叠的推测。MP1 的中心在内部，二阶、四阶张量却按不同速度衰减，法向速度在接近纯 E2 的位置先变号。仅检验中心会漏报。若独立控制给出非零下限，须从新边界重检，强取向端见证可能被排除。异号及跨占优采用消元变号的充分条件，空白保留未决。普通折叠与 profile-RMI 多段须区分。当前等误差灵敏度沿用 [[dco-rmi-injection-20261225-source]] 的假设。

各组合的数值判号与对角布居复算共享辐射振幅。只有 MP1 另由精确耦合系数和有理包围核验。下次优先按具体装置的有限立体角、实际方位和共同取样协方差重新求和，如折叠先后或信息量排序变化则撤回对应点角推荐。缺少这些输入时止于几何筛选。

## Extracted Pages

[[sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction]] 汇总实验选角应用。报告第 7 页给出依赖与复算顺序，解包后重建 proof.json、checks.json 和两份类型表，逐字节一致。
