---
type: source
title: "P–ADO 单点的主导多极判定与有限角窗对照"
title_original: "用有限角组从一个 P–ADO 点估计带符号的混合比（校订版）"
aliases: [P–ADO 占优判定, PADO E2 dominance]
created: 2026-12-03
updated: 2026-12-03
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO E2 dominance and finite-angle reanalysis, 2026-12-03"
citation_key: PADODominance20261203
raw_file: "raw/writing/pado/20261201-research/open-study/dominance/manifest.json"
raw_sha256: "76b76af7257fd1354b96cbc1f730eaed229690769d5cf17b6bbfc459748c6132"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-balanced-angles-20261203-source, pado-single-point-20261202-source, lv-2022-evidence-against-wobbling-135pr, biswas-2026-o6-like-80se-polarization-mixing, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, gamma-intensity, finite-geometry, coverage]
---

# P–ADO 单点的主导多极判定与有限角窗对照

## Bibliographic Record

Wiki P–ADO 续研校订版，2026 年 12 月 3 日，本地 LaTeX 报告与可复算计算集。

## Scope and Reading Depth

校订版报告第 3 页修正配平显式式，第 7–8 页比较两套角响应、主导多极判据、真值注入与实验验收。输入、代码、证书与报告的身份由 `raw_file` 的清单绑定。采用共同分母与轴对称高斯布居的正向响应，反演遍历所有 $s=\sigma/I_i$。旧 Pr 实测的角响应及联合误差仍按独立登记的工作模型处理。

## Summary

用完整混合比集合对照 $E2$ 光子强度的 50% 门槛。保留四阶的有限角窗在指定注入中能排除另一主导多极。既有测量的验收限由原响应和改善后的误差计算。

## Key Results

| ID | claim_kind | evidence_level | locator | 事实及范围 |
| --- | --- | --- | --- | --- |
| PAD-D1 | model-result | direct | 校订报告第 7 页，`results.json/balanced` | $E2$ 在总光子强度中的份额为 $f_{E2}=\delta^2/(1+\delta^2)$。原配平 $5\to4$ 的 $[-9.212,-0.402]$ 对应 13.9%–98.8%。$\delta=-1,s\simeq0.71053$ 的等混合预测距注入中心 0.539 个白化标准差。原线段方法在工作误差同比减至约 $(0.0418,0.0209)$ 以下时才会在该生成中心排掉等混合。 |
| PAD-D2 | model-result | direct | 校订报告第 7 页图 3，`results.json/retained_rank_four` | 以 $26^\circ/90^\circ$ 为中心的两个半宽 $3^\circ$ 有限窗对同真值重新生成 $(0.247330,0.652034)$。对同一工作误差 $(0.10,0.05)$，绝对残差投影外包约 $[-8.528,-1.378]$，份额下端约 65.5%。边缘误差矩形和概率并集界在未知相关性时仍给 $[-9.860,-1.227]$ 的保守外包络，下端约 60.1%。全宽度 Bernstein 检查排除了接受范围外的两张符号图区域。 |
| PAD-D3 | model-result | direct | 校订报告第 8 页，`results.json/injections`、`literature_input_simulations` 与 `repeated_ellipse_decisions` | 80 个生成场景中，原配平线段法确定 12 个 $M1$ 占优，保留四阶的圆盘法确定 13 个 $M1$ 与 9 个有符号的 $E2$ 占优。$s=3$ 与 $\lvert\delta\rvert=1$ 均待判。对指定 $-5$ 注入，两角组在同一圆盘判据下的模拟正确判定比例约为 10.4% 与 59.2%。这是逐级加密网格上的设计比较。 |
| PAD-D4 | model-result | direct | 校订报告第 3 页与第 8 页校订说明，`results.json/balanced/formula` | $5\to4$ 全配平的显式式为 $\hat\delta=3(2P-\kappa D)/[2\sqrt{10}(6P+\kappa D)]$，$D=R_{\mathrm{ADO}}-1$，$\kappa=H_{2b}/\Delta A_2$。代原生成点为 $-5.000$，旧正文手算式误得约 $-0.289$。旧程序使用辐射系数和前向拟合，复算仍为 $-5.000$。 |
| PAD-D5 | model-result | direct | 校订报告第 8 页，`results.json/pr_remeasurement` | 对原 $^{135}$Pr 中心 $(0.04,0.37)$ 和同一工作响应，若可把边缘标准误减至 $(0.050,0.040)$，未知相关性的矩形投影外包络为 $[-0.925,-0.374]$，$E2$ 光子份额不超过约 46.1%。这是重测精度指标。 |
| PAD-D6 | model-result | direct | 校订报告第 8 页，`results.json/mixture_of_gaussians_counterexample` | 在 $26^\circ/90^\circ$ 例混合 $s=0.10,1.50$ 两种轴对称布居，权为 $(0.237,0.763)$，$\delta=-0.98$ 重新进入 68.27% 圆盘。实测解读须核对单一离散高斯取向和门选。 |

## Competing Interpretations and Limitations

主导多极的判定要求完整相容集合非空且整体位于 $f_{E2}=50\%$ 的一侧。单独的中心、符号或注入中心恢复无法给出这一结论。$f_{E2}$ 是光子强度份额，$B(E2)$ 和包含内转换的分支须分别定义和计算。角组比较以相同边缘误差为条件，未假定在真实阵列的固定束流时间内能取得相同误差。公开自旋和误差量级构造的 12 个有限窗场景均为模拟。原 $^{135}$Pr 747.3 keV 点按 [[lv-2022-evidence-against-wobbling-135pr]] Table 1 和已声明工作响应保留 $-1$ 两侧。旧几何与弱取向的精确同点依然限制单点推断。


## Extracted Pages

- 第 3 页给全配平 $5\to4$ 的正确显式式，第 7 页图 3 比较光子强度份额。
- 第 8 页列指定注入矩阵、重测门槛与混合布居反例。
