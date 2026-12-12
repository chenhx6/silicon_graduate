---
type: source
title: "原 ⁸⁰Se 的角接受度定量精度与 Pr/Au 原件续核"
title_original: "Angular-aperture precision of the original 80Se observation and Pr/Au evidence audit"
aliases: [Se783 angular tolerance, PADO unknown aperture confidence tube, Pr Nd high-side gate, Au ordered pair calibration]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Original Se angular-aperture response precision and Pr/Au response audit, 2026-12-12"
year: 2026
citation_key: PADOSeAperture20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/manifest.json"
raw_sha256: "630b059f0ef0feee6441e711083783b21d75516fc2d2d267e3af7fd1e57b12d0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-low-spin-identification-20261212-source, pado-composite-belt-20261212-source, pado-band-validation-20261211-source, pado-marked-counts-20261212-source, pado-au-gate-provenance-20261210-source]
tags: [pado, mixing-ratio, finite-acceptance, calibration, response-uncertainty]
---

# 原 ⁸⁰Se 的角接受度定量精度与 Pr/Au 原件续核

## Summary

$^{80}$Se 783.5 keV 的原 $P,R_{\mathrm{ADO}}$ 和两项原标准误同时进入角权族反演。名义生成态在三组 $1.75^\circ$ 半宽、零相关，或者三组 $1^\circ$ 半宽、$\lvert\rho\rvert\le0.0625$ 时，均达到原 20% 严格重复精度。更大的角权族容许与原双读数相同的其他生成态，能构成对统一定量能力的反例。Pr 找到来自同次采集的高侧 Nd 候选通路，Au 两套未验证曝光响应的独立校准门槛已具体量化。

## Bibliographic Record

本页为原始刊件和科学复算的续研记录。Se 原角组、观测由 Biswas 等，*Physics Letters B* **881**, 140929 (2026) 的主文表 1 和刊补 PDF 3 式 (2) 定位。Pr 角比和污染候选分别读自 Lv 等，*Physics Letters B* **824**, 136840 (2022)，刊补图 2(c)、4、表 1，以及 Lv 等，*Physical Review C* **98**, 044304 (2018) 的表 I。Au 使用 Guo 等，*Physics Letters B* **828**, 137010 (2022) 的刊版与刊补和 Urban 2020 的表 3.1。观测值均按冻结定义。

## Scope and Reading Depth

Se 三个角组按各自正权支持认证，并用已核证名义曲线把约一倍标准差的覆盖转移到全物理域。严格重复证书对原名义生成态，另以同一原均值下的不同生成态证明角权族统一精度上界。Pr 复核真符合候选、门两侧污染、矢量图读和同母态相对产额，Au 复核原翼窗、逐方位权和峰形判据。三核均没有新的实际逐对曝光。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SAP-1 | Se 783.5 原 0.03、0.03 误差不变。允许三组各 $1.75^\circ$ 半宽的独立角权、零相关时，名义生成态的严格重复下界为 68.43333%。各 $1^\circ$ 且 $\lvert\rho\rvert\le0.0625$ 时为 68.62271%。取向与幅比全域的覆盖至少 68.47473%。 | conditional-model-result | interval-bernstein-diameter-and-repeat-certificate | [1.75° 证书](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/tube-175deg.json) · [1° 相关带证书](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/tube-1deg-band.json) |
| SAP-2 | Se 三组各 $6.25^\circ$ 半宽时存在原 $(0.18,0.46)$ 的另一套生成态，幅比约 $-1.46470$。按其 20% 原相对判据及共同零相关误差，所有统一覆盖规则的严格重复最多 68.24126%。$6.5^\circ$ 另有有限非零取向见证，上界 68.11581%。 | mathematical-model-limit | exact-observation-mixture-and-np-bound | [相同原点的参数及功效反证](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/ceiling.json) |
| SAP-3 | Pr 名义 796.4 真门有 660 与 955 符合标记。新复核同次 $^{136}$Nd 的 $812.1\to330.0\to975.0\to798.7$ 高能侧串入路径。偏差预算取原误差的 10% 时，偏振和角比各臂所需污染阈值约为 0.1% 和 1%，前提含独立的 $Q\ge0.12$ 核验。 | primary-source-and-conditional-calibration | direct-cascade-and-conditional-bias-budget | [Pr 原刊、峰窗及偏差式](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/pr-source-check.md) |
| SAP-4 | Au 462.01 两套固定见证分别要求有序曝光比跨度约 569.84 与 96.48。独立实测跨度不超过 100 可排除第一套固定权，但不能据此排除某个幅比下的所有响应。471 keV 控制峰在列明条件下需同门峰矩上界约 $0.01914\,\mathrm{keV}^2$，以检验 2.12% 的条件污染预算。现有图缺这些量。 | conditional-model-result | fixed-witness-and-moment-algebra | [Au 翼窗、方位与峰形](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/au-source-check.md) |

## Competing Interpretations and Limitations

有源通路并不确立目标峰的污染比例。Se 名义生成态的正证和未知校准族中另一生成态的功效上界有不同的量化对象。本轮没有改原角中心和误差，也未核定 Se 实际真门及角权。Pr 和 Au 的新可检验条件尚无逐线实测应用证据。原 $5\to4$ 的 4 档可达、36 档排除仍适用，整个研究目标维持未完成。

## Extracted Pages

[推导、三个核素成果与复算](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/README.md) · [Se 角权精度图](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/se-angle-precision.pdf) · [原件与程序清单](../../raw/writing/pado/20261201-research/response-profile-study/se-aperture-precision-20261212/manifest.json)
