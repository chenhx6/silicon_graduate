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
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/LikelihoodLM/manifest.json"
raw_sha256: "de22e5f7b9ceb9dd3f83fa5b5e13d4d88519418fbed0b8f71a5011f513027b8c"
initial_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/manifest.json"
initial_sha256: "6b65720f7e453fa4066a078553c5798453b8e2bc612c4af4b2dc470711dc4d8a"
additional_file: "raw/papers/gpt/query/20261228-wobbling-dco/manifest.json"
additional_sha256: "d2b14822b58888a14852e6b54a643bb384287ad0bb798c190d356fca0ce518e3"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pado-experiment-20261224-source, lv-2021-tilted-precession-135nd, guo-2022-low-spin-wobbling-187au, timar-2019-transverse-wobbling-105pd]
tags: [wobbling, mixing-ratio, dco, ado, polarization]
---

# 按文献核对 wobbling 讨论中的混合比

## Bibliographic Record

[LikelihoodLM 扩展工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_LikelihoodLM_20261228.xlsx) · [P-DCO 输入 CSV](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/LikelihoodLM/likelihoodlm_p_dco_input.csv) · [读图复算](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/LikelihoodLM/digitize.py) · [首轮核验工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/wobbling_delta_20261228.xlsx) · [原汇总表](../../raw/writing/pado/20261029_review_v1/polarization_delta_collection_20261119_final.xlsx)

## Scope and Reading Depth

首轮从原汇总表 425 行涉及的 69 个文献编号检索正文，包含支持、检验、反证和倾斜进动等竞争解释。查阅选中论文的实验段、能级图、混合比表、门条件及原表列出的四份补充材料。R051 另核正式版本。Refs 中其余 22 条无 Data 记录。

第二轮从 [[low-spin-wobbling-controversies]]、核素与来源页及本地馆藏继续查阅同实验的论文、会议稿、学位论文、补件、勘误和原文引用。工作簿「方法与原件」列出 68 份带编号的材料及各自阅读位置，包含 32 个专题文献条目。新增原件清单收录 15 份材料，包括八份 NNDC XUNDL 编译。编译与期刊论文共享来源。对只在图上报告的实验点回读刊图，各页按刻度及端帽定位。未做 LikelihoodLM 反演。

## Summary

首轮 17 篇论文涉及 16 个核素，104 行摘录及 23 行补录对应 102 个单线组和两个合并组。扩展后的「δ 全表」保存 22 个核素的 304 条结果，含分支、门检验、上限、合并量和同源重分析。文献 δ 供反演后对照。

「LikelihoodLM」有 88 行，按文献和跃迁归组有 69 条，再按采集及同一跃迁合并为 67 组。专题 48 组，其中 46 组初末自旋差为 1，另有 105Pd 603.3 keV 的同自旋线和 151Eu 554.5 keV 的 13/2 到 15/2 线。同采集的 82Kr 对照另有 19 组。具备数字角对、单一相邻 E2 候选门和门能量的共有 40 组，其中专题 24 组。此筛选保留推定门、待核的角序和图表冲突。不同门条件的同源测量可能共享计数。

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

## Competing Interpretations and Limitations

同一文献出现多种解或方法、同实验不同通道、合并测量及重复转引时需保持谱系。105Pd 1158/1159 keV 的偏振只约束合峰，163Lu 的两解属于合并结果。135Nd 的 618.3 和 566.0 keV 采用表 II 负号并记录正文冲突。127Xe 的 876 keV 角比误差在正文和补表不同，保留两种写法。

工作约定采用 P-DCO，只有明确保留偏振方向门时才改用 PDCO。先用正文和注脚指明的 DCO 门，再按示例门谱与级联邻近性选门，缺乏可用门谱时假定上游拉伸 E2。工作簿分别记录三类依据，并对原文门集、合门、中间跃迁和偏振能量门作注。无能量依据时只列工作自旋。未报告的取向不由注入测试补齐。

183Au 的 495 和 588 keV 两条 DCO 门分别是 502 和 283 keV。N20 图1 的门谱有 125° 和 90°，工作顺序按外角在分子推定。图2 左右列横刻度不同，AuX p.1 明示编译取自原图。588 keV 的 R 复读为 0.50(6)，编译为 0.44(7)。495 keV 的 P 图读 0.15(9)，GN p.2 的误差重估约 0.61，G22 补件也提出质疑。185Au 的方法引用 N20 和 [[pal-2025-190tl]]，后者用不同装置。R034 八条线将 125/90 列作候选，输入角度保留空白。610.7 keV 的 P 误差表为 0.11、图约 0.10。

105Pd 的 EUROBALL 2019 图2 与后续 Pd25 表I 来自同一采集。1034 keV 的 R 误差前者读作 0.05，后者 1033.8 keV 列 0.06。82Kr 的 Kr21 图2 有两处影响反演的差异，698.4 keV 的 R 图读约 1.84 而补表 II 为 1.57，1317.1 keV 的 P 图读约 +0.05 而表为 −0.05。KR25 的 1651.4 keV 横误差在补图8(c)约 0.11，在补表II为 0.06。保留表列输入和逐图读数，未经事件重处理无法裁定其来源。

133Ba 的 1067.0 keV 在 D21 表1 缺门脚注，图2(a,c)可见目标峰，暂取相邻 680.4 keV，候选 930.4 keV。889.8 与其共末态。135Nd 的 R041 图6 门用于角分布。163Lu 的 LuNPA 表1 所称 P 属散射计数差比。上述不对称量须取得相应的灵敏度与约定才能转入物理 P。101Ru 的 Ru24 p.134 有三组按自旋给出的 δ，缺原始配对。125Xe 用 Xe125 作者稿和 XeX 逐线核对，保留角分布与 DCO 方法差异。范围受可读原件及可识别图点限制。

## Extracted Pages

「读图核对」记录 64 个 PDF 矢量点和 6 个初报位图点。复算程序从脚本同级清单校验原件哈希，用 PyMuPDF 1.28.2 重取矢量路径及端帽，位图按 xref 36 保留人工读出的像素坐标。图读误差为作者画出的误差棒。工作簿保留 19 处原图叠框和 10 张首轮图件。扩展原表 686 行，学位论文角比 176 行，163Lu 附表 353 行。首轮同文表列 361 行、纲图能量 373 条是定位索引。跨页重复及多级联均按能级和自旋核对。
