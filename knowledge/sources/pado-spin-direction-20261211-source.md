---
type: source
title: "升一阶自旋跃迁的单点 P–ADO 同号异主导双解"
title_original: "Same-sign and opposite-dominance P–ADO aliases for rising-spin transitions"
aliases: [PADO rising spin aliases, rising spin weak alignment, same sign opposite dominance]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 rising-spin branch control at both frozen P–ADO point angles"
year: 2026
citation_key: PADOSpinDirection20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/spin-direction-20261211/manifest.json"
raw_sha256: "bcaba406dcbb9eb71331de60cabd7f8a5f381c74d38fef6447ffadabdd7ffbc8"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-angle-threshold-20261211-source, pado-global-geometry-20261209-source]
tags: [pado, weak-alignment, spin, mixing-ratio]
---

# 升一阶自旋跃迁的单点 P–ADO 同号异主导双解

## Bibliographic Record

2026 年 12 月 11 日追加理论与模拟对照。角动量耦合采用已有独立螺旋度两实现和原有符号幅比约定。[[pado-angle-threshold-20261211-source]]

## Scope and Reading Depth

同宇称且允许 \(M1/E2\) 的升一阶跃迁。共同 \(90^\circ\) 偏振和分母、原有两个点角分子及完整离散高斯取向。新增八个自旋对照仅为模拟，原 40/14/11 数据不改。

## Summary

即使事先知道负号，原几何的单点仍可能在同一观测下同时容许 \(M1\) 主导与 \(E2\) 主导。充分弱取向的近各向同性展开给出通用的有限取向双解。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SDR-1 | 对 \(J\to J+1\)、\(J\ge1\)，二阶系数的对应有限根满足极限乘积 \(a/c=7J/[5(J+6)]\)。取 \(\delta_0=-0.10\)，另一负根在弱取向极限至少达到 \(\lvert\delta\rvert=2\)。在正的有限弱取向下仍有精确同点。 | model-result | independent-replay | `README.md` 的三步极限推导和 `certificate.json` 的 `rank_two_limit` |
| SDR-2 | 两原角组的四个整数、半整数升自旋对照各有两个可核证的等观测根。两根同为负，另一支约为 \(-3.489\) 到 \(-6.580\)。两套辐射实现核查了全部八个模拟方盒。 | model-result | independent-replay | `certificate.json` 的 `additional_spin_controls` |

## Competing Interpretations and Limitations

这里只求同号幅度与主导性的退化。真符合门、多角独立定标和不同自旋序列需要各自的响应。该证明没有改动原 \(5\to4\) 两角组的实验输入。整个原验收仍受原 O09 独立精确同点限制。

## Extracted Pages

[自旋机制、原几何复算和证书](../../raw/writing/pado/20261201-research/response-profile-study/spin-direction-20261211/README.md)
