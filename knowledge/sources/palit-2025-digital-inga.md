---
type: source
title: "Palit、Dey 与 Kundu 2025：Digital INGA 的装置、DAQ 与谱学响应"
aliases: [Digital INGA 2025, TIFR INGA response, 82Kr INGA apparatus]
created: "2026-12-20"
updated: "2026-12-20"
status: active
source_type: journal-review-method
reading_depth: read
title_original: "Nuclear structure and reaction studies with digital INGA"
authors: ["Rudrajyoti Palit", "Piku Dey", "Ananya Kundu"]
journal: "The European Physical Journal A"
year: 2025
volume: "61"
pages: "74"
doi: "10.1140/epja/s10050-025-01520-w"
canonical_source: "https://doi.org/10.1140/epja/s10050-025-01520-w"
citation_key: palit_2025_digital_inga
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF 首页题名、作者、卷号、文章号和 DOI，与归档 manifest 一致。"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/palit-dey-kundu-2025-digital-inga.pdf"
raw_sha256: "cb6b4bd177285199c88cd51ceb89b78b05c2235f2717985f59bc45e24a63b37d"
manifest_file: "raw/papers/gpt/query/20261208-pado-se-response/manifest.json"
manifest_sha256: "f39dffb6cac24489b2deab101d8d88e91b55d7a6d0c718a9a34a89fd605db5ae"
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
experiments: [Digital INGA, TIFR BARC-Pelletron]
methods: [HPGe Clover gamma spectroscopy, digital DAQ, gamma-gamma coincidence, RDCO, IPDCO, DSAM, LINESHAPE, Geant4 response]
observables: [energy resolution, efficiency, add-back, timing, polarization asymmetry, lifetime, B-E2]
tags: [inga, digital-daq, response, dsam, gamma-spectroscopy, 82kr]
---

# Digital INGA 的装置参数能约束哪些 ⁸²Kr 谱学解释？

## Summary

这篇综述提供了 Digital INGA 的装置和数据处理背景。它直接给出探测器布局、典型效率、源谱与在束分辨率、数字 DAQ 的时间戳事件构建、Geant4 响应以及 ⁸²Kr 所属反应。它是装置和方法来源，不是 TW2 或 QB2 的第二次独立物理测量。

## Bibliographic Record

R. Palit、P. Dey 和 A. Kundu，*The European Physical Journal A* **61**, 74（2025）。[本地归档原件](../../raw/papers/gpt/query/20261208-pado-se-response/palit-dey-kundu-2025-digital-inga.pdf)与[归档清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)中的 SHA-256 一致。

## Scope and Reading Depth

本轮定向回读与 ⁸²Kr TW2/QB2 直接相关的装置与方法段落，包括印刷 PDF 第 2–3 页的 INGA 布局、效率、分辨率、Geant4 响应和数字 DAQ，第 7–8 页的 ⁸²Kr E(5) 例子，以及第 9–10 页关于角分布、RDCO、IPDCO 和偏振观测的概述。其它核素的物理结果只作方法背景，没有当作 ⁸²Kr 的独立证据。

## Direct evidence

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| INGA25-1 | experimental-method | direct | PDF p.2, §2 |
| INGA25-2 | experimental-method | direct | PDF pp.2–3, Figs.2–5 |
| INGA25-3 | bibliographic-fact | direct | PDF p.7, Table 2 |
| INGA25-4 | experimental-method | direct | PDF pp.7–8, §4.2, Fig.9 |
| INGA25-5 | experimental-method | direct | PDF p.9, §5 |

| ID | 原件定位 | 直接记录 | 对本任务的作用 |
|---|---|---|---|
| INGA25-1 | PDF p.2, §2 | TIFR Digital INGA 可容纳 24 台 Compton-suppressed Clover，探测器位于 25 cm，约 1 MeV 处总峰效率约 5%，单晶源谱分辨率约 2.2 keV FWHM，典型在束分辨率约 2.4 keV FWHM | 给出 1269.0/1271.1 keV 邻线混合的响应尺度 |
| INGA25-2 | PDF pp.2–3, Figs.2–5 | 96 个 Ge 通道和 BGO veto 由数字 DAQ 记录时间戳，MARCoS 按时间差构造符合事件。Geant4 几何响应与效率、add-back 因子比较 | 说明门纯度、事件构建和响应模拟是同一分析链的共同 nuisance |
| INGA25-3 | PDF p.7, Table 2 | `9Be + 76Ge`、约 31 MeV 的反应列出 79Se、82Kr 的融合蒸发道 | 独立确认 2025 ⁸²Kr 论文所属反应和装置家族 |
| INGA25-4 | PDF pp.7–8, §4.2, Fig.9 | 综述将 ⁸²Kr 低自旋能级和 B(E2) 与 E(5) 计算比较，并说明该结果来自 INGA 的 DSAM 研究 | 支持方法谱系，不能作为 TW2/QB2 的新独立测量 |
| INGA25-5 | PDF p.9, §5 | INGA 研究使用角分布、RDCO 和 IPDCO。Clover 还用于测量偏振不对称度和线偏振 | 限定 DCO/偏振证据必须依赖具体门、取向和响应标定 |

## 对 TW2 邻线的响应边界

2025 ⁸²Kr 补充材料把 1269.0 和 1271.1 keV 分列为两条跃迁，但部分双门图使用 `1269.0+1271.1` 合并标签。两线中心间隔约 2.1 keV。Digital INGA 综述给出的典型在束分辨率约 2.4 keV FWHM，处于同一数量级。

由此可以得到一个有界推断。两线在未经门条件和峰形拟合控制的投影中发生响应混合是物理上可行的，尤其在 Doppler 展宽、邻峰尾和 add-back 共同作用时。该分辨率数字来自同一装置的典型性能，不能直接替代 ⁸²Kr 这次采集的 1269/1271 局部分辨率，也不能给出混入比例。它把当前问题从“是否可能混入”推进到“必须取得本次采集的局部响应和双峰协方差”。

1271.1 keV 没有独立偏振和混合比栏，因而不能用综述中的 IPDCO 方法概述补出目标线的多极性。1269.0 keV 的带内 E2 DCO 也不能直接充当 1271.1 keV 的纯 E2 响应标定，因为两条线的门拓扑和邻线组成不同。

## 对 QB2 线形的响应边界

综述记录的数字 DAQ 以时间戳合并多模块事件，并用时间差搜索构造符合事件。它还说明 Geant4 响应包含探测器精确位置和周围材料，且用实验效率和 add-back 因子进行比较。这些内容支持 QB2 的四条上馈线和 1662.4 keV 线形分析必须保留以下共同输入：

- 各角度和各 Clover 的几何响应
- 峰效率与 add-back 因子
- 时间差门、随机窗和 BGO veto
- Doppler 运动学和峰形
- 上下门的侧馈模型及其协方差

综述没有给出 ⁸²Kr 2024 采集的事件级文件、逐门净峰、LINESHAPE 输入或 Geant4 job，因此不能补足 QB2 的 16⁺独立寿命，也不能把装置级典型参数当作该次采集的实测响应。

## 证据分层与迁移限制

### 可以直接使用

- Digital INGA 的装置布局、典型分辨率、效率和数字事件构建方式。
- 该装置可执行 RDCO、IPDCO、DSAM 和 Geant4 响应研究的实验方法范围。
- ⁸²Kr 研究属于同一 TIFR INGA 反应和方法谱系的确认。

### 只能作为方法迁移

- 2.4 keV 的典型在束分辨率不能替代 1269/1271 keV 局部峰的实测 FWHM。
- 5% 的约 1 MeV 总峰效率不能替代具体能量、角度和门条件下的效率矩阵。
- 综述中的 ⁸²Kr E(5) 总结不能作为 2024/2025 论文之外的独立结构证据。
- 数字 DAQ 的时间戳结构不能恢复缺失的随机窗、门宽和逐事件协方差。

## Knowledge Impact and Learning Decision

本页将 Digital INGA 作为 ⁸²Kr TW2/QB2 的方法学 source 接入。它提高了邻线混合和门响应审计的先验约束，但没有改变 TW2 的双根未裁决状态，也没有改变 QB2 16⁺寿命仍依赖 GTB、外推侧馈和单侧上限的判断。

## Competing Interpretations and Limitations

同台装置的典型在束分辨率支持邻线混合的可行性，但不能证明 1269/1271 keV 已经发生不可分辨的合峰。局部 Doppler 条件、门宽、add-back 选择和峰形尾部都可能改变实际响应。综述中的 ⁸²Kr E(5) 总结也不能作为 TW2/QB2 的独立实验支持。

## Open Questions

1. 2025 TW2 数据中 1269/1271 keV 局部峰的实际 FWHM、峰尾和双峰协方差。
2. 2024 QB2 数据中四条高能上馈线的逐门净峰、随机窗和共同响应矩阵。
3. MARCoS 时间差门和 TIFR INGA Geant4 响应是否存在可公开取得的输入卡或作者数据包。

## Extracted Pages

PDF pp.2–3、7–10，重点为 §2、§4.2、§5 及 Figs.2–5、9。

## Agent self-audit triage

- **P0**　INGA25-1、INGA25-2。它们能改变 TW2 邻线混合的可行性边界，但不能给出混入比例。
- **P1**　INGA25-3–5。它们确认实验谱系和方法范围，不能增加 ⁸²Kr 的独立物理测量数。
