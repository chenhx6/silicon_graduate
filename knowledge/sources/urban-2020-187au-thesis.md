---
type: source
title: "Urban 2020 年博士论文中的 ¹⁸⁷Au 近峰、AFRODITE 同时门与 DCO 对照"
aliases: ["Róbert Urban 2020 187Au", "AFRODITE PR235", "Urban 187Au thesis"]
created: 2026-12-19
updated: 2026-12-20
status: active
source_type: doctoral-thesis
reading_depth: read
title_original: "In-beam gamma-ray spectroscopy of 187Au at the AFRODITE array"
authors: ["Róbert Urban"]
year: 2020
school: "Comenius University in Bratislava"
institution: "Institute of Physics, Slovak Academy of Sciences"
language: en
canonical_source: "http://sok11249.dnp.fmph.uniba.sk/sok11249/works/urban-1592979212-thesis.pdf"
citation_key: urban_2020_187au_afrodite
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "大学公开服务器归档件第 1–2 页核对作者、题名、学校、博士学位和年份，第 8、46–47 页核对 PR235。采用清单记录的原始 HTTP 地址。"
raw_file: raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf
raw_sha256: 50f732b0abdaa3a4a63ea95de9132fcd85beb2f626cf925e80596dacc525e55e
raw_storage_status: archived-local
archive_required: true
nuclei: [187Au, 188Au, 188Pt, 187Pt]
reactions: ["175Lu(16O,4n)187Au", "181Ta(12C,6n)187Au"]
reaction_channels: ["175Lu(16O,4n)187Au", "181Ta(12C,6n)187Au"]
residual_nuclei: [187Au]
experiments: ["iThemba LABS PR235", AFRODITE]
models: [PTRM, HIVAP]
methods: [gamma-gamma-coincidence, gamma-gamma-gamma-coincidence, DCO, RadWare]
observables: [transition-energy, relative-intensity, DCO-ratio]
tags: [187au, afrodite, coincidence-gates, shape-coexistence, doctoral-thesis]
---

# ¹⁸⁷Au 的 462 和 465 keV 近峰在更换符合门后如何辨认？

## Bibliographic Record

Róbert Urban，Comenius University in Bratislava 数学、物理与信息学院博士论文，Bratislava，2020 年，导师 Martin Venhart。[学位论文原件](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf)共 114 页，馆藏 LIT-002477，7109383 字节。[归档清单](../../raw/papers/gpt/query/20261209-pado-au-response/manifest.json)记录大学公开 HTTP 下载及 HTTPS 验证限制。

## Scope and Reading Depth

- Covered scope 为完整文本回读 PDF 1–114 页，并视觉重点核对第 44–79、87–105 页的实验装置、门谱、近峰、DCO、污染物、候选新带和结论。
- Not covered 包括原始事件树、最终 EFFIT 输入、逐门净峰计数、逐探测器响应和完整联合协方差。图谱以论文印刷图为直接证据，不把图上峰高转为统计量。

## Summary

400.2 keV 单门同时留下 462 和 465。再要求同一事件含 316.5，图 3.15 标出 462。换用 376.7 与 318.9 同时门，图 3.14 标出 465。两种门各选中一条竞争路径。论文给出级联证据，未报告这对近峰各自的偏振、DCO 或门内混入比例。

## Method and Design Logic

PR235 要寻找与侵入态相连的转动带。2014 年 11 月第一个实验周末用 77 MeV ¹⁶O + ¹⁷⁵Lu、4n 道，其后两个周末用 89 MeV ¹²C + ¹⁸¹Ta、6n 道。第 104 页结论只提 Ta，运行范围依第 46–47 页表 2.2，图 3.10–3.15 未给两反应各自的权重。HIVAP 估计促使实验省去反冲衰变标记，实际有强 ¹⁸⁸Au 混入，金 X 射线门难分同位素（第 47、55、79 页）。

8 台 Clover 分居 135°、90°，6 台 LEPS 分居 45°、90°。采集要求至少两个 Ge 晶体符合，在线否决 BGO 符合。离线用 0–20 ns 瞬发窗减 60–80 ns 随机窗。ESCL8R 分析对称 γ–γ 矩阵，LEVIT8R 用 Clover γ–γ–γ 立方体检查双门。作者估计双门谱计数率约降三个数量级，弱峰漏检和残留偶然符合均需考虑（第 47–54、73–74 页）。

## Key Results

| ID | 原件报告，能量单位为 keV | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| U20-1 | 带 2 的 815.9、15/2⁻ 态经 462.01(4) 到带 1 的 13/2⁻，或经 318.93(4) 到带 2 的 11/2⁻。相对光子强度分别为 43(3)、28(2)。 | experimental-fact | direct | 第 56–59、66 页图 3.1、表 3.1 | single | high |
| U20-2 | 带 3 的同一 21/2⁺ 态经 316.50(5) 到 17/2⁺，或经 464.68(6) 到带 2 的 19/2⁻，强度分别为 38(2)、24(2)。带 3 的 400.15(4) 从上方喂入该母态。 | experimental-fact | direct | 第 57、59 页图 3.1、表 3.1 | single | high |
| U20-3 | 带 4 另有 4225.4 态发出的 463.04(8)，41/2⁻→39/2⁻。508.8 门与 567.0 门都标出 463，638.6 门选取侧馈点上方。 | experimental-fact | direct | 第 60、62–65 页表 3.1、图 3.3–3.5、3.7 | single | high |
| U20-4 | 带 1 已知 E2 强线给出约 $0.9\pm0.1$ 的经验 DCO 参照，高端四行列 1.10、1.11、1.63、1.98。作者讨论侧馈、污染和换门。 | experimental-criterion | direct | 第 77–78 页表 3.2–3.3、式 (3.2) | single | medium |
| U20-5 | 作者依据粒子–三轴转子模型（PTRM）和奇质量金同位素系统学寻找新带。预期的 657 线及 104、306 伴随关系未获支持，作者保留污染或未布居的可能。 | author-interpretation | direct | 第 44、72、75–76 页图 3.17、3.22–3.23 | single | medium |
| U20-6 | HIVAP 预估 4n、6n 分别占优，最强带电粒子蒸发污染道约弱三倍，裂变份额低于 10%。此预测未限制相邻中子蒸发道的实际谱峰。 | model-result | contextual | 第 47 页表 2.2 前段，对照第 79 页 | single | medium |

U20-1 至 U20-3 的高置信限于表列和谱图标识。强度以带 1 的 413.79(4) 为 100(4)，来自 RadWare 纲图分析，表列内转换系数也依赖指认。图 3.1 和表 3.1 共用 PR235，采用了文献 [6、7] 的既有纲图信息。1989 年 Bourgeois 带 4、结构 8 分别对应这里的带 3、带 4，依据为正宇称级联及 2670 附近的 31/2⁻ 异能态与 509 支路。

## Key Evidence and Reasoning Chain

| 门条件，单位 keV | 直接图证 | 按图 3.1、表 3.1 推断 |
|---|---|---|
| 416.8 或 400.2，各开单门 | 第 68 页图 3.10、3.11 各标 462、465，邻近另标 470 + 472。 | 464.68→416.79→462.01 可以连续发生，417 门两侧都可有峰。400 门位于两条路径上游。 |
| 376.7 ∩ 318.9 | 第 70 页图 3.14 标 465、417、400、565。 | 选中 815.9→497.0→120.3，排斥同母态的直接 462 支路，仍可接受上游 465。 |
| 316.5 ∩ 400.2 | 第 70 页图 3.15 标 462、565、319、377。 | 选中 316.50 后可经 564.83 到 815.9，排斥与 316.50 竞争的 464.68。 |
| 471.8 单门及 469.9 ∩ 471.8 | 第 69 页图 3.12 标 470，第 71 页图 3.16 同时门标 462、465。 | 469.85 与 471.77 可顺次发生。两门都在分支点上方，同时门也可保留两条近峰。 |

图 3.14–3.16 中的加号表示同时满足两门，区别于独立单门谱相加。表中“排斥”指理想真符合路径。图上未标出另一分量，缺少峰窗、侧窗净计数和响应，无法给出泄漏上限。

## Analytical Reconstruction

- **能量闭合。** 两峰相距 2.67 keV。由表 3.1，$462.01+233.68=695.69$，$318.93+376.70=695.63$ keV。上游 $316.50+564.83=881.33$，$464.68+416.79=881.47$ keV。第 59 页 21/2⁺ 母态印作 1697.7，按 2097.3−400.15 和 1380.7+316.50 分别得 1697.15、1697.20 keV。图 3.1 标 1697。保留印数和差值，暂按自旋与支路识别该态。
- **上游双门。** 表 3.1 的 471.77 行把初态列作 2659.0 keV。按 3038.9−469.85 和 2097.3+471.77 分别得 2569.05、2569.07 keV，均与图 3.1 的 2569 一致。第 69、71 页门谱也支持级联。复用时保留表文异读，避免将 2659.0 直接用于能级拟合。
- **角比回代。** 第 37、77–78 页式 (2.7)、(3.2) 用 135° 为环 1、90° 为环 2，$R_{\mathrm{DCO}}=A_1\epsilon_2/(A_2\epsilon_1)$。以表 3.3 峰面积和效率逐行计算，233.7 得 0.9300，760.1 得 1.6286，前八行舍入至两位均重现。777.4 得 1.9725，表列 1.98。按所印输入各放宽末位半单位，范围约 1.9652–1.9798，舍入可解释此差异。
- **标定复核。** 第 77 页图 3.24 的环 2 截图提示 100 次迭代后未收敛，$\chi^2/\mathrm{ndf}=7.165$，其中 $D,E,F$ 为 4.499、−0.733、0.017，表 3.2 最终值为 4.501、−0.725、0.022。按第 53 页式 (2.13) 取自然对数并代入表 3.2，704.5、760.1 的环 2 效率约为 116.47、110.11，表 3.3 为 120.75、114.19。另七行两环各与表值相差小于 0.02。截图与最终表的拟合版本关系待查，沿用表 3.3 原值回代。

## Competing Interpretations and Limitations

- **近峰反例（本页推断）。** 第 87–88 页图 3.33、表 3.6 的 ¹⁸⁸Pt 有 417.19(9)→464.3(2) 级联。与 ¹⁸⁷Au 的 416.79、464.68 分别相差 0.40、0.38 keV，两步和为 881.49 与 881.47 keV。若 416.8 门接收该支，能量闭合本身难以区分。可查同路径下游 598.0、513.62 和 405.50 是否伴随，实际混入量待原谱核验。第 92 页表 3.7 的 ¹⁸⁷Pt 也列 463.0(1)、465.5(1)，仅凭能量相近不能指派到上述门内。
- **历史范围。** 第 97 页图 3.40 转引 Sensharma 等 [62]，其中带 3 是旋称伙伴候选。第 100–105 页图 3.47 的 404.5 ∩ 265.3 门可容纳 ¹⁸⁸Pt 的 405.50、265.70 级联。Urban 对该新带的结论止于 PR235 未能确认，仍允许 ¹⁸⁷Au 存在相近跃迁。此质疑与已列入表 3.1 的 462.01 分属不同证据。

## 2026-12-20 Full-thesis continuation

全文实验章节明确写出，PR235 的污染在数据采集完成后才充分发现，缩短 coincidence window、使用 γγγ 立方体和金 X 射线门只能部分降低污染，无法完全移除。作者最终因此没有把新的 intruder-band transitions 加入 187Au level scheme，并指出 188Pt、188Au、187Pt、185Ir 和 181Ta 均在数据中出现。

作者还说明，双门谱计数下降约三个数量级但路径选择性提高。DCO 参照表中的高能 E2 行出现明显离散，峰面积污染被列为可能原因。对新带的 404.5、265.3、412.3 和 548.6 keV 路径，作者逐一比较 188Pt 的 265.7、405.5、513.6、583.8、411.6、523.5 和 548.6 keV 旁路，最后不能确认新带属于 187Au。

这些是作者直接报告的实验限制。它们支持当前近峰门身份审计的污染边界，不提供 188Pt 泄漏比例，也不替代逐事件响应和联合拟合输入。

## Knowledge Impact and Learning Decision

2026-12-19，supports / limits，source-only。AUGP-3 的共同母态判断得到两组互补门和上游双门对照支持。新增 ¹⁸⁸Pt 双重能量重叠及带 1 标定限制。PR235 可检验路径，其他阵列的合谱权重、翼窗混入和混合比分支仍须由各自的逐门数据确定。

## Agent self-audit triage

- **P0（U20-1、U20-2，resolved）** 核过图 3.10–3.16 的坐标、门标和图注，限定为谱图标识与理想路径。把同时门当合谱或将未标峰当零会误定峰纯度。
- **P0（U20-4，resolved）** 第 37–38 页给方法定义，第 77–78 页只列表 3.3 带 1 控制线。用其经验值替代 462 的 DCO 或偏振会虚构混合比约束。
- **P1（remains-open）** 第 66 页写 564.3、17/2⁻，图 3.1、表 3.1 支持 564.83(5)、17/2⁺。同页约 127 keV 未见支路按 815.9−688.7 应从带 2 到带 1，正文带号反置。保留为待证，精确能级、¹⁸⁸Pt 泄漏与效率差异需原始纲图、分门谱和最终 EFFIT 文件。

## Extracted Pages

[图 3.1](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf#page=57) · [表 3.1](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf#page=59) · [单门](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf#page=68) · [同时门](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf#page=70) · [带 1 控制表](../../raw/papers/gpt/query/20261209-pado-au-response/urban-2020-au187-afrodite-thesis.pdf#page=78)

## 2026-12-20 Full PR235 contamination continuation

本轮回读 PDF pp.46–50、55–79 和 87–105 的实验合同、门谱、DCO、污染物章节和结论。PR235 使用 `175Lu(16O,4n)` 77 MeV 与 `181Ta(12C,6n)` 89 MeV 两条反应链，AFRODITE 配备 8 台 Clover 与 6 台 LEPS。采集写入至少两个 Ge 晶体符合的事件，BGO 符合事件在线丢弃。离线 prompt 窗为 0–20 ns，random 窗为 60–80 ns。

作者明确记录 188Au、188Pt、187Pt、185Ir 和 181Ta 污染。污染在采集完成后才充分暴露，缩短符合窗和 γγγ 立方体只能部分降低，不能完全去除。论文还说明双门谱计数下降约三个数量级，能提高路径选择性，但不能由图上峰存在或缺失得到污染分数。

对 462/465 keV 近峰，Urban 的直接线路是 187Au 462.01 keV 由 316.50/400.15 路径选择，187Au 464.68 keV 由 376.70/318.93 路径选择。独立的 188Pt 417.19→464.3 路径与 187Au 416.79/464.68 能量高度接近。DCO 参照表中高端 E2 行出现明显离散，论文将污染和峰面积拟合作为可能原因之一。

该续读加强了 `au187-462-gate-test` 的门纯度边界，但没有给出 188Pt 泄漏比例、原始事件立方体、门宽、侧窗净计数或共享峰形协方差。审计回执为 [`20261220-187au-urban-pr235-contamination-audit.json`](../../outputs/l4/20261220-187au-urban-pr235-contamination-audit.json)。
