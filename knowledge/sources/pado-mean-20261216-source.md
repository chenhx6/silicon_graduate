---
type: source
title: "单点 P–ADO 混合比的端点修正与均方误差界"
title_original: "Endpoint correction and risk bounds for signed mixing ratios from P–ADO"
aliases: [PADO joint confidence and mean response 20261216]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Signed mixing ratios, 2026-12-17"
year: 2026
citation_key: PADOMean20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/manifest.json"
raw_sha256: "3c9316eaff4a3368cbde32c2a0df0a94e70e8776b809f8526f2927a59cbebc5e"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-raylimit-20261216-source, pado-whole-20261216-source, pado-se419-provenance-20261209-source, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, alignment, precision, INGA]
---

# 单点线偏振和角分布比反演

## Bibliographic Record

[八页研究报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/report.pdf) · [独立中文论文稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/journal-npr/paper.pdf) · [逐线区间](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/ledger.csv) · [计算入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/README.md) · [离线计算包](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/reproduction.zip)

## Scope and Reading Depth

问题与验收沿用[研究定义](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/../../01-research-question.md)。按 [[yamazaki-1967-aligned-angular-coefficients]] 和 [[droste-1996-pdco-formalism]] 的谱学约定，名义模型采用同一发射态布居及共同分母，取向比 0 至 1，幅比角正负 89 度。独立对称高斯误差是工作假设。数据来自 [[biswas-2026-o6-like-80se-polarization-mixing]] 补充表 I、[[lv-2022-evidence-against-wobbling-135pr]] 表 1 和 [[guo-2022-low-spin-wobbling-187au]] 图 3 与补充材料。原相位、几何、门及不对称量见[实测登记](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/../../data/experimental_suite_inputs.json)。

统计方法的原文核查限于 von Luxburg 与 Franz [第 2.1 节](../../raw/papers/gpt/query/20261202-pado-identifiability/von-luxburg-franz-arxiv-0711.0198.pdf#page=5)，以及 Andrews 与 Armstrong [引理 2.1、定理 2.1 和 2.2](../../raw/papers/gpt/query/20261216-pado-gaussian-ratio/arxiv-1501-06630/source/paper.pdf#page=9)。后者按 PDF 标出的 arXiv 1501.06630v7 标识引用。有限积分方差恒等式、局部二阶界的应用和均方根误差分组是本轮计算与推导。未据检索范围主张首创。

## Summary

沿 [[pado-raylimit-20261216-source]] 的全域中心和原置信带，利用同自旋 3/2 在取向弱端的概率余量，按预定理论方向收窄一个横向尾部。强端保持原检验。对每个原连通段保留所有拟合中心和未删幅比，再取最小闭区间。固定设计下满足同一覆盖下限且集合不会变宽。实际覆盖可以比原法低。原 [[pado-whole-20261216-source]] 的联合表没有替换主法。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PM-1 | 找回全部 464 个生成幅比。330 项单根，134 项双根。指定组 8 项双根。整数 125 度的正十与约负 1.65698 产生同一中心。 | model-result | interval inversion | [独立隔根](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/independent.json) · [报告第 2 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/report.pdf#page=2) |
| PM-2 | 定量从 103 提至 104/464，定号 329，多极 230，原矩阵 36/80。H135 新段为 [−0.29932,−0.10266]。移动 0.05 个标准误，八方向都未达标。 | model-result | input-level comparison | [逐例](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/ledger.json) · [位移](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/stability.json) |
| PM-3 | 四种设计 60209 个候选格逐格外包，6500 段前缀积分非负。第三批分散 70 至 71/576、局部 14 至 17/96，未损失原有定号、多极和宽度判断。 | mathematical-result | fixed geometry and independent centers | [积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/trim-proof.json) · [冻结](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/lock3.json) · [计数](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/totals.json) |
| PM-4 | 104 个达标中 32 个的较大侧宽小于局部二阶标准差下界。整数 26 度低误差的负五有一、二阶下界 1.9506 和 2.0649。若参考态标准差不超过 1，两邻态至少一态绝对偏差超过 1.088。 | mathematical-result | local mean matching and finite biased bound | [导数](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/jets.json) · [对手](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/near.json) |
| PM-5 | 若另要求同一估计量的均方根误差不超过该真态的目标半宽，则指定组 47 对冲突、最多 60/80 项同时符合，扩展组 1321 对冲突、至多 253/464。 | mathematical-result | two-law integral and clique certificate | [外包积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/weighted.json) · [分组复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/cliques.json) |
| PM-6 | 名义 7/14，其中两条在取向边界。采用任意相关高斯边缘矩形时，按同一拟合中心仅 783.5、338.5、419.1 三条满足宽度。10 条纯线最小距离均超过 2.034。 | model-result | original errors and explicit controls | [独立矩形及纯线](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/controls.json) |
| PM-7 | 硒 338.5 在同一假设曝光、两种门条件下，幅比 −0.16558 与 −18.31579 都能回代原点。此为响应敏感性，实际权重未知。 | model-result | conditional coincidence model | [原件与推导](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/spectral/README.md) · [数值](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/spectral/results.json) |
| PM-8 | H094 固定窄报区域内始终定量时，两态最差条件覆盖低于 54.79%。该限制是额外的选择后诊断。 | mathematical-result | conditional two-state test | [条件证明](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/selection/README.md) · [复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/selection/result.json) |

## Competing Interpretations and Limitations

全域中心唯一、单次置信集合窄、近似无偏标准差小、选择后覆盖分别检验。原 80 档已包含精确异号反例。存在单根的其他实测点仍值得定量。硒的级联依据见 [[pado-se419-provenance-20261209-source]]，谱图不能替代逐臂净峰窗、探测器曝光与事件重叠。控制线的偏离不支持把全部名义区间直接当作重新定值。

独立审查最初把同自旋公式的末态误标为 1/2。按两种自旋的独立振幅对照更正为 3/2。固定旧接受格、整数与浮点角度键、初版搜索空邻点和极端积分溢出的问题已经核验。原实现的有限取向校准仍依赖上游模型，未将新增审稿检查泛化为所有设计的形式化证明。

## Extracted Pages

[数理审稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/review/numerical.md) · [端点审稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/review/trim-review.md) · [修订后回归](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/regression.json) · [2068 个中心入口核对](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/guard.json) · [22 项整链回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-mean-20261216/replay.json)
