---
type: source
title: "原误差下的单点 P–ADO：窄窗、精确双解和实验响应"
title_original: "单点 P–ADO 的窄区间、精确双解与实验响应"
aliases: [单点 P–ADO 窄窗及功效, PADO fixed-error frontier]
created: 2026-12-08
updated: 2026-12-08
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO fixed-error frontier, 2026-12-08"
citation_key: PADOFrontier20261208
raw_file: "raw/writing/pado/20261201-research/frontier/manifest.json"
raw_sha256: "bce4832f616d98ec9c8b07694c310ecd8578c8b36b782da89fb15bb50e67dfc4"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-fold-common-noise-region-20261208, pado-precision-acceptance-20261208-source, pado-solution-20261208-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, identifiability, confidence-set, detector-response]
---

# 原误差下的单点 P–ADO 定量验收

## Bibliographic Record

2026 年 12 月 8 日。原公开谱学数据及原 40 个注入的连续计算、统计证明、源图和响应复算、中文研究报告及期刊稿修订。具体程序、证书、获取版本和 PDF 的 SHA-256 见本地档案。

## Scope and Reading Depth

固定一个 $P,R_{\mathrm{ADO}}$ 观测对、原几何与两个对称边缘误差。全轴对称离散高斯取向 $s=\sigma/I_i$ 含 $0,\infty$。一维置信水平为 $\gamma=2\Phi(1)-1$。按原验收，在小幅值测试的精度半宽为 0.10，大幅为其绝对值的 20%。另考察在相同噪声条件下，反复观察时既覆盖生成值又全落在指定窗内的概率能否达到 $\gamma$。［[研究定义](../../raw/writing/pado/20261201-research/01-research-question.md) · [研究报告](../../raw/writing/pado/20261201-research/frontier/report.pdf) · [回放入口](../../raw/writing/pado/20261201-research/frontier/README.md)］

## Summary

全套定量验收仍未通过。已知案例的条件窄窗可以摆脱零相关假设。自动编译的统一方向窗在两条剩余的联合高斯注入上给出合格的原点区间和附加重复功效。原 125°/90° 几何有四种精确跨窗双解，原两档噪声下四者都在全高斯相关域获得正的共同像概率下界。三核各原门的完整共同响应仍有实验缺项。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PFR-1 | 任意依赖的正态边缘下，固定窗与回退联合校准给 Au 376 的名义集合 $[-0.34375,-0.15625]$、Se 671.8 的 $[0.12890625,0.3203125]$。覆盖至少约 68.27%，连续搜索的精确根均在返回集合内。对应名义中心约为 $-0.254505,+0.222540$。 | model-result | direct | §1–2；`reporting-replay.json`；`independent-windows.json` 四个命名规则 |
| PFR-2 | 原四组 $125^\circ/90^\circ$ 同点，低误差档对两边缘正态的联合高斯 $\rho\in[-1,1]$ 的连续共同像概率下界依次为 2.423%、2.550%、40.032%、34.198%。后两项有异号根；高误差档对应 1.372%、1.447%、21.921%、22.690%。 | model-result | direct | §3；`fold-refinement.json` 和 `fold-independent-check.json` |
| PFR-3 | 已知零相关的 36/40 项和未知高斯相关的 38/40 项达不到独立于覆盖要求设定的重复精度概率目标。统一方向规则只按响应和误差编译，填入原测量选窗。在余下两项 26°/90° 的 $+0.1$ 注入中，原点均得 $[0.00048828125,0.19970703125]$，全相关域重复成功率至少为 91.2108%、74.5142%。 | task-inference | direct | §4；`precision/results.json`；`common/freeze.json`；`common/results.json` N06 P10/P20 |
| PFR-4 | 任意正态边缘依赖下，斜投影窗的两个窗外覆盖反例至多约 44.14%、41.02%。输运对偶和等方差正态移位似然比的凸性将二元确定性成功域约化为矩形。两条 $+0.1$ 注入的确定性最坏重复功效上界为 87.5%、64.0%，共可排除 39/40 项。独立随机化高误差档仅有 74.79% 的上界。 | task-inference | direct | §4；`dependence-limit.md`、`rectangular-power-limit.json`、`common/copula-audit.json`、`copula-power-bound.json` |
| PFR-5 | Au 前向角比乘子 $[0.97,1.03]$ 和加性偏振偏移 $\pm0.004$ 一起进入校准时，一个此前已冻结的小触发区保持原点窄窗；较大触发区未获证书。Pr 747.3 在后角有效权重自由、归一化固定的诊断中，精确中心外包约 $[-0.56430,-0.49360]$，原误差盒外包约 $[-2.54411,-0.24790]$。 | model-result | direct | §5；`response-envelope.json`；`response/bounds.json` |
| PFR-6 | Au 刊补图 1(g,h) 同一条 376 keV 峰的两门、七门角比之比约为 0.827。用不同读图配置得 0.756–0.887，逐箱再容许半像素误差的外包含 1。早期预印本所写 26°/90° 与刊版、同次采集 HIRFL 年报的 154°/90° 不一致。 | task-inference | direct | Guo SI PDF 2 Fig. 1(g,h,j,k)；`response-secondary/au-gate-spectra.json`；年报 §3-3 印刷页 39 |
| PFR-7 | 独立验根给 O09 的 $+5$、$-0.464357969159$ 在有限宽度精确同点。若采样律相同，点估计两态的最坏精度命中率至多 $1/2$，诚实集的窄且含真概率至多 $1-\gamma$。合成泊松共用事件证明已知且随分支变化的相关结构可携带额外信息。 | theory | direct | §3；`identifiability/results.json` 的 `O09`、`synthetic_count_controls` |

## Competing Interpretations and Limitations

窄窗是同一已知研究案例的冻结设计与回放。它们的端点来自覆盖构造。差值可描述上下范围，但不代表对局部高斯标准差的直接估计。统一方向窗优先面向小幅值，通过连续模型和全部 54 行重放，其中 14 条名义实验拟合在方向分支无一达到该幅值门槛。普通边缘反演与命名窗的结果按各自条件使用。

同均值本身不能保证一般计数实验同分布。原固定输入允许共享联合高斯误差律，因此要求统一保证仍必须面对确切同分布态。未知绝对产额可使一类计数模型同分布；已知绝对计数律或事例重叠模型则需要原实验独立证据。Au 的刊图响应敏感性无法认证逐门绝对效率。Pr 近角偏振与刊作者的作图条件未完全对齐。Se 812.8 的共门响应校验失败，见 [[pado-se-response-20261208-source]]。

补充随机化复算中，高偏振误差档的一个预选窄窗以任意依赖覆盖为约束，得到 68.369% 的最坏重复功效下界。经独立振幅验证，它会以约 31.638% 的概率从精确中心丢掉窗外根 $\delta=0.200001$。强制保留精确逆像的第二候选只认证了 61.017% 的严格功效下界。［[固定候选、复算及反例](../../raw/writing/pado/20261201-research/frontier/randomized-pilot/README.md)］

## Extracted Pages

- [新报告 PDF](../../raw/writing/pado/20261201-research/frontier/report.pdf)，第 1–2 页给原点及覆盖，第 2–3 页给双解与重复功效，第 4 页给三核响应和验收记录。
- [完整中文期刊稿 PDF](../../raw/writing/pado/20261201-research/frontier/paper.pdf) 采用《原子核物理评论》模板，主张限于条件方法与有证明的精度极限。作者信息和声明按真实情况补入。另存[修订摘要](../../raw/writing/pado/20261201-research/frontier/manuscript-amendment.pdf)，便于与既有 [[pado-solution-20261208-source]] 对读。
- [逐线和逐注入矩阵](../../raw/writing/pado/20261201-research/frontier/acceptance-matrix.json) 列出 40 条注入、14 条混合拟合、11 条纯多极或缺项，以及 4 条补充几何/自旋对照。
