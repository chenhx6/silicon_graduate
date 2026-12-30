---
type: source
title: "P-ADO 与上游 P-DCO 单点反演的连续根、整组置信集与实验边界"
title_original: "有限探测角下的混合比估计、误差与多解"
aliases: [single-likelihood-20261229, 整组似然反演, 上游 P-DCO 四根, 单点网格择支]
created: 2026-12-29
updated: 2026-12-30
status: active
source_type: reproducible-local-research
reading_depth: read
year: 2026
canonical_source: "P-ADO and P-DCO single-observation study 2026-12-29"
citation_key: PadoDcoSingleLikelihood20261229
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/manifest.json"
raw_sha256: "0ca1ab1be22c420c89cd3607d6f38a96a85727aab6f672c37cabc2ac224cd8a9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-45-injection-20261226-source, p-dco-lm-injection-20261229-source, dco-rmi-injection-20261225-source, multipolelm-physical-response-20261227, rahaman-2026-82kr-negative-parity-octupole, rajbanshi-2025-82kr-two-neutron-wobbling, chakraborty-2020-multiphonon-longitudinal-wobbling-127xe, lv-2022-evidence-against-wobbling-135pr, kerr-1973-fe55-same-state, romano-shaikh-2010-identified-set]
tags: [mixing-ratio, pado, dco, wobbling, likelihood, confidence-set, magnetic-substates]
---

# 单点似然反演、等优根与实验条件

## Bibliographic Record

2026-12-29，Wiki 本地数值研究。用户指定原计划与上游 P-DCO 注入，正式研究按 `$research-go` 启动。[中文报告](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/report.pdf) · [22 表工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/results.xlsx) · [计算说明](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/README.md) · [哈希清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/manifest.json)

## Scope and Reading Depth

2026-12-30 图解版把原 19 节的计算与案例扩展成 118 页报告。第 20、21 页对照十二套规则和固定注入表现，第 22–33 页逐套展示从观测、参数面到一维曲线与完整区间的过程，第 34–37 页比较四类辅助问题。第 38 页按条件索引第 39–118 页的 40 对图。[逐页数据清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/figures/atlas/inventory.json) · [原版 PDF](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/editions/20261229/report.pdf) · [原版清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/editions/20261229/manifest.json)

回查研究计划、两套观测输入、旧剖面行和 multipoleLM 0.1.0 发行包。复算全部主表和连续根。旧 P-ADO 120 例及 P-DCO 80 例的区间复用，新增 45°/90° 的 40 例补齐。正确的数据谱系见 [[pado-45-injection-20261226-source]]、[[p-dco-lm-injection-20261229-source]]、[[dco-rmi-injection-20261225-source]]。同一响应在不同坐标表达、同一核反应的不同论文、同一线的多角比均保留依赖关系。

每例只有单线 P(90°) 和一个常规角比。目标 5 → 4 或 11/2 → 9/2。A 为 26°、45°、125°，B 为 90°。P-ADO 用目标初态宽度，P-DCO 用上游纯拉伸 E2 门初态宽度，取向比分别为 0.3、0.6。幅比为 ±0.1、±0.5、±1、±5、±10。独立绝对误差为 P 0.10、ADO 0.05、DCO 0.10。完整域与原域均有单独的表。逐线读数取各自误差。

## Summary

本轮报告全部同分布中心及其联合置信集合。中心可以多于区间段数，相容区间也可没有精确根。原单点参考域在 240 个无噪声中心中判 E2 9、M1 41、未决 190。前 9 个全部来自 P-ADO，8 个同时能定号。可接受的实验解释取决于相位、布居、门方向、测量相关性和区间边界。[主要逐例表](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/reported.csv) · [完整分支](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/branches_belts.csv)

## Key Results

以下定位中的 JSON 和 CSV 均相对于 [统计结果目录](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/)。研究块所用 `single-likelihood-20261229-` 系列标识是下表各组的来源别名。R1–R18 和求值器版本另见清单的 `checked_evaluators`。

| ID | 核验所得 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| R1 | 1、2、3、4 个根分别有 122、111、6、1 例。原域 366 根、55 例跨占优，扩域 372 根、59 例跨占优。 | model-result | continuous elimination and recoupling | 报告第 3、8 页，root_audit.json，root_reference.csv |
| R2 | 主表按所有同均值角箱整组接受。在角箱外包与独立正态条件下，154300 格回读最低下界 68.27113%。768 个离网均值的平均角长 69.23°，圆盘 78.03°。 | model-result | rational lower mass and replay | 第 6–8、18 页，proof_belts.csv，confirmation.csv |
| R3 | L102 高于全顺排角比上限。L006 在 s=2 时全圆 Q≤0.55817。48 个 DCO 的 E2 注入有 47 个判出率上界低于 68.27%。 | model-result | physical opposing witnesses | 第 2、10 页，envelope_audit.json，opposition.csv |
| R4 | 第二角比共用 P。含 26° 的两种 ADO 组合从最佳单臂 6/16 到 8/16。DCO 三组合均为 0/16。 | model-result | conditional design | 第 13 页，arms.csv，arm_covariance.csv |
| R5 heldout | 独立离网均值上，缩带由 69.19° 到 67.74°，误报 E2 从 1.30% 升至 2.00%。 | model-result | new design stream | 第 12 页，recovery_audit.json，pruning_stress.json |
| R6 | 联合正态且相关系数绝对值至多 0.5 时保护表最低下界 68.2766%。零相关、非联合正态对照可降至 62.60%。 | model-result | corroborating quadrature and counterexample | 第 11 页，correlation_certificate.csv，copula_audit.json |
| R7 | ⁸²Kr 1399.8、1434.3 与 ¹²⁷Xe 483.4 的主区间均允许 M1 占优。¹³⁵Pr 747.3 的合环权重和偏振角另外测试。 | task-inference | published inputs under explicit response | 第 16 页，experimental_lines.csv，Pr_sensitivity.csv，measurement_checks.json |
| R8 center | 7680 次含噪回放有 3977 单根、1907 多根、1796 最近点，后者含 4 个空集。 | model-result | seeded replay | 第 9 页，center_refit/center_trial_audit.json，cli_verification.json |
| R9 counts | 三档条件二项模型在既定的 192 个非等强输入中都给出 63 个单位距离排除。边界构造会翻转。 | model-result | expected contrast plus exact count example | 第 11 页，count_edges.json，count_check.json |
| R10 target | 原格 5% 方向检验只有 A065 拒绝，事后选择可能破坏名义水平。 | model-result | uniform upper tail bound | 第 12 页，e2_calibration.csv，selection_audit.json |
| R11 reference | 同源参考角比误差 0.10 的三维球下，ADO 与 DCO 分别判出 20 和 12 个 E2，均为 s=0.3。 | model-result | conditional projection | 第 13、17 页，reference_ranges.csv，ref_windows.csv |
| R12 population | 排除等强输入，放松为对称递减布居新增 8 例跨侧精确解，67 个相反侧见证均直接回代。 | model-result | continuous cone inversion and LP | 第 14 页，shape_check.json，shape_limits.json |
| R13 measure | 130/240 的 E2 积分质量在四种测度间跨一半，含 62 个单根。 | model-result | independent quadrature | 第 5 页，weight_compare.csv，local_by_cap.csv |
| R14 priority | 定向完整区间提升 E2 判出率，同时增加误报。对 A003 细格逐观测挑短后，整组覆盖约 67.44%。 | model-result | post-selection stress | 第 12 页，priority_revision.json，priority_audit.json |
| R15 elimination | 两角 ADO 加同初态普通参考角比可消至四次必要条件。120 个确定中心中，任意对称布居与递减布居分别有 94、108 个唯一解。 | model-result | rank and substate feasibility | 第 14、15 页，elimination_roots.csv，rank_limits.json，reference_rounding.csv |
| R16 resolution | 同号 5 与 10 允许重拟取向，在 37/48 与 48/48 个起点存在一对真态使较弱一端的成功上界低于 68.27%。 | statistical-bound | integer polynomial and witness | 第 9 页，resolution_proof.json，pure_audit.json |
| R17 lattice | 原域 240 个全域离散最高峰偏差均小于 0.00105。平移取向半步，118 个多根例中 93 个换根。25 个等强注入以外，48/93 跨占优。 | model-result | targeted grid maxima and direct checks | 第 4 页，lattice_comparison.csv，lattice_check.json |
| R18 limits | 72 个端点、12 个各向同性、24 个极大有限幅比控制核验，等强端点份额按 0.5 返回。 | numerical-validation | closed-edge replay | 第 17–18 页，closed_check.json，limit_checks.csv |

### 图解版的跨方法复核

- **确定中心与区间**。以方案、注入编号为键，P-ADO 12 套、上游 P-DCO 11 套，每套每种模式 120 个观测，合计 2760 组。历史 G06 仅有 P-ADO。合并同段多根的重复端点后，保留 4069 段、4070 个段峰或中心标记。721 段无精确中心，713 段含多个中心。九套新规则共用原域的 366 个连续根。相同主法在不同对照页、多重放大及坐标变换中只计一次。见报告第 20–21、38 页及 [分支核对程序](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/atlas_data.py)。
- **取向错配反例**。固定 G03 权重后，P-ADO 70 个判 E2 中有 10 个真 M1、12 个等强，上游 P-DCO 78 个中有 23 个真 M1、12 个等强。这 57 个错误的 E2 判断均来自 $s=0.6$ 的确定中心。没有叠加测量涨落，计数仅描述本批注入。A107 的 G06 以两支支持 E2，真值 $+5$ 落在两段之间。见第 21、24 页，`baseline.csv` 的 gate、lo、hi 与 `truth.csv` 按 id 联接，判别遍历该例的全部闭区间。
- **图形与统计**。三条历史剖面回查 A107 的 `mix.csv.gz`。其余图解从已校准的接受域反查每个角箱关联的相容均值格数。正数表示保留，格数本身依赖网格，不能作为选支概率。2160 组新区间逐段比对最终位图。幅比和反正切分别变换每段的两端及每个中心，触边和无根段单列。见 [流程图实现](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/atlas_flows.py) 与 [复绘入口](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/draw_atlas.py)。

## Competing Interpretations and Limitations

连续根的消元从已存双精度通道出发。几何登记采用二阶界、正分母检验、浮点余量和抽查，最终位图的概率下界用整数权重重读。最近点核验约束最小残差，极小点的唯一性未普遍证明。未检查的自旋、门序和有限角权需要按实验重建响应。对旧单位阈值所给的是反例上界，不能推出每个设计都欠覆盖。

每个功效界都假定共同协方差。条件计数使用假定总数尺度，不能替代实验原始计数。参考线要检查共同馈入、门、计数协方差及角接受度。12 个 ⁸²Kr 参考配对对应 10 条目标线，所发表的目标和参考中心在任意对称布居下都无精确公共解，纳入测量误差则均有解。角比分母、E2 门和单线偏振不能当成三条独立的制备证明。

⁸²Kr 的原数据见 [[rahaman-2026-82kr-negative-parity-octupole]] 及同次采集的 [[rajbanshi-2025-82kr-two-neutron-wobbling]]。1114.0 keV 的 1.05(9) 属 DCO。¹²⁷Xe 的上游门和当次 P 见 [[chakraborty-2020-multiphonon-longitudinal-wobbling-127xe]]，早期偏振的双线限制见 [[urban-1985-xe127-angular-polarization]]。¹³⁵Pr 取 [[lv-2022-evidence-against-wobbling-135pr]] 的非对称误差与合环。文献混合比只作历史对照。

## Extracted Pages

- 页 1–5 给出几何、四根、网格平移和测度。页 6–12 给出整组校准、全表统计、重复覆盖、功效、计数与选择检验。
- 页 13–17 给出第三角组、参考线、布居消元、实测与 CLI。页 18–19 给出数值证明、适用域和原件定位。
- 修正链包括 [口径和上限](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/measure_scope.json)、[等强容差](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/shape_check.json)、[正 45° 闭箱](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/priority_revision.json) 及[扩域边界](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/closed_check.json)。H1 初始记录的扫描域为概数，精确端点按 [Protocol](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/protocol.json)。
- 进一步的解释与唯一研究卡见 [[pado-dco-likelihood-20261229]]。
