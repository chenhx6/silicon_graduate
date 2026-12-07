---
type: source
title: "单点 P–ADO 混合比的全取向反演和边缘误差校准"
title_original: "从一个 P–ADO 实验点提取有符号的混合比"
aliases: [P–ADO 单点提取, PADO optimized margins]
created: 2026-12-08
updated: 2026-12-08
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO full-alignment inversion and precision, 2026-12-08"
citation_key: PADOSolution20261208
raw_file: "raw/writing/pado/20261201-research/solution/manifest.json"
raw_sha256: "75184260a544f48ac74c1b16b9e5e1fffc3f301538ca71139578f4cf0bde34ed"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-precision-20261203-source, yamazaki-1967-aligned-angular-coefficients, droste-1996-pdco-formalism, starosta-1999-pdco-experimental-test, robins-van-der-vaart-2006-adaptive-confidence-sets, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, confidence-set, identifiability, angular-acceptance]
---

# 单点 P–ADO 混合比的全取向反演和边缘误差校准

## Bibliographic Record

2026 年 12 月 8 日 Wiki 单线混合比方法研究。档案包含研究报告、独立中文方法稿、图表、代码和可复算工作包。

## Scope and Reading Depth

[研究报告](../../raw/writing/pado/20261201-research/solution/report.pdf) 与[中文方法稿](../../raw/writing/pado/20261201-research/solution/paper.pdf) 分别给出逐线复算、证明和论文论证。常规谱线统一走同一流程。用实测一对中心及两项对称误差，在轴对称离散高斯布居的 $s\in[0,\infty]$ 内反演。实际几何按已刊代表角、权重和同门单线模型近似；主分析不固定观测相关系数。数据、脚本、分支和版本见 [solution](../../raw/writing/pado/20261201-research/solution/README.md)。Guo 等 2022 补充材料 PDF 第 3 页图 2、第 4 页首段已扫描自由取向。本文的增量为覆盖校准、可识别性反例和原误差下的精度界。见 [[guo-2022-low-spin-wobbling-187au]]、[[lv-2022-evidence-against-wobbling-135pr]]、[[aoki-1979-linear-polarization-coefficients]]。

## Summary

给定角响应和两项边缘误差，完整取向域的校准反演对普通谱线给出混合比中心候选及置信集合，区分有实用幅值精度、误差过宽和精确同点。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PAS-1 | 每个混合比小箱和全部取向用有理 Bernstein 预测矩形覆盖。边长为 $\ell$ 的轴按最大误拒绝 $\Phi(-h)+\Phi(-\ell-h)$ 分配边缘风险。份额在看观测前选定，取向小盒取并集。在正确固定响应和给定正态边缘标准差下，任何依赖结构均至少有 $2\Phi(1)-1$ 的覆盖。 | theory | direct | 报告 §3，`solve.py` 的 `marginal_padding`、`DirectBands` |
| PAS-2 | 名义响应下，Se 783.5 keV 条件拟合 $-1.58645$，集合约 $[-1.75945,-1.41436]$，两侧约 11%。Au 376 keV 约为 $-0.255^{+0.116}_{-0.169}$，优化边缘构造去掉等额边缘扩张留下的远支。Pr 747.3 keV 约为 $[-1.790,-0.268]$，跨越等量混合，沿用 $(0.105,0.040)$。 | model-result | direct | 报告 §§1、6，`results.json` 三行，`profile-benchmark/statistical-review.md` |
| PAS-3 | 125°/90° 的原 O02 有 $-5$ 和约 $-11.81448$ 两个中心根，集合可经纯 $E2$ 无界。$2\to1$ 在 $(\theta_P,\theta_a,\theta_b)=(65^\circ,130^\circ,84^\circ)$ 有精确异号同点，正根约 $+3.51396075$，负根 $-0.5$。正支存在由带方向的张量残差区间异号证明。整数及半整数低自旋还有适用于任意单线角组的解析同点。 | theory | direct | 报告 §4，`tensor-route/verification.json/opposite_sign_gaussian_alias`，`probability-review/audit.json/aliases` |
| PAS-4 | 原 N02-P10 的两态距离 $d=0.907412$，两状态的 ±1 点估计最坏成功率至多 67.50%，含真且直径至多 2 的统计上限是 66.72%；Au 邻近两态在 ±0.10 的对应点估计上限为 64.23%。两点界是重复测量性质。 | theory | direct | 报告 §4，`probability-review/audit.json/N02_P10`，`profile-benchmark/statistical-review.md` |
| PAS-5 | 两套角组及两档误差的 40 个无噪声注入全保留真值。按 $0.10$ 绝对／20% 相对半宽，观测中心只有 26°/90° 的 $+0.1$ 两档同时定号且合格。54 行独立重复各 4096 次，七种自旋和两有限窗的 1008 个快验场景各 1024 次，覆盖、分支和精度事件均有数据。 | model-result | direct | 报告 §5，`validation/repetitions.json`、`validation/matrix.json` |
| PAS-6 | N02 压力态 $s=3$ 的 $\Delta q=1$ 重复覆盖仅 56.60%。O02 两档误差下全域 Fisher 面积加权的 68.27% 角最高密度集合漏掉两个中心根。Se 783.5 允许一般轴对称非高斯布居时，原中心有正比值 $+1.69$ 见证。 | model-result | direct | 报告 §7，`profile-benchmark/weak_alignment.json`、`prior-sensitivity/results.json`、`tensor-route/verification.json` |
| PAS-7 | Se 419.1 keV 给 $s=0$ 的窄正支，与作者另行求得的约 $-0.08$ 冲突。十条 Se 固定多极对照在名义单线模型下有八条未进入零相关的 95% 绝对残差域。812.8 keV 是模型固定均值 $(0,1)$ 对门选实测 $(0.36(22),1.72(13))$ 的可定位对照。 | model-result | direct | 报告 §6；`data/experimental_suite.json` 的固定多极对照；Biswas 补表 I、II |

## Competing Interpretations and Limitations

有角组、相位、标准差及响应模型时，任何合法混合跃迁均可输入。定量分辨能力由保留集合判定。有符号幅比精度不能用仅能定号或主导多极判定替代。宽、断开和无界集合均有物理或统计解释。Se 783.5 提供条件定量例，原实验完整接受度和逐事件协方差未重建。对 462 keV 的 Au，对称化用到跨门的不对称误差包络，作为模型敏感性结果。独立审稿与结果校核均为 Codex 科学复核。原文、同一实验补充和本复算共享实验来源。

## Extracted Pages

- 报告第 1–4 页为定量示例、张量模型、覆盖与精度界。
- 报告第 5–8 页为原注入、实测比较和其他反演路线。
- 期刊稿 §§2–4 为物理同点、统计方法与固定误差的精度界，§5 列原观测点和响应对照。
