---
type: source
title: "P–ADO 有限角组配平与单点混合比续研"
title_original: "用有限角组从一个 P–ADO 点估计带符号的混合比"
aliases: [P–ADO 有限角组, PADO 取向消元, PADO balanced angles]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO finite acceptance continuation, 2026-12-03"
citation_key: PADOBalanced20261203
raw_file: "raw/writing/pado/20261201-research/open-study/manifest.json"
raw_sha256: "c2945a6f6485e5d9b082bf8a6ba5dab8d36cdb9eb8438402aed055de6210acb9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-one-sigma-20261202-source, aoki-1979-linear-polarization-coefficients, taras-1971-phase-defined-polarization-formulas, finite-detector-area-gamma-polarization, bizzeti-2015-agata-triple-cluster-polarimetry, lauritsen-2025-gamma-angular-formalism-tracking-arrays, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, spin-alignment, finite-geometry, confidence-set]
---

# P–ADO 有限角组配平与单点混合比续研

第 3 页显式式的校订、主导多极判据和有限角窗复算见 [[pado-dominance-20261203-source]]。

## Bibliographic Record

本地续研报告、中文方法稿与计算包的字节身份由 `raw_file` 清单绑定。研究报告第 1–3 页给共同分母、角矩条件、相位与自旋判据，第 4–6 页给覆盖、模拟、仪器与旧角组实测复算。论文使用《原子核物理评论》官方模板。

## Scope and Reading Depth

同一跃迁的一个 $P,R_{\mathrm{ADO}}$ 观测及两项对称误差。取向宽度无需点值或先验。采用轴对称单线、反射对称布居、已知探测响应，覆盖定理另需已知联合高斯协方差。三核新角组样本为真值设计；旧几何的 $^{135}$Pr 747.3 keV 来自已刊实验。

## Summary

共同分母允许用一个线性对比隔离干涉项。若两个四阶贡献各自消去，择定混合比后的全宽度响应是一条有限线段。有向射线和物理幅度限制共同给出精确中心的全部候选。线段端点的最不利高斯覆盖用于报告不确定度。

## Key Results

| ID | claim_kind | evidence_level | locator | 事实及范围 |
| --- | --- | --- | --- | --- |
| PAB-1 | model-result | direct | `balanced-pado.pdf` 第 2 页式 (1)–(2)，`results.json/interference_only_design` | 共同分母时，只须 $\Delta A_4+ H_{4b}\Delta A_2/(6H_{2b})=0$ 即可从一个线性对比隔离 $B_2\beta\delta/[W_b(1+\delta^2)]$。点几何化为 $\cos^2\theta_a+2\cos^2\theta_b=1$。 |
| PAB-2 | model-result | direct | `balanced-pado.pdf` 第 3 页，`spin_review.py`，`spin-review.log` | 四阶全配平时，二阶有向根按 $ac$ 的符号分类。$5\to4$ 的有限非零中心有唯一根，高自旋降一阶与升一阶可有同号双根。采用两种实现及 288 次独立光子振幅的比较。 |
| PAB-3 | model-result | direct | `balanced-pado.pdf` 第 4 页图 2，`results.json/injections` 与 `simulation` | 白化线段的端点为覆盖最不利位置。按其长度标定接受距离，对指定响应给至少 68.27% 的覆盖。80 个注入场景的中心均恢复，另模拟 240 万次观测。$\delta=-5,s=0.30$ 的例给约 $[-9.212,-0.402]$。 |
| PAB-4 | model-result | direct | `balanced-pado.pdf` 第 6 页，`fixed-geometry-results.json/worst_p_directional_outer` 与 `point_comparisons` | 给原公开 Pr 点的固定几何条件外包络 $[-1.230,-0.3095]$，并保留 $-1.05$ 和 $-0.95$。比旧数值区间短约 6.2%。外包络端点本身不声明相容。 |
| PAB-5 | task-inference | direct | `instrument_weights.py`，`results.json/jurogam_subset_seed`，[[bizzeti-2015-agata-triple-cluster-polarimetry]] Table 1，[[lv-2022-evidence-against-wobbling-135pr]] 补充材料 | AGATA 半宽 $2^\circ$ 的名义角正权种子给全配平。JUROGAM $157.6^\circ$ 强度配合 $74.317^\circ$ 偏振首击子窗的种子给干涉定号。其共同分母、有效角矩、计数和门须由实测验证。 |

## Competing Interpretations and Limitations

只看无限直线方向，既会丢掉二阶取向固定符号，也可能保留超过物理最大信号的根。响应线段的方法利用了这些信息。弱取向仍可在有限宽度发生同点。`interference-review.log` 给出单独改变偏振选门时干涉项翻号的独立振幅反例。原几何同点异号的反例限制任何单点估计。浮点端点是数值结果，离散高斯的信号上限证明与真实系统误差是独立条件。

## Extracted Pages

- 研究报告第 2–3 页给角矩条件、干涉对比、自旋序列和物理上限。
- 第 4–5 页给覆盖构造、有限窗模拟及阵列候选，第 6 页给原 Pr 实测点的条件复算。
