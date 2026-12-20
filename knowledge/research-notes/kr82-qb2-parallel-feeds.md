---
type: research-note
title: "⁸²Kr QB2 16⁺ 四条上馈线的并列馈入证据边界"
aliases: [82Kr QB2 parallel feeders, 82Kr 16+ feeder coincidence]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rajbanshi-2024-82kr-antimagnetic-rotation]
created_from: "bounded coincidence-evidence audit"
promotion_target: kr82-critical-point-antimagnetic-rotation-and-wobbling
nuclei: [82Kr]
observables: [gamma-gamma-coincidence, DCO, level-placement, side-feeding]
tags: [82kr, QB2, coincidence, side-feeding, 16plus]
---

# QB2 的四条高能线是否独立证明 16⁺ 并列馈入？

## Research Trigger

Rajbanshi 2024 图 3 和正文报告 1173.0、1354.0、1740.0、1853.0 keV 四条线彼此不符合，但均与下方 QB1 级联同现，并据此将它们并列放置为馈入 16⁺。需要区分能级放置证据和独立母态/侧馈证据。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| QB2-FEED-1 | experimental-fact | direct | PRC 109, 064308, p.4, Fig.3 and p.5 Table I | Four lines have relative intensities 3.2(4), 2.9(4), 2.4(4), 1.9(4) and DCO 0.90(11), 0.88(9), 0.96(9), 0.86(9). |
| QB2-FEED-2 | experimental-fact | direct | p.4正文 and Fig.3 caption | The paper says the four lines are mutually non-coincident and coincide with the lower QB1 gate list. |
| QB2-FEED-3 | our-inference | indirect | system/scripts/kr82_qb2_parallel_feed_audit.py | The statement supports parallel placement into the 16+ level, but no per-feeder covariance or event counts are published. |

## Provisional Reasoning

Mutual non-coincidence is consistent with four alternative upper feeding paths. It does not by itself distinguish independent parent states from low statistics, gate efficiency, unobserved shared branches or incomplete triple-coincidence sensitivity. The lower QB1 coincidence establishes the common downstream structure more directly than the independent status of the four feeders.

## Assumptions

The paper's coincidence statement is taken literally. No numerical detection efficiency, gate width, random-window subtraction or per-line coincidence significance is reconstructed from the figure.

## Competing Explanations

The four lines may be separate high-lying parent states, unresolved weak cascades, or different branches whose mutual coincidence was below sensitivity. Shared stopping and sidefeeding assumptions also couple the inferred 16+ lifetime to the feeder assignment.

## Transfer Conditions

The result supports the published level placement and the need to treat the four lines separately in a gate scan. It cannot be used as four independent sidefeeding measurements or as proof of four independent parent states.

## Failure Conditions

If the original triple-coincidence cube shows significant mutual peaks after efficiency and random corrections, the parallel-feeder interpretation must be revised. If the four lines share a common unresolved upper state, the sidefeeding model must be rebuilt.

## 2026-12-20 GTT 与并列馈入边界

Rajbanshi 2024 第 5 页和图 5 说明，只有 $10^+$、$12^+$ 有足够统计执行 GTT。
$14^+$、$16^+$ 的侧馈时间由低能状态外推，1662.4 keV 的 $0.52$ ps 是线形拟合输入的
有效寿命上限。它支持表 I 的界限，但不能提供独立的 $16^+$ 完整寿命。

四条高能线互不符合且分别与低能 QB1 级联符合，这个拓扑支持并列馈入的能级放置。
公开图表没有逐线事件数、随机窗、效率校正后的互符合上限或共同侧馈协方差，因而
不能把四条线当作四次独立侧馈测量，也不能从当前材料构造 16⁺ 末点的联合寿命似然。

正文 Figure 3 的 gate list d 还给出一个门条件例外。1173.0、1354.0、1740.0 和
1853.0 keV 四条线与下方 QB1 级联共同出现，但 1383.0-keV 线被排除在该共同符合
集合之外。这个细节支持更精确的门拓扑记录，不能用“所有 QB1 线均共同符合”概括。

## Open Questions

The original triple-coincidence cube and efficiency-corrected pairwise limits are missing.

## Falsification or Reverse Tests

Use each of the four lines as an upper gate and inspect all pairwise triple-coincidence projections with random-window controls. Report net counts, efficiency-corrected mutual coincidence limits and a joint sidefeeding profile for the 1662.4-keV line.

## Promotion or Rejection History

2026-12-19，保留为 provisional placement/evidence-boundary audit.

## Reproducibility

Run `python3 -B system/scripts/kr82_qb2_parallel_feed_audit.py`. The receipt is `outputs/l4/20261219-kr82-qb2-parallel-feeds.json`.
