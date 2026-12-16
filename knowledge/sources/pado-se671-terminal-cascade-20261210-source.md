---
type: source
title: "⁸⁰Se 671.8 keV 的终端门、中间光子全迹与单点幅比"
title_original: "Se-671.8 terminal gate and intermediate-photon marginalization"
aliases: [Se 671.8 clean 665.8 gate, Se 671.8 traced photon]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Se-671.8 conditional terminal-gate analysis and independently replayed interval certificates"
year: 2026
citation_key: PADOSe671TerminalCascade20261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se671-cascade/manifest.json"
raw_sha256: "92d4caaef2ef15cbc7ceb8dec1cdbcceb5e54a368384ea34195affef70378a50"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-se-acquisition-20261209-source, pado-se-coincidence-provenance-20261210-source]
tags: [pado, mixing-ratio, gamma-cascade, coincidence, confidence-set]
---

# ⁸⁰Se 671.8 keV 的终端门、中间光子全迹与单点幅比

## Bibliographic Record

Se-671.8 conditional terminal-gate analysis and independently replayed interval certificates。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/se671-cascade/manifest.json)，共 9 项。

## Summary

在假设干净 665.8 keV 门、未观测 783.5 keV 中间光子、不固定 $\sigma/I_i$ 和中间线 E2 份额时，原 671.8 keV 读数的精确幅比落在 $(0.03,0.30)$，且有两个不同的正幅比精确解。用原两项误差构造的一维约 68.29% 置信外包络为 $[-0.05,+0.80]$，已核实正负示例及 M1 占优，未通过原幅值精度。

## Scope and Reading Depth

使用原 $\left(-0.55,1.08\right)$ 及原标准误差 $\left(0.20,0.12\right)$。保留 $90^\circ$ 偏振与 $157^\circ/90^\circ$ 角比。物理路径由 Biswas 主文 Fig. 1(b)、补充材料第 3 页式 (2) 和第 16 页表 I 确认。原逐线实际门仍属证据缺口。采用假设方位点阵、组间单位归一和偏振与角比分母共权，通过三条纯控制线校验模型。连续排除包含所有不同 clover 组成的配对，相比存在性见证所用的掩码更宽。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| S671-1 | 783.5 keV 中间光子全迹的二阶与四阶衰减，M1 为 $(1/2,-2/3)$，E2 为 $(-3/14,2/7)$。在中间 E2 份额 0.70 时两阶同时消失，回到名义单线响应。 | model-result | direct | `witnesses.json`，`angular_checks` |
| S671-2 | 原中心存在 $+0.13,+0.22$ 精确回代。两套正权的两个纯控制通道具有完全相同的 $I_{90},Q_{90},I_{157}$。剔除同极角配对后，另有 $+0.13,+0.20$ 精确回代。 | model-result | direct | `witnesses.json`，`cases/same_controls` 与 `cases/exclude_ring_same_controls` |
| S671-3 | 原中心的幅比必要范围是 $(0.03,0.30)$。原误差的正态边缘矩形反演以至少 68.29% 覆盖外包于 $[-0.05,+0.80]$，有 $-0.005$ 和 $+0.60$ 的回代见证。 | model-result | direct | `all-exclusions.json`；`witnesses.json`，`gaussian_opposite_sign`、`gaussian_high` |

## Competing Interpretations and Limitations

相同的目标观测与纯控制强度可来自不同的目标幅比、取向和实际权。两种模型允许时，相同目标采样律无法区分这两个精确解；这不等于给每个已校准固定权的响应判定不可辨。终端显示门与原偏振、原角比分选的关系尚未逐线证明。1449.3 keV 直接支路、addback、能量和时间旁带及中间光子触发都可能影响真实响应。只对目标两轴的原正态边缘赋覆盖。

## Extracted Pages

[核算、见证与回放](../../raw/writing/pado/20261201-research/response-profile-study/se671-cascade/README.md) · [同采集分选核查](../../raw/writing/pado/20261201-research/response-profile-study/acquisition-20261210/README.md)
