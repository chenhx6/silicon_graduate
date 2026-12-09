---
type: source
title: "单点 P–ADO 的已知相关精度界及同门响应反例"
title_original: "Continuous fixed-correlation precision and gated response in single-line P-ADO"
aliases: [PADO known-correlation atlas, Se 783.5-keV 13.45-percent precision, Au same-gate calibration test]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO original coordinate, response and fixed-correlation precision study"
year: 2026
citation_key: PADOKnownCorrelationPrecision20261209
raw_file: "raw/writing/pado/20261201-research/correlation-study/manifest.json"
raw_sha256: "24625d2ad670e7c91cd76195d2af9179b61d4ff37c2a43e8cbb91e07fd830881"
supporting_originals_file: "raw/papers/gpt/query/20261209-pado-response-transfer/manifest.json"
supporting_originals_sha256: "0cd83de2e2c053060290bb119eeaf956ebba536141a9f6fcd154bba759f758b8"
se783_calibration_file: "raw/writing/pado/20261201-research/se783-calibration-extension/manifest.json"
se783_calibration_sha256: "af7ef5f296eddb0c1117c24e2b4f29018a3001330c74edfae44e600611203c6b"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-global-geometry-20261209-source, pado-se419-trigger-selection-20261209-source, pado-se783-fourteen-five-20261209-source, pado-pr135-same-campaign-gates-20261209-source, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, confidence-set, detector-response]
---

# 单点 P–ADO 的已知相关精度界及同门响应反例

## Summary

固定原观测、误差、角组与全离散高斯取向，把严格重复精度的限制连续延伸至已知的共同高斯协方差。Se 783.5 的定量可达半宽收紧至 13.45%。Se 419.1 有新的固定四光子响应下的异号和异主导反例。Au 同门纯控制与 Pr 分环证据分别限制实际响应解释。

## Bibliographic Record

2026 年 12 月 9 日的 Wiki 区间复算与条件响应研究。新的外部原件包括 SCOAP3 `68421` 的 Guo 等正式全文 XML、附件目录以及用于有向射线绕数的 Seidel 讲义。原实验数值沿用 Biswas 等刊补表 I、Guo 等刊表与刊补、Lv 等主表，同次采集来源不会重复计为实验验证。

## Scope and Reading Depth

原两几何、两档误差的 40 项注入，三核 14 条名义混合拟合，另含 11 条纯多极或缺项。所有上限以原两维共同高斯误差和各自冻结的正向模型为条件。对 Se 783.5 的独立校准规则仅需原两边缘正态。门权示例使用明示的假设点阵。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PKC-1 | 从窗外对手与已知共同正态相关的 Mahalanobis 距离得到闭相关区间。单对手覆盖全相关区的原注入有 31 项，名义混合拟合有 8 条。 | model-result | direct | `rho/verified.json`、`acceptance-matrix.json` |
| PKC-2 | 多态积分与连续协方差界使零相关下有反例的总数达到 36 项注入与 12 条名义混合拟合。未证排除的相关区间仍需可达性验证。 | model-result | direct | `acceptance-matrix.json` 的 `certified_exclusion_examples_at_rho`，两份多态证书 |
| PKC-3 | Se 783.5 名义规则的相对半宽为 13.45%，原点报 \([-1.783929,-1.377921]\)，全域覆盖至少 68.27317%，原名义拟合态严格重复至少 68.33477%。任意两条原正态边缘依赖均可用。 | model-result | direct | `se783/certificate.json`、`se783/rule.json` |
| PKC-4 | 原 O09 在各档连续响应预算内，经拓扑度认证的异号且异主导观测共同区，以原同点为均值时，全高斯相关概率下界分别至少 8.0942%、6.6451%。只知边缘时有避开这片认证区的耦合。 | model-result | direct | `area/certificate.json` 的 `dominance_P10` 与 `dominance_P20` |
| PKC-5 | Se 419.1 的一个固定点阵响应在原点同时有 \(\delta=-0.025\) 与约 \(+71.1633\) 两个正则根。338.5 的原点也与同一权相容，且未用于构造权。 | model-result | direct | `gate/certificate.json` / `opposite_sign_and_dominance`；Biswas 刊补 PDF 16 Table I |
| PKC-6 | Au 相同条件门和正权可保持 319 E2 的 \(P,R\) 与平坦曝光一致，而 376、462 的响应改变。Au 原误差未调整，标量压力设定仍属条件模型。 | model-result | direct | `au/results.json`；Guo SI PDF 1–3、Urban PDF 57、59、77 |
| PKC-7 | Se 783.5 降触发后校准盒覆盖可认证至 \(\lambda=0.001\)。采用 \(\lambda=0.0004\) 的盒时，在允许均值移动并使用名义全域拟合中心的严格重复口径下达标至少 68.27530%。原未降触发规则在 \(\lambda=0.004\) 有合法边缘耦合使覆盖至多 68.19609%。 | model-result | direct | `se783-calibration-extension/attenuated-001.json`、`power-box-0004.json`、`weighted-adversary-004.json` |

## Competing Interpretations and Limitations

几何上有唯一逆解，仍可能因原误差得到宽区间。逐线确定性和随机性证书均需按各自的误差律、名义响应与开发样本解释。固定 Se 四光子权重产生反号同点的结论只用于这套候选响应。公开原件没有给出足以重建实际的四光子触发、Au 的相对曝光或 Pr 的逐门组权。原全套仍未通过。

## Extracted Pages

[研究报告和期刊稿](../../raw/writing/pado/20261201-research/correlation-study/README.md) · [逐例表](../../raw/writing/pado/20261201-research/correlation-study/acceptance-matrix.json) · [相关区间证明](../../raw/writing/pado/20261201-research/correlation-study/rho/README.md) · [Au 原件与附件读档](../../raw/writing/pado/20261201-research/correlation-study/au/README.md) · [Se 783.5 校准续证](../../raw/writing/pado/20261201-research/se783-calibration-extension/README.md)
