---
type: source
title: "P–ADO 急弯处的对称残差椭圆"
title_original: "Centered ellipses for P–ADO inversion"
aliases: [PADO neutral]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Centered ellipses, 2026-12-15"
year: 2026
citation_key: PADONeutral20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/manifest.json"
raw_sha256: "69fb5cbd031117e7fa414e46776f0abea98dc574fbe49ea708dd0e2adc3fbe95"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-moment-error-20261215-source, pado-offset-20261214-source, prekopa-1973-logarithmic-concavity]
tags: [pado, injection, profile, INGA]
---

# 急弯处的中心对称误差区域

## Bibliographic Record

[三页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-moment-error-20261215-source]] 的 406 项输入和独立高斯工作模型。取向比 0 至 1，幅比角绝对值至多 89 度。冻结后另做 72 个单次理论中心。

## Summary

用弱取向端切线确定急弯处残差椭圆的长轴，不引入朝向纯 M1 或纯 E2 的单侧偏移。将标准正态绝对值取对数后，由 [[prekopa-1973-logarithmic-concavity]] 定理 6 得到半轴对数插值的概率下界。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| NE-1 | 13 对轴长的正态概率下和均高于 0.68305，对数插值保留下界。 | mathematical-result | analytic and numerical | [节点](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/integrals.json) |
| NE-2 | 406 项的宽度、同号及主导判定逐项与旧规则相同。原 80 档宽度合格 22 档，H077、H090、V018 多出分段。 | model-result | unshifted replay | [重算](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/blind.json) · [对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/summary.json) |
| NE-3 | 另取 72 个整数注入，保留 107 个根，两版均为 3 项合格，未显示普遍提精度。 | model-result | deterministic holdout | [新例](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/hold.json) |

## Competing Interpretations and Limitations

只有部分急弯候选采用对称椭圆，其他位置仍按原几何方法。检验方向和规则过渡影响区间，不能视为无偏点估计。开发结果与独立新例分列。实际符合选门未确定。

## Extracted Pages

[入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/neutral.py) · [原理图](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/figure.png) · [距离检查](../../raw/writing/pado/20261201-research/response-profile-study/pado-neutral-20261215/check.json)
