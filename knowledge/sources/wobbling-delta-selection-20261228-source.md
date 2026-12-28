---
type: source
title: "Wobbling 讨论文献的混合比和同实验跃迁核对"
title_original: "Wobbling literature selection and transition-level audit for P-DCO and P-ADO"
aliases: [wobbling-20261228]
created: 2026-12-28
updated: 2026-12-28
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Polarization and mixing ratio workbook, article selection 20261228"
year: 2026
citation_key: WobblingDeltaSelection20261228
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/manifest.json"
raw_sha256: "a1fe6b65c1c4b895f2333f7d87cb19d8be4f2589469e9c40ac03a399bd849de2"
dco_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/manifest.json"
dco_sha256: "7db4fa16cd737fdd9523fb59df63f6d68bfac4c1665a05e51dd685f1f0179dd4"
initial_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/manifest_as_collected.json"
initial_sha256: "6b65720f7e453fa4066a078553c5798453b8e2bc612c4af4b2dc470711dc4d8a"
digitization_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/LikelihoodLM/manifest.json"
digitization_sha256: "1f91e2196afb5fbe51ee53c239606a94d74046fcf1ae650d83cebaa451f47aa7"
additional_file: "raw/papers/gpt/query/20261228-wobbling-dco/manifest.json"
additional_sha256: "d2b14822b58888a14852e6b54a643bb384287ad0bb798c190d356fca0ce518e3"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-experiment-20261224-source, lv-2021-tilted-precession-135nd, guo-2022-low-spin-wobbling-187au, timar-2019-transverse-wobbling-105pd]
tags: [wobbling, mixing-ratio, dco, ado, polarization]
---

# 按文献核对 wobbling 讨论中的混合比

## Bibliographic Record

[实验数据完整版](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_20261228.xlsx) · [按同源跃迁预览](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_20261228_preview.xlsx) · [工作簿重建](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/build_workbooks.py) · [读图复算](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/LikelihoodLM/digitize.py) · [前两轮快照与清单](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/archive/wobbling-20261228/) · [原汇总表](../../raw/writing/pado/20261029_review_v1/polarization_delta_collection_20261119_final.xlsx)

## Scope and Reading Depth

首轮从原汇总表 425 行涉及的 69 个文献编号检索正文，包含支持、检验、反证和倾斜进动等竞争解释。查阅选中论文的实验段、能级图、混合比表、门条件及原表列出的四份补充材料。R051 另核正式版本。Refs 中其余 22 条无 Data 记录。

第二轮从 [[low-spin-wobbling-controversies]]、核素与来源页及本地馆藏继续查阅同实验的论文、会议稿、学位论文、补件、勘误和原文引用。工作簿「方法与原件」列出 68 份带编号的材料及各自阅读位置，包含 32 个专题文献条目。新增原件清单收录 15 份材料，包括八份 NNDC XUNDL 编译。编译与期刊论文共享来源。对只在图上报告的实验点回读刊图，各页按刻度及端帽定位。2026-12-28 完成 multipoleLM 的 P-DCO 实测反演和角序核验。

## Summary

首轮 17 篇论文涉及 16 个核素，104 行摘录及 23 行补录对应 102 个单线组和两个合并组。扩展后的「δ 全表」保存 22 个核素的 304 条结果，含分支、门检验、上限、合并量和同源重分析。文献 δ 供反演后对照。

「LikelihoodLM」有 88 个角组行，按文献和跃迁归组有 69 条，再按采集及同一跃迁合并为 67 组。专题 48 组，同一采集的 82Kr 对照 19 组。全体 ΔI=1、0、−1 分别有 62、4、1 组。2026-12-28 经研究约定订正，全部 67 组进入试算清单，其中 66 组单门，1 组三线合门。「级联路径」把 88 个观测行展开为 90 个门分量。精简版的「P-DCO」以一行一组保留每个角组的 R_DCO 和主表行号，「82Kr P-ADO」另列 18 条混合线。

## Key Results

| ID | 核验结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| W1 | 首轮有表列或正文数值的 16 个 P-DCO 单线组为 154Tb 7、185Au 8、127Xe 1。127Xe 483 keV 两根共用一组观测。 | data-audit | direct | 首轮 P-DCO 数值第 2–17 行。R033 表1，R034 表1，C20 正文和图3 |
| W2 | 154Tb 文中明确检验 wobbling 并保留其他解释。表1 共13条 δ，另有6条仅给 DCO 的 D+Q 结果。 | source-reported | direct | R033 第2、6、8、11页，表1 |
| W3 | 185Au 图4给出逐线门能量。518.1 keV 用 323、409、548 合门，554.9 keV 用 264 keV E1 门。 | source-reported | direct | R034 第3页图4，第4页表1脚注 c |
| W4 | 首轮 ADO/Rac 配对 24 条，其中 187Au 两条来自项目工作簿。扩展后含额外控制线和 82Kr 的 Rθ 共 92 行。 | data-audit | direct | G22 图3及补图1，Kr26 表II，G24 补表I |
| W5 | 图读增加 20 条 E2/M1 对照，分别为 183Au 10、105Pd 4、133La 3、151Eu 3。另收两条异多极校验及两条 105Pd 标定。 | digitization | derived | N20 图1–2，T19 图2，Biswas2019 图4，M23 图6、8、10 |
| W6 | 独立的 105Pd INGA 工作有 4 条带 P 和 δ 的跃迁，每条报告两个 DCO 角组。取向 0.31(3)，拉伸 E2 门集为 481 与 772 keV。 | source-reported | direct | [[karmakar-2025-doublet-wobbling-105pd]] pp.3–4，表I，图5，PdX6 |
| W7 | 82Kr 的 2025 年补表有 8 条完整混合线。1237.0 只报正号，1700.0 未列 P。2026 年同一采集分析另给 157/90、140/90 和全角符合的 Rθ。 | source-reported | direct | [[rajbanshi-2025-82kr-two-neutron-wobbling]] 补表II，[[rahaman-2026-82kr-negative-parity-octupole]] pp.2–5 |
| W8 | 127Xe 的同实验早期论文给出分子为待测线 148°，门 90°。131Xe 复用的 2020 年实验则将待测线 90° 置于分子。 | method-trace | direct | C20 p.2 Ref.39，[[xe127-two-neutron-alignment]] p.2；R045 p.2 Ref.22，[[banik-2020-131xe-multiple-band-structures]] p.3 式(1)，Xe131DAE p.1 |
| W9 | 139Pm 的 60 行编译中 32 行同时有 POL 和 DCO，9 行另有 δ。未拿到 2024Ra31 期刊全文，POL 定义、角度和取向待补。 | compilation | limited | PmX 的 XUNDL-3 pp.2–5 与脚注；PmDAE p.866 采用另一反应 |

## P-DCO 计算用的跃迁与门条件

### 183Au 与 185Au 的角组

两文实验段均给出 146 MeV 的 20Ne 束、169Tm 靶、VECC K-130、INGA 的 8 台 Clover 和 2 台 LEPS、250 MHz Pixie-16 及 15 亿个二重及以上符合事件。183Au 为 6n 道，185Au 为 4n 道。185Au 列出 40°、90°、125°，分析细节回指 Refs. [3,41]。其中 [3] 的图 1(a,b) 显示 125° 与 90° 两组门谱。见 [[pal-2026-au185-transverse-wobbling]] 第 2 页和第 5 页 Ref. [3]，[[nandi-2020-multiple-transverse-wobbling-183au]] 第 2 页。

按 2026-12-28 研究约定，两个反应道采用同一 DCO 处理。主表 R034 第 45–52 行和 N20 工作角组取 A=125°、B=90°、P 在 90°。分子取目标线在 125°、门线在 90°，分母交换方向。R034 的角对、角序和偏振角标作同实验推定。185Au 图 4 和表 1 注 c 指定的 264 keV E1 门适用于 554.9 keV，555.6 keV 使用 585 keV E2 门。

### 从主表生成单门及合门输入

按「LikelihoodLM」的文献、记录编号和角组定位观测，按「同源跃迁组」合并计数。P 和 R_DCO 的正负误差分别输入，目标线 δ 留作对照。多角组共用的 P 只计一次，逐角分析时分别报告。K25 的 40°+140° 先合环强度，再取比值。

| 试算条件 | 角组行数 | 同源组数 | 依据 |
|---|---:|---:|---|
| 相邻 E2 门 | 59 | 42 | 含同实验角度推定的 185Au 395.2、555.6 keV |
| 相邻 E1 门 | 1 | 1 | R034 第 49 行，554.9 keV |
| 假设或替代 E2 门 | 2 | 2 | 105Pd 442、151Eu 415.0 keV，见下文 |
| 中间线按拉伸 E2 传播 | 15 | 13 | 第 26、29、31、32、35–37、41、44、45、47、51、52、86、87 行。133La 982 keV 依次经 789、681 keV 到 445 keV 门，见 Biswas2019 图 1、4 |
| ΔI=1 中间线，工作 δ=0 | 10 | 8 | 第 27、28、39、40、42、43、84、85、88、89 行。同宇称 6 组按 M1，跨宇称 2 组按 E1 |
| 三线合门 | 1 | 1 | 185Au 518.1 keV 分三条路径，权重暂取 1:1:1 |
| 合计 | 88 | 67 | 82Kr 27、105Pd 8、127Xe 1、133La 3、151Eu 3、154Tb 7、183Au 10、185Au 8 |

原分级为 62 组常规、3 组附加假设、2 组待处理。根据用户指定的路径和合门规则，优先沿选定端点之间可达的拉伸 E2 路径传播，必须经 ΔI=1 中间线时令其工作 δ=0。该约定替代了此前拟固定中间混合比为文献中心值的做法。「直连候选」保留数字角对、门能和相邻 E2 的筛选，原 40 组加 185Au 两组、151Eu 一组，现为 57 行、43 组。

下列文献 δ 作为溯源对照，计算假设另列。按目标线 → 中间线（文献 δ）标注，能量单位为 keV。82Kr 的 1522.2 → 1399.8（−1.52）、1579.8 → 1434.3（−1.44）见 KRSI 第 19 页补表 II，403 → 847（+0.05）、657.4 → 445（−0.12）见 Kr26 表 II。154Tb 的 154.5 → 140.8（+2.35）、204.7 → 244.6（+1.59）见 R033 第 8 页表 1。

| 主表行 | 核素与目标线 | 计算假设和证据 |
|---|---|---|
| 34 | 105Pd 442 keV | T19 图 2、PdX3 第 2 页。按上游 11/2+ → 7/2+ 拉伸 E2 假设试算。程序按自旋传播，实际门能未知 |
| 42 | 183Au 262 keV | 165 门经 428 到目标。N20 图 1(f) 给出 δ(M2/E1)=−0.08(2)。中间线按 E1 近似 |
| 43 | 183Au 368 keV | 283 门经 266 到目标。AuX 第 1 页给出 17/2+ → 15/2−，按 E1 近似 |
| 38 | 151Eu 415.0 keV | M23 图 1、3 及表 I。524.6 门谱路径经 489.6、447.4、445.7，末条 ΔI=0 混合比缺失，保留为原候选。试算采用 1040 → 611 keV 的上游 429.1 keV 拉伸 E2 门，自旋 17/2 → 13/2，实际 DCO 门待核 |
| 48 | 185Au 518.1 keV | R034 第 3 页图 4 与正文用 323+409+548 三线合门。工作权重 1:1:1。548 门直连，409 门经 548、484，323 门再经 409。按权重分别加和分子、分母符合强度后取比，共用一次 P 和一次 R_DCO |

程序核验见 [输入解析](../../raw/code/likelihood/src/multipolelm/io/input.py)、[级联约束](../../raw/code/likelihood/src/multipolelm/contracts.py)、[符合及单线响应](../../raw/code/likelihood/src/multipolelm/physics/joint.py) 和 [[multipolelm-illustrated-20261227]] 第 19–34 页。用 `job_from_dict` 逐条核验 90 条路径的自旋衔接和参考自旋。multipoleLM 0.1.0 每次接受一条门线，518.1 的三路符合强度在分析入口按能量门合成。9 → 7 → 5 → 4 的合成例以 9 → 7 作 E2 门，`target_first=false`，`intermediates` 按发射次序填 7 → 5 的 E2，目标为 5 → 4 的 M1+E2。取向参考自旋为 9。125/90、P 在 90°、方位角平均、δ=0.5、σ/I=0.3 的合成观测经 51 × 9 网格跑通响应、似然和 Profile-RMI。

### P-DCO 反演结果与方向检查

[逐例索引](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results.md) · [统计工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/Likelihood_RMI.xlsx) · [角序证据](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/angle_audit.csv) · [方向检查图](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/figures/R_DCO_below_one.png)

用 `raw/code/likelihood/src/multipolelm/` 在 1,552,051,389 个格点计算 P 和 R_DCO。每个观测的几何、网格、似然和计算程序版本随原始文件存于 `raw/code/likelihood/outputs/P-DCO/<核素>/<案例>/`。两坐标共享同一剖面，端点由混合角经 tan 变换得到。统计用全网格，二维图使用显示抽样。以下计数见 results/summary.csv、branches.csv 和 groups.csv。文献中心落入任一分支即计为包含。多角共享 P，逐行与归组比较分别统计。

| 处理 | 88 行含中心 | 与文献区间相交 | 多段 | 触及扫描边界 | 67 组任一行含中心 | 67 组每一行含中心 |
|---|---:|---:|---:|---:|---:|---:|
| 全域 | 67 | 82 | 27 | 20 | 53 | 49 |
| G(0.3,0.1) | 65 | 77 | 15 | 1 | 52 | 46 |

取向门明显减少多段和触边，同时有部分文献参照离开 RMI。以 183Au 495 keV 为例，全域存在负、正两段，均触及端点。加门后只剩负段。185Au 的 518.1 keV 全域峰 −1.800，区间 [−57.290, −0.533] 左端触边。加门峰 −1.624，区间 [−7.063, −0.565]。两者都包含文献 −3.4。三份原始强度逐点合成与存储比值完全一致，单取 323 或 409 门相对 548 门最大绝对差 1.33e−15，限于该模型的纯拉伸 E2 路径和相同探测响应。见 results/gate_sum_check.json。

逐篇回查 11 篇主文和 12 份辅助材料。R033 第 3 页式 (1) 规定目标在 125°、门在 90° 作分子，同文纯偶极标定 1.49 仍需原始门谱核对。M23 第 4 页式 (1) 分母重复标记 γ2，按两方向交换理解。K25 的 40°、140° 各三台，合环强度暂取等权。Kr26 第 2 页式 (1)、(2) 明确 157/90 和 140/90。不同文章的 618.7 keV 在角序标注上有差异，依各表保留。工作定义与原工作簿 88 行一致。

实测 59/88 行 R_DCO 小于 1。按每个 s 的 17,801 个等距混合角网格点统计，在 0.3 和 0.6 分别有 87 和 86 行的理论值以小于 1 为主。82Kr 的 1810.6 keV 属 ΔI=0，按 Kr21 补件第 2 页式 (1) 在两切片上分别有 63.24% 和 55.58% 的预测大于 1。185Au 的 554.9 keV 为 E1 门，在 s=0.6 时该比例为 50.44%。保留原公式，扫描比例仅用于定位待核角组。见 results/angle_check.csv 和 checks 下各行的 ratios 表。用独立重耦合式抽查每行 6 点，528 点的 P 与 R_DCO 最大绝对差为 6.66e−16、8.88e−16，见 results/spot_check.csv。

### 同批 82Kr 的 P-ADO 核验

18 条混合跃迁已在 [[pado-experiment-20261224-source]] 补算并比较 Upload/p_ado 和 multipoleLM。两程序原始文件分别在 Upload 的 20261224-experiment/82Kr 和 raw/code/likelihood/outputs/P-ADO/82Kr。

按矩阵与门条件区分角比。两张指定角度对全角矩阵在全角轴开相同能量门，用效率归一后的目标线强度取比。187Au 的 154/90、135Pr 和 136Nd 的远角组对近 90° 组均按 P-ADO 处理，保留原名 R_ac 和原角组权重。见 G22SI 第 1 页、L22SI 第 1 页式 (1)、ND22 图 3 和 [[lv-bingfeng-2019-chirality-136nd-135nd-thesis]] 第 4 章式 (4.8)、(4.10)。DCO 交换两条射线的探测方向。

[[rahaman-2026-82kr-negative-parity-octupole]] 第 2–3 页说明 Rθ 采用 157° 与 90°、伴随线在其余探测器开门。用表 II 第 4–5 页的 Rθ 与 P 及误差。原表「P-ADO 与 Rac」的 48 条配对包含 23 条 E2、7 条 E1 和 18 条 M1+E2。混合线在第 47、50、55、59、64、66、67、70、73、76、78、81、83、84、86、89、91、93 行，其中 698.4、735.7 keV 为 ΔI=0，另 16 条为 ΔI=1。15 条有同表 δ。618.7 keV 的 +0.9(2) 来自 [[rajbanshi-2021-82kr-critical-point]] 补件第 12 页，1434.3 的 −1.44(14)、1399.8 的 −1.52(13) 来自 [[rajbanshi-2025-82kr-two-neutron-wobbling]] 补件第 19 页。同源对照按初末态、能量和 P 核对，保留 Kr26 的 Rθ。两列 R_DCO 和 Rθ 共用同一 P。

## Competing Interpretations and Limitations

同一文献出现多种解或方法、同实验不同通道、合并测量及重复转引时需保持谱系。105Pd 1158/1159 keV 的偏振只约束合峰，163Lu 的两解属于合并结果。135Nd 的 618.3 和 566.0 keV 采用表 II 负号并记录正文冲突。127Xe 的 876 keV 角比误差在正文和补表不同，保留两种写法。

工作约定采用 P-DCO，只有明确保留偏振方向门时才改用 PDCO。先用正文和注脚指明的 DCO 门，再按示例门谱与级联邻近性选门，缺乏可用门谱时假定上游拉伸 E2。工作簿分别记录三类依据，并对原文门集、合门、中间跃迁和偏振能量门作注。无能量依据时只列工作自旋。未报告的取向不由注入测试补齐。

183Au 的 495 和 588 keV 两条 DCO 门分别是 502 和 283 keV。N20 图2 左右列横刻度不同，AuX p.1 明示编译取自原图。588 keV 的 R 复读为 0.50(6)，编译为 0.44(7)。495 keV 的 P 图读 0.15(9)，GN p.2 的误差重估约 0.61，G22 补件也提出质疑。185Au 的方法引用 N20 和 [[pal-2025-190tl]]，后者用不同装置。610.7 keV 的 P 误差表为 0.11、图约 0.10。

105Pd 的 EUROBALL 2019 图2 与后续 Pd25 表I 来自同一采集。1034 keV 的 R 误差前者读作 0.05，后者 1033.8 keV 列 0.06。82Kr 的 Kr21 图2 有两处影响反演的差异，698.4 keV 的 R 图读约 1.84 而补表 II 为 1.57，1317.1 keV 的 P 图读约 +0.05 而表为 −0.05。KR25 的 1651.4 keV 横误差在补图8(c)约 0.11，在补表II为 0.06。保留表列输入和逐图读数，未经事件重处理无法裁定其来源。

133Ba 的 1067.0 keV 在 D21 表1 缺门脚注，图2(a,c)可见目标峰，暂取相邻 680.4 keV，候选 930.4 keV。889.8 与其共末态。135Nd 的 R041 图6 门用于角分布。163Lu 的 LuNPA 表1 所称 P 属散射计数差比。上述不对称量须取得相应的灵敏度与约定才能转入物理 P。101Ru 的 Ru24 p.134 有三组按自旋给出的 δ，缺原始配对。125Xe 用 Xe125 作者稿和 XeX 逐线核对，保留角分布与 DCO 方法差异。范围受可读原件及可识别图点限制。

## Extracted Pages

「读图核对」记录 64 个 PDF 矢量点和 6 个初报位图点。复算程序从脚本同级清单校验原件哈希，用 PyMuPDF 1.28.2 重取矢量路径及端帽，位图按 xref 36 保留人工读出的像素坐标。图读误差为作者画出的误差棒。工作簿保留 19 处原图叠框和 10 张首轮图件。扩展原表 686 行，学位论文角比 176 行，163Lu 附表 353 行。首轮同文表列 361 行、纲图能量 373 条是定位索引。跨页重复及多级联均按能级和自旋核对。
