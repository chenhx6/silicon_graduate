---
type: source
title: "⁸⁰Se 单点所有相容生成态的精度及 INGA 响应边界"
title_original: "Precision across all same-mean Se P–ADO generating states and INGA response limits"
aliases: [Se783 same-mean PADO precision, mirror TV PADO calibration, Se circular cone acceptance]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783.5 same-mean fibre and detector-response continuation, 2026-12-12"
year: 2026
citation_key: PADOSeFiberPrecision20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/manifest.json"
raw_sha256: "49efa1d25fcd2b0e705ae9561f7438b7b4f38d0e14f5de88522c8d29be070233"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-aperture-precision-20261212-source, pado-low-spin-identification-20261212-source, pado-band-validation-20261211-source, biswas-2026-o6-like-80se-polarization-mixing, pado-composite-belt-20261212-source]
tags: [pado, mixing-ratio, identifiability, detector-calibration, finite-acceptance]
---

# ⁸⁰Se 单点所有相容生成态的精度及 INGA 响应边界

## Summary

保留 Se 783.5 原双读数、原边缘误差及全取向。在同一名义均值的全部相容角权和取向上，核证了严格重复统一下界和对单次报告同时适用的下界。不同角开口族、远臂镜像总变差和相关带分别声明。较大无镜像限制角权族的四对手上界收紧。出版装置原件量化几何半角与光峰模拟，实际原分选有效权仍未核实。

## Bibliographic Record

Se 数据取 Biswas 等，*Physics Letters B* **881**, 140929 (2026)，主文 3–4 页、刊补 PDF 3 式 (2) 和表 I。装置比较采用 Saha 等，*JINST* **11**, P03030 (2016)，图 3、§3.1、图 8(c) 和 §4.6，以及 M. Saha Sarkar 等，*NIM A* **491**, 113–121 (2002)，§2.1–2.3 的 TIFR Clover 源测量。原件均核版并归档。 [装置证据](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/detector-symmetry.md)

## Scope and Reading Depth

固定同一条线的原测量与原误差。覆盖全物理幅比和离散高斯取向，重复精度下界取能产生该观察中心的全部响应生成态。单光子角响应下区分独立极角权、极角镜像及绕探头轴的局部反射，相关带由条件设定。整阵模拟未给真实选择的逐对曝光。其他核素和原 40 档判定沿用既有资料。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SFP-1 | 三组各 $0.75^\circ$ 半宽、独立非负任意角权及 $\lvert\rho\rvert\le1/32$，同一次报告对所有原点相容生成态同时满足 20% 严格精度的概率至少 68.61269%。 | conditional-model-result | continuous-directed-interval-and-repeat | [任意角权证书](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/arbitrary-075.json) |
| SFP-2 | 三组各 $3^\circ$ 局部圆锥、远角镜像 TV 至多 0.10、$\lvert\rho\rvert\le1/32$，每个生成态和同一次报告的严格重复下界分别为 69.29693%、69.02748%。原点所有拟合中心在 $[-1.59595,-1.57811]$，置信集合外包 $[-1.76514,-1.43568]$。 | conditional-model-result | cone-geometry-and-coverage-certificate | [局部锥正证](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/local-mirror-3.json) · [原点区间](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/point-ranges.json) |
| SFP-3 | 各 $3.5^\circ$ 极角半窗、远角极角镜像 TV 至多 0.10、同一相关带的统一严格重复至少 68.67802%，同时下界 68.27403%。极角镜像等权及零相关时，各 $5^\circ$ 极角窗的统一下界至少 68.69144%，同时下界 68.06379%。 | conditional-model-result | conservative-physical-envelopes-and-repeat | [极角镜像结果](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/README.md#原读数下的幅比报告及重复率) |
| SFP-4 | 在两个标准化残差绝对下界 $A\ge B$ 的均值与观测盒上，相关带 $\lvert\rho\rvert\le r$ 的 Mahalanobis 距离平方至少为 $A^2+[B-rA]_+^2/(1-r^2)$。相较只用最大协方差特征值的外包，逐格排除更紧。 | mathematical-result | analytic-constrained-minimization | [距离消元](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/README.md#对相关性直接作距离下界) |
| SFP-5 | 任意角权的四对手界给 6° 的统一严格重复率上界 68.47143%，未决定是否可达。6.19025° 的上界为 68.26983%，排除这一族统一达标。| mathematical-model-limit | density-duality-directed-certificate | [四个实际可回代对手](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/multi-rival.md) |
| SFP-6 | 同型 INGA 原件给 25 cm 标称距离和 87/47 mm 几何尺度条件。它们无法确定实际远角的镜像有效权。旧 6.25° 特定生成态若在局部镜像锥中重现原角比，远角 TV 至少约 0.722；此限制针对该见证。 | primary-source-and-model-result | archived-instrument-and-moment-readback | [装置和奇偶矩校准范围](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/detector-symmetry.md) |

## Competing Interpretations and Limitations

同均值生成态的严格重复属于条件核验。实际角接受度、伙伴门、逐线曝光和联合相关均须与原采集对应。中心对称外形不保证镜像有效权相等，原模型也不包含真级联的附加角依赖。宽角任意权上界与有镜像限制的下界适用于不同的模型族。截至本次，原 $5\to4$ 保留 4 档可达、36 档排除，严格全套未通过。

## Extracted Pages

[主报告、方法和各证书链接](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/README.md) · [原点置信和统一精度图](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/se-fiber-precision.pdf) · [原件与复算清单](../../raw/writing/pado/20261201-research/response-profile-study/se-fiber-precision-20261212/manifest.json)
