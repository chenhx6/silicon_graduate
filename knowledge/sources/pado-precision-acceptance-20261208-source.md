---
type: source
title: "单点 P–ADO 定量验收续研：精度功效界、固定像素反演及 Se 响应"
title_original: "原误差下的单点 P–ADO 混合比验收续研"
aliases: [P–ADO 全套定量验收, PADO strict precision continuation]
created: 2026-12-08
updated: 2026-12-08
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO strict precision continuation, 2026-12-08"
citation_key: PADOPrecisionAcceptance20261208
raw_file: "raw/writing/pado/20261201-research/continuation/manifest.json"
raw_sha256: "fafba4634ee8b3ac9811190dd15619d2fae663623dc77aafb1ecb1b8e269daa0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-solution-20261208-source, robins-van-der-vaart-2006-adaptive-confidence-sets, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, identifiability, confidence-set, detector-response]
---

# 单点 P–ADO 定量验收续研

## Bibliographic Record

2026 年 12 月 8 日，原误差和原角组下的定量验收续研。档案包含统计与物理证书、冻结像素掩模、独立复验、原件清单与中文 LaTeX 报告。统计功效的工作与截至当天已核验的原件绑定。

## Scope and Reading Depth

[中文验收报告](../../raw/writing/pado/20261201-research/continuation/report.pdf) 与 [运行和逐线链接](../../raw/writing/pado/20261201-research/continuation/README.md)。依 [[pado-solution-20261208-source]] 及原课题文件，使用固定 $(P,R_{\mathrm{ADO}})$、角组和边缘误差，遍历完整的轴对称离散高斯取向域。68.27% 是覆盖目标。把同一比率用作**重复达标率**是另一个可验证的性能命题。单次达标需要有符号有限单支在目标窗内。$h=0.10$ 当 $\lvert\delta_0\rvert\le1$，其余为 $0.20\lvert\delta_0\rvert$，沿用方案原用途门槛。

## Summary

原条件下全套定量验收未通过。给定零相关正态工作模型，Au 376 keV、Se 671.8 keV 及三个既有注入中心新达到幅值门槛。原 125°/90° 有四个注入状态存在幅值相隔超过目标的精确同点，因此全域方法无法在这些观测上同时收全同点并达到约定的幅值宽度。固定误差下的重复分辨力对更多案例有上界。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PAV-1 | 原 $125^\circ/90^\circ$ 的 $-10,-5,+5,+10$ 与另一根的目标窗严格不交，两档仍成立。后两组有异号竞争。有限幅值同点由光子振幅及区间不动点核验。四个中心周围均有非零面积的共同可达观测邻域，两分支的幅值窗依然不交。 | theory | direct | 报告 §3，`limits/certificates.json` 中的 O01、O02、O09、O10，`alias-neighborhood.json` |
| PAV-2 | 两态功效及同坐标两侧竞争给完整定心事件的上界。已知零相关下 33/40 个注入的该上界低于 68.27%，未知相关要求统一有效时合并为 34/40。14 条名义拟合态中有 10 个低于。N02 P10、Pr 747.3、Au 376 的零相关上界分别约 38.09%、33.46%、57.08%。 | task-inference | direct | 报告 §4，`acceptance-matrix.json`、`equivalence-rho0.json`；Romano 2005 §2 定理 2.1 的正态等效性先例 |
| PAV-3 | 固定像素 Neyman 反演给 Au 376 约 $-0.255_{-0.097}^{+0.083}$、Se 671.8 约 $+0.223_{-0.066}^{+0.082}$。26°/90° 的低偏振误差档 $-0.1,+0.5,+5$ 亦在无涨落中心达标。覆盖限于给定联合正态零相关。Au 拟合态若用原零相关掩模而真 $\rho=-0.50$，覆盖降至约 65.17%。 | model-result | direct | 报告 §§1–2，`power/locked-audit.json`、`pixel-transfer/results.json` |
| PAV-4 | 允许未知高斯相关的旋转矩形使 26°/90°、$\delta_0=+0.1$、$u_P=0.10$ 的零相关严格命中从 1,894 增至 2,844/4,096。Au 原观测端点没有改变。未知任意依赖下的非对称尾分配在十例耦合回放未整体提高严格达标率。 | model-result | direct | `oblique-results.json`，`marginal/README.md` 及结果 |
| PAV-5 | $^{80}$Se 812.8 keV 原门角比 $1.72(13)$ 与无条件 $R=1$ 不符。共用、方位均匀、原五环下游门并允许公共二四阶衰减的响应上端约 1.406，仍低于刊值的边缘 95% 下端 1.465。已检共同单乘数亦不相容。 | model-result | direct | 报告 §5，`response/README.md` 的原文定位，`response/diagnostics.json` |

## Competing Interpretations and Limitations

公开资料逐条核验了 Se 原装置与门定义、同次 Kr 校准和独立 ⁸⁰Br 衰变的谱系。原资料尚缺同门有效探测器对、逐线门权与同门联合误差。模型内定量通过不直接验证实测装置的精度。Au 的像素修复属于已知观测的固定规则再分析，复现和覆盖通过以实际连续零假设为条件。共点反例及概率上限均使用同一对原观测模型，未改几何或误差。小于目标的理论概率上界不规定某次测量的最短区间。

## Extracted Pages

- 报告第 1–2 页为改进、定量表及精确同点；第 3 页为邻域证书与功效界，第 4 页为 Se 比值检验、交付与原件。
- [逐例 40+14 对账](../../raw/writing/pado/20261201-research/continuation/acceptance-matrix.json) 给出所有原观测中心的分支状态及概率界。
