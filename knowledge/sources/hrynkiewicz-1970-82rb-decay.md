---
type: source
title: "Hrynkiewicz 等 1970 年 ⁸²Rb 基态衰变中的 ⁸²Kr 双峰控制"
aliases: [Hrynkiewicz 1970 82Rb, 82Kr 698 doublet, 2172 branch independent control]
created: 2026-12-20
updated: 2026-12-20
status: active
source_type: journal-article-experimental
reading_depth: read
title_original: "The decay of the ground state of 82Rb"
authors: ["A. Z. Hrynkiewicz", "J. Styczen", "W. Walus", "R. Broda"]
journal: "Acta Physica Polonica"
year: 1970
volume: "A38"
pages: "501–513"
canonical_source: "Acta Physica Polonica A38 (1970) 501–513"
language: en
identity_verified: true
bibliography_verified: true
bibliography_basis: "PDF title page, article text, volume/page metadata and local archive file."
citation_key: hrynkiewicz_1970_82rb_decay
raw_file: "raw/papers/gpt/query/20261220-kr82-hrynkiewicz-1970/hrynkiewicz-1970-82rb-decay.pdf"
raw_sha256: "5a3fe48f3c27f801b48eee853308df25ac10ac929417b8f4c36a3fa256ee0d78"
manifest_file: "raw/papers/gpt/query/20261220-kr82-hrynkiewicz-1970/manifest.json"
manifest_sha256: "d078439e2981c6715b7c997791ee8f29c1c8123c20eefa9794c15fd527ec6121"
raw_storage_status: archived-local
archive_required: true
nuclei: [82Rb, 82Kr]
reactions: ["82Sr source -> 82Rb ground-state decay"]
experiments: [GeLi, NaI, gamma-gamma coincidence, directional-correlation]
observables: [gamma-energy, relative-intensity, gamma-gamma-coincidence, directional-correlation, level-identity]
methods: [gamma-ray-spectroscopy, coincidence-gating, directional-correlation]
tags: [82kr, 82rb, 698-kev, 1395-kev, 776-kev, doublet, branching-ratio]
---

# ⁸²Rb 基态衰变是否直接显示 698 keV 双峰？

## Bibliographic Record

A. Z. Hrynkiewicz 等，*The decay of the ground state of 82Rb*, *Acta Physica Polonica* **A38**, 501–513 (1970)。全文 13 页，已归档并核对 SHA-256。

## Summary

这篇独立于 Meyer 1983 和 Nino 2016 的 ⁸²Rb 基态衰变实验，用 Ge(Li)、NaI(Tl)、γγ 符合和方向关联研究 ⁸²Kr。作者明确发现 698.1 keV 峰由两条近能线组成，并用不同能量门把两项分别连接到 776.9 与 1475.5 keV 级联。

## Scope and Reading Depth

逐页核读 PDF 第 1–13 页，重点覆盖表 I、图 1–8、§3.1–3.2.4 和方向关联段。原件提供门谱和相对强度，但没有现代事件级协方差、逐探测器响应或可直接重拟合的原始通道文件。

## Key Results

| ID | Statement | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| HY70-1 | ⁸²Rb 基态衰变中观察到 698.1 keV 双峰，两项相对强度为 2.2(7) 和 10.0(10)，表 I 将 1395.5 keV 相对强度列为 37.8(4.0)，776.9 keV 归一为 1000。 | experimental-fact | direct | PDF p.505 Table I |
| HY70-2 | 776.9-keV 门中可见 698.1、1395.5、1705.0、2169.0 和 2411.0 keV，说明这些线与 776.9 存在符合。 | experimental-fact | direct | PDF pp.505–506, Figs.3a–b |
| HY70-3 | 640–720 keV 门与 550–649 keV 对照门显示 698.1 与 1475.5 的共同出现不能由 776.9 尾部完全解释。1350–1550 keV 门中可见 698.1，1210–1410 keV 门中缺失。 | experimental-criterion | direct | PDF p.505, Fig.4–5 and §3.2.2 |
| HY70-4 | 作者据门谱将 698.1 双峰的一项归于 1475.5→776.9，另一项归于 2172.4→1475.5，并给出两项相对强度 10.0 与 2.2。 | level-identity | direct | PDF pp.505–506, §3.2.2 and Fig.8 |
| HY70-5 | 1395.5→776.9 方向关联给出 $A_2=0.30(9)$、$A_4=1.25(25)$，唯一支持 $0^+\to2^+\to0^+$ 的级联。 | experimental-criterion | direct | PDF pp.509–511, Fig.7 and §4 |

## Analytical Reconstruction

以作者表 I 的 696.9-keV 弱项 2.2(7) 和 1395.5-keV 主线 37.8(4.0)，在两支均按 E2 处理时，得到

\[
R_{2172}=\frac{B(E2;2172\to1475)}{B(E2;2172\to776)}
=\left(\frac{1395.5}{696.9}\right)^5\frac{2.2}{37.8}=1.874.
\]

只对印刷边际误差作端点敏感性检查，范围约为 1.155–2.762。该区间没有联合置信含义。中心值接近 Nino 2016 的 1.487，明显低于 Meyer 1983 的 4.673，也高于 2021 在束结果 0.162。

## Competing Interpretations and Limitations

Hrynkiewicz 的双峰证据直接支持早期 697/698 峰区存在两条物理线，并减弱“单纯把弱支吞进 698 峰”的解释。它仍缺现代 HPGe 逐道协方差和当前实验门响应，不能单独说明 2021 在束测量为何得到近零弱支。作者对 1395.5→776.9 的方向关联给出明确 (0^+) 母态约束，但本实验的双峰分量与 1983/2016/2021 的归一合同仍需逐线对账。

## Knowledge Impact and Learning Decision

`supports`: 697/698 双峰和 2172→1475 弱支在早期独立 ⁸²Rb 基态衰变中已经被门谱分离并赋予级联身份。\n\n`revises`: 当前 2172 分支冲突不能再以“是否发生 697/698 合峰”作为二元解释，必须比较不同实验的双峰分解、效率和门选择。\n\n`limits`: 没有事件级协方差、原始峰拟合参数或现代门响应，不能用该中心比简单合并三组实验。

## Extracted Pages

- PDF p.502，摘要与实验动机
- PDF p.503，仪器与源制备
- PDF p.505，表 I、图 3、图 4 和双峰讨论
- PDF p.506，图 5 与 698.1 两分量相对强度
- PDF pp.509–511，1395.5–776.9 方向关联与 2172.4-keV (0^+) 指认
