---
type: source
title: "Se 783.5 先发与末端门同点的有序角类诊断"
title_original: "Ordered detector-pair flags for two same-mean Se 783.5 keV gate responses"
aliases: [Se upstream ordered mark, Se783 two gate witness, Se gate contamination flag]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se 783.5 same-mean gate diagnostic, 2026-12-13"
year: 2026
citation_key: PADOSeUpstreamOrderedMarks20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-diagnostic/manifest.json"
raw_sha256: "544ec6ebffd8e5a36c79ff586b12ea94ff18aae8f6fc34a4e791b8b2d63a2c32"
raw_storage_status: archived-local
archive_required: true
family_file: "raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-family/manifest.json"
family_sha256: "e29bf033ecc8f66a90959361ab33cb2f8e955c42fb3c85f6654e59ad967c3a42"
evidence_sources: [pado-se-upstream-gate-tests-20261212-source, pado-se-original-sort-audit-20261212-source, pado-se-ordered-alias-information-20261212-source]
tags: [pado, se80, detector-response, gate-provenance, identifiability]
---

# Se 783.5 先发与末端门同点的有序角类诊断

## Summary

对 1045.2 等臂和 665.8 固定候选两个精确回到原点的物理态，按洁净近臂事件条件化可消去绝对产额。两态的有序角类标记概率仍可差很大。合并标记同时分离固定 1045.2 原点态和整个 665.8 固定四真窗的 60 倍原点族。

## Bibliographic Record

2026 年 12 月 13 日对 [[pado-se-upstream-gate-tests-20261212-source]] 的两个固定候选作计算。Biswas 等刊补表 I 给出原 Se 谱线、角比和母级。计算的实际有序角槽仍沿候选响应。

## Scope and Reading Depth

先比较两个固定见证，再把下游扩至 60 倍全原点族。标记是用于核定原响应的额外分选资料，混合比反演仍按原两数。允许污染时，每态的选择样本可含不同污染比例和任意标记分布。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SGOM-1 | 目标近臂 $90^\circ$ 的伙伴若属 $115^\circ$ 及折叠方位 $60^\circ/120^\circ$，上/下游见证标记概率约为 8.1290%/57.7053%。再并入 $157^\circ$ 和方位 $60^\circ$ 后为 13.3946%/77.8713%。 | conditional-model-result | directed-mark-probability-bound | [角类及概率回代](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-diagnostic/certificate.json) |
| SGOM-2 | 合并角类的干净单事例二态正确率分别至少 86.6054%、77.8713%。任意标记污染比例至多 12% 时，固定确定规则的最差正确率至少 68.5267%。在 15% 上限下，给定的随机规则仍至少 68.5271%。 | conditional-model-result | closed-contamination-envelope | [模型和概率证明](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-diagnostic/README.md) |
| SGOM-3 | 固定上游标记概率低于 13.3946%，声明的 60 倍下游全原点族严格大于 40%。取六个独立清洁事例，至少两次标记则选下游，上、下游正确率分别至少 81.3525%、76.6720%。5% 污染时仍分别至少 71.1116%、73.4321%。 | conditional-model-result | directed-global-mark-support-and-binomial-test | [全族证书](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-family/README.md) |

## Competing Interpretations and Limitations

现有发表数据未给所需的原逐对净事例。全族概率仍限于固定上游等臂、下游真值窗、声明的曝光上限和精确目标原点。其他目标真均值、门及范围需要独立核验。标记结果未计入原两量验收。

## Extracted Pages

[两固定见证的角类诊断与重放](../../raw/writing/pado/20261201-research/response-profile-study/se-upstream-gate-tests-20261212/mark-diagnostic/README.md)
