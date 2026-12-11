---
type: source
title: "Se 783.5 keV 的单点 P–ADO 联合标定与严格重复"
title_original: "Joint finite calibration and repeat precision of single-point P–ADO for the 783.5-keV transition in 80Se"
aliases: [PADO Se joint finite calibration, Se 783.5 A B common rule, Se target-arm transfer alias]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO continuation with clean ordered-class calibration"
year: 2026
citation_key: PADOSeJointCalibration20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-joint-calibration-20261211/manifest.json"
raw_sha256: "582b6178fa9b75d64db8699807604173a93f022aeed375a6c533f1b8e3f1208f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-response-robustness-20261211-source, pado-se-ordered-gate-trace-20261211-source, biswas-2026-o6-like-80se-polarization-mixing, russell-2025-surrey-quadrupole-deformation-se80]
tags: [pado, 80se, mixing-ratio, coincidence-response, confidence-coverage]
---

# Se 783.5 keV 的单点 P–ADO 联合标定与严格重复

## Bibliographic Record

2026 年 12 月 11 日的固定输入续研，原实验为 Biswas 等，*Physics Letters B* 881, 140929 (2026)，DOI `10.1016/j.physletb.2026.140929`。

## Scope and Reading Depth

保留原 \((P,R_{\mathrm{ADO}})=(0.18,0.46)\)、两项标准误差 0.03、\(90^\circ\) 偏振和 \(157^\circ/90^\circ\) 角比。原刊定位为 Biswas 等主文 PDF 第 4 页表 1、刊补 PDF 第 3–4 页式 (2)–(6) 和 PDF 第 16 页表 I。模型用完整离散高斯取向、有号幅比与纯 \(E2\)。清洁 665.8 keV 下游门、角核、同环偏振排除、目标两臂尺度和曝光转用为本计算前提。

## Summary

在两套参考响应附近，用同一程序结合无限制取向的目标拟合与有限纯控制标定。另证固定控制律下的目标尺度同点、低计数排除和边缘误差的一致性边界。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| JSC-1 | 已知零相关的一套共用规则先检验 200 万清洁控制事例的 A 门，否则检验累计 1.5 亿事例的 B 门。完整域覆盖至少 68.33329%。在 A、B 的参考生成态，原双侧 20% 精度严格重复至少 82.77686%、69.03305%。 | model-result | direct-computation | `combined-certificate.json` |
| JSC-2 | A 允许 3.5% 曝光相对半宽，原读数区间 \([-2.29159,-1.66690]\)。B 允许 0.4%，原读数区间 \([-2.95499,-2.21303]\)。一组模拟原点计数给唯一联合拟合中心 \(\hat\delta\simeq-2.597403\)。 | model-result | independent-replay | `candidate-a/certificate.json`、`shifted-certificate.json`、`original-example.json` |
| JSC-3 | B 在 0.3% 相对曝光盒、未知 \(\lvert\rho\rvert\le0.008\) 和 3.8 亿构造控制计数下，覆盖与严格重复至少 68.39697% 和 72.96141%。固定精确 B 曝光另有未知 \(\lvert\rho\rvert\le0.0109\) 的固定表正例。 | model-result | direct-computation | `shifted-rho-certificate.json`、相邻 `se-b-rho-transfer-20261211/band-certificate.json` |
| JSC-4 | 独立清洁纯控制与目标的全二十格模型，至多 50 例且零相关时，原精度严格重复至多 68.19342%。若控制全部概率相同而目标 \(157^\circ\) 臂仍可有独立乘因子，8.31% 下调给全小相关带约 68.24565% 上界。允许该因子约 0.828215089 时可使窗外幅比精确同点，原精度上界为 31.73%。 | model-result | independent-replay | `upper/certificate.json`、`upper/transfer_certificate.json` |
| JSC-5 | 将两个原偏振计数当作角比分母的互斥泊松子样本时会给零一阶相关。固定刊载标定并忽略权重和本底，由原两项误差反推的约 23461、746 个等效计数与这个包含关系冲突。 | model-result | independent-replay | `published-errors.json` |

## Competing Interpretations and Limitations

目标表按固定真响应落在所用标定盒内或外分情况控制漏盖，组合取上界的最大值。A/B 共用规则另外包围错误候选的触发概率。均匀覆盖和生成态严格重复可用预定计数设计下的边缘律核证。联合最大似然解释另需条件独立及声明的可变曝光域。A、B 是冻结参考响应，当前公开材料未确定原线实际符合任一模型。构造计数只是充分例；低计数反证及转用反例没有确定真实最小计数或实测归一。原 O09 在同一固定响应上仍有共律反号原像，原全套验收未通过。

[[russell-2025-surrey-quadrupole-deformation-se80]] 的独立库仑激发可核对核结构和退激支路，对原 INGA 的逐对计数与归一没有直接约束。

## Extracted Pages

报告第 3–5 页核证联合概率与两套响应切换，第 5 页给转用反例。逐例表保留全部原数据及三核历史证书回链。

[报告、期刊稿、原 40/14/11 逐例表与复算包](../../raw/writing/pado/20261201-research/response-profile-study/se-joint-calibration-20261211/README.md) · [交付回执](../../outputs/plans/20261211-pado-se-joint-calibration/acceptance.md)
