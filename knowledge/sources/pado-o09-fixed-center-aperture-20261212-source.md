---
type: source
title: "原 O09 冻结读数在三组有限角权下的反号双解"
title_original: "Opposite-sign aliases of the frozen O09 reading over three detector apertures"
aliases: [O09 same fixed readout with finite polar acceptance, O09 frozen centre two-root degree]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "O09 frozen-readout finite-aperture degree certificate, 2026-12-12"
year: 2026
citation_key: PADOFixedCenterO0920261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/o09-fixed-center-aperture-20261212/manifest.json"
raw_sha256: "18db803164b886302bff7bc1ff2989c74f47a9394d3bbdb24ed39ae456a16b23"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-composite-belt-20261212-source, pado-response-evidence-next-20261212-source]
tags: [pado, identifiability, finite-acceptance, mixing-ratio]
---

# 原 O09 冻结读数在三组有限角权下的反号双解

## Summary

沿用原 $5\to4$ O09 的固定序列化读数和两档误差。对原 $90^\circ/125^\circ/90^\circ$ 的三个独立归一极角权，每组各允许 6° 支持半宽时，每套固定响应在同一个读数上仍有异号、异主导的两个精确解。4° 半宽时，正支保在原 $[4,6]$ 窄窗内。

## Bibliographic Record

冻结 O09 见研究定义和原注入 JSON 的 `cases.O09`。原解析螺旋振幅、秩二与秩四强度以及连续响应扰动来源见 [[pado-composite-belt-20261212-source]] 与归档清单。原角组的权重支持是这轮的假设模型。

## Scope and Reading Depth

三个角响应权均非负、积分为 1、支撑在原角组闭区间。权可彼此不同，每套权对两候选态保持一致。采用原单光子参考平面、混合相位及轴对称离散高斯取向全域。固定中心求所有响应的分支存在性。误差律共用才继承同律概率判断。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| OIF-1 | 4° 时每套角权在原固定点有一个正根位于 $(4,6)$ 和一个负根位于 $(-0.475,-0.452)$。所需两根直径严格大于 4.452。 | conditional-model-result | directed-continuous-boundary-degree | [4° 证书](../../raw/writing/pado/20261201-research/response-profile-study/o09-fixed-center-aperture-20261212/README.md) |
| OIF-2 | 6° 时正根、负根分别位于 $(3.10,6.40)$、$(-0.48,-0.45)$，两根间距严格大于 3.55。 | conditional-model-result | directed-continuous-boundary-degree | [6° 证书](../../raw/writing/pado/20261201-research/response-profile-study/o09-fixed-center-aperture-20261212/both-branches.json) |
| OIF-3 | 共用原误差律时，逐态 68.27% 覆盖使两根同时纳入的重复下界为 36.54%，任一指定单符号窄报的重复上界为 31.73%。在冻结读数上两根本身均为全局零残差中心。 | conditional-model-result | probability-of-equal-laws | [原等律推导](../../raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/o09-directional/README.md) |

## Competing Interpretations and Limitations

原点保持固定的有限角证书与按不同响应重新生成正真态的旧证书是不同检验。当前盒仅证明各支存在，未判定是否另有原像，也未要求所有候选响应的正支恰为 $+5$。实际三核的逐线伙伴门、响应混入和联合误差仍按其各自证据核查。原 40 档的定量验收沿冻结工作律，通过 4 档、排除 36 档。原生目标保持进行中。

## Extracted Pages

[证明、逐段证书与复算](../../raw/writing/pado/20261201-research/response-profile-study/o09-fixed-center-aperture-20261212/README.md)
