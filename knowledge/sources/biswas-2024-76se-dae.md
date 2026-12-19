---
type: source
title: "Biswas 等（2024）⁷⁶Se 的 558.8 keV 符合门与 Z(5) 临界点检验"
aliases: ["Z(5) Critical Point Symmetry in 76Se", "Biswas 2024 76Se DAE 68"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: conference-paper
reading_depth: deep-read
title_original: "Z(5) Critical Point Symmetry in 76Se"
authors: ["Rahul Biswas", "S. Rajbanshi", "Habibur Rahaman", "Sajad Ali", "Abhijit Bisoi", "G. Manna", "A. K. Singh", "S. Chakraborty", "S. Bhattacharyya", "G. Mukherjee", "S. S. Nayak", "S. Bhattacharyya", "S. Pal", "S. Basak", "Suchorita Paul", "A. Pal", "A. Deb", "W. Sheikh", "A. Karmakar", "S. Nag", "M. Prajapati", "A. Kumar", "C. Majumder"]
booktitle: "Proceedings of the DAE Symposium on Nuclear Physics"
year: 2024
volume: 68
pages: "119--120"
language: en
edition: published
canonical_source: "Rahul Biswas et al., Proceedings of the DAE Symposium on Nuclear Physics 68 (2024), 119–120."
citation_key: "biswas_2024_76se-critical-point"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "印 119 题名及 23 项署名，印 119–120 页眉卷年、会议录页脚和清单中的 INSPIRE PDF。按原刊保留两处 S. Bhattacharyya。"
raw_file: "raw/papers/gpt/query/20261211-pado-se-ordered-gate-trace/biswas-2024-se76-dae.pdf"
raw_sha256: "8e5405292261dcc3e2ff526b599c6a4a08f7958f63109f8040ff021f629a29d9"
raw_storage_status: archived-local
archive_required: true
nuclei: ["76Se"]
reaction: "natGe(alpha,x)76Se"
residual_nuclei: ["76Se"]
experiments: [VECC, K-130, INGA]
models: ["Z(5)"]
observables: ["level energies", "coincidence spectrum", "B(E2)"]
methods: [gamma-gamma-coincidence, critical-point-symmetry]
tags: [76se, critical-point-symmetry, triaxiality, e2, dae]
---

# ⁷⁶Se 的 558.8 keV 门谱能把 Z(5) 检验推进到哪一步？

## Summary

表 I 的基带能量接近 Z(5) 预言。表 II 的基带 $8\to6$ 和奇自旋 γ 带 $7\to5$ 强度列值却分别低于预言约 31% 和 52%。作者提出 **⁷⁶Se 可能具有 Z(5) 对称性**。判断的主要限制在于强度数据的出处、归一化和误差，以及图 1 新线的放置。

## Bibliographic Record

Rahul Biswas 等，*Z(5) Critical Point Symmetry in 76Se*，DAE 核物理会议录 **68**（2024），119–120。第 9、12 项均印作 S. Bhattacharyya，单位上标分别为 6,7 和 6，照录两项。[会议稿原件](../../raw/papers/gpt/query/20261211-pado-se-ordered-gate-trace/biswas-2024-se76-dae.pdf)的 754986 字节和 SHA-256 与[归档清单](../../raw/papers/gpt/query/20261211-pado-se-ordered-gate-trace/manifest.json)一致。

## Scope and Reading Depth

- **Covered scope**　通读印 119–120 两页正文、致谢及文献 [1]–[4] 的题录，核式 (1)–(2)、表 I 全部 10 项、表 II 全部 8 项，放大核图 1–2 的能级、箭头和峰标。
- **Not covered**　缺原始符合矩阵、逐门本底、寿命、分支和计算输入。未逐篇追查文末文献。另核 Henderson 等接收稿 PDF 第 7 页的三轴性适用范围。

## 实验与模型

印 119 引言记载 VECC 的 K-130 回旋加速器提供 28 MeV α 束轰击天然 Ge 靶，印 120 致谢提及 INGA。靶中具体同位素、蒸发道、探测器角组及符合窗均未列。作者以长椭球到扁椭球过渡为问题，在 $\gamma=30^\circ$ 附近取 γ 谐振子势、β 无限深势阱。式 (1) 用贝塞尔函数零点给出能量 $E=E_0+A x_{s,\nu}^2+C n_\gamma$，式 (2) 用电四极矩阵元及角动量耦合系数给出 B(E2)。$n_w$ 是模型量子数，表中 $L_{s,n_w}$ 的第二下标沿用该记号。

## Key Results

| ID | 可追溯的判断 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| Se1 | 作者提出部分能级纲图，基带画至 11772 keV 的 $20^+$。图注用红色且带星号标新线。 | experimental-fact | direct | 印 119 结果段首句至 120 图 1 | single | medium |
| Se2 | 558.8 keV 门对应图 1 约 559 keV 的 $2_1^+\to0_1^+$。图 2 蓝字标出 517.1、602.3、1160 keV，另见 656.8、772、809.6、931.5、1007.2、1029.8、1130 keV 黑字标峰。 | experimental-fact | direct | 印 120 图 1–2 及跨栏文字 | single | medium |
| Se3 | 作者称能量符合至基带 $10_{1,0}$、偶自旋 γ 带 $4_{1,2}$ 和奇自旋 γ 带 $7_{1,1}$。表 I 还列出 $6_{1,2}$ 的明显偏差。 | model-result | direct | 印 119 表 I，120 右栏首段 | single | medium |
| Se4 | 作者称 B(E2) 分别符合至 $8_{1,0}\to6_{1,0}$、$6_{1,2}\to4_{1,2}$、$7_{1,1}\to5_{1,1}$，据此提出 Z(5) 候选。 | author-interpretation | indirect | 印 120 表 II 及下段 | single | low |
| Se5 | 三条新线的能差相符，但按图示自旋会有两条要求八阶及以上多极性的跃迁。初态自旋待核。 | our-inference | indirect | 印 120 图 1 右端、图 2 蓝字 | single | medium |

**数据出处。** 作者明确将部分纲图归于本次工作，图 2 给出实测门谱。表 I、II 各有 Z(5) 与 ⁷⁶Se 两列，均无误差栏，文中没有逐项指明实验值来自本次测量还是前人资料。文献 [2] 用于 Z(5)，[2,4] 用于跃迁公式。表 II 缺单位、归一分母及实验提取过程，不能把这八项当作本次新测的绝对 B(E2)。单门峰高还受布居、分支和效率影响。

## Analytical Reconstruction

**逐线核对。** 由图 1 的整数能级差可复现图 2 的三条蓝标线。若逐字采用图右端的 $0^+$，单光子跃迁须满足 $L=J_f$，同宇称时偶数阶为电多极、奇数阶为磁多极。下表末列是据此作的条件检验。

| 图 2 峰标（keV） | 图 1 星号支路能差（keV） | 图示初末态 | 按字面所需多极性 |
|---:|---:|---|---|
| 517.1 | 3786 − 3269 = 517 | $0^+\to8^+$ | E8 |
| 602.3 | 2290 − 1688 = 602 | $0^+\to3^+$ | M3 |
| 1160 | 5565 − 4405 = 1160 | $0^+\to9^+$ | M9 |

尤其 E8、M9 对在束符合线的解释要求极高。原图没有说明这些 $0^+$ 是否为占位符。保留峰和拟议放置，待互符合、时间窗和角分布验证，避免据图认定三个新 $0^+$ 态。图 1 另有红色无星连线，三条蓝标峰只对应带星的三条。

**两表复算。** 图 1 基带的 $1330/558.8\approx2.380$、$3269/558.8\approx5.850$ 与表 I 实验列吻合，支持按首个 $2^+$ 能量归一的读法。下表把两个原表按带和初态配对。每对数依次为 Z(5) 预言和 ⁷⁶Se 实验列值，百分偏差按 $100(X_{\mathrm{Se}}/X_{\mathrm{Z}(5)}-1)$ 计算，只比较中心值。破折号表示表 II 未列该项。

| 带 | 自旋 $L$ | 表 I 能量（模型，实验） | 能量偏差 | 表 II 带内 $B(E2; L\to L-2)$（模型，实验） | 强度偏差 |
|---|---:|---|---:|---|---:|
| 基带 | 4 | 2.350，2.380 | +1.3% | 1.590，1.530 | −3.8% |
| 基带 | 6 | 3.984，4.047 | +1.6% | 2.203，1.616 | −26.6% |
| 基带 | 8 | 5.877，5.850 | −0.5% | 2.635，1.812 | −31.2% |
| 基带 | 10 | 8.021，7.690 | −4.1% | 2.967，1.159 | −60.9% |
| 偶 γ 带 | 2 | 1.837，2.175 | +18.4% | — | — |
| 偶 γ 带 | 4 | 4.420，3.624 | −18.0% | 0.736，0.780 | +6.0% |
| 偶 γ 带 | 6 | 7.063，5.324 | −24.6% | 1.031，0.646 | −37.3% |
| 奇 γ 带 | 3 | 2.597，3.020 | +16.3% | — | — |
| 奇 γ 带 | 5 | 4.634，4.453 | −3.9% | 1.235，1.497 | +21.2% |
| 奇 γ 带 | 7 | 6.869，6.140 | −10.6% | 1.851，0.894 | −51.7% |

## Competing Interpretations and Limitations

谱线能量差支持候选放置。低阶多极归属和图示初态自旋仍有冲突，角关联或偏振测量可区分重新指派和未分辨叠峰。

## Knowledge Impact and Learning Decision

[[pado-se-ordered-gate-trace-20261211-source]] 关注 ⁸⁰Se 分选，本页补足另一反应的 ⁷⁶Se 结构比较。[[henderson-2019-triaxiality-selenium76]] 的低阶不变量约束平均三轴性，仍容许 γ 软性。当前两表还难区分临界点与一般非轴对称集体谱，数据谱系待核，保留为单篇来源。

## Agent self-audit triage

- **P0 · downgraded**　Se1、Se2、Se5 的能量闭合允许这些放置，但图示初态引出 E8、M3、M9。核清原始自旋标注和逐线互门前，仅引用作者报告的新线候选。
- **P0 · blocked-needs-source**　Se3–Se4 的强度偏差延伸到作者声称符合的区间。需逐项找到寿命、分支、归一基准与协方差，才能检验 Z(5) 对强度的符合程度和独立性。
- **P1 · remains-open**　图 2 缺门宽、侧窗、净面积及弱峰误差。复核应比较替代门与本底变化下三条线的显著性，并用带间 E2 和 γ 带交错检验竞争模型。

## Extracted Pages

印刷第 119 页式 (1)–(2) 和表 I，第 120 页图 1–2 与表 II。核对归一后再和 [[henderson-2019-triaxiality-selenium76]] 比较。
