---
type: source
title: "硒单点 P–ADO 同点支的纯线有序角对核验"
title_original: "Pure-transition ordered-pair diagnostic for same-point Se P–ADO aliases"
aliases: [Se pure ordered pair calibration, PADO Se twin response discriminator]
created: 2026-12-13
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Se P–ADO pure-transition paired event count diagnostic, 2026-12-13"
year: 2026
citation_key: PADOSePurePairDiagnostic20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-ordered-pair-diagnostic-20261213/manifest.json"
raw_sha256: "a6a83f26bd1a3a33b9d2db4ec0aeeee2922f308ab7a3f8c90ba8e5cada8b61e2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-pair-exposure-20261213-source, pado-se-sort-provenance-20261213-source]
tags: [pado, se80, ordered-pair, calibration]
---

# 硒单点 P–ADO 同点支的纯线有序角对核验

## Bibliographic Record

Se P–ADO pure-transition paired event count diagnostic, 2026-12-13。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/pado-ordered-pair-diagnostic-20261213/manifest.json)，共 9 项。

## Scope and Reading Depth

核对纯线角对分布及有限曝光下的矩形投影。目标估计与控制计数分开。

## Summary

在声明的共同清洁末级门及原相同目标两量下，硒 783.5 keV 的 $-1.36,-1.13$ 两个候选分别可以回代纯线角比 1.72。遍历两个幅比各自的原点全部取向，至少一臂纯线有序角对分布的总变差超过 0.0560648。以 812.8 keV 各类有序净计数构成一个分数，按原门独立净事例建模时，每臂 677 个独立事例已足以使两种方向的单侧误判各不超过 31.73%，每臂 1766 个对应 5%。这是两种指定响应解释的纯线资格核验。未将控制计数用于目标估计。实际事件共享及旁带仍需原记录。 [证明、复算代码和定义](../../raw/writing/pado/20261201-research/response-profile-study/pado-ordered-pair-diagnostic-20261213/README.md)

另对该研究的 40% 曝光下限宽族，原误差 1.41 倍矩形投影在一个原真均值格内的真 $\delta=-1.33$ 态严格窄报至多 67.38219%。用在纯线资格及增益限制内的连续权重插值扩大竞争观测域，以有向积分证明其并事件概率至少 32.61781%。上界只约束此固定矩形报告构造。 [条件矩形反证](../../raw/writing/pado/20261201-research/response-profile-study/pado-ordered-pair-diagnostic-20261213/repeat-projection.md)

## Key Results

| 核验项 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 两种指定响应的有序角对判别 | model-result | direct | `pure-marks.json` |
| 固定矩形投影的竞争观测域 | model-result | direct | `repeat-projection.md` |

## Competing Interpretations and Limitations

计数判别依赖独立净事例。共享事件、旁带和实际曝光仍需核查原记录。

## Extracted Pages

`pure-marks.json` 和 `repeat-projection.md`，连续竞争观测域见 `repeat-continuous-rivals.json`。
