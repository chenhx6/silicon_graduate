---
type: source
title: "Se 783.5 keV 的伴随能窗、Kr 近峰和臂归一取证"
title_original: "Same-acquisition side-gate peak shapes and response provenance for the Se-80 783.5 keV P–ADO point"
aliases: [Se783 gate window Kr 1044, 1177 feeder gain audit, 80Se original companion spectra]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: public-source-retrieval-audit
reading_depth: read
canonical_source: "Se783 companion-window audit with original INGA campaign Kr documentation and Meyer 1983, 2026-12-13"
year: 2026
citation_key: PADOSeGateWindowAudit20261213
raw_file: "raw/papers/gpt/query/20261213-pado-se-gate-window-audit/manifest.json"
raw_sha256: "58d8d02d56b65b3bb93e75f123047186db32a15029b77d1e1a8f11462b118f46"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-original-sort-audit-20261212-source, pado-se-upstream-gate-tests-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, kr82, gate-provenance, detector-response]
---

# Se 783.5 keV 的伴随能窗、Kr 近峰和臂归一取证

## Summary

补核同次 Kr 原刊、会议原件与相邻 Kr 谱线的独立原实验。已知的公开峰形能量信息约束候选伴随窗，仍不足以确认为 Se 783.5 的原 ADO 分选。

## Bibliographic Record

Rajbanshi 等 Phys. Rev. C **111**, L061301，刊补 PDF 第 13 页 Fig. 4。该组的 Kr Phys. Rev. C **109**, 064308 (2024)，PDF 第 3–4 页及 Fig. 3。Rahaman 等 Phys. Rev. C **113**, 014309 的采集谱系与同批会议原件。Meyer 等 Phys. Rev. C **27**, 2217 (1983)，Tables I、V。Se 原刊图 1，刊补方法及表 I。

## Scope and Reading Depth

已数字化两套相同采集谱系的展示峰。候选窗口和旁带敏感性有直接复算。原 Se 逐线分选、Doppler 校正、臂接受和联合误差未从公开展示中确认。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SGW-1 | 原 Kr 1044.2 的两臂展示 FWHM 约 3.05–3.24 keV。候选 \(1045.2\pm1.0\) keV 伴随窗在所核旁带模型中允许约 25%–26% 的 90° 峰与约 32% 的 157° 峰。这个份额并不测量 Se 783.5 的污染率。 | digitization-model-result | vector paths and displayed scale | [归档数字谱](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/README.md#the-10441045-kev-window) |
| SGW-2 | 同次 Kr 有 1173.0 keV 线和约 1180 keV 的竞争馈入，独立 Meyer 实验确认 1180.4(2) keV 与 777 keV 符合。Se 两上游纯 E2 线是替代馈入，因此洁净的二者 AND 无同级联产额。 | direct-report and task-inference | independent in-beam table and level-scheme topology | [轨迹和级联出处](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/README.md#the-1177-kev-window-and-multi-gate-evidence) |
| SGW-3 | 1177.1 清洁纯门任何角权有 \(R/K\ge0.50\)，上一候选近臂支持 \(x\le0.617\) 时有 \(R/K>0.6393\)。原 33/40 的简单求和增益在这两个角支持模型中的意义不同。 | conditional-model-result | exact quadratic forms and Bernstein proof | [算式与原臂权敏感性](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/extracts/gain-bounds.json) |

## Competing Interpretations and Limitations

候选窗口中有 Kr 伴随光子不表示 Kr 在 Se 目标峰有同样的比例。实际应按两臂原信号和旁带通道对照 776.6、783.5、665.8 和 1449.3 keV 级联，并保留原冲击矩阵、Doppler 校正与联合分选信息。原 ADO 式不能核定逐线的实际窗、去重逻辑、峰形与归一。

## Extracted Pages

[原件、谱图、复算及访问边界](../../raw/papers/gpt/query/20261213-pado-se-gate-window-audit/README.md)
