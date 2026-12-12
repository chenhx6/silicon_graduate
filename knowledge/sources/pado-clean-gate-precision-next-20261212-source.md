---
type: source
title: "单点 P–ADO 清洁门的原误差精度正反证"
title_original: "Strict same-error P–ADO inference at fixed clean coincidence responses"
aliases: [Se four pure controls strict repeat, Pr 450 downstream mixing gate, O09 width-only failures]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "PADO Se four-control fixed clean gate, Pr450 downstream gate and O09 widths, 2026-12-12"
year: 2026
citation_key: PADOFixedCleanPrecision20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/manifest.json"
raw_sha256: "d063b99909a7ca7a869023f8f7bbcbae09bcccb92242369e2e0aa21fb80b7721"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-response-evidence-next-20261212-source, pado-low-spin-paired-rivals-20261212-source, pado-o09-fixed-center-aperture-20261212-source, pado-au462-both-signs-20261212-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr]
tags: [pado, se80, pr135, confidence-coverage, identifiability, mixing-ratio]
---

# 单点 P–ADO 清洁门的原误差精度正反证

## Summary

保持目标原观测、原误差、原角组，遍历完整离散高斯取向。Se 783.5 的同一固定清洁门候选响应与四条纯多极控制的原边缘误差相容，且达到原严格定量门。Pr 450.2 的实际偏振门是下游混合跃迁，固定候选有序响应精确回代原点，但全高斯相关下仍有严格精度上界。半整数有两项新的共用正证，原 O09 在旧禁格之外另发现只因宽度而失败的窄带。

## Bibliographic Record

Biswas 等刊补 PDF 第 3–4 页给五类探测器角组和 P、ADO 构造，第 16 页表 I 给 783.5、812.8、1207.6、1035.2 和 664.5 原读数。主文图 1 的 665.8 keV 是展示门。Lv 等原刊 PDF 第 2 页图 1 和第 3 页表 1 给 450.2 keV 能级和原读数，刊补第 1 页式 (1)–(2)、第 3 页图 5、第 4 页选门段及第 5 页表 1 给角组和真实偏振的 747.3 keV 下游门。Konki 的装置槽只作候选角响应。 [原件和计算清单](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/README.md)

## Scope and Reading Depth

Se 采用同一候选清洁门点阵和固定配对权、原两标准差 0.03 及声明的共同高斯律。四条纯线只检查选定响应的相容性。Pr 使用固定下游门候选 $\kappa=-0.50$、实际偏振门与名义有序权。原 450.2 目标工作标准误 0.095、0.040，按原规则对称化。补充半整数及 O09 均按原声明的名义几何、原注入和联合误差。所有证书均从原输入独立绑定，不更改冻结规格。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CGP-1 | Se 783.5 的四纯线相容固定响应下，原点唯一中心 $-2.0746324$，置信集合 $[-2.465999,-1.68007452]$。零相关时全域覆盖至少 68.85237%，原严格重复至少 79.49955%。 | conditional-model-result | directed-continuous-coverage-and-independent-fit-replay | [原误差正证](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/se783/README.md) |
| CGP-2 | 同一 Se 固定表在共同高斯相关 $[-0.40,0.40]$ 时保留全部相应度量下的拟合中心，覆盖至少 68.34590%，严格重复至少 78.52249%。 | conditional-model-result | closed-observation-cell-and-covariance-continuum | [相关带证书](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/se783/refit-band.json) |
| CGP-3 | Pr 450.2 在声明清洁下游门中唯一精确中心约为 $-0.306952$，原边缘误差置信外包 $[-0.7602,-0.1588]$。在同响应下全共同高斯相关的原 0.10 半宽严格成功率至多 54.7405%。 | source-located-plus-conditional-model-result | independent-helicity-replay-and-common-support-power | [原刊门与严格界](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/pr450/README.md) |
| CGP-4 | 半整数补充 26°/P20 的 $+0.10$ 与 $+0.50$ 用同一固定规则，覆盖至少 69.14624%，严格重复至少 80.11594% 与 82.38354%。补充 40 档为 5 正证、27 排除、8 未判。 | conditional-model-result | exact-integer-bounds-with-global-ellipse-projection | [共用窄报规则](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/halfspin/README.md) |
| CGP-5 | 原 O09 的 322 条新窄带在原真窗内部仍有两侧宽度失败。与旧禁格严格去重后，原共同零相关两档严格成功上界为 6.323698%、6.640240%。 | conditional-model-result | directed-domain-exclusion-and-deduplicated-probability | [只因宽度而失败的反例](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/o09/README.md) |

## Competing Interpretations and Limitations

Se 的四条纯控制允许本候选固定权，无法由原公开汇总值唯一确定该权。Pr 已核实真实偏振门先后，角比门和有序曝光仍为物理条件。Au 的同响应异号相容和严格功效上界仍沿 [[pado-au462-both-signs-20261212-source]]。原 40 档仍为 4 可达、36 排除，完整严格验收未通过。半整数新增正证不改变原整数台账。所有派发的证书与数值复核均在归档保留真实工作范围。

## Extracted Pages

[中文续研报告](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/report.pdf) · [逐线复算](../../raw/writing/pado/20261201-research/response-profile-study/clean-gate-precision-next-20261212/README.md) · [交付核验](../../outputs/plans/20261212-pado-clean-gate-precision-next/acceptance.md)
