---
type: source
title: "单点 P–ADO 的标定重拟合、保根精度和真符合门检验"
title_original: "P–ADO continuous calibration refits, all-center precision and clean gated response"
aliases: [Se 783.5 all-center calibration refit, PADO response profile, Se 783.5 true gate]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO frozen same-line observations and response-profile research"
year: 2026
citation_key: PADOResponseProfileSe78320261209
raw_file: "raw/writing/pado/20261201-research/response-profile-study/manifest.json"
raw_sha256: "66bb3f5cb7b55e69d158cb0b7e596358ced708a7db56315585ebea266718d78d"
instrument_evidence_file: "raw/papers/gpt/query/20261209-pado-se-pair-noise/manifest.json"
instrument_evidence_sha256: "82fa8145b7a971c090d57230a3f4dd90525f5efe31c1579ede9294ab22365adb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-known-correlation-precision-20261209-source, pado-se783-fourteen-five-20261209-source, pado-se-acquisition-20261209-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, confidence-set, detector-response, coincidence]
---

# 单点 P–ADO 的标定重拟合、保根精度和真符合门检验

## Summary

在保持原观测、误差和取向域的基础上，对每个闭观测格包围全部标定下的全域拟合幅比。旧小标定盒的名义端点有可复现重复精度反例。更新端点后原 13.45% 窄窗恢复条件通过，原 20% 合同在更大的标定盒内有严格重复证书。正式逐例表保留 40 个原注入、14 条名义拟合及 11 条纯多极或缺项。实际全套仍未通过。

## Bibliographic Record

2026 年 12 月 9 日的全域重拟合、名义精度及实验响应续研。直接复核 Biswas 主刊 Fig. 1 与补充材料 Eq. (2)–(6)、Table I，同次 Rahaman 原刊的分选段及 Palit 早期装置论文。装置原文与本轮条件 Poisson 构造分别记录。

## Scope and Reading Depth

只用同一条原线偏振与角比，遍历完整离散高斯取向。标定盒为已冻结的三个标量响应变化范围。待测线的纯多极邻线及同级联事件用于响应核对。两项正面规则均以原名义比值和取向为重复生成的物理态，再在线性偏差盒内改变生成均值，采样依赖可任意。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCS-1 | 旧 13.45% 端点在 \(\lambda=0.0004\) 标定盒中的严格达标至多 68.256443%。更新端点后在同盒覆盖至少 68.27066%，严格达标至少 68.27512%。五个原超宽子矩形全被更新端点修复。 | model-result | direct | `opponent/certificate.json`、`tight/certificate.json`、`tight/repaired-rectangles.json` |
| PCS-2 | 原 20% 合同、\(\lambda=0.10\) 时，覆盖至少 68.27116%、严格重复至少 75.71847%，原点报 \([-1.868804,-1.292774]\)。原读数处全部标定拟合中心的精确投影约为 \([-1.604321,-1.568596]\)。 | model-result | direct | `wide/certificate.json`；`opponent/center_box_certificate.json` 的 `.10` |
| PCS-3 | 固定名义响应及任意正态边缘依赖时，不论如何构造置信集，12.965% 半宽在指定最坏采样律的严格重复上界为 68.269768%。 | model-result | direct | `precision-limit/certificate.json`，`decimal_68p27` |
| PCS-4 | 假设原极角点阵与清洁 665.8 keV 真门，非负共用权下 \(\delta=-3\) 可精确回代原 Se 783.5 读数，同时兼容原三条纯 E2 控制边缘窗。另两套权可产生同控制、同观测而 \(\delta\) 不同。 | model-result | direct | `gate/certificate.json` 与 `gate/common-control-bound.json` |
| PCS-5 | 条件 Poisson 模型的两个构造保持原边缘统计量，783.5 的相关由约 −0.04866 变为 +0.05159，671.8 由 −0.26133 变为 +0.19483。已刊显示谱含带符号箱，没有实际事例交集和逐门净面积。 | model-result | direct | `counts/counts.json`、`counts/figure1b-red-bins.json`；Biswas Fig. 1(b)，Rahaman 采集段 |

## Competing Interpretations and Limitations

标量标定传递及取向包络不包含两光子门条件改变的任意形式。控制线相容的真门反例是明确的候选响应，未由原装置确认。正态边缘是频率覆盖条件，Poisson 计数见证以原误差匹配为例，两者不能互换。逐例表保留已证不可辨、可条件估计、未决三种情形及原实验边界。

## Extracted Pages

[中文研究报告与期刊稿](../../raw/writing/pado/20261201-research/response-profile-study/README.md) · [原表逐行](../../raw/writing/pado/20261201-research/response-profile-study/acceptance-matrix.json) · [标定盒原点完整逆像](../../raw/writing/pado/20261201-research/response-profile-study/opponent/CENTER_BOX.md) · [同门计数边界](../../raw/writing/pado/20261201-research/response-profile-study/counts/README.md)
