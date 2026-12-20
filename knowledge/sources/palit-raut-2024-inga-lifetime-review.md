---
type: source
title: "Palit 与 Raut 2024：Digital INGA 的寿命测量范围与 ⁸²Kr DSAM 方法"
aliases: [Palit Raut 2024 INGA lifetime, 82Kr DSAM facility review]
created: "2026-12-20"
updated: "2026-12-20"
status: active
source_type: open-access-review-method
reading_depth: read
title_original: "Nuclear level lifetime measurements across varied ranges using the digital INGA at TIFR"
authors: ["Rudrajyoti Palit", "Rajarshi Raut"]
journal: "AAPPS Bulletin"
year: 2024
volume: "34"
pages: "35"
doi: "10.1007/s43673-024-00141-7"
canonical_source: "https://doi.org/10.1007/s43673-024-00141-7"
citation_key: palit_raut_2024_inga_lifetime_review
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "Open-access PDF 首页、DOI 和归档记录一致。"
raw_file: "raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/palit-raut-2024-lifetime-review.pdf"
raw_sha256: "66d39c83c997a68e5427d482de967bff93ee7d0f61591426b316f7a1364a60bb"
manifest_file: "raw/papers/gpt/query/20261213-pado-se-sort-provenance/manifest.json"
manifest_sha256: "82d3bcad018323297d0664eb91e369fb71790ff80b466b62642392f6e099bdb7"
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
experiments: [Digital INGA, TIFR BARC-Pelletron]
methods: [fast timing, DSAM, TRIM trajectories, stopping powers, time-stamped DAQ]
observables: [lifetime, B-E2, Doppler lineshape, timing correlation]
tags: [inga, lifetime, dsam, timing, 82kr, qb2, tw2]
---

# Digital INGA 的寿命方法如何约束 ⁸²Kr QB2/TW2？

## Summary

这篇开放获取综述系统整理了 TIFR Digital INGA 的寿命测量范围和方法链，并专门回顾 ⁸²Kr 的低自旋 DSAM/ (B(E2)) 研究。它直接给出 48-bit 时间戳、16-bit CFD、全局时钟同步、HPGe 与 LaBr3(Ce) 的寿命范围、TRIM 轨迹、SRIM stopping power、Doppler 线形拟合和 ⁸²Kr E(5) 研究的谱系。它不能替代 2024/2025 ⁸²Kr 运行的逐门谱或事件级拟合输入。

## Bibliographic Record

R. Palit 与 R. Raut，*AAPPS Bulletin* **34**, 35（2024）。[本地归档原件](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/palit-raut-2024-lifetime-review.pdf)和[归档清单](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/manifest.json)已核对。

## Scope and Reading Depth

本轮核读 PDF 第 1–5 页和第 8 页，覆盖第 2 节 Digital INGA 寿命程序、第 3 节选定寿命结果、⁸²Kr 小节、数字 DAQ、DSAM、TRIM/SRIM、Doppler 线形和数据可用性声明。

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| PR24-1 | experimental-method | direct | PDF pp.2–3, §2 |
| PR24-2 | experimental-method | direct | PDF pp.3–4, §3 |
| PR24-3 | experiment-lineage | direct | PDF pp.4–5, ⁸²Kr paragraph and Fig.4 |
| PR24-4 | experimental-boundary | direct | PDF p.8, data availability |

- TIFR Digital INGA 用 12-bit、100 MHz Pixie-16 处理 HPGe，用 12-bit、250 MHz 模块处理快闪烁体，两套模块由全局时钟同步。
- 每次探测保存 48-bit 时间戳和 16-bit CFD 值，用于建立不同探测器间的时间关联。
- HPGe/LaBr3(Ce) 混合阵列可覆盖约 50 ps–2 μs 的快时序寿命，DSAM 可覆盖几十 fs 到几 ps 的间接寿命范围。
- ⁸²Kr 低自旋研究使用更新的 DSAM 方法提取寿命和 (B(E2))，并以 (B(E2;2_1^+	o0_1^+)=21.3) W.u. 归一图示结果。
- DSAM 线形使用反冲能量–角度分布、TRIM 轨迹和实验标定的 stopping powers，随后以最小二乘拟合 Doppler 线形。
- 数据可用性声明说明，已发表论文中的数据和图属于作者，其他数据可向作者合理请求取得。

## 对 QB2 的方法增益

QB2 的 1662.4 keV 线形属于几十 fs 到几 ps 的 DSAM 区间。该综述收紧了寿命合同的输入层：

- stopping power 必须与实际靶、背衬和反冲路径一致
- 反冲速度分布必须使用反应的能量–角度分布
- TRIM 轨迹和慢化过程会进入峰形而非只改变一个标量寿命
- 五个角度的线形应在同一速度和响应合同下联合拟合
- GTT/GTB 的门选择与侧馈模型要和时间戳事件样本绑定

这些方法信息支持 QB2 16⁺ 的 0.52 ps 保持为条件有效上限。综述没有提供 2024 采集的速度剖面、TRIM 输入、LINESHAPE 输出、逐门计数或联合协方差。

## 对 TW2 的方法增益

TW2 的 1271.1 keV DCO 和 7532.4 keV 顶部寿命同样受事件时间、门纯度和侧馈影响。综述确认 Digital INGA 的时间戳能力可以支持这些分析，但没有给出 2025 运行的实际时间窗、随机窗或逐角局部谱。1271.1 的双根仍需直接响应和峰形数据裁决。

## Competing Interpretations and Limitations

同一设施具备时间戳和 DSAM 能力，不能证明具体论文已经保存或使用了完整的事件级响应输入。综述中的 ⁸²Kr E(5) 总结与 TW2/QB2 的高自旋指认属于不同物理层，不能互相替代。

## Extracted Pages

PDF pp.2–5、8，重点为 §2、§3、⁸²Kr 段落、Fig.1、Fig.3–4 和 Data availability。
