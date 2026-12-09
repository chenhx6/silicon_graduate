---
type: source
title: "单点 P–ADO 的拟合中心精度与三核条件响应"
title_original: "单点 P–ADO 的拟合中心精度：原误差复验与三核响应核查"
aliases: [PADO fitted-center precision, 全域拟合中心两侧精度]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO fitted-center precision and detector-response audit, 2026-12-09"
citation_key: PADOFitCentered20261209
raw_file: "raw/writing/pado/20261201-research/fit-study/manifest.json"
raw_sha256: "ec0393441dbce6271890a79c1004f6e33b165164bfa7cca3a93c9fd55f240ee1"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-branch-coupling-20261208-source, pado-exact-repeat-20261208-source, pado-frontier-20261208-source, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, confidence-set, fitted-center, detector-response]
---

# 单点 P–ADO 的拟合中心精度与三核条件响应

**Pr 图轴更正。** 本阶段 `pr/` 中 450.2 keV 的绿轴诊断被后续复算修正。Fig. 2(e) 的底刻度为 2。更正后的装机数加权角比约为 0.51772，与原刊 \(0.49(4)\) 相容。747.3 与 813.2 的绿轴在同一检查中确认。见 [[pado-global-geometry-20261209-source]] 及[更正记录](../../raw/writing/pado/20261201-research/global-geometry-study/experiment/correction.json)。

## Summary

原 \(26^\circ/90^\circ\) 的 \(+0.1\) 注入两档都能做到含真、保持预定符号，而且区间端点相对每次全域拟合中心的两侧各不超过 0.10。方法保留所有精确原像，对固定原正态边缘的任意依赖给出覆盖。Se 两条原线的名义重复精度被量化为低于目标。新 Pr 与 Au 证据限制有限角接受度、门选择、归一和混峰的解释。原全套仍有冻结反例。

## Bibliographic Record

2026 年 12 月 9 日，固定输入的拟合中心宽度续研。归档含中文报告、期刊稿、源文件和可重放的中心外包、边缘耦合、逐例与响应证书。原定义为 `raw/writing/pado/20261201-research/01-research-question.md`。

## Scope and Reading Depth

固定 40 项原注入、14 条有成对观测的名义拟合、11 条纯多极或缺项、原响应角组与对称误差。遍历完整离散高斯取向。注入的真值窗与每次拟合的宽度检验分别登记，实测重复功效以名义拟合态为生成态。实验核对使用原出版表、原图和独立控制，不把其它数据并入目标线反演。

## Key Results

| ID | 证据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PFC-1 | 原 \(26^\circ/90^\circ,+0.1\) 的 P10 与 P20，一维覆盖下界为 68.3508% 和 68.2800%。同时满足真值窗和每次拟合中心两侧宽度的最坏重复达标下界为 80.5197% 和 71.3088%。宽度触发输出 \([U-0.10,L+0.10]\cap W\)，其中 \([L,U]\) 包围全域所有最优 \(\delta\)。 | model-result | direct | `center/p10-signed-coverage.json`、`center/nested-coverage.json`，原响应闭格及覆盖证书 |
| PFC-2 | 零相关 4096 次对照，固定窗的原真值窄报分别有 3485、2951 次，两端同时符合拟合中心宽度为 0、0；移动区间有 3348、2950 次同时达标。40 个注入全部按原几何、原误差和同一档内规则回放。 | model-result | direct | `repeat-matrix.json` 中 `N06_P10`、`N06_P20` 和整个 `injections` |
| PFC-3 | 名义 Se 671.8、1455.3 的最优最坏重复精度分别在 41.0093%–43.1607%、14.2772%–19.8392%。零相关即使放宽逐次保根仍各至多为 64.9464%、36.2958%。 | model-result | direct | `se/README.md`、`se/upper-certificate.json`、两条 `transport-256.certificate.json` |
| PFC-4 | Pr 747.3 的刊图绿色强度按 \(157.6^\circ\) 份额 \(1/3\) 得 \(R=0.3851\)；若份额为 \(2/3\)，图示盒需至少 1.0289 的组间尺度才进入原 \(0.37(4)\) 的一标准差区间。相反局部方位等权且约 \(20^\circ\) 开角时两枚理论标记的偏振仍比上界高 0.01758、0.01023。 | task-inference | direct | `pr/results.json`，Lv 刊版 PDF 第 3 页 Fig. 2、补充材料及 Konki 原件 PDF 第 22–23 页 |
| PFC-5 | Au 376 的独立旧实验给 \(P=-0.10(5)\)。462/465 的搭门重叠见独立 400.2 keV 谱。条件 \(R=kR_0\) 下，462 排除非负 \(\delta\) 的临界尺度约 0.9130；在 \(k\in[0.97,1.03]\)、偏振偏移不超过 0.004 的盒投影中同时容许 \(E2\) 占优。 | model-result | direct | `au/results.json`，Bourgeois 1989 表 1，Urban 2020 图 3.11、3.15，Guo 2022 刊补 |

## Competing Interpretations and Limitations

已定窗的单次定量能力、真实态下的重复达标率和实际逐线响应各需对应证据。移动区间在已知注入上开发，覆盖声明对名义全参数域成立。实测仍条件于实际同门曝光、相对效率、偏振分析本领与未由边缘统计确定的依赖。原 \(125^\circ/90^\circ\) 的 O09 异号同点及 O01/O02 冻结列表反例仍约束原目标。

## Extracted Pages

[研究报告](../../raw/writing/pado/20261201-research/fit-study/report.pdf) · [中文期刊稿](../../raw/writing/pado/20261201-research/fit-study/paper.pdf) · [逐例矩阵](../../raw/writing/pado/20261201-research/fit-study/acceptance-matrix.json) · [复算入口](../../raw/writing/pado/20261201-research/fit-study/README.md)
