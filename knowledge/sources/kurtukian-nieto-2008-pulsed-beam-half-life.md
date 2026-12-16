---
type: source
title: Kurtukian-Nieto 等 2008 脉冲束下的植入–β 衰变半衰期
aliases: [脉冲束正反关联比, 195Re 首个 β 候选, 停束时间关联]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: read
title_original: A new analysis method to determine beta-decay half-lives in experiments with complex background
year: 2008
canonical_source: Kurtukian-Nieto et al., Nuclear Instruments and Methods in Physics Research A 589, 472–483 (2008)
citation_key: KurtukianNieto2008NIMA
doi: 10.1016/j.nima.2008.02.098
raw_file: raw/papers/gpt/query/20261203-li-course-decay-exposure/kurtukian-nieto-2008-complex-background.pdf
raw_sha256: 413b742ffdbcd66ae462a3f0ff66471fb145f9b25a6cd3e11fe09217f90686b0
raw_storage_status: archived-local
archive_required: true
tags: [decay, half-life, pulsed-beam, time-correlation, monte-carlo]
journal: "Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment"
volume: "589"
pages: "472--483"
authors: ["T. Kurtukian-Nieto", "J. Benlliure", "K.-H. Schmidt"]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原件或来源页的题名与出版标识相符。作者表和卷页按 Crossref DOI 记录补齐。"
---

# Kurtukian-Nieto 等 2008 脉冲束下的植入–β 衰变半衰期

## Bibliographic Record

T. Kurtukian-Nieto、J. Benlliure、K.-H. Schmidt，*Nuclear Instruments and Methods in Physics Research A* **589** (2008), 472–483，DOI `10.1016/j.nima.2008.02.098`。核读的是 arXiv `0711.0095v1` 的 21 页[本地原件](../../raw/papers/gpt/query/20261203-li-course-decay-exposure/kurtukian-nieto-2008-complex-background.pdf)，[下载清单](../../raw/papers/gpt/query/20261203-li-course-decay-exposure/manifest.json)保存取得时间及哈希。

## Scope and Reading Depth

读装置与植入定义、§5 数值方法、§5.1–5.3 率模型及灵敏度、§6 对设计的讨论。页码按 arXiv 原件。对照 [[li-zhihuan-implant-decay-exposure-20261203]] 的全候选 α 课例。这是独立的实验及分析方案。

## Summary

在有明显束流相位结构的实验中，作者模拟同一关联算法生成的正向谱和反向谱，并以谱比拟合平均寿命与 β 探测效率。原文同时给出整周期及只收束间歇 β 候选的对照。首候选的时间形状取决于信号，也取决于在真衰变之前出现的偶然候选。

## Key Results

| 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 模拟输入含 spill 序列、束内植入率、束内及束间歇的本底率，用实测与数值正反关联比拟合平均寿命和探测效率 | experimental-method | direct | §5–5.2，PDF 第 10–16 页，图 5–8 |
| ¹⁹⁵Re 全周期和只收束间歇候选分别给出半衰期 6 ± 2 s 和 6 ± 1 s，两者来自同一实验 | experimental-result | direct | §5.2，第 16 页，图 8 |
| ¹⁹⁸Ir 同单元率较高，关联窗不超过 30 s，束间歇分析给 8 ± 2 s，图 9 切片固定效率 40% | experimental-result | direct | §5.2，第 17 页，图 9 |
| 这批数据用全候选时本底涨落妨碍取寿命。首候选抑制本底和子代衰变，也会被更早的偶然候选抢占 | author-interpretation | direct | §5.2、§6，第 12、19 页 |

## Extracted Pages

第 9 页给出植入标签与同探测单元 β-like 候选。第 10–12 页定义正向及反向搜索、数值谱和每单元输入。第 13–17 页图 5–9 对比全周期与束间歇，图 7 展示不同寿命的形状须跨多个 spill 才能区分。第 17–18 页讨论统计及关联长度，第 19 页比较首候选和全候选。

## Competing Interpretations and Limitations

反向谱排除了当前植入的真子事件，仍可含更早植入的真实衰变。作者对模拟与实测都应用同样的首候选和束相位门。反向谱仅直接描述植入之前、按相同算法找到的候选；其形状可与正向偶然项不同。束间歇模式保留真实经历时间，并按 β 候选所在相位选取。

原方案在非空且近高斯的谱比上用最小二乘。第 18 页的灵敏度公式比较半衰期内的信号期望与四倍本底计数标准差，依赖其近似率和窗口。第 11 页使用的 $\Delta\chi^2=1$ 对应逐参数投影的近似区间。首候选的收益取决于束相位、本底率、探测效率、时间窗及子代问题，其他装置需要重新比较。公开全文可核验流程，未取得该实验的逐事件数据与完整模拟输入。
