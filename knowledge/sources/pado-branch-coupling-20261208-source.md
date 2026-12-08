---
type: source
title: "单点 P–ADO 固定误差的随机精度、有限表反例与 Se 响应"
title_original: "单点 P–ADO 反演续研：固定原误差的精度增益与全套验收界"
aliases: [PADO randomized precision and frozen limits, 固定误差保根随机精度]
created: 2026-12-08
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO randomized precision and frozen limits, 2026-12-08"
citation_key: PADOBranchCoupling20261208
raw_file: "raw/writing/pado/20261201-research/coupling/manifest.json"
raw_sha256: "e370635a4c57506ebb4453fe7e0ca795d96b760882eb01d13b89a111f3f839ed"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-exact-repeat-20261208-source, pado-frontier-20261208-source, pado-fold-common-noise-region-20261208, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, confidence-set, optimal-transport, detector-response]
---

# 单点 P–ADO 固定误差的随机精度、有限表反例与 Se 响应

## Summary

原 \(26^\circ/90^\circ\) 高偏振误差注入 \(+0.1\) 达到有符号幅值窗、全域一维覆盖、逐次保根和额外的重复精度目标。原 \(125^\circ/90^\circ\) 的精确同点及固定列表中两条指定真值的误差重叠保留全套反例。三核实测的区间仍以原选门和有效仪器响应为条件。

## Bibliographic Record

2026 年 12 月 8 日原输入复算。研究报告和中文期刊稿、精确根、两轴触发规则、窗外像上界和固定列表失败见证一起归档。定义文件是 `raw/writing/pado/20261201-research/01-research-question.md`。全部数值直接用已有的冻结观测、角组、对称标准差及全域离散高斯取向。混合反演仅使用 \(P\) 与 \(R_{\mathrm{ADO}}\)。

## Scope and Reading Depth

同一物理态的两个标准化边缘均按固定正态误差，相关结构允许任意耦合。每个态需达到一维覆盖 \(\gamma=2\Phi(1)-1\)。严格重复精度是置信集含真、全落在原真值窗且为有号单支的概率。明确区别原一次点的实际两侧宽度、全域一维覆盖和真态重复达标的额外目标。评分设计使用已知命名注入，精确原像的保留和覆盖对完整参数域成立。

## Key Results

| ID | 证据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PBC-1 | 原 \(26^\circ/90^\circ\)、\(5\to4\)、\(+0.1\) P20 的 \(u_P=0.20,u_R=0.05\)。以原中心为参照的固定评分在原点确定给 \([0.000001,0.199999]\)，拟合中心两侧各 0.099999。三倍原标准差观测盒回退，保守覆盖至少 68.2810%，重复精度至少 70.3201%。 | model-result | direct | `original-point.json`、`finite-fallback-guarantees.json` 的 `variants/balanced` |
| PBC-2 | 同一案例允许任何原正态边缘耦合。合规随机规则的最优最坏重复精度夹在 71.6237%–72.7724%。下界可用全域或两轴 \(4.06u\) 观测盒回退。上界使用 441 个连续窗外精确像格及 29 个竞争态，额外强制逐次完整保留精确分支。 | model-result | direct | `n06-p20-score.json`、`review/independent-result.json`、`n06-p20-upper.json`、`upper-witness.json` |
| PBC-3 | 保根评分形态为 \([a(z_P)-b(z_R)]_+\)。预选窗的任意有界可测成功函数可由此形态下包并保持锚态最坏功效到任意精度。每个窗外均值的上限用 \([a-v]_++[v-b]_+\) 和两边缘积分核验；闭格外包保护原像。 | task-inference | direct | `coupling/README.md`，输运势约化；主来源定理 1，`raw/papers/gpt/query/20261208-pado-copula-duality/` |
| PBC-4 | 在 125°/90° 原 \(-10,-5\) 两指定态，零相关下任意单点规则较低的重复达标率两档上限为 67.6232%、66.7151%。完整保根再给 \(+5,+10\) 配对 36.101% 和 44.365%，以及 26°/90° 的 \(-1,-0.5\) 配对 41.127% 和 45.856%。 | model-result | direct | `strict-bounds.json`，`finite_list_without_coverage_or_geometry_of_outputs`、`exact_inverse_retention_without_coverage` |
| PBC-5 | 同采集谱系的 \(^{79}\)Se 和 \(^{82}\)Kr 对 ADO 伴随轴指其它极角事件。按这一掩码，\(^{80}\)Se 两目标环潜在有序对数为 33 与 40。逐线门及真实曝光未核实。Se 发表的 1035.2 和 1455.3 keV 寿命显示谱面积比，无法用同一乘数落入两条线各自两倍刊表边缘误差内。 | task-inference | direct | `experiment/README.md`，\(^{79}\)Se PDF 第 3 页、\(^{82}\)Kr PDF 第 3–5 页、Biswas 图 4 和 SI 表 I；Palit 2012 装置原文印刷第 92、94–95 页 |
| PBC-6 | Se 783.5 与 419.1 keV 的名义拟合态，原 20% 幅值窗下严格重复精度分别在 91.0000%–92.9512% 和 78.9344%–80.0755% 之间。名义原点也有两侧约 15%、17.5% 的复验方案，最坏达标下界仍为 72.4923%、70.6539%。419.1 名义拟合在 \(s=0\)，补充表 I 的负小幅值在模型全取向域给 \(P\lesssim0,\ R_{\mathrm{ADO}}\lesssim1\)，比原报道约低 10、7 个边缘标准差。 | model-result | direct | `measured/rectangle-certificate.json`、`measured/score-783-certificate.json`、`measured/upper-certificate.json`、`measured/published-reference-gap.json` |

## Competing Interpretations and Limitations

两个相异混合比具有完全相同的原点响应时，不能用独立随机数增加观测本身含有的物理信息。O09 仍保留 \((+5,0.30)\) 与约 \((-0.464358,1.105469)\)，同点含反号和相反主导多极，实测定量需原门及配对校准。只有在相同观测采样律下才进一步得到同分布结论。有限冻结列表中的互斥窗证明独立于对该表外竞争态的覆盖。输入情形的 68.27% 一维覆盖和续研的严格重复阈值分别讨论。全套严格目标未通过。

## Extracted Pages

[中文研究报告](../../raw/writing/pado/20261201-research/coupling/report.pdf) · [中文期刊稿](../../raw/writing/pado/20261201-research/coupling/paper.pdf) · [完整逐例矩阵](../../raw/writing/pado/20261201-research/coupling/acceptance-matrix.json) · [同批分选、逐线响应和检索边界](../../raw/writing/pado/20261201-research/coupling/experiment/README.md)
