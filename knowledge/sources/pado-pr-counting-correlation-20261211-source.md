---
type: source
title: "¹³⁵Pr 原角比分选的一阶独立后角方差与相关界"
title_original: "Pr-135 correlation bound from an independent rear-angle target count"
aliases: [Pr independent rear count, Pr PADO counting correlation]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Original Pr angular-sort and polarization definitions plus first-order Poisson variance decomposition"
year: 2026
citation_key: PADOPrCountingCorrelation20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pr-counting-correlation-20261211/manifest.json"
raw_sha256: "075d61ff967c7d5c5b51de40572e7a718a6d2346d3494287c14ad127ad8820eb"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, pado-pr-known-response-precision-20261210-source, pado-pr813-anticorrelation-20261210-source]
tags: [pado, 135pr, poisson, gaussian-correlation, confidence-set]
---

# Pr 的后角计数方差与 P–ADO 相关

## Summary

干净一阶 Poisson 计数模型中，后角目标计数独立于 clover 偏振样本及近角目标计数。对角比 $R=kX/Y$ 有 $\lvert\rho\rvert\le\sqrt{R/(R+k)}$。813.2 keV 的原 $R=0.48$ 给出达到 $\lvert\rho\rvert\ge0.95$ 至少要求 $k\le0.051856$。达到近完全反相关正例的门槛则要求 $k\le8.1601\times10^{-7}$。

## Bibliographic Record

Lv 等，Phys. Lett. B 824, 136840 (2022)，正文实验节与表 1。补充第 1 页式 (1)–(2) 定义实际角组及 clover 散射，图 4 及第 4 页定位 813 的 796 keV 偏振门。

## Scope and Reading Depth

读取原两种分选。唯一目标光子与后角独立的 Poisson 一阶模型用于评估相关性，非本实验的直接测量。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRCOV-1 | 独立后角贡献角比分差的份额为 $k/(k+R)$，给阳性或阴性相关相同的绝对值界。 | proof | derived | README「独立后角计数强制留下噪声」 |
| PRCOV-2 | 当 $k=1$ 时 813.2 上界约 0.56950；实际若 $k>0.051856$ 且计数假设成立，则进入已有严格精度排除的相关区。 | model-result | direct-computation | `certificate.json` `/lines/L22_813p2` |

## Competing Interpretations and Limitations

真实混合峰、系统误差、事例多重填充和组间去除可能破坏 Poisson 分流假设。分环曝光及峰净计数未获得。结果判断近完全反相关可达性的实验要求，并未测定原协方差。

## Extracted Pages

[解析式、原图定位及复算](../../raw/writing/pado/20261201-research/response-profile-study/pr-counting-correlation-20261211/README.md)
