---
type: source
title: "P–ADO 固定取向的反号配对与定号"
title_original: "Opposite-sign partners at equal alignment"
aliases: [PADO pencil]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Opposite signs, 2026-12-15"
year: 2026
citation_key: PADOPencil20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/manifest.json"
raw_sha256: "9f4e779c12bdd46c0291b4161b509cb21b00a80e38b17bbfaf8d2e2611b14092"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-moments-20261215-source, pado-neutral-20261215-source, pado-alignment-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 同取向反号配对与定号核查

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-alignment-20261215-source]] 的 26 个临界组合、464 个单次注入与 14 条名义混合线。取向比 0 至 1，幅比角绝对值至多 89 度。原名义共分母单光子响应，误差按独立正态。

## Summary

固定取向的精确退化由三行强度系数矩阵的秩决定。升阶可有同取向异号且主导多极相反的双解。共同 90 度分母的同自旋点角响应从 3/2 起排除该退化，降阶另有充分角度条件。伴随矩阵的两个对比量用于独立核查符号和主导多极。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PEN-1 | 原 26 个临界组合中 20 个允许同取向反号配对。6 到 7 的 26 度例为 +0.019883 和 −25.76676，放开取向另有 −28.19605。 | mathematical-result | interval signs and root enclosures | [配对](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/opposite.json) · [盲算](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/blind.json) |
| PEN-2 | 降阶初态 J 至少为 2 时，分子角余弦平方大于 (J−2)²/[3J(J+2)] 可排除固定取向退化。14 条名义混合实测均非退化。 | mathematical-result | coefficient bound and interval positivity | [符号代数](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/symbolic.json) · [矩阵](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/rank.json) |
| PEN-3 | 全取向线性判据单项定号 9 条，主导可判 7 条，联合阈值下两项均可判 4 条。单一对比反演仅有 3/80 档满足宽度。 | model-result | full-domain checks | [对比量](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/tests.json) · [分支](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/ledger.csv) |

## Competing Interpretations and Limitations

固定取向非退化不排除不同取向之间的竞争根。名义角组不是实际选门的核定。线性判据与全局反演分别校准，不能事后取交或选最窄区间。新增角度仅用于诊断。原单次计数不变。

## Extracted Pages

[单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/observe.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/figure.png) · [直接求逆](../../raw/writing/pado/20261201-research/response-profile-study/pado-pencil-20261215/audit.json)
