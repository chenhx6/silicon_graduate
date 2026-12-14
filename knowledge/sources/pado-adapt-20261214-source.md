---
type: source
title: "硒 783.5 keV 共用报告与分幅值段的成功率保证"
title_original: "Common selenium confidence reports with amplitude-specific success events"
aliases: [PADO selenium 30 percent]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Selenium exposure family with shared reporting rules, 2026-12-14"
year: 2026
citation_key: PADOAdapt20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/manifest.json"
raw_sha256: "e24d27b3dfb985267691b57f0f666cce94f005672425b3c9efa0ab2b18ca63bc"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-wide-20261214-source, pado-se-five-ring-20261214-source, pado-se-calibration-path-20261214-source]
tags: [pado, confidence, exposure, selenium]
---

# 硒 783.5 keV 共用报告与分幅值段的成功率保证

## Bibliographic Record

[中文附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/appendix.pdf) · [计算条件与原文定位](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/README.md) · [单点程序](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/observe.py)

## Scope and Reading Depth

沿用 [[pado-wide-20261214-source]] 的 A、B 近臂曝光混合。条件于原两标准误 0.03、联合高斯相关绝对值至多 0.08、固定增益和洁净门。真实取向比 0 至 1、幅比角绝对值至多 89 度。候选 B 的份额为连续干扰参数。

## Summary

每个观测格仅保存一个报告。不同真幅比段允许使用不同的成功事件。对每段先证明可达均值范围，再下包围成功格质量。全域漏盖独立于分段，用三阶 Hermite 展开核查，并以五阶和整数细分复核一阶不决部分。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| AD-1 | B 份额上限 27%，覆盖至少 68.2704%，整格严格重复至少 68.9048%。 | model-result | 152 shared cells | [表与回放](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/h27/audit.json) |
| AD-2 | 上限 30%，覆盖至少 68.2721%，整格严格重复至少 68.4371%。179 格中 78 格对全部十个幅值段有效。 | model-result | 206 segments, exact inverse checks and conditional Gaussian sums | [成功积分](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/h30/check80.json) · [覆盖](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/h30/hermite80.json) · [独立复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/h30/recheck.json) |
| AD-3 | 30% 表在原点给 [−2.2369704,−1.6420535]，拟合中心范围约 [−2.05257,−1.86414]。 | model-result | integer lookup and corner enclosures | [汇总](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/summary.json) |

## Competing Interpretations and Limitations

候选路径与误差带未被实验确认。两张表见过原点，表外返回整个允许域。原真均值格内的严格成功保证不能由单次读数自动认证。39.6% 上界仍有效；中间区间未判。全套注入未通过。

## Extracted Pages

[读数格与方向复核](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/h30/audit80.json) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-adapt-20261214/adaptive.png)
