---
type: source
title: "⁸⁰Se 原逐线门的 Se–Kr 采集谱系、旁路与同环掩码检验"
title_original: "Se–Kr campaign provenance, alternate gamma branches and detector ring masks"
aliases: [Se Kr acquisition follow-up, Se raw acceptance provenance]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Se/Kr campaign provenance with public supplemental data, DAE proceedings and conditional checks"
year: 2026
citation_key: PADOSeCoincidenceProvenance20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/acquisition-20261210/manifest.json"
raw_sha256: "06da11a28a116eb48e3b642adc23db01015e914e8a4ddaf6796fbd540a4b9f9c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-acquisition-20261209-source, biswas-2026-o6-like-80se-polarization-mixing, pado-response-profile-se783-20261209-source]
tags: [pado, coincidence, detector-response, spectra]
---

# ⁸⁰Se 原逐线门的 Se–Kr 采集谱系、旁路与同环掩码检验

## Bibliographic Record

Se/Kr campaign provenance with public supplemental data, DAE proceedings and conditional checks。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/acquisition-20261210/manifest.json)，共 14 项。

## Summary

补核同束靶采集的 ⁸²Kr 刊补、⁷⁹Se 分选说明与会议原件。两条目标线各自的原 P、ADO 门窗、探测器对权和事例交集仍未公开核得。671.8 keV 的直接旁路与未观测中间光子的物理假设相关。

## Scope and Reading Depth

直接核读 Rajbanshi 2021 ⁸²Kr 刊补 PDF 第 2–3、6–11 页、Sen 等 DAE 68 印 121–122、同批 ⁷⁹Se 原刊印 064316-2–3 和 Rahaman 等 ⁸²Kr 原刊印 014309-2–8 的指定表与图。下载与失败访问记录注明实际返回范围。 [原件集合](../../raw/papers/gpt/query/20261210-pado-se-coincidence-provenance/manifest.json)

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SCP-1 | 原刊 665.8 keV 的显示谱有两条 Se 目标线。原文未逐线指定刊表 P 与 ADO 的实际门窗及共同探测器对。⁷⁹Se 的 ADO 段写其它极角，偏振段写其它探测器，实际掩码须按具体分析核对。 | experimental-fact | direct | Biswas 主文 Fig. 1(b)、SI PDF 3、16；⁷⁹Se 印 064316-3 式 (2)及分选段 |
| SCP-2 | 以公开的 ⁸²Kr 角系数、角比及各逐边误差计算，八条标定线的共同比例 $K$ 划在 $[0.98888,1.04600]$。179.6、209.4、246.5 keV 三条线的逐边上界分别为 0.79831、0.85796、0.86798，共同比例不能覆盖这两组报值。 | our-inference | direct | Rahaman Eq. (6)、表 I–II 和印 014309-7–8；`conditional-checks.json` |
| SCP-3 | $2_2^+$ 的直接 1449.3 keV 退激与经 783.5、665.8 的路径互斥。两路径的原分支比为 $11.1/88.9\simeq0.1249$。聚合能量与真单峰重合，需要逐晶体及不同 clover 的事件信息判断。 | our-inference | direct | Biswas 刊补 PDF 16 表 I；`conditional-checks.json` |
| SCP-4 | 原假设点阵中，采用剔除同极角配对的掩码，有限数值见证仍可在 783.5 keV 原点回代 $-2$ 与 $-3$，三条控制均相容。 | model-result | direct | `conditional-checks.json`，`se_conditional_other_ring_test` |

## Competing Interpretations and Limitations

角系数的复用和共同束靶条件不能赋予多个分析独立采集身份。由逐项误差形成的兼容盒未赋联合概率。显示谱峰肩能定位待查能区，无法给原 Se 门窗赋净污染率。缺实际有序配对掩码、活时间与环境、净峰和共享事例。

## Extracted Pages

[分选核查、定位页图和条件复算](../../raw/writing/pado/20261201-research/response-profile-study/acquisition-20261210/README.md)
