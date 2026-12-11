---
type: source
title: "单点 P–ADO 在纯 E2 极限的正负无界尾"
title_original: "Signed unbounded confidence tails at the pure-E2 limit in P–ADO"
aliases: [PADO signed infinite tails, PADO pure E2 lower probability]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 signed-tail probability bounds for original P–ADO injections"
year: 2026
citation_key: PADOSignedTail20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/three-window-common-20261211-tail-bound/manifest.json"
raw_sha256: "f530517098e53130ab97136f41f45461208e3bce5db6641d98d2775330a4427b"
raw_storage_status: archived-local
archive_required: true
archive_query_file: "raw/papers/gpt/query/20261211-pado-tail-inference/manifest.json"
archive_query_sha256: "1f16e34a00942b55e3f7b7010071750c83db11df9900849df72ac4a5e9e72f05"
evidence_sources: [pado-common-rule-fallback-20261211-source, pado-algebraic-inversion-20261210-source, pado-frozen-alias-replay-20261210-source]
tags: [pado, mixing-ratio, confidence-set, statistical-inversion]
---

# 单点 P–ADO 在纯 E2 极限的正负无界尾

## Summary

有号幅比的正负无穷趋向同一物理纯 \(E2\) 响应。要求每个有限真幅比一维覆盖至少 68.27% 时，纯极限下正无界和负无界各至少有 68.27% 的重复概率，二者同时至少有 36.54%。对同协方差的有限原真态，纯极限与原态的马氏距离可将界传到原观测律。

## Bibliographic Record

2026 年 12 月 11 日固定原观测模型自审。Dufour 原作者稿定理 3.3 及 3.6 为一般无界直径的背景。Gleser–Hwang 只获得出版入口响应，原文未据此声称已归档或已读。

## Scope and Reading Depth

原两角组、原两误差、同一支持空间上的共同协方差。两侧界来自有限正、负幅比的总变差极限，与置信区间是否连通无关。有限幅比的结果按原两项对称误差、零相关高斯工作律验算，纯 E2 参考态的取向仅为可回代竞争见证。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| STB-1 | 纯 E2 极限律中正无界和负无界各至少 68.27%，同时无界至少 36.54%。 | theory | direct-proof | 实验同输入附记“有号尾界”，Dufour 作者稿定理 3.3、3.6 仅为背景 |
| STB-2 | 原 125° O01 的 \(\delta=-10\) 两误差档下，每侧无界重复概率至少 65.3369%、66.7296%，有限同号严格重复至多 34.6631%、33.2704%。 | model-result | interval-replay | `certificate.json` 的 `O01_P10`、`O01_P20` |
| STB-3 | 原两套角组共 16 个大幅值注入逐行回代。原 26° 若距纯 E2 曲线较远，此项下界可以很弱。 | model-result | interval-replay | `certificate.json` 的 `finite_truth_rho_zero` |

## Competing Interpretations and Limitations

纯 E2 的射影角点与有限实幅比集合的有号无界是两个报告指标。本文结论按 \(\delta\) 轴，未限制报告的连通性，也允许随机化。O09 精确共律异号同点的定量反证更强。非共同协方差或不同计数律应用这些数值前需另外核证。

## Extracted Pages

[有号尾界推导、16 档证书和程序](../../raw/writing/pado/20261201-research/response-profile-study/three-window-common-20261211-tail-bound/README.md)
