---
type: source
title: "⁸²Kr 的两条近 1073 keV 跃迁与角分布多解"
aliases: ["Meyer 1983 82Kr spectroscopy", "⁸²Kr 1072.6 keV 混合比"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article-experimental
reading_depth: read
title_original: "Collective excitations of 82Kr observed by in-beam and decay spectroscopy and their characterization by the interacting boson model"
authors: ["R. A. Meyer", "J. F. Wild", "K. Eskola", "M. E. Leino", "S. Väisälä", "K. Forssten", "U. Kaup", "A. Gelberg"]
journal: "Physical Review C"
year: 1983
volume: "27"
issue: "5"
pages: "2217--2238"
doi: "10.1103/PhysRevC.27.2217"
language: en
canonical_source: "Physical Review C 27, 2217–2238 (1983)"
citation_key: "meyer_1983_82kr-collective-excitations"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 影印本首页题名、八位作者、卷期与年月，末页页码，PDF 内嵌 DOI 及馆藏清单。"
raw_file: "raw/papers/gpt/query/20261213-pado-se-gate-window-audit/sources/meyer-1983-82kr-aps.pdf"
raw_sha256: "bf927b993d22a83089c84d77256c7fc265c92a7fdc1fa47346d8c9126e074efd"
raw_size: 1027965
raw_mtime: "2026-12-12T16:51:31+00:00"
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
reaction: "80Se(4He,2n)82Kr"
reactions: ["80Se(4He,2n)82Kr"]
experiments: ["Åbo Akademi", "82Rb and 82Br decay spectroscopy"]
models: ["IBA-II"]
methods: ["angular distribution", "gamma-gamma coincidence", "decay spectroscopy"]
observables: ["multipole mixing ratio", "gamma-ray intensity", "branching ratio"]
tags: [82kr, angular-distribution, mixing-ratio, gamma-spectroscopy, octupole-correlation]
---

# ⁸²Kr 的两条近 1073 keV 跃迁与角分布多解

## Summary

Meyer 等在表 I 中把 696.86 keV 明确列为 $2171\to1474$，把 1395.14 keV 拆成 $2171\to776$ 的 35.1(2) 和 $2656\to1474$ 的 1.3(1)。因此 1395 峰的邻级贡献约占该表总 1395 计数的 3.6%，不足以解释后续实验把 2172 keV 分支比改到接近零的幅度。原文图 2(b) 还给出 697 与 698 keV 光峰的 GAMANAL 分峰，图 2(c) 给出 777 keV 门谱中的 698 与 711 keV 峰。

表 VI 的两组混合比属于 $2548\to1475$ 的 1072.6 keV 线，后来 DB2 的 1072.8 keV E2 线是另一条 $4668\to3595$ 跃迁，不能把两组解合并。2548 keV 线的 $3\to2$ 解为 $\delta=+0.8\pm0.10$ 和 $-5.7\pm2.4$，分别对应不同的取向宽度。2172 keV 态的旧衰变谱与新在束谱换算的约化跃迁几率排序仍相反，须回查共同分支、门响应和峰面积协方差。

## Bibliographic Record

R. A. Meyer 等，*Physical Review C* **27**(5), 2217–2238（1983 年 5 月）。[刊版 PDF](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/sources/meyer-1983-82kr-aps.pdf)共 22 页，1,027,965 字节，SHA-256 与[清单](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/manifest.json)一致。下文能量均用 keV。

## Scope and Reading Depth

- **Covered scope**　逐页核读 PDF 第 3、12–13 页的采集、表 I、表 VI 和脚注，并目核图 2(b,c)。回查第 1–2、4–7、9、11、16、18–22 页相关段落、表 II–V、VII、IX 及图 2、6、9–10、13、15。对照 Nino 2016 年 PDF 第 3–8、10 页的实验、表 I、图 4 与引文，2021 年主文第 2–4、6 页及刊补第 2、12 页，2026 年第 4–6、17 页。
- **Not covered**　未重建全部模型参数、逐角净峰和双峰拟合协方差，也没有完整 $\chi^2(\sigma,\delta)$ 面。原件提供了峰分离图和门谱图，但没有事件级计数，因此保留原表分支。

## Newly verified 2172-keV peak accounting

- 表 I 的 $696.86(15)$ keV 行为 $2171\to1474$，强度为 5.1（相对 776.52 keV 取 1000）。
- 表 I 的 $1395.14(3)$ keV 峰分列为 $2656\to1474$ 的 1.3(1) 和 $2171\to776$ 的 35.1(2)，合计 36.4。按该表分支计算，$B(E2;2172\to1475)/B(E2;2172\to776)=4.673$。若误把整条 1395 峰都归给 2172，得到约 4.506，变化约 3.6%。
- 图 2(b) 的 caption 明确写出 GAMANAL 对 697 和 698 keV 光峰作分峰，图 2(c) 的 777-keV 门谱同时显示 698 与 711 keV 峰。它证明 Meyer 组当时确实把邻近 697/698 keV 结构作为可分辨的峰区处理，但没有提供逐通道拟合参数或协方差。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| M83-1 | 衰变谱与在束符合支持低能级支路，另有通向 3595 的近等能线 | experimental-fact | direct | 印 2220–2221 表 II–IV、2225 表 V、2232 图 9–10 | multiple-independent | medium |
| M83-2 | 作者选择 $3\to2$，在 E2/M1 假设下保留两组宽度与混合比 | experimental-criterion | direct | 印 2220–2222、2228–2229 表 VI 注 a–d | single | medium |
| M83-3 | 作者提出 2648 起的多准粒子带与 2556 起的八极带可能混合 | author-interpretation | indirect | 印 2235–2237，§V B、图 15 | single | low |
| M83-4 | 两代采集能交叉核查跃迁位置，2172 态的分支比存在未解差异 | our-inference | direct | 印 2219 表 I、图 2、6、13，2021 年表 I 和刊补表 II | multiple-independent | medium |

### 采集与符合关系

芬兰 Åbo Akademi 用 16.0–21.3 MeV 的 $\alpha$ 束轰击丰度 99.45% 的 ⁸⁰Se，经 2n 道布居 ⁸²Kr。Ge(Li) 在 $55^\circ$ 测产额，在 $24^\circ$ 至 $90^\circ$ 间按 $\cos^2\theta$ 等距取六角，另用固定 $90^\circ$ 探测器归一。角分布用 Mylar 衬，符合用金衬，符合测量 22 h，分辨时间 40 ns，峰门配邻近本底门（印 2218–2219，§II E）。表 I–IV 来自 ⁸²Rb、⁸²Br 基态及同核异能态衰变。表 I 已合并赫尔辛基和利弗莫尔的 ⁸²Rb 基态数据。

| 表 V 的 $E_\gamma$ | 初态到末态 | 表列符合线 | 身份依据 |
|---|---|---|---|
| 1072.8(4) | $2548\to1475$ | 698、777、1475 | 表 VI 列 1072.6，与 $2547.5-1474.9$ 相符。表 II–IV 的同支为 1072.99(2)、1072.99(7)、1072.9(1) |
| 1073(1) | $4668\to3595$ | 98、183、428、584、668、675、777、1008、1044、1099 | 图 10 的上方馈线。表 VII 对这两个能级留空自旋宇称 |

### 1072.6 的两解

印 2220–2221 以偶次勒让德多项式拟合至四阶，$a_k=A_k/A_0$。表 VI 列 $100a_2=-13.7\pm7$、$100a_4=6\pm10$。作者结合产额随束能的变化限制自旋，对每组自旋同时改变初态磁子态的高斯宽度 $\sigma$ 和振幅比 $\delta$。

| $J_i\to J_f$ | $\chi^2_{\min}$ | $\sigma$ | $\delta((L+1)/L)$ | 本页换算的 E2 光子份额 |
|---|---|---|---|---|
| $2\to2$ | 16 | 未列 | 未列 | — |
| $3\to2$（原表下划线） | 14 | 1.2 | $+0.8\pm0.10$ | 39.0% |
| 同一自旋组合 | 续行留空 | 1.6 | $-5.7\pm2.4$ | 97.0% |
| $4\to2$ | 80 | 未列 | 未列 | — |

注 a、b 说明下划线标记所选自旋，$\sigma$ 是极小值处的磁子态宽度。注 c 按 $\chi^2$ 偏离最小值一个标准差给混合比误差，未列两支相对权重。$\delta^2$ 为 E2/M1 光子强度比，本页末列用 $\delta^2/(1+\delta^2)$。注 d 指多极性也依赖衰变资料。印 2222 据 $^{82\mathrm{m}}\mathrm{Br}$ 直接布居及两个 $5^-$ 母态间接馈入等提出 $3^+$，并称角分布符合偶极特征。该措辞偏向小解，缺少排除大解的定量证据。两个拟合点的 $\sigma/J_i$ 分别为 0.40 和 0.53，不能按同一取向的两个等权根计数。

## Competing Interpretations and Limitations

**低能级支路的宇称仍有争议。** [[nino-2016-82rb-82kr-angular-correlations]] 是独立的 Gammasphere ⁸²Rb 基态衰变测量。1072 门出现 698、776、1475，且未见提示异能态混入的 554、828 强线。表 I 列 $2547.38(11)\to1474.89$ 的 1072.49(8)，与 Meyer 表 II 的 1072.99(2) 相差 0.50，超出两项印刷误差。Nino 按其文献 [16] 沿用 $(3^-)$，表注 a、b 指本衰变中新见能级与跃迁，未标新角关联定旋的 c。若负宇称成立，$3^-\to2^+$ 应检验 M2/E1，表 VI 两解的 E2 份额仅适用于 Meyer 的正宇称假设。须先核对同态性与能标。[Nino 表 I、图 4 及 §IV A](../../raw/papers/gpt/query/20261209-pado-fair-se/nino-2016-82rb-osti-bnl.pdf)

**与 INGA 的独立性。** Meyer 的衰变和在束实验均独立于 TIFR 约 31 MeV 的 ⁷⁶Ge(⁹Be,3n) 采集。2026 年第 4 页明确复用 2021 年数据，另指向同批摆动及反磁转动分析。2021 与 2026 年论文中相同的 698.4 混合比和 1080.8 偏振只计一次。2021 年以 1007.6 E1 线标定 $\sigma/j=0.35$，采用 $140^\circ/90^\circ$ 互换门。旧角分布的 $\sigma$ 须按原反应和初态处理。[2021 年主文图 1–2](../../raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-82kr-critical-point.pdf)、[刊补第 2 页和表 II](../../raw/papers/gpt/query/20261210-pado-se-coincidence-provenance/rajbanshi-2021-kr82-aps-supplement.pdf)、[2026 年主文表 II、图 3 及文献 49–52](../../raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf)

**DB1、DB2。** 旧图 15 的 2648、2828、3037、3496 对应 DB1 低端。旧表 V 的 $4668\to3595$ 对应 DB2 的 $4667.7(7)\to3594.9(6)$，新表 II 指认 $9^-\to7^-$，1072.8(7) 的两组 $R_{\mathrm{DCO}}$ 为 1.09(8)、1.05(8)，$P=+0.72(25)$，支持 E2。旧文仅把 3595 列为八极带候选。旧文用未见 $3011\to2648$ 限制带混合，2026 年表 II 已报 362.4(4) 的 M1+E2 支路。旧文对 2556 的 $3^-$ 也保留 $4^+$ 备选（印 2222、2225），2026 年图 3 采用 $4^+$，将 $3011\to2556$ 的 454.8(5) 定为 E1。前者修正了缺线依据，后者使旧八极带的带头指认存疑。

## Analytical Reconstruction

**2172 态的分支冲突。** 旧图 6(a) 的 2171.65 和 2021 年图 1 的 2172 均经两支到 1475、777。旧表 I 给 696.86(15)、1395.14(3) 的相对强度 5.1(2)、35.1(2)，图 2(b) 展示 697 与 698 的双峰拟合。2021 年刊补表 II 报 696.9、1395.3 分支为 0.5(10)%、99.5(10)%。在两支均纯 E2、采用光子强度并忽略差分内转换修正时，同母态寿命约去，按 2021 年第 4 页的方向得

$$
\frac{B(E2;0^+\to2_2^+)}{B(E2;0^+\to2_1^+)}
=\frac{I_{\mathrm{low}}}{I_{\mathrm{high}}}
\left(\frac{E_{\mathrm{high}}}{E_{\mathrm{low}}}\right)^5
\approx
\begin{cases}
4.67 & \text{Meyer 1983}\\
0.162 & \text{Rajbanshi 2021}
\end{cases}
$$

2021 年报 0.2(3)，弱支与零相容。[[nino-2016-82rb-82kr-angular-correlations]] 表 I 的 696.85(7)、1395.26(7) 强度 0.176(4)、3.81(19) 给 1.487。其文献列 0.51(2)、3.51(2) 正是 Meyer 表 I 改归一后的旧值。旧图 13 横轴标倒比，2172 附近柱长约 5，表 I 算出的倒比却为 0.214。以 2450 态的 975.2(1)、1673.5(2) 两支交叉核对，按上式得 17.73，图柱约 15，方向也更接近上式。图轴标注疑点和两代原始强度比差异须分别追查。旧图 6 还列有更低的 1487.7 $0^+$，2021 年图注明确按本实验所见编号。Meyer 印 2235 倾向 IBA-II 的 SU(5) 极限，旧数据给临界点解释提供独立检验。

**下一级 698.4 的混合比。** 1072.6 馈入的 1475 态经 698.4 退激。旧表 VI 取 $\delta=2.7^{+1.0}_{-0.5}$，2021 年刊补表 II 取 $0.6(1)$。将 1474.8 与 698.4 的光子比乘 $(698.4/1474.8)^5$ 再除以 698.4 的 E2 份额，旧表 IX 的光子比 0.51(3) 给 0.0138，吻合原报 0.014(1)。2021 年刊补的 $38.0/62.0$ 给 0.0551，与 $1.9/34.6$ 相符。此处须核对混合比大小，单改相位符号无法消除差异。

## Knowledge Impact and Learning Decision

限定 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 中 2172 态的 0.2(3) 为 [[rajbanshi-2021-82kr-critical-point]] 的结果。保留两代观测及 [[rahaman-2026-82kr-negative-parity-octupole]] 对旧缺线的修正，按三组测量分别比较。

## Agent self-audit triage

- **P0，M83-4，2026-12-19。** 表 I、图 2、6、13 与新刊补表 II 已逐项对读。两代分支比冲突尚未解决，合并会改变 E(5) 判别。三组数据分别用 1474.8 门约束 696.9 分量、用 776.5 门测 1395，校正下游分支、效率、角关联和触发选择，核查 698.4 串入。
- **P0，M83-1、2。** 表 VI 的 $3^+$ 与 Nino 表 I 的 $(3^-)$ 分列，先查 2547 附近的能量标定、上馈符合及独立电磁性质，避免跨宇称移用 E2 份额。
- **P1，M83-2。** 表 V 两线均与 777 符合。先按旧表分别开 1475 与 675 门检验低、高两路，再用 1044 门复查高路，检查 1073 峰和邻窗，按角度联合拟合两成分及取向。缺原谱时无法量化表 VI 的串入或选择唯一解。新测 DB2 的偏振只约束高路。

## Extracted Pages

[[multipole-mixing-ratio]] 可用此例区分振幅比与光子份额。[[huang-2021-mo92-angular-distribution-two-solutions]] 可对照独立约束取向后再选支的条件。
