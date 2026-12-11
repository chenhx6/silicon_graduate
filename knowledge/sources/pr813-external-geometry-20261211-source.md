---
type: source
title: "JUROGAM/SAGE 公开几何对 Pr 813.2 原角响应的可转用范围"
title_original: "Public JUROGAM/SAGE geometry and its applicability to the Pr 813.2 response"
aliases: [Pr813 JUROGAM acceptance, Saxen SAGE detector configuration audit]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: public-source-retrieval-audit
reading_depth: read
canonical_source: "Pakarinen JUROGAM 3 and public Saxén SAGE instrument geometry"
year: 2026
citation_key: Pr813ExternalGeometry20261211
raw_file: "raw/papers/gpt/query/20261211-pr813-response-geometry/manifest.json"
raw_sha256: "a5188125864263a3efee1a094398a3217c287f9ede118956acb1002618b51315"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-pr135-same-campaign-gates-20261209-source, pado-pr-known-response-precision-20261210-source]
tags: [135pr, jurogam, sage, detector-response, pado]
---

# JUROGAM/SAGE 公开几何对 Pr 813.2 原角响应的可转用范围

## Summary

保存公开 JUROGAM 3 / SAGE 软件、仪器正文及数据目录记录。公开对象可核实探测器布置、代码角定义及外部数据谱系。Pr 813.2 的运行级角权和同门协方差缺件仍保留。

## Bibliographic Record

Pakarinen 等，Eur. Phys. J. A 56 (2020)，DOI `10.1140/epja/s10050-020-00144-6`，装置第 2 节及图 7。Saxén 等 JATS 原件 `PMC12644196` 第 2–3 节及数据、代码声明。官方软件快照 `swh:1:dir:c9db6dc09d7a9e90646cb88feadc6ccd2366158b`。Etsin 数据对象为 `JYFL-ACCLAB-S07`。

## Scope and Reading Depth

原件核到实际模拟配置和构造坐标、探测器环计数、相关公开数据身份，以及三条 Metax 目录查询的返回材料。未将装置名义角与同一原采集的门后有效角矩直接等同。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PEG-1 | 仪器文中的 6.5° 用于特定多普勒算例，不能直接确定 Pr 796 keV 门的有效角权。 | task-inference | primary-source | Pakarinen 第 2 节、图 7 |
| PEG-2 | `Sage.detector` 的 34 个配置块包含 133.57°、75.5° 和 104.5° 环，缺 157.6° 环。`Jurogam.cc` 给出 clover 参考半径的构造方式。 | direct-report | raw-record | `Sage.detector`，`Jurogam.cc`，`instrument-audit.json` |
| PEG-3 | Etsin 配套对象为利用 SAGE 的 188Pb S07。Metax 在本次查询范围内未取得 Pr 813.2 的原分选对象。 | direct-report | archived-record | `etsin-s07-datacite-metadata.json`，`fairdata-metax-135pr.json` |

## Competing Interpretations and Limitations

通用几何、旧模拟配置和另一采集的绝对效率可以帮助识别应核对的字段。Pr 的实际活道、角比择门、极角矩与有序曝光依赖原运行。目录空结果不扩展至本次未查的全部资料。

## Extracted Pages

[原件、哈希和具体配置](../../raw/papers/gpt/query/20261211-pr813-response-geometry/manifest.json) · [有限角证据与运行边界](../../raw/writing/pado/20261201-research/response-profile-study/response-robustness-20261211/pr813/README.md)
