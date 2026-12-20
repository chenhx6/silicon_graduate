---
type: source
title: "Hoppes 等 1987 年 ⁸²Rb 的相对光子发射率和 698 keV 峰区"
aliases: ["1987Ho06","NBS 82Rb 698.3 keV"]
created: "2026-12-19"
updated: "2026-12-20"
status: active
source_type: journal-article
reading_depth: skimmed
title_original: "National Bureau of Standards decay-scheme investigations of strontium-82-rubidium-82"
authors: ["Dale D. Hoppes","Bert M. Coursey","Francis J. Schima","Dongliang Yang"]
journal: "International Journal of Radiation Applications and Instrumentation. Part A. Applied Radiation and Isotopes"
year: 1987
volume: "38"
issue: "3"
pages: "195–203"
doi: "10.1016/0883-2889(87)90088-8"
canonical_source: "doi:10.1016/0883-2889(87)90088-8"
citation_key: hoppes_1987_82rb_emission
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原刊首页及 Elsevier XML 核对美国 NBS 工作的题名、作者、卷页和 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/hoppes.xml"
raw_sha256: "0ebad2fa046d9a8e847bc7c6a353885195c45f5ed17a978219963302a66a7652"
first_page_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/hoppes.pdf"
first_page_sha256: "5c21e477b61fa303b234c0e3db2f3f2c3da51fdec6e94a3478b30bc54ae44d24"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json"
manifest_sha256: c3c33d76b4117b17c91f2c30b1c38087a064f93566b7012e26e2252f101e9af2
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr","82Rb","82Sr"]
methods: ["gamma spectroscopy","source calibration"]
observables: ["gamma-ray intensity","energy resolution"]
tags: ["82rb","82kr","germanium","doublet","source-calibration"]
---

# 旧测量的 698.3 keV 一行涵盖了什么？

## Summary

NBS 测得的 698.3 keV 邻域值得追溯到原峰拟合。若表 6 的单行收进 696.85 和 698.32 两个全能峰，结合 ⁸²Br 基态衰变的控制比，剩余面积接近 Meyer 的弱支。若有独立杂峰、峰尾截断或 1475 标尺偏移，推算会改变。**该行的峰区定义仍待核，不能用它给三组分歧的强度加权。**

## Bibliographic Record

D. D. Hoppes 等，*Applied Radiation and Isotopes* **38**，195–203（1987）。[出版商首页](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/hoppes.pdf>)、[出版商 OCR 正文](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/hoppes.xml>)和[来源清单](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json>)。

## Scope and Reading Depth

- Covered scope 为摘要、两种几何、表 3、§3.1 与表 5–6、结论。电子学参数和弱线标度仅按可辨内容使用。
- Not covered 包括表 6 的原刊页影像、1985 年各条单谱及 698 keV 区域的峰拟合记录。出版商 OCR 丢失表 6 的十次幂指数。下表以 L. Pibida 的 *Summary of Gamma-ray Spectrometry Measurements* 第 4 页 NIST1987 列的[索引文字数值转录](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/pibida-transcription.json>)补核，档内保留原链接和取得范围。该转录与原论文为同一组数值。幻灯原件仍缺，以下计算须保留条件。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


**H87-1，experimental-fact，direct，single。** 原刊第 195 页摘要给 776 keV 发射概率 0.149(4)。作者综合八种测量条件，同时指出液闪和湮没辐射谱两类正电子测量有超出所报误差的差异。这个绝对概率在同一初态的光子比中消去。

**H87-2，experimental-criterion。** 表 3 与 §3.1 给出安瓿源距 26.6 cm，1983、1985 年 776 keV 分辨率依次约 1.83、1.48 keV。表 6 的 698.3 和 1704 只用 1985 年数据，其他列值结合两年。文中对 511 和 514 的重叠说明了专门的峰形处理。现有文字不足以确认相同步骤是否用于 697 和 698。

**H87-3，synthesis，multiple-dependent。** 表 6 的能量、尾数和百分误差与后述 NIST 列逐项相符。按 $I_{776.5}=100$ 重标度如下，表内误差百分数为相对值。

| 能量，keV | 698.3 | 710.6 | 776.5 | 1395.2 | 1474.8 | 1704 |
|---|---|---|---|---|---|---|
| 相对光子率 | 1.54 | 0.470 | 100 | 3.52 | 0.601 | 0.330 |
| 所报误差，% | 1.2 | 4.5 | 0.72 | 0.82 | 2.3 | 3.5 |

## Analytical Reconstruction

记 698.3 行为 $A$，1474.8 行为 $G$，1395.2 行为 $H$。令 $r$ 为 1475 态的 698/1475 光子比。若两条近峰均完整计入、相对响应相同，且无其他贡献，则 $I_{697}=A-rG$。取 [[krane-2011-82br-summing]] 表 2 的 $r=34.0/19.6$，得到 0.4974。以 Nino 的峰能换算得 $R=(A-rG)(1395.26/696.85)^5/H=4.548$，矩形误差端点为 3.940–5.153。独立调节各边际误差只是灵敏度检查。若 698.3 单行只含 698，所需 $r=2.562$，远高于该对照。

允许弱支按比例 $p$ 计入并加上净偏移 $C$，则 $A=rG+pI_{697}+C$。即使 $p=1$，若采用 Nino 或 INGA 中心分支，分别需 $C=0.335$ 或 0.480。另一项反证是 710.6 行 0.470 高于 Meyer 的 0.38(2) 及 Nino 的 0.358(8)。用 1475 一行作锚时，还须查 698 加 777 的同晶求和。现有数据不足以分解 $p$ 与 $C$。

## Method lineage check

[[schima-hoppes-1979-peak-area-method]] 记录了 Hoppes 所引 CONF-780421 方法论文的在线峰面积评估谱系。它确认方法来源，但没有给出本次 697–698 keV 处理的实际积分窗、双峰拟合参数或协方差。

NBS 目录条目的方法摘要进一步说明，该方法使用二阶差分寻峰、线性本底校正、近高斯区的归一高斯拟合，并根据拟合峰位和宽度定义一致求和窗。这提高了方法链的可解释性，但仍然不能把该通用方法步骤转成 Hoppes 1985 年 697–698 keV 峰区的实际处理记录。

## Independent evaluation check

[[lnhb-2015-rb82-evaluation]] independently places Hoppes `1.54(2)` in the 698.37 keV column and leaves 696.86 keV blank. Its `(o)` footnote only records exclusion from the statistical adoption and does not disclose the peak-area reason. This fixes the evaluation-table identity while leaving the 1985 peak integration unresolved. [[pibida-2009-sr82-half-life]] confirms the NIST 776.517 keV monitoring route, but contains no 697/698 keV table or peak fit.

## 2026-12-20 XML and NIST transcription audit

The archived publisher XML is a full-text OCR response for the Hoppes article. Its manifest records the article-level XML, the one-page publisher PDF, and the separate NIST transcription with their individual hashes and access boundaries. The NIST PDF itself was not obtained. See the [archive manifest](../../raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json) and the [manual transcription](../../raw/papers/gpt/query/20261219-kr82-2172/decay/pibida-transcription.json).

The XML gives four directly relevant statements.

1. Pulses were normally sorted into 8192 channels. For isolated peaks, the analysis used simple summing over a defined peak region after continuum-background subtraction.
2. Table 6 is titled “Relative probabilities of gamma rays following the decay of 82Rb” and lists `698.3`, `710.6`, `776.5`, `1395.2`, `1474.8` and `1704 keV`. The OCR loses the powers of ten, while the NIST transcription restores the numerical column as `0.0154`, `0.0047`, `1.000`, `0.0352`, `0.00601` and `0.0033` on the `776.5 keV = 1` scale.
3. The XML states that the listed values are the simple mean of the 1983 and 1985 series, except for the `698.3` and `1704 keV` transitions, for which only the more precise 1985 data were used. It also says that weaker and higher-energy gamma rays were not measured.
4. The special component-fit procedure described immediately afterward was developed for the `514.009 keV` 85Sr line and the positron-annihilation peak. It used background-corrected reference spectra, channel shifts and a nonlinear fit. The XML does not say that this procedure was applied to the 696.9–698.3 keV region.

The NIST transcription reproduces the Table 6 numerical column and explicitly labels itself as a manual transcription of indexed text. It is not a digitized spectrum, an image of Table 6, or an original Hoppes file. It therefore confirms the rate and its quoted uncertainty, while leaving the local peak shape and integration boundary unknown.

### What the XML supports

| Evidence | Supports | Does not establish |
|---|---|---|
| Table 6 `698.3` row | Hoppes published one relative-emission-rate entry under the 698.3 keV label, with the 1985 series supplying the value used in Table 6 | Whether the counted area came only from a resolved 698.3 peak or from a window containing a nearby 696.9 keV contribution |
| “Isolated peaks” summing sentence | The general area procedure for peaks treated as isolated after background subtraction | That the 696.9–698.3 keV region satisfied the isolated-peak condition |
| 1985 resolution of 1.48 keV at 776 keV | A nearby pair separated by about 1.5 keV could be only marginally separated under a similar detector response. This is a conditional resolution comparison | The actual 698 keV FWHM, centroid, peak-window limits or doublet fit |
| Missing 696.9 keV row | No separate 696.9 entry appears in the Table 6 OCR or the NIST numerical transcription | Whether the branch was merged into the 698.3 area, omitted as too weak, or excluded by a different selection rule |

### Judgement on the merge or split question

The local original-material chain supports the statement that Hoppes reported a single `698.3 keV` Table 6 rate. It does not support a resolved 696.9/698.3 doublet, because no local raw spectrum, peak centroid, integration window, two-component fit, or covariance is available. It also does not prove that the reported area excluded 696.9 keV. The admissible interpretations remain a 698.3-only area, a combined or partially contaminated window, and an omitted weak 696.9 branch. The XML method paragraph cannot select among them.

The previous residual-area reconstruction therefore remains conditional. The XML strengthens the method and version provenance, but it does not change the numerical residual or justify reweighting Meyer, Nino or Rajbanshi from the Hoppes row alone.

## 2026-12-20 full-text recovery recheck

按 DOI `10.1016/0883-2889(87)90088-8` 重新尝试出版社全文获取。合法获取到题录/元数据响应，ScienceDirect PDF 端点返回 HTTP 403，未取得完整刊版、Table 6 原始页影像、697–698 keV 通道谱或峰拟合协方差。实际响应和 SHA-256 保存在 `raw/papers/gpt/query/20261220-kr82-hoppes-full/manifest.json`。NBS 报告号 PB89-161558 的目录记录只确认作品身份和 NBS 报告存在，不能替代原始表格。

因此本页继续只使用已归档的出版商 XML、首页影印和独立评价转录，并明确保留 698.3 行的峰区定义缺口。

## 2026-12-20 NBS report-lineage audit

本地的 `NBS-SP626.pdf` 是 Ge 效率校准汇编，记录一般性的发射概率和效率不确定度，
没有 ⁸²Rb 的 698.3 keV 局部谱、Hoppes 表 6 原始影像或 1985 年通道数据。

`NBS-SP305-Suppl12-1980.pdf` 在目录第 189 页（印刷第 177 页）只登记了
Schima、Hoppes 和 Hirshfeld 的 CONF-780421 会议论文
*An accurate on-line method for the evaluation of peak areas in pulse-height-analyzer data*。
该文件没有会议论文正文、峰面积算法参数、697–698 keV 实例或协方差。

因此 NBS 资料链目前只能支持 Hoppes 的方法谱系和标尺背景。它没有增加 698.3 行的
峰区组成证据，也没有改变本页对 696.9/698.3 分峰问题的 `metadata-only` 实验边界。

## Knowledge Impact and Learning Decision

对 [[kr82-critical-point-antimagnetic-rotation-and-wobbling]] 的 KR82-0PLUS，优先复查原谱的总面积、重心和宽度。完整合峰假设的重心约 697.85 keV，若沿用 776 处的宽度并取同宽高斯，两峰合成方差对应的高斯宽度约 2.19 keV。此为二阶矩等效值，实际非高斯峰的半高全宽须另测。表头的 698.3 可能只是线名。若确认它是实测重心且远离预言，则反驳完整合峰解释。

## Agent self-audit triage

- P0，H87-3。XML 确认表 6 的 `698.3` 是单独列出的相对发射率，并确认孤立峰的一般求和方法。它仍未给出 696.9–698.3 keV 的局部峰区、分峰参数或原始图像，因此不能判断该行是否包含 697 keV。取得原刊表格影像、1985 年通道谱或积分记录后，仍需核查局部标定、本底和峰形。保留模型所需的额外面积，不据此修订 [[nino-2016-82rb-82kr-angular-correlations]] 或 [[meyer-1983-82kr-spectroscopy]] 的表值。
- P1，H87-1、2。绝对标尺来自原刊摘要，置信度高。分辨率向 697 的移用为条件假设。与 [[judge-1987-82rb-normalization]] 的比较限于 776 标尺。

## Extracted Pages

在出版商文字中查 §3.1、Table 6 和其后关于 1983 与 1985 两组的说明。复算见[峰区检验](../../system/scripts/kr82_peak_balance.py)及[数值记录](../../outputs/l4/20261219-kr82-peak-balance.json)。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
