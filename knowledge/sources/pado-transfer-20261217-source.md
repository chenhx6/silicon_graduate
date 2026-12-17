---
type: source
title: "单点 P–ADO 新角组下的统一取向轨迹校准"
title_original: "Endpoint compensation for a continuous Gaussian response curve"
aliases: [PADO continuous trajectory endpoint compensation]
created: 2026-12-17
updated: 2026-12-17
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Continuous-curve correction, 2026-12-17"
year: 2026
citation_key: PADOTransfer20261217
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/manifest.json"
raw_sha256: "e9925d77c6d35f4c83ad6a95681806181d4e0c7324c0ca4267e83cddd64aded5"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-mean-20261216-source, pado-reading-20261217-source, pado-tile-20261216-source, pado-bent-20261216-source]
tags: [pado, confidence, mixing-ratio, alignment, nuclear-spectroscopy]
---

# 单点 P–ADO 的角组推广

## Bibliographic Record

[四页补充报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/report.pdf) · [计算与报告材料](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/calculation.zip) · [原 478 和新增 144 例](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/results.csv) · [入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/README.md)

## Scope and Reading Depth

沿用 [[pado-reading-20261217-source]] 和 [[pado-mean-20261216-source]] 的原始数据。实测见 [[lv-2022-evidence-against-wobbling-135pr]] 表 1、[[guo-2022-low-spin-wobbling-187au]] 图 3 和 [[biswas-2026-o6-like-80se-polarization-mixing]] 补充资料表 I。已回读 [[pado-tile-20261216-source]] 的固定距离限制与 [[pado-bent-20261216-source]] 的位置补偿。新构造允许读数在取向轨迹的不同位置有不同的横向限值。比较条件仍为已知原标准误、独立正态、轴对称高斯取向。保留两个幅比截断端点。

## Summary

新设计不依赖旧表的角组匹配。对固定幅比，先取完整取向轨迹的高斯圆邻域。候选在纵向端点间距大于 1、横向宽度不超过 0.5 时，在两端各保护两倍横向宽度平方，保留中部横向半宽 1.00006 加 0.135 倍横向宽度平方的带。两端的概率下界覆盖端外损失。只在原段内填回内部空隙，三根和截断分开处理。判据作用于每个候选，不要求事先选择谱线。已知设计另保留冻结方法。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| TR-1 | 33 种原设计回代镜像、拆权和调序，478 个输入等价。956 次相邻浮点误差变化均识别为新设计。18 例最小正向浮点改动在统一入口分辨率下未改变端点。 | model-result | exact weights and original response | [系数](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/equivalent.json) · [扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/adjacent.json) |
| TR-2 | 逐态覆盖下限 0.6827。端点单位宽度平方的缺额系数至多 0.091058，补偿至少 0.098825。实际 390225 个删格经独立计算无失败。 | mathematical-result | analytical inequality and directed quadrature | [第 2 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/report.pdf#page=2) · [积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/adaptive-proof.json) · [验证](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/cuts.json) |
| TR-3 | 对 464 项，保留段结构后相对圆投影缩短 337 项，定号 303 到 316，主导多极 207 到 222。原专用校准相应为 329、230。三核 14 条与原专用校准逐条定号和主导判别一致。 | model-result | fixed original observations | [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/adapt8192.json) · [比较](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/audit.json) |
| TR-4 | 144 个冻结新中心均找回生成根。两类分母各 72 项，分别有 48、45 项缩短。非共同分母可定号从 45 到 48。 | model-result | independent parameter designs | [设计](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/locked.json) · [结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/confirmation.json) |
| TR-5 | 新例 119 的 6 到 5 跃迁有三个局部可逆的正幅比，约为 3.09508、4.35394 和 6.43243。按原模拟误差仍允许负支和零。 | mathematical-result | integer dyadic isolation | [回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/triple.json) · [独立消元](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/audit.json) |

## Competing Interpretations and Limitations

第 54 层二分时浮点端点重合，曾导致回代失败。先在第 52 层检查，后用整数分子和 94 层二进制分母重新核定。原主台账的隔根层数低于上述失效处。几何等价仅适用于当前模型，不能混用不同的实验门。数值稳定性诊断不能证明全域连续。表格的统一法和原专用法不能按观察结果取较短者。统计覆盖证明限定固定方案，不替代实际响应核定。

## Extracted Pages

[单点](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/apply.py) · [角权规范化](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/equivalent.py) · [固定宽度初算](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/proof.json) · [主校准](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/adaptive.py) · [独立数值核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-transfer-20261217/verify_cut.py)
