---
type: source
title: "P–ADO 弯曲取向轨迹与横向补偿"
title_original: "P–ADO curved locus"
aliases: [PADO curved locus]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Curved locus, 2026-12-16"
year: 2026
citation_key: PADOBent20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/manifest.json"
raw_sha256: "c844bce66c2ae9e177907e8ed781470f510a726dad8a3976e2a9972a69765aaf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-tail-20261215-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 弯曲取向轨迹与横向补偿

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/report.pdf) · [原 478 项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/ledger.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-tail-20261215-source]] 的低自旋程序和 [[pado-endcap-20261215-source]] 的原端点校准。保留原同一跃迁的七字段输入，独立高斯工作误差、共同分母和两参数闭域。另有 96 个分散新点、24 个近邻点及 48 个小偏移检查。

## Summary

对标准化观测按候选理论轨迹端点弦旋转。当横向均值在宽度为 W 的盒内、两侧各延伸 g，最坏接受概率为 $\Phi(g)+\Phi(g+W)-1$。用此式计算共同横向区间的余量，纵向用端点附近的高斯补偿。直接移植低自旋偏斜区间在高自旋组退步。最终仅在长度至少 3.5、厚度至多 0.30 的候选区间采用渐变修正。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| BC-1 | 原注入从 83 到 85/464，增加 H007 与 H025，原矩阵仍为 24/80，三核实测 4/14。 | model-result | direct replay and refinement | [表](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/ledger.csv) · [细化](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/deep.json) |
| BC-2 | 268 项中角宽缩小 147 项，扩大 8 项。分散点均为 1/96，开发例近邻从 0 到 14/24。 | model-result | separate new inputs | [新增点](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/extra.csv) · [冻结记录](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/design.json) |
| BC-3 | 两个改善例各在偏移 0.01 个标准误时通过 8/8，在 0.05 和 0.10 时各为 5/8。 | model-result | perturbation diagnostic | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/perturb.csv) |

## Competing Interpretations and Limitations

两项均在看过输入后设计；改善位置靠近原判据，分散样本未见通过数提升。角宽缩短不等同于有用的精度或重复成功率。五个候选位置的独立积分不能代替全域覆盖证明。下一步应检验较厚轨迹的局部包围和实际门响应。

## Extracted Pages

[几何](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/figure.png) · [覆盖与扰动](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/check.png) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-bent-20261216/observe.py)
