---
type: source
title: "P–ADO 原三窗相关带、联合回退及自旋和 80Se 分支核查"
title_original: "Joint fallback calibration, three-window precision, and spin and branching controls for P–ADO"
aliases: [PADO ordered Gaussian fallback, N07 finer table, Se783 branch normalization]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 P–ADO curve-ordered fallback, original inputs"
year: 2026
citation_key: PADOCurveFallback20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/curve-fallback-continuation-20261211/manifest.json"
raw_sha256: "b58abf21754c5c431285a0c2e302f44d1917fbc26a97c74b208712fe13495860"
raw_storage_status: archived-local
archive_required: true
archive_query_file: "raw/papers/gpt/query/20261211-se783-branch-normalization/manifest.json"
archive_query_sha256: "fbfbfa105859ae81ca31930e3eeed1cc2512386af9e4d6896518fe1bbefbb697"
evidence_sources: [pado-common-rule-fallback-20261211-source, pado-se-ordered-gate-trace-20261211-source, pado-frozen-alias-replay-20261210-source]
tags: [pado, mixing-ratio, coverage, alignment, 80se]
---

# P–ADO 原三窗相关带、联合回退及自旋和 80Se 分支核查

## Summary

四张预先冻结的表让原 \(26^\circ/90^\circ\) P10 的 N05、N06、N07 在相接的共同高斯相关闭段同时达到原精度。回退检验用径向和以取向响应弦定向的矩形尾概率，按联合分布和未命中窄窗重新校准。两类新自旋控制分别展示精确异号同点和高定号功效下的低幅值精度。原 O09 共律反号点继续否证全套严格通过。

## Bibliographic Record

固定原课题、数据及两档误差的 2026 年 12 月 11 日续研。Se 归一使用 Biswas 主文 PDF 第 4 页表 1、刊补的寿命和环角，以及 NNDC 反应专属早期记录、库仑激发强度。独立辐射振幅代码用于合成自旋和原 40 项注入回代。

## Scope and Reading Depth

原取向 \(s=\sigma/I_i\) 遍历完整区间。三窗闭段和回退以原共同联合高斯误差模型为条件。物理证书采用整数 \(1\to1\) 和半整数 \(17/2\to15/2\) 合成检验，原 40 档仍属 \(5\to4\)。三核使用原实测输入，纯控制参与响应核定。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CF-1 | 四个相接的原 \(26^\circ\) P10 共同通过段合并为 \([-0.34375,-0.314453125]\)。最末段三例严格重复依次至少 68.64250%、88.97083%、68.27526%。 | model-result | continuous-certification | `triple/certificate-fine.json` 的 `original_CI` 及另外三张表 |
| CF-2 | 按径向和定向矩形尾概率的最小值作联合秩，并计入选中活动格的概率，可保一维 68.27% 覆盖。七个原回退点中六个角外包总长缩短，N01 由 30.15° 至 19.06°，仍留小竞争段。 | model-result | proof-and-replay | `derive.md`、`original-26-P10.json`、`angular-lengths.json` |
| CF-3 | 半整数合成 \(17/2\to15/2\) 的原 \(125^\circ\) 响应，在 \([5,10]\times[0.28,0.31]\) 每个生成态有负幅比原像。整数合成 \(1\to1,+1,s\ge1\) 在两原误差全共同高斯相关的严格功效低于 32.05%。 | model-result | interval-replay | `weak-physics/README.md` 的连续同点和有限误差等自旋控制 |
| CF-4 | 原 Se 两分支印刷下端所容许的直达光子份额至多 12.74%，旧较低库仑激发强度及原寿命要求至少 40.1%。两干净峰的乘性响应至少差 4.589 倍。原 665.8 展示门提供具体的响应差异机制。 | model-result | published-source-cross-check | `se-normalization/results.json`；Biswas 表 1 图 1 及 NNDC 80034002/08/14 |

## Competing Interpretations and Limitations

三窗择取使用已知研究案例，运行冻结后只读取本次原观测。联合回退的区间收缩不等同原两侧宽度通过。Se 比较为印刷端点条件，不产生新一维实验混合比。公开原有序峰面积及响应转用仍缺。Pr 和 Au 原证据沿既有逐例回执。

## Extracted Pages

[中文图文报告、独立期刊稿、40/14/11 逐例账本及复算](../../raw/writing/pado/20261201-research/response-profile-study/curve-fallback-continuation-20261211/README.md)
