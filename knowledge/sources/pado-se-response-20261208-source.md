---
type: source
title: "⁸⁰Se 单点 P–ADO 的同门响应、级联见证和归一化检验"
title_original: "⁸⁰Se 单线 P–ADO 实验响应核查"
aliases: [Se 812.8 下游门, PADO Se 同门响应]
created: 2026-12-08
updated: 2026-12-08
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: skimmed
year: 2026
canonical_source: "Wiki ⁸⁰Se P–ADO evidence audit, 2026-12-08"
raw_file: "raw/papers/gpt/query/20261208-pado-se-response/manifest.json"
raw_sha256: "f39dffb6cac24489b2deab101d8d88e91b55d7a6d0c718a9a34a89fd605db5ae"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-solution-20261208-source, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, coincidence-gating, angular-acceptance, clover-polarimetry]
---

# ⁸⁰Se 单点 P–ADO 的同门响应、级联见证和归一化检验

## Bibliographic Record

2026 年 12 月 8 日 Wiki 实验响应核查。直接实验源为 Biswas 等，*Phys. Lett. B* 881, 140929，及 Rahaman 等，*Phys. Rev. C* 113, 014309。独立级联实验为 Ramayya 等，*Phys. Rev.* 157, 1015–1022。各出版底本、SI、评价来源及 DOI 见下列归档清单。本条为本地证据核查单元，没有对应的出版条目或 BibTeX 键。

## Scope and Reading Depth

核对 Biswas 等主文 PDF 2–4、7 和 SI PDF 2–5、13、16–17 的实验响应与对照行。同批 ⁸²Kr 读束靶、标定原式和与本题相关的表。独立 ⁸⁰Br 衰变读正反门和角关联系数，核对 ENSDF 关于级联、候选污染峰及来源脚注。逐原件定位及证据身份在[支线核查](../../raw/writing/pado/20261201-research/continuation/response/README.md)，直接来源和文件哈希在[归档清单](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)。

## Summary

Se 的全角轴符合门保留方向选择。812.8 keV 给出独立的纯级联物理见证和两个响应反证。783.5 keV 在冻结名义响应中的幅比精度约 11%，同门实验响应仍有缺件。

## Key Results

| ID | 核验结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PSR-1 | Se 的 $R_\theta$ 是待测 $157^\circ/90^\circ$，两张矩阵的能量门在全角伴随轴。$P$ 来自 $90^\circ$ clover 的平行/垂直散射矩阵，伴随轴用其它探测器。刊出的 $a(E)$ 和 $Q(E)$ 有 ¹⁵²Eu/¹³³Ba 源测及同批 ⁸²Kr 校准支撑。Se 逐线门、角组效率和探测器对权重缺记录。 | experimental-fact | direct | 同次 Se，SI PDF 3–4 式 (2)–(6)。同采集 Kr，Rahaman 2026 PDF 2–4、Fig. 1 和两表，Rajbanshi 2025 SI PDF 2–4、10、12。 |
| PSR-2 | 主文 Fig. 1(b) 的 665.8 keV 门见 813 峰，表 I 812.8 keV 是纯 E2 的 $0_2^+\to2_1^+$。独立 ⁸⁰Br 衰变的 812.0↔665.6 正反门及 $A_2=0.29(13),A_4=1.32(37)$ 支持该身份。ENSDF 另列暂定的 813.3 keV 支路到 $4_1^+$，及可能馈入 $0_2^+$ 的近能 1035.7 keV 线。原实验的峰分解和门曝光仍待查。 | experimental-fact | direct | Se 主文 PDF 2 Fig. 1、SI PDF 16 表 I。Ramayya 1967 pp. 1017–1019 图 2(d)、3(c) 及 §§ IV–V。ENSDF PDF 2、5、7 回链衰变，另列 813.3 的散射来源。 |
| PSR-3 | 812.8 原角比 $1.72(13)$ 距无条件自旋零的 1 为 5.54 个原边缘标准差。对纯 $0\to2\to0$，五个原门环上的公共非负方位均匀权重只可给 $R\leq1.3334$，放开两秩公共衰减为 $R\leq1.4059$，两者都低于原刊 95% 边缘下限 1.4652。若各目标组分别加权，则五环点模型的允许范围扩大到 $[0.7008,1.6889]$。 | model-result | direct | 原物理角和固定多极前向检验。闭式与两套既有 PDM 核一致。 [级联推导与脚本](../../raw/writing/pado/20261201-research/continuation/response/README.md#下游-e2-门) |
| PSR-4 | 812.8 与同篇刊定 E1 的 664.5 联合排除无门模型上的单一公共角比乘子。全 $s$ 域、原点角的线性对比至少 5.01 个标准差，放宽为任意非负归一角窗仍至少 4.27。限制仅针对该模型，保留两个谱线归属及原边缘误差。 | model-result | direct | Se SI PDF 16 表 I。 [数值和输入哈希](../../raw/writing/pado/20261201-research/continuation/response/diagnostics.json) |
| PSR-5 | 逐线采用同门权重前，单线 $(P,R_\theta)$ 无法同时识别 $\delta$、$s$ 与自由响应。783.5 的旧名义区间约 $[-1.75945,-1.41436]$，严格实验幅值验收需原响应与额外固定多极留出。 | our-inference | direct | 同批控制失败，现存区间仅在冻结响应下成立。 [名义结果](pado-solution-20261208-source.md) · [最小输入](../../raw/writing/pado/20261201-research/continuation/response/README.md#可辨识性与最小缺件) |

## Competing Interpretations and Limitations

原实验逐线矩阵的门窗、探测器对响应、峰纯度、效率和误差分解未公开复现。Se 主文数据条款为按请求提供。在找到这些输入或等价的独立标定前，783.5 的原双值反演保留名义结果。Pr 的别次 JUROGAM II 设备资料澄清 157.6° 和 133.6° 环的台数为 5:10，实际分析权重依赖本次实验。Au 已刊效率归一与门能量，分别归一的门接受度仍缺。原件工作均按定位范围核对。

## Extracted Pages

Se 主文 PDF 2–4、7，补充材料 PDF 2–5、13、16–17。校准、独立级联和装置资料的逐项已读位置在[本次来源归档](../../raw/papers/gpt/query/20261208-pado-se-response/manifest.json)。
