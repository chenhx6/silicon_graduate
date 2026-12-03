---
type: source
title: "P–ADO 单点混合比的全局可辨识性和定量精度"
title_original: "从一个 P–ADO 实验点估计有符号的混合比"
aliases: [单点 P–ADO 精度, PADO two-point precision, PADO confidence enclosure]
created: 2026-12-03
updated: 2026-12-03
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki single-point P–ADO precision, 2026-12-03"
citation_key: PADOPrecision20261203
raw_file: "raw/writing/pado/20261201-research/precision/manifest.json"
raw_sha256: "e8994230fff66cb0d79c0f1841708b9a399145548ac586b2f2d652f07f9aebca"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-one-sigma-20261202-source, pado-dominance-20261203-source, pado-balanced-angles-20261203-source, robins-van-der-vaart-2006-adaptive-confidence-sets, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, identifiability, confidence-set, angular-acceptance]
---

# P–ADO 单点混合比的全局可辨识性和定量精度

## Bibliographic Record

2026 年 12 月 3 日 Wiki L4 续研。收录中文研究报告、独立期刊稿、代码、图件、重放脚本与逐例数据。精度判断绑定原题 `01-research-question.md` 的当次快照及声明的轴对称离散高斯响应。

## Scope and Reading Depth

报告 §§2–4 推导全角组秩二同点、固定误差的双点界和全箱校准的覆盖。§§5–7 给冻结原注入、扩展矩阵、三核已刊点、有限接受度敏感性及独立角设计模拟。实验线仍使用原发表的中心和误差，其中不对称误差以明确对称化处理。真实门谱和联合协方差没有由此推定。

## Summary

准确估计依赖实验点在观测误差下对竞争混合比的分离。整数和半整数均存在角组无关的秩二同点。保守全箱反演可以对部分原实验给有限的符号与幅值区间。精确同点或有限分离不足均保留，且可各自量化其限制。

## Key Results

| ID | finding | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PAP-1 | 对 $1\to1$，$\delta=-0.5,-2$ 在同一 $s$ 给相同二阶量。半整数 $3/2\to5/2$ 的 $(0.1,0.8)$ 与约 $(2.8,1.45647)$ 有相同二阶量。两类自旋的秩四消失，两对的 $E2$ 份额分别跨过 50%。 | model-result | direct | `report.pdf` §2、式 (1)，`results.json/rank_two_geometry_check` |
| PAP-2 | 同协方差平移高斯的两点白化距离为 $d$。当幅比间隔大于目标集合直径时，覆盖至少 $\gamma$ 的正确窄集合概率至多为 $\Phi(d-\Phi^{-1}(\gamma))$。有限窗 $5\to4$ 的竞争点距注入幅比 2.01，$d=0.9004$，在两真值间点估计达到 $\pm1$ 的较低成功率至多 67.4%。 | theory | direct | `report.pdf` §3，`results.json/cases/retained/separation` |
| PAP-3 | 在 $\delta$、$1/\delta$ 全箱和完整 $s$ 域中，正分母 Bernstein 控制点包围响应。以白化矩形最不利角点校准，得至少 68.27% 的覆盖。未知相关性使用边缘高斯矩形。1,008 个交叉注入场景的最低经验覆盖 67.37%，中位数 70.85%，跨场景使用共同随机数。 | model-result | direct | `report.pdf` §§4–5，`precision.py`，`results.json/matrix` |
| PAP-4 | 名义响应的 $^{80}$Se 783.5 keV 原观测给 $\hat\delta=-1.586$，边缘误差集合约 $[-1.829,-1.399]$。$^{135}$Pr 747.3 保持 $(u_P,u_R)=(0.105,0.040)$ 后，零相关集合跨越 $-1$，独立核对中的 $-1.05,-0.95$ 都能回代。 | model-result | direct | `report.pdf` §§1、6，`results.json/cases/{B26_783p5,L22_747p3}`，`response_checks.json` |
| PAP-5 | $^{80}$Se 419.1 keV 的工作响应在 $s=0$ 给出窄的大正分支。已刊的小负分支使用不同联合观测；把其中心代回本响应有明显残差。该行用于检验门谱与有效响应。 | model-result | direct | `report.pdf` §6，`response_checks.json/literature_values/B26_419p1`，[[biswas-2026-o6-like-80se-polarization-mixing]] |
| PAP-6 | 理想有限窗模拟保持同一工作误差，选中 $(\theta_P,\theta_a,\theta_b)=(90^\circ,78.5^\circ,3^\circ)$。无涨落的 $-5$ 注入区间约为 $[-5.953,-4.031]$。4,096 次成对涨落中，单支、正确且直径至多 2 的次数为 984，原窗为 3。全部落在 $[-6,-4]$ 的次数分别为 14 和 1。只用边缘误差时，生成中心的集合扩大到约 $[-6.206,-0.734]$。 | model-result | direct | `report.pdf` §7，`design_utility_results.json` 的 `best_by_objective`、`paired_repeats`，`response_checks.json/designed_ring_stress` |

## Competing Interpretations and Limitations

理论给的是正确响应与声明误差下的覆盖或分辨力，不估计实测覆盖。实验样本的角接受度、角关联门和共同布居的校准会改变给定曲线，未把不同角组生成的点作为旧数据。双点概率针对重复测量。注入矩阵用于覆盖审计，不能确认所有未测自旋或探测器。实际半整数大幅值的正面对照仍不足。

## Extracted Pages

- `report.pdf` pp. 2–4 的式 (1)–(3)、二阶同点和统计覆盖构造。
- `report.pdf` pp. 5–7 的冻结注入、三核复算和两套角设计对照。
- [[robins-van-der-vaart-2006-adaptive-confidence-sets]] 提供诚实置信集合的直径与检验功效之间的统计先例。
