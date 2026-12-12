---
type: source
title: "Se 1035.2 keV 纯 E2 检验排除三套旧固定曝光"
title_original: "A 1035.2-keV pure E2 control excludes three previous Se exposure witnesses"
aliases: [Se1035 pure E2 gate discriminant, Se control veto of three previous weights]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 1035.2 control of fixed exposure witnesses, 2026-12-12"
year: 2026
citation_key: PADOSe1035Control20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-1035-control-falsification-20261212/manifest.json"
raw_sha256: "ec17b227d9b4ae8cb0f112414550132a4c2aafbcff736004948599ed2439f500"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-clean-gate-precision-next-20261212-source, pado-se-joint-control-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, coincidence-response, pure-E2]
---

# Se 1035.2 keV 纯 E2 检验排除三套旧固定曝光

## Summary

给同一清洁终端门条件增加 1035.2 keV 原纯 E2 控制窗。三个以前能给目标近点或精确同点的固定曝光权，在 1035.2 的完整离散高斯取向域中无法同时满足其原 P、R 边缘窗。

## Bibliographic Record

Biswas 等刊补 PDF 第 16 页表 I，1035.2 keV 的 $4_1^+\to2_1^+$ 接续 665.8 keV 的 $2_1^+\to0_1^+$。原表 $P=0.37(2)$、$R=1.49(6)$。候选点槽和三套旧曝光见 [[pado-se-joint-control-20261212-source]]。

## Scope and Reading Depth

固定同一清洁门与共享近臂，臂间增益 1。用旧证书包络的正权，扫描纯控制整段取向。核对的观测必要式为 $P\le0.39$ 与 $R\ge1.43$。此处控制约束只用于筛选响应，目标反演照用原两量。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SMC-1 | 对三套固定旧权，控制的联合必要式 $(S-0.39W)+(1.43W-F)\le0$ 分别有严格正裕量下界 0.04101067、0.16003110、0.07755418。全 $t\in[0,1]$ 的 Bernstein 正性排除这些具体响应。 | conditional-model-result | directed-full-domain-control-test | [控制筛选与复算](../../raw/writing/pado/20261201-research/response-profile-study/se-1035-control-falsification-20261212/README.md) |

## Competing Interpretations and Limitations

四纯控制的全部曝光可行族尚未定量验收，这里排除了三个具体旧见证。若 1035.2 的原分选不与目标共享所述门和曝光，当前排除不可转用。原整数 O09 的同律条件和 40 档的 4/36 判定维持。

## Extracted Pages

[逐固定权证书](../../raw/writing/pado/20261201-research/response-profile-study/se-1035-control-falsification-20261212/README.md)
