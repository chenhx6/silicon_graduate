---
type: source
title: "Kibédi 等 2022 年 E0 汇编中 ⁸²Kr 的时间单位与强度风险"
aliases: ["Kibédi Garnsworthy Wood 2022","82Kr E0 2171.7"]
created: "2026-12-19"
updated: "2026-12-20"
status: active
source_type: review
reading_depth: skimmed
title_original: "Electric monopole transitions in nuclei"
authors: ["T. Kibédi","A. B. Garnsworthy","J. L. Wood"]
journal: "Progress in Particle and Nuclear Physics"
year: 2022
volume: "123"
pages: "103930"
doi: "10.1016/j.ppnp.2021.103930"
canonical_source: "doi:10.1016/j.ppnp.2021.103930"
citation_key: kibedi_2022_electric_monopole
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "出版商 XML 的题名、三位作者、卷号与文号，Crossref 对应 DOI。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/kibedi-2022.xml"
raw_sha256: "7fe70344b9d0e01bd8f9b5d036843be4bb12ff21e0911c2f122957b6d5eee51d"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json"
manifest_sha256: fcd9b21ef716ef1a9872fd5792f4fe5b64255a1cb0c3454b6c30d1a8cfff3e73
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
observables: ["E0 strength","half-life"]
tags: ["82kr","electric-monopole","data-evaluation","lifetime"]
---

# ⁸²Kr 在 2022 年 E0 汇编中的 1.5 ns 能否采用？

## Summary

**暂停使用 2171.7 keV 行的纳秒半衰期和绝对单极强度。** 该行间接引用的 1395 keV 光子支本身已要求短得多的寿命。独立的转换电子信息仍支持 E0 分量。相对强度可按原标尺引用，并交代所用电子因子与校准。

## Bibliographic Record

T. Kibédi、A. B. Garnsworthy 与 J. L. Wood，*Progress in Particle and Nuclear Physics* **123**，103930（2022）。[出版商结构化全文](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/kibedi-2022.xml>)、[归档清单](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json>)。表列时间单位可查原 XML 中数学节点 d1e9222 之后的文本。

## Scope and Reading Depth

- Covered scope 为摘要、式 (3)–(14)、检索与不确定度方法、表 1 的 ⁸²Kr 两行和文献 [132–134]。截止说明在 d1e33706，统计方法在 d1e34075。
- Not covered 包括其他核素的全面审计、逐核输入卡、UncTools 运行文件和完整相关矩阵。当前版本为出版商 XML。定向查了该 DOI 及相邻五个 DOI 的 Crossref 更新关系，见[查询记录](<../../raw/papers/gpt/query/20261219-kr82-2172/history/manifest.json>)。本次未检出正式更正，记录覆盖有限。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| 初态，keV | 表列 $T_{1/2}$ | E2 参照，keV | $q_K^2$ | $X$ | $10^3\rho^2(E0)$ |
|---|---|---|---|---|---|
| 1487.6 | 10(3) ps | 711.1 | 0.100(11) | 0.0195(23) | $9.1^{+2.7}_{-3.0}$ |
| 2171.7 | $1.5^{+0.7}_{-0.9}$ ns | 1395.1 | 0.121(30) | 0.083(21) | 0.013(8) |

K22-T，评价数据，直接核表，multiple-dependent。文献 [132] 为 [[zemel-1985-82kr-e0]]，[133] 为 [[tuli-browne-2019-82kr-ensdf]]，2171.7 行额外引用 [134] [[brussermann-1985-82kr-coulomb]]。调查截止 2021-09-01，[[rajbanshi-2021-82kr-critical-point]] 于 2021-09-07 刊发。此行的三条引文均未直接给出表中这个纳秒半衰期。

K22-X，式 (6)、(7)、(10)、(13)。K 壳电子强度比 $q_K^2=I_K(E0)/I_K(E2)$，$X=B(E0)/B(E2)$，$B(E0)=\rho^2e^2R^4$。可先核电子比，随后用独立的 E2 率检验绝对单极强度。作者对非线性量用蒙特卡洛传播，区间按 16% 和 84% 分位给出。不同边际中心值未必对应同一组联合输入。

## 2026-12-20 citation-chain audit of the 1.5 ns row

The 2171.7-keV row in the XML table cites only references [132–134], namely Zemel 1985, Tuli–Browne 2019, and Brüssermann 1985. The cited records establish conversion-electron/E0 information, evaluated level data, or Coulomb-excitation E2 input, but none directly reports the table's `1.5 ns` half-life. The same state is listed as approximately `2 ps` in the 2005 E0 evaluation, citing Zemel 1985 and Tuli 2003.

The 2022 XML also states that its review re-evaluates reported values from raw input data, but the public article does not expose a 2171.7-keV input card, lifetime producer, or calculation worksheet. The nanosecond value therefore remains an evaluated table output with an unresolved source-to-number mapping. It is not promoted to an independent lifetime measurement.

## 2026-12-20 literal unit and neighboring-row audit

The structured Table 1 text uses `ps` for the adjacent 1487.6-keV row, written as
`10(3) ps`, and `ns` for the 2171.7-keV row, written as
`1.5^{+0.7}_{-0.9} ns`. The 2005 evaluation lists the same 2171.7-keV state as
approximately `2 ps`. The table therefore contains an explicit row-level unit difference,
while the neighboring entry remains internally consistent with its printed unit.

This rules out a blanket table-unit transcription error as the explanation for the 2022 value.
The unresolved possibilities are a state/input-card mismatch, an unpublished evaluation
calculation, or a source-to-row mapping problem.

## 2026-12-20 ANU repository access audit

The ANU institutional repository record for this review was queried through its public DSpace
API. The item metadata identifies the three authors, 2022 publication, DOI
`10.1016/j.ppnp.2021.103930` and the review abstract. Its `ORIGINAL` bundle currently lists
zero bitstreams. The API response and an access manifest are archived in
`raw/papers/gpt/query/20261219-kr82-2172/e0/anu-kibedi2022-item.json` and
`anu-kibedi2022-access-manifest.json`.

This closes one public-repository check. It shows that the institutional record does not expose
the review's input card or worksheet through a listed bitstream. It does not establish whether
the authors' internal evaluation files exist elsewhere or whether they are available on request.

## 2026-12-20 public-table internal consistency audit

The new deterministic check [`kr82_e0_internal_consistency.py`](../../system/scripts/kr82_e0_internal_consistency.py) compares the table's (X=0.083), (10^3\rho^2=0.013), 1.5 ns half-life, and two plausible photon-branch inputs. It uses the public E0 formulas and the 1395.1-keV E2 rate without introducing a new covariance model.

- (X) and (\rhoho^2) imply (B(E2)=0.1157 e^2\mathrm{fm}^4).
- 1.5 ns with a 0.873 photon branch implies (B(E2)=0.0623 e^2\mathrm{fm}^4).
- 1.5 ns with the 2021 in-beam 0.995 branch implies (B(E2)=0.0710 e^2\mathrm{fm}^4).
- Conversely, the (X,\rhoho^2)-implied (B(E2)) gives a half-life of about 808–921 ps for those two branch choices.

The public row therefore does not explain itself through a simple unit conversion or a single consistent combination of the printed (X), (\rhoho^2), half-life and branch values. The result is an internal consistency diagnostic. It does not replace the evaluation or identify the hidden input card.

## 2026-12-20 publisher PDF object audit

The archived Elsevier XML attachment metadata exposes a canonical publisher PDF object for this
review under the object key ending in
`6b3e22c79a5c13a3f797a8704b01488e/main.pdf`. A direct retrieval of that object returned HTTP
403 in the current environment, and the response was not archived as a research source. The XML
remains the usable structured source. This closes the identity of the publisher PDF object while
leaving the actual PDF, input card, and worksheet unavailable.

## 2026-12-20 evaluation algorithm contract

The public XML method section states that the review searched ENSDF and XUNDL for level,
spin-parity, half-life, branching, multipolarity and mixing-ratio inputs. Where original
intensities were available, the authors recalculated (q_K^2), (X), and (\rhoho^2) using
BrIcc conversion coefficients and E0 electronic factors. The uncertainty procedure samples
normal, split-normal, or rectangular input distributions and uses 100,000 Monte Carlo trials,
with the recommended value taken as the output mean and the quoted interval based on the 16th
and 84th percentiles.

This makes the evaluation algorithm auditable at the method level. The public XML still does
not expose the 2171.7-keV input vector, branch selection, producer output, or random seed. A
known Monte Carlo procedure therefore cannot reconstruct the isolated nanosecond row without
the row-specific inputs.

## Competing Interpretations and Limitations

[[kibedi-spear-2005-e0-evaluation]] 同一态写约 2 ps。出版商 XML 的数值和 ns 分开编码，排除了此次 OCR 将 ps 读成 ns 的解释。印刷、录入、状态匹配或计算输入问题都有待查。即便把单位换成 ps，也没有依据按千倍同步修改绝对强度列。

## Knowledge Impact and Learning Decision

[[kr82-2172-lifetime-and-e0]] 以 1395 光子单支给出保守半衰期上限，并以 1488 态作单位对照。绝对单极强度对 E2 归一敏感。同一电子实验经不同年代的汇编不增加独立测量数。

## Agent self-audit triage

- P0，K22-T。表格转录置信度高，2171.7 态的绝对数值可用性低。核清输入前，避免据此反推混合角或以极弱 E0 排除形状混合。
- P1，K22-X。相对量与原电子谱量级相容。仍须核对 2168 标定、电子转换系数、1395 光子率和共同系统项。

## Extracted Pages

表 1 用 1487.6 和紧邻的 2171.7 行联查。另核式 (10) 的 E2 分母、表头的千分量标度及 [134] 的向下跃迁方向。
