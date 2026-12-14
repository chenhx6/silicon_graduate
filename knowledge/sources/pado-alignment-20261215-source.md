---
type: source
title: "P–ADO 升阶同取向双根"
title_original: "Same-alignment inverses in P–ADO"
aliases: [PADO alignment]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Same alignment, 2026-12-15"
year: 2026
citation_key: PADOAlignment20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/manifest.json"
raw_sha256: "fd82b4e7de4268abc5dc1f627f419b80ce8731ff48bd5a376d1cf1b8fd39bad5"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-moments-20261215-source, pado-neutral-20261215-source, pado-spin-direction-20261211-source]
tags: [pado, injection, profile, INGA]
---

# 固定取向仍有不同幅比同点

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/appendix.pdf) · [方法](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/README.md) · [逐项表](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/ledger.csv)

## Scope and Reading Depth

沿用 [[pado-neutral-20261215-source]] 的 464 个单次注入与 14 条名义混合线。另检验 74 个初态自旋与点角组合，固定取向诊断不作为未知谱线的输入。主域取向比 0 至 1、幅比角绝对值至多 89 度。

## Summary

固定取向时，归一化强度的三行二次系数矩阵可降秩，使两个幅比共享同一对读数。在升阶跃迁用 [[pado-moments-20261215-source]] 的矩凸性证明两指定角组各自至多有一个临界取向。共取向反例区别于此前允许取向不同的双解。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AL-1 | 26 个组合存在临界取向。6 到 7、26 度在取向比约 0.130547 有 −5 与 −0.128679 同点，主导多极相反。 | mathematical-result | analytic involution and interval signs | [判据](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/critical.json) · [独立回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/audit.json) |
| AL-2 | 该对固定幅比在共同取向比 0 至 1 的全域，按 0.10 与 0.05 标准化的预测距离小于 0.761。两支局部雅可比均非零。 | model-result | Bernstein positivity | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/uniform.json) |
| AL-3 | 464 档中 327 档固定生成取向仍能触及精度窗外，58 档放开取向才触及，79 档单位剖面整体入窗。 | model-result | reversed projections and nearest rival distances | [逐项](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/ledger.csv) · [距离](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/distances.json) |
| AL-4 | 旧取向消元在四个临界例留下未决格。结合矩求交与二维根盒收缩后，四例分别有 3、3、2、2 个中心。 | model-result | interval root covers | [根盒](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/recovery.json) · [盲算](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/blind.json) |

## Competing Interpretations and Limitations

单位剖面只用于诊断，不替代覆盖校准。临界例是理论构造，不能据此认定实际门响应。对其他奇异输入仍可能未决。单次诊断没有改变原 80 档合格数。

## Extracted Pages

[修订求解入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/readout.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/plot.png) · [诊断](../../raw/writing/pado/20261201-research/response-profile-study/pado-alignment-20261215/slices.py)
