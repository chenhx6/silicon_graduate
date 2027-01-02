---
type: source
title: "P-DCO 上下游 E2 门的三角组注入反演与 45/90 多解"
title_original: "288 P-DCO injections with upstream and downstream E2 gates"
aliases: [P-DCO 288, P-DCO 45/90 上下游 20270102]
created: 2027-01-02
updated: 2027-01-02
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "P-DCO upstream and downstream injection and Profile-RMI results, 2027-01-02"
year: 2027
citation_key: PDCOInjection20270102
raw_file: "raw/code/likelihood/outputs/P-DCO/inject/results/manifest.json"
raw_sha256: "bae3e721fa8504001e9719fc06b2b0746a1a638216e257ce7fc3d136bdf8afe4"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [p-dco-lm-injection-20261229-source, pado-injection-20261230-source]
tags: [p-dco, mixing-ratio, alignment, likelihood, profile-rmi]
---

# P-DCO 上下游 E2 门的三角组注入反演

## Bibliographic Record

[SVG 图册](../../raw/code/likelihood/outputs/P-DCO/inject/index.html) · [统计工作簿](../../raw/code/likelihood/outputs/P-DCO/inject/results/P_DCO_RMI.xlsx) · [原始网格索引](../../raw/code/likelihood/outputs/P-DCO/inject/grids/index_288.csv) · [复现入口](../../raw/code/likelihood/outputs/P-DCO/inject/README.md) · [核验清单](../../raw/code/likelihood/outputs/P-DCO/inject/results/manifest.json)

[[p-dco-lm-injection-20261229-source]] 中 L001–L120 为三个角组的上游门单线偏振注入。本轮复用这些原生快照，新增 L121–L144 上游 δ = ±0.3，L145–L288 补齐下游全部 12 个 δ。全程以 likelihoodLM 的 P_DCO 模式生成观测和反演。四组目标自旋与取向条件以及绘图版式参照 [[pado-injection-20261230-source]]。这里每个 R_DCO 的绝对标准差为 0.10。

## Scope and Reading Depth

每次输入单线偏振 P(90°) 和一个方向关联比。分子为目标线在 A、门线在 90° 的符合强度，分母交换方向。强度先在方位角上平均。A 为 125°、45°、26°。同一门序、自旋、注入取向与混合比下，三个角组的单线 P 一致。P 和 R_DCO 误差独立对称，均取 0.10。注入 δ = ±0.1、±0.3、±0.5、±1、±5、±10，注入 s = σ/I_ref 为 0.3、0.6。

| 门序 | 级联 | I_ref | 扫描 s 下限 | s 点数 |
|---|---|---:|---:|---:|
| 上游 | 7 → 5 → 4 | 7 | 0.022 | 990 |
| 上游 | 7.5 → 5.5 → 4.5 | 7.5 | 0.028 | 987 |
| 下游 | 5 → 4 → 2 | 5 | 0.032 | 985 |
| 下游 | 5.5 → 4.5 → 2.5 | 5.5 | 0.038 | 982 |

目标为 M1+E2，门为纯拉伸 E2。相同 s 的上下游对照按各自级联首态定义宽度。下限取严格高于 0.15/I_ref 或 0.20/I_ref 的首个 0.002 节点，上限 2。混合角 −89° 至 89°，步长 0.01°。观测中心直接代入注入值正算。逐例保留原始 P、R_DCO、有效性掩码和对数似然。改变门时复用该网格。

在全域或乘以取向门 G(0.3, 0.1)、G(0.6, 0.1) 后沿 s 取最大，分别归一到峰高 1。RMI 为相对高度至少 exp(−1/2) 的所有连通区间。混合角端点线性插值后取正切得到混合比端点。同一组解的两种坐标表示共享一次剖面评估。以下“单段”同时要求区间含真值且未触及混合角扫描边界。

## Summary

每行 48 例。全域和匹配门的全部 288 例均有区间包含注入值。错配门共 120 例含真值。全域下 156 例多段、121 例触边，二者可以重叠。[分组统计](../../raw/code/likelihood/outputs/P-DCO/inject/results/overview.csv) · [上下游逐例配对](../../raw/code/likelihood/outputs/P-DCO/inject/results/paired.csv)

| 门序 | 角组 | 全域单段 | 匹配门单段 | 错配门单段 | 错配门含真值 |
|---|---|---:|---:|---:|---:|
| 上游 | 125/90 | 9 | 29 | 19 | 19 |
| 上游 | 45/90 | 14 | 35 | 18 | 18 |
| 上游 | 26/90 | 26 | 40 | 18 | 20 |
| 下游 | 125/90 | 13 | 33 | 17 | 17 |
| 下游 | 45/90 | 16 | 36 | 18 | 18 |
| 下游 | 26/90 | 33 | 40 | 22 | 28 |

45/90 的 96 个注入中，40 例复用、56 例新增。全域下有 12 对上下游均为单段。仅上游满足的 2 例对应两种自旋的 s = 0.6、δ = +0.5。仅下游满足的 4 例对应两种自旋的 s = 0.3、δ = −1 或 +0.3。两种门序的总数接近，仍有六对在逐例判读上不同。

### 45/90 与新增的 δ = ±0.3

两个自旋与两种门序合计 16 例。全域在 s = 0.3 时有 6/8 单段，s = 0.6 时 8 例均为多段。匹配门后 16 例均为单段。错配门下，s = 0.3 的 8 例均含真值，而 s = 0.6 的 8 例均排除真值。每一种错配都仅余单段。[统计分支](../../raw/code/likelihood/outputs/P-DCO/inject/results/branches.csv)

以上游 7 → 5 → 4、s = 0.6、δ = −0.3 的 L127 为例。全域有 [−0.84817, −0.07942] 和 [2.54336, 40.90250] 两段，峰分别在 −0.300014 和 +4.071271。后一段相对峰高为 0.9999976，取向最优值为 0.240。匹配门保留负值段，错配门仅余正值段 [3.21827, 13.67673]。同条件下游 L185 的第二段峰在 +2.777607，相对高度 0.903678，取向最优值 0.032 落在取向扫描下限。[上游分支图](../../raw/code/likelihood/outputs/P-DCO/inject/figures/Up_Ii5_If4_s0.6/compare_RMI_branches_angle.svg) · [下游分支图](../../raw/code/likelihood/outputs/P-DCO/inject/figures/Down_Ii5_If4_s0.6/compare_RMI_branches_angle.svg)

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| D288-1 | 全域、匹配门、错配门单段且未触边含真值分别为 111、213、112 例 | model-result | direct | overview.csv，single_hit |
| D288-2 | 45/90 全域单段上游 14/48、下游 16/48，匹配门分别 35/48、36/48 | model-result | direct | overview.csv，theta=45 |
| D288-3 | 45/90 注入 ±0.3 且 s = 0.6 的八例全域均多段，错配门均排除真值 | model-result | direct | summary.csv，coord=delta，s0=0.6 |
| D288-4 | 12 种门序、自旋和角度的完整网格均有雅可比变号，严格零点计数均为 0 | numerical-diagnostic | direct | geometry.csv，sign_change 和 exact_zero |

## Competing Interpretations and Limitations

L264 是下游 5.5 → 4.5 → 2.5、45/90、s = 0.6、δ = +10。全域曲线最低相对高度约 0.6422，整个扫描域均过阈。网格最高点在 δ = −0.21019、s = 1.266。注入附近 δ = +10.00105 的相对高度为 0.9999999981。下游 26/90 的 L216 也有近等高峰。两例在准确注入坐标重新正算时，与输入中心的标准化残差平方和均为零。离散网格对近等高峰的排序不足以确定物理解。单段也可能横跨全部扫描域。[L264 全域剖面](../../raw/code/likelihood/outputs/P-DCO/inject/figures/Down_Ii5.5_If4.5_s0.6/pdf_mix_angle_L_global_profile.svg)

本轮采用确定中心。纳入次数只描述所选网格、误差及门条件下的结果。匹配门已使用注入取向信息。比较真实实验时还需考虑门跃迁、初态布居与误差的适用性。

## Extracted Pages

以 [统计脚本](../../raw/code/likelihood/outputs/P-DCO/inject/analyze.py) 读取全部 5,054,914,368 个节点，核对网格哈希、逐点对数似然及全域剖面。864 次投影对应 1,728 行双坐标汇总，单一坐标共 1,142 段 RMI。旧 120 例全域 193 段逐一核对。另在每种响应中用原生接口重读 s = 0.6、δ = +0.3 的一个快照，共 12 例，按标准化残差重新取最小值，三门相对剖面最大绝对差小于 1.0 × 10⁻¹⁵。

八套 16:10 图各含 22 幅纯矢量 SVG。观测空间和参数空间的分块取峰、等高线简化、峰值归一与自适应显示范围仅用于显示。雅可比取 det ∂(P,R_DCO)/∂(x,s)，混合比坐标下乘 cos²(x)。全域网格变号与固定取向截面变号分开登记。[几何诊断](../../raw/code/likelihood/outputs/P-DCO/inject/results/geometry.csv)
