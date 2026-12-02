---
type: source
title: "从 P–ADO 单点估计有符号混合比与 68.27% 不确定度"
title_original: "一个 P–ADO 实验点怎样给出混合比与一倍标准差"
aliases: [PADO one sigma 20261202, P–ADO 定向椭圆]
created: 2026-12-02
updated: 2026-12-02
status: ai-draft
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki local P–ADO one-sigma study and manuscript, 2026-12-02"
raw_file: "raw/writing/pado/20261201-research/one-sigma/delivery-20261203/manifest.json"
raw_sha256: "57429f482decf6db5d549648ef0e45413f6214de6f94c9aca76f0270c4b1de33"
raw_storage_status: archived-local
archive_required: true
citation_key: PADOOneSigma20261202
evidence_sources: [pado-single-point-20261202-source, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, spin-alignment, confidence-set, research-method]
---

# 从 P–ADO 单点估计有符号混合比与一倍标准差

## Bibliographic Record

本地中文研究报告、期刊稿、代码和数值材料由上述清单绑定。方法稿使用《原子核物理评论》的 LaTeX 模板。两稿、数据和模拟评审可按任务回执及本地文件定位。实验源是三项已发表采集，其刊载误差和当前响应模型需分开处理。

## Scope and Reading Depth

一条跃迁只用 $P$、$R_{\mathrm{ADO}}$ 及当前对称边缘误差。以共同的轴对称高斯取向宽度为自由参数。精确投影的覆盖保证有前向响应正确、协方差已知且联合误差正态的条件。

## Extracted Pages

研究报告第 1–3 页给读数、前向响应和定向概率；第 4–7 页给重复模拟、三核物理判断与理想角组；第 8 页给漏支回归和独立数值复核。

## Summary

全局剖面给中心。定向接受椭圆在延伸切向的同时缩短法向，得到一维的条件置信集合。弱取向反例和数值漏支反例要求同时保留定向区间的外包络及纯 $E2$ 状态。

## Key Results

| ID | claim_kind | evidence_level | locator | 事实及范围 |
| --- | --- | --- | --- | --- |
| PA68-1 | model-result | direct | `report.tex` 第 3 节；`data/calibration.json` | 轴比 2 和阈值 1.3291704204 的精确定向投影覆盖率至少 68.27%。在正则线性模型中实际一维覆盖约 75.10%，同标称圆盘约 87.03%。 |
| PA68-2 | model-result | direct | `data/center_checks.json`，`data/coverage.json/scenarios/N02_P10_s3`；`audits/numerics/v2.json` | 20 个生成中心及 14 个混合实测中心已重新检查。在 26°/90°、生成 $\delta=-5,s=3$ 的一条模拟流中，一维剖面纳入 4619/8192 个真值；另一独立算法和随机流为 18523/32768。 |
| PA68-3 | model-result | direct | `data/directional_enclosures.json/cases/R1_narrow` | 两级搜索可漏掉已知回应分支。模型直接回代 $\delta=-0.6673881,t=0$ 得定向分数 1.07905，保守外包络仍纳入。 |
| PA68-4 | model-result | direct | `data/deterministic.json/cases/L22_747p3`，`data/headline_enclosures.json` | 工作模型中，$^{135}$Pr 747.3 keV 中心 $-0.5304$；$\Delta Q=1$ 约 $[-1.104,-0.324]$，定向区间数值端点约 $[-1.285,-0.304]$。保守外包络为负，且 $-1.05,-0.95$ 两候选各有相容见证。 |
| PA68-5 | model-result | direct | `data/deterministic.json/unfitted_controls`；`report.tex` 第 5 节；[[biswas-2026-o6-like-80se-polarization-mixing]] 补表 I | 812.8 keV 固定多极线，刊值与无门响应之间的标准化角比残差平方约 30.67。存留边缘误差和任意正定协方差时，联合平方残差仍至少为 30.67。 |

## Competing Interpretations and Limitations

联合使用线偏振与角分布、统计接受域反演和比值区间均有先例。当前新增结果在此单点场景的覆盖校准、有限弱取向反例、数值包络及理想两角的四阶抵消。三核已刊误差与同源系综不能估出实际覆盖；同一线的两个观测可能来自不同条件门、归一和峰面积处理。未决投影区段是需保留的数值范围。$^{187}$Au 462 keV 的数值定向区间虽全为负，存档的保守外包络容许很小的正值。
