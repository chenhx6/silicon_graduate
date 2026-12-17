---
type: source
title: "取向与误差相关性未知时的单点 P–ADO 反演"
title_original: "Signed mixing ratios from one polarization and angular-distribution pair with unknown alignment and error dependence"
aliases: [PADO adaptive marginal intervals 20261217]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Marginal error allocation and terminal caps, 2026-12-17"
year: 2026
citation_key: PADOAllocation20261217
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/manifest-final.json"
raw_sha256: "1908f2e73ea32199e403d94633f98ddfd180c520ae0409d0e6ce784e5a323360"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-lipschitz-20261217-source, pado-mean-20261216-source, pado-se-response-20261208-source, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, alignment, confidence, mixing-ratio]
---

# 误差依赖未知时的幅比提取

## Bibliographic Record

[十页研究报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/report.pdf) · [中文期刊方法稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/journal-npr/paper.pdf) · [完整计算包](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/calculation.zip) · [逐支表](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/complete.csv) · [运行说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/README.md)

## Scope and Reading Depth

沿用 [[pado-mean-20261216-source]] 的单点数据与 [[pado-lipschitz-20261217-source]] 的取向分段基础。原输入见 [[biswas-2026-o6-like-80se-polarization-mixing]] 补充表 I、[[lv-2022-evidence-against-wobbling-135pr]] 表 1、[[guo-2022-low-spin-wobbling-187au]] 图 3 及作者稿表 1。硒的刻度复算另核对 [[pado-se-response-20261208-source]] 引用的 [Rahaman 等表 I 与图 1](../../raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf#page=3)。仪器校准不参与单点选支。保留原中心、对称化误差、取向闭域和幅比正负 89 度截断。未利用外线混合比。

## Summary

有符号中心来自两个强度方程的全域共同根。无精确根时按对角权重包围约束极小点。只给高斯边缘标准误时，对每个候选幅比按理论曲线平移矩形的面积上界分配误拒概率。在纯多极附近让半宽向等额解收回，限制干涉变弱时的远支放大。以同一个取向满足两项窗口为准。插值保持边缘概率下界，额外的联合正态假设允许使用乘积界。只在独立工作误差下使用另一套带端帽的旋转检验。每个规则逐态控制至少 68.27% 的覆盖。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CA-1 | 原 464 个理论中心均含生成解。330 个单根、134 个双根。独立带保留全部 610 个根框和两项实测约束外包。 | model-result | original designs | [按自旋分组](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/spin.json) · [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/analytic/audit.log) |
| CA-2 | 只知高斯边缘，保护方案相对等宽保留全部 274 项定号，主导明确从 193 增至 201，365 项角长缩短、83 项变宽。原 80 项为 57 项定号、43 项主导。 | model-result | paired original inputs | [统计](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/comparison.json) · [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/cases.json) |
| CA-3 | 另冻两组 144 加 48 个参数。第一批独立带分别有 37 和 48 项角长缩短，硒附近实际跨度降幅中位 29.1%。第二批保护矩形保留原 63 和 34 项定号。长尾局部组 37 项角长增加。 | model-result | fresh single centers | [取向带](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/check192.json) · [矩形](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/validation.json) · [矩形输入](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/holdout.json) |
| CA-4 | 硒 783.5 的名义读数给唯一幅比 −1.58645、取向 0.30359。独立带 [−1.70483,−1.45290]，仅知边缘的保护区间 [−1.78312,−1.41821]。独立求根并复核 350 个删除格。 | model-result | helicity plus ball arithmetic | [根](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/independent/se_center.json) · [删格](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/independent/replay350.json) |
| CA-5 | 镨 813.2 的等宽边缘矩形在 −1 有取向见证。连续分配排除全部等强取向。保护方案给 [−0.86014,−0.18718]，全角 E2 份额上限约 42.5%。镨 747.3 与金 462 仍跨 −1。三核总计 11 条定号、12 条主导。 | model-result | nominal point-angle response | [独立镨线核算](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/robust/audit.md) · [14 条入口回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/real.json) |
| CA-6 | 直接代入刊出刻度系数得 Q(783.5) 约 0.21738。同批氪刻度八个表值不加权拟合得 0.21915。末两点图表误差棒有差别。 | model-result | instrument calibration replay | [原件和证据边界](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/physics/audit.md) · [复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/physics/replay.json) |
| CA-7 | 独立高斯时，横宽至 0.8 且通过端点条件的任意正长子弧可直接接实际端点半圆。半宽导数比较及端帽条件逐项成立。 | mathematical-result | interval bounds | [多项式](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/adaptive.md) · [连续性与控制点](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/analytic/review.md) |

## Competing Interpretations and Limitations

连续分配在 T052 把端点从约 −6.06 推到截断，保护后约 −6.37。后者并不处处缩短。两条纯多极极限附近的保护长度按开发例选定，再用新一批参数核对。原专用法在独立高斯条件下的原宽度比较仍达到 104/464，改进带为 73/464。样本为理论中心，不能当作重复实验定量率。改进带在 147 项收短，但总幅比跨度减少超过一成的只有 4 项。多种方法事后择短没有覆盖证明。实测门与相依性限制及纯线反证均保留。

粗格原型曾叠用细格基准，不能据此认定嵌套，正式结果采用同格条件。第一次离散联合高斯分配没有对称等宽基准，改为对数概率等分后重算。冻结研究脚本的导入曾经影响其他模块，重载复现递归错误。正式入口显式传递规则，14 条线重载后复核。三个矩形与表一致，独立带因圆投影末层差异最大约 0.000058。PDF 首次检查抽取出数学括号控制字符，调整公式后重新编译并验收，采用最终清单。

## Extracted Pages

[单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/solve.py) · [独立审稿](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/independent/review.md) · [报告第 6 页三核表](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/report.pdf#page=6) · [指定注入第 7–10 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-cap-20261217/report.pdf#page=7) · [实验附件核查](../../raw/papers/gpt/query/20261217-pado-calibration/manifest.json)
