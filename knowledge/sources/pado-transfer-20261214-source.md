---
type: source
title: "P–ADO 新闭域严格重复正例与生成取向稳定段"
title_original: "Transfer of signed mixing-ratio power to the closed domain and continuous alignment ranges"
aliases: [PADO alignment transfer]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Restricted-domain power transfer, 2026-12-14"
year: 2026
citation_key: PADOTransfer20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/manifest.json"
raw_sha256: "6272310a4580b87f9ed668bfceddc304f4526e9fce5e1dda050299fb52aaa602"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-domain-20261214-source, pado-common-rules-20261214-source, pado-joint-exposure-frontier-20261212-source]
tags: [pado, alignment, precision]
---

# P–ADO 新闭域严格重复正例与生成取向稳定段

## Bibliographic Record

[附录和表格](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/appendix.pdf) · [条件、复算和历史版本](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/README.md) · [原新域排除](../../raw/writing/pado/20261201-research/response-profile-study/pado-domain-20261214/ledger.json)

## Scope and Reading Depth

保持 0 ≤ σ/Iᵢ ≤ 1 和幅比角绝对值不超过 89 度。两种原自旋和几何各两档独立高斯误差，原 17 档逐项重核。三核选门模型不在本轮转移证明内。

## Summary

对旧成功事件，若某个原最优仍留在新域，新的全局最优集合不会扩大。被删取向与目标幅比窗交叉的区域内，满秩意味着内点最优须为精确解。按观测平面方向分离给出损失上界。改变生成取向时用高斯平移下界与 Bernstein 控制点证实连续稳定段。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| TR-1 | 原 17 档均在新域达到 68.27% 的覆盖与严格重复门槛。最低成功下界 69.5974%。原 63 档排除见 [[pado-domain-20261214-source]]。 | model-result | prior coverage, directional loss bound | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/results.json) |
| TR-2 | 半整数 26 度的三项大幅比将固定半宽 1 改为每次拟合中心幅值的 20%，重新积分的局部漏盖上界均在旧区域预算内。 | model-result | strip probability bounds | [重算](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/relative.json) |
| TR-3 | 半整数 26 度 P10 的 −5 可证生成取向段为 [0,0.33343]，+5 为 [0.289383,0.308598]。 | model-result | Gaussian probability transfer | [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/intervals.json) |

## Competing Interpretations and Limitations

稳定段为保守充分范围，段外是否达标另验。规则用过注入网格，不用于证明一般谱线可稳定估计。调用时使用旧题设快照核对原证书，实际输出另按现行闭域取交并纳入新全局中心。数学置信构造与程序的近似显示应分开。

## Extracted Pages

[原中心回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/replay.json) · [数值抽查](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/check.json) · [计算代码](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261214/transfer.py)
