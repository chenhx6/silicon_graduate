---
type: source
title: "Krane 2011 年 ⁸²Br 与 ⁸⁰Br 衰变的变距离求和检验"
aliases: ["Krane 2011 82gBr","2011Kr06"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: journal-article
reading_depth: read
title_original: "γ-ray spectroscopy in the decays of 80mBr and 82gBr"
authors: ["K. S. Krane"]
journal: "Applied Radiation and Isotopes"
year: 2011
volume: "69"
issue: "1"
pages: "201–204"
doi: "10.1016/j.apradiso.2010.07.024"
canonical_source: "doi:10.1016/j.apradiso.2010.07.024"
citation_key: krane_2011_82br_summing
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "出版商提供的第 201 页及结构化 XML 核对题名、作者、期卷、页码和 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/krane.xml"
raw_sha256: fe562dddaf204104fa9dfb6b650abbc022da53fc8413f231570d283104568ab6
first_page_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/krane.pdf"
first_page_sha256: "86df9d343b8ead1a4e20646c7ac989f999547768a4998713245cdc4b01bf6738"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json"
manifest_sha256: c3c33d76b4117b17c91f2c30b1c38087a064f93566b7012e26e2252f101e9af2
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Br","82Kr","80Br","80Kr","80Se"]
methods: ["gamma spectroscopy","true coincidence summing"]
observables: ["gamma-ray intensity","beta feeding"]
tags: ["82br","82kr","80se","coincidence-summing","upper-limit"]
---

# ⁸²Br 基态衰变的 1395 keV 峰里有多少真跃迁？

## Summary

Krane 在多种源距下检查同一组谱线，发现 1395.2 keV 峰至少 80% 来自求和。校正后该线相对强度仅给出 **小于 0.003**，以 776.5 keV 为 100。作者因此质疑 ⁸²Br 基态向 2171.7 keV 态的直接 β 馈入。这项测量同时为 ⁸²Kr 的 1475 keV 态提供了另一种布居下的两支光子比。

## Bibliographic Record

K. S. Krane，*Applied Radiation and Isotopes* **69**，201–204（2011）。[出版商正文与结构化表格](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/krane.xml>)、[期刊首页](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/krane.pdf>)及[清单](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json>)。各表的 Present 和 Previous 按列头辨认。

## Scope and Reading Depth

- Covered scope 为正文第 1–4 节、表 1–4、图 1–3 图注，以及 [[tuli-browne-2019-82kr-ensdf]] 的 35.282 h 数据集第 1–4 页。
- Not covered 包括第 202–204 页原貌、图中逐道计数及各距离的效率曲线。PDF 仅含首页，表值来自出版商 XML。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| ID | 直接记录与定位 | 证据性质 |
|---|---|---|
| K11-G | §2，样品 2 冷却过夜，源距 25、20、15、10、7.5 cm，每档约 36 h。Ge 探测器在 1332 keV 处分辨率 1.68 keV。各档伴随放射性衰减，死时间由 17% 至 3%。 | experimental-criterion，单次实验内的几何干预 |
| K11-S | 表 2、§3，1173.4、1395.2、1871.8 keV 处的求和贡献依次约 40%、至少 80%、约 70%。1395.2 的旧列为 0.014(2)，本测量给上限 0.003。214.8 的强度小于 0.004。 | experimental-fact，作者校正，直接 |
| K11-R | 表 2，698.361(10)、1474.895(10) keV 的强度分别为 34.0(3)、19.6(2)，619.105(10) 为 52.3(5)。表 4 对 2171.7 态的直接 β 馈入给出小于 0.006%，$\log ft>10.4$。 | experimental-fact，强度与由平衡导出的限值分列 |
| K11-Se | 表 1、3，⁸⁰Br 衰变中 783.06、1449.35 两线相对 616.848 取 100 分别小于 0.007、0.002。由此给到 ⁸⁰Se 的 1449.35 态馈入小于 0.0006%，$\log ft>7.3$。 | experimental-fact，涉及表 3 所取的两个子核基态份额 |

§4 作者判断原先提出的五级禁戒馈入很可能不存在。该判断针对 35.28 h 的母态。另一条 182.842(40) keV 线对 776.5 的比例随时间稳定，但跨实验的同线身份仍存疑。这说明相同半衰期可以定位母核，安放到具体能级还需要符合证据。

## Analytical Reconstruction

由 K11-R 得 $r=I_{698}/I_{1475}=1.7347$。将两强度分别移动一个所报误差，端点为 1.7020 和 1.7680。[[tuli-browne-2019-82kr-ensdf]] 所列强度复用了这次测量。

按表 2 的初末态，619.105 馈入 1474.9，经过 698.361 才到 776.5。首尾光子在同晶体相加，中间光子未向该晶体贡献可辨能量时，$619.105+776.511=1395.616$ keV，距候选峰约 0.42 keV。该路径可用第三台探测器的 698 门检验。[[nino-2016-82rb-82kr-angular-correlations]] 表 I 的 619 线在同样以 776 为 100 的尺度上仅为 0.0103(8)，还需另查 696.85 与 698.32 的求和。直接使用 80% 去校正 ⁸²Rb 会混淆布居和几何。

## 2026-12-20 source-distance response boundary

Krane's direct summing test varied the source-to-detector distance over 25, 20, 15, 10,
and 7.5 cm, with approximately 36 h at each distance. The 1395.2-keV peak changed by at
least 80% as a summing contribution, while the corrected photon intensity was only
`<0.003` on the 776.5-keV = 100 scale. The 698.361/1474.895 control ratio was
34.0(3)/19.6(2), giving 1.7347 with printed marginal sensitivity endpoints 1.7020–1.7680.

This is a direct response-layer counterexample for a 1395-keV peak. It does not provide a
universal correction factor for Goswamy, Hoppes, Meyer, Nino or the 2021 INGA data. Source
distance, detector geometry, cascade population, angular correlation, total/full-energy
efficiency and gate topology differ between those experiments. The Krane result should
therefore enter the 82Kr forward model as a geometry-specific response control, not as a
fixed subtraction.

## Knowledge Impact and Learning Decision

本实验的 698/1475 可作为 [[hoppes-1987-82rb-photon-window]] 的控制量。[[hamdy-1975-rb-thesis]] 所涉 ⁸⁰Br 的弱线须先对齐强度参照，再同 K11-Se 比较。关于跨源距的定量预言，应使用 [[in-beam-true-coincidence-summing-tcs-correction]] 的峰效率和总效率区分。

## Agent self-audit triage

- P0，K11-S、R。表列限号与求和说明互相支持，转录置信度高。强度比跨实验使用依赖效率、峰尾和求和响应，置信度中等。核谱前需检查源距扫描及 698 门。
- P1，K11-Se。先区分相对光子上限和绝对 β 馈入上限。§4 的基态馈入输入来自旧评价，相同假设下的比较存在相关性。

## Extracted Pages

原件 XML 的表 2 和表 4 可按 1395.2 和 2171.67 定位。§3 求和段给出原因，§4 给出作者结论。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
