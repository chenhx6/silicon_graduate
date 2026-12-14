---
type: source
title: "单点 P–ADO 的有限定号与幅值漏盖"
title_original: "Paired comparison of signed P–ADO confidence sets under measurement noise"
aliases: [PADO paired noise study]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Paired comparison on the original P–ADO designs, 2026-12-14"
year: 2026
citation_key: PADONoise20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/manifest.json"
raw_sha256: "a32af313a238a0f48fc67d7501044e666bbb891ee652e45a4557f71aba20ef6f"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-common-rules-20261214-source, pado-integer-centres-20261214-source]
tags: [pado, confidence, simulation]
---

# 单点 P–ADO 的有限定号与幅值漏盖

## Bibliographic Record

[工作报告和复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/observe_local.py) · [逐项图](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/final/noise.png)

## Scope and Reading Depth

同一原观测均值、原独立高斯误差、全取向。新旧规则仅在旧查表返回全域时可能不同。受影响七组各十态各 8192 次，整数 125 度 P20 沿用原报告，增量为零。随机样本验证方法行为，与真实谱线无关。

## Summary

用原有限报告区外包计算每个参数盒的漏盖上界，按剩余概率缩小径向半径。只有新增有限定号或有希望达到真值窗宽度时采用较窄报告。选择结果逐点包含窄版，因此继承覆盖保证。有限同号集合若全部入小幅比真值窗，总宽必不超过 0.20，若入大幅比真值窗，最大与最小绝对端点比必不超过 1.5。因而不会损失窄版原严格成功事件。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PN-1 | 相对原全域行为，有限同号且含真值增量从 45.286% 到 48.888%，额外漏盖从 3.272% 到 5.063%。在非等份态，主导判断且含真值增量从 41.522% 降到 40.714%。 | model-result | paired Gaussian replay | [计数](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/final/scores.json) |
| PN-2 | 半整数 125 度 P20 的 −5 注入该有限定号指标从 3676/8192 到 6508/8192，整数 26 度 P10 则从 5213 到 5214 次。 | model-result | held-out draws with binomial bounds | [逐态](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/final/table.csv) |
| PN-3 | 半整数 125 度 P20 的 −5 理论中心，代表拟合根约 −5，外包 [−64/7,−256/71]。 | model-result | fixed observation | [程序输出](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/final/example.json) |

## Competing Interpretations and Limitations

这里只计全域触发后新增的事件，分母为各态所有抽样。报告整体入窗还须检查全部全局拟合的两侧宽度，不能直接当作严格成功。两种改变后的方法都未消除 63 档精度排除。等份态被判为某一侧的比例增加。多极主导与幅值定量可能支持不同选择。外包半径依赖联合独立高斯假设。

## Extracted Pages

[误差界](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/local.py) · [选择](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/guard.py) · [树形索引](../../raw/writing/pado/20261201-research/response-profile-study/pado-noise-20261214/tree.cpp)
