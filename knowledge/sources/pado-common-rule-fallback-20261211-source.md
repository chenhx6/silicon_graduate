---
type: source
title: "原 P–ADO 共用报告、覆盖预算回退及实测条件界"
title_original: "Common signed-ratio reporting, residual noncoverage budget, and precision limits for P–ADO"
aliases: [PADO common fallback, PADO three-window rule, O05 O06 common precision, Pr814 control]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 original P–ADO shared reporting and confidence inversion"
year: 2026
citation_key: PADOCommonFallback20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/three-window-common-20261211/manifest.json"
raw_sha256: "4779ae483efeb73e4203395d1b952058521348f53e996f3f8b7279b9a4c143b3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-multi-window-selector-20261211-source, pado-frozen-alias-replay-20261210-source, pado-angle-threshold-20261211-source, lv-2022-evidence-against-wobbling-135pr]
tags: [pado, mixing-ratio, coverage, attainable-precision, statistical-inversion]
---

# 原 P–ADO 共用报告、覆盖预算回退及实测条件界

## Summary

对两原角组，以同一跃迁的 \(P,R_{\mathrm{ADO}}\) 直接触发一维置信区间，每次反演包含全离散高斯取向及整个有号射影幅比域。同一报告器可给多个原注入达到预定精度的区间。一张共用表需要配合共同漏盖预算，原 125° 两小幅案例展示分别可达但共同不可达的相关闭段。新回退条件将活动格用掉的概率扣出，再按尾部检验反演取向曲线。O09 的共律反号同点仍排除原全套严格定量。

## Bibliographic Record

2026 年 12 月 11 日固定原输入连续研究。原测量来源为 Biswas 等、Lv 等、Guo 等主文及刊补。Pr 补查 [同数据来源的 Nd 纯控制及出版元数据](../../raw/papers/gpt/query/20261211-pr813-close-control/manifest.json)。Neyman 构造历史说明回到 [Feldman–Cousins 原稿 III 节及图 1](../../raw/papers/gpt/query/20261211-pado-confidence-belt/manifest.json)。研究所用的正态误差和试验态为工作模型，窄报表使用已知原点作开发。

## Scope and Reading Depth

唯一研究定义、原两几何、原两档误差及原 40/14/11 行身份冻结。本轮复算覆盖原 P10 三窗与双窗、活动闭格的全域最优中心、双窗共同精度对偶、回退的最小残差外包和真实 Pr/Au 的条件响应。合成清洁门和模拟注入依赖实际取向模型与响应，实验事实回到原印刷值与对应分选。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| JRF-1 | 原 26° P10 同一表在 \([-0.34375,-0.3359375]\) 一维覆盖至少 68.27011633%，N05、N06、N07 严格重复至少 68.27076%、86.19046%、68.68375%。 | model-result | continuous-certification | `certificate.json` 的 `three_strict_originals`、`closed_chart_risk_proof` |
| JRF-2 | 原 125° P10 的 O05/O06 在 \([0.49,0.50]\) 可共用一张表。在 \([0.22975,0.3701171875]\)，两个原例各自可过；共用规则的最小功效至多 68.20773%。 | model-result | independent-replay | `old-geometry/positive-certificate.json`、`old-geometry/negative-certificate.json` |
| JRF-3 | 活动格外，以真态漏盖和回退尾概率的和检验候选，再对取向和相关投影。组合覆盖至少 68.27%。压力点 \((-0.335,0.8375)\) 使用选择修正可排除 \([0.0995,0.1005]\)，并包围所有固定相关的全域拟合中心。 | model-result | independent-fallback-check | `fallback-results.json`、`fallback-review/stress.json` 和 `selection-adjusted.json` |
| JRF-4 | 原 Pr 813.2 在声明 \(\pm5^\circ\) 角窗及 814.6 纯 E2 控制高斯边缘的条件例下，总曝光转用比至多 1.008998 时可排除非负及纯 E2。保留已有转用范围有固定响应原误差下 56.51345% 的严格功效上界。 | model-result | independent-replay | `pr813/results.json` 的 `bounds_5deg`、`witnesses` 及原刊控制表 |
| JRF-5 | 原 Au 462.01 的固定清洁门及旧正交方差预算，对每个允许的参考高斯律可用另一个允许的竞争律；按覆盖 0.6827，严格重复至多 62.13124%。 | model-result | independent-replay | `au462/certificate.json` 的 `one_admissible_rival_law_for_every_reference_law_in_old_clean_budget` |
| JRF-6 | 原固定 O09 的 \(+5\) 与 \(-0.464358\) 观测同律，使原窄报严格成功至多 31.73%，与估计器和随机化无关。 | model-result | algebraic-witness | [[pado-frozen-alias-replay-20261210-source]]，原 O09 两误差档 |
| JRF-7 | 原 125° P10 保留全部精确原像时，联合排除连续至 \(\rho=0.42186\)。三个共用报告表从 \(\rho=0.426875\) 连续接到旧正段。首段两例严格重复至少 68.28948%、68.28756%。 | model-result | independent-continuous-replay | `old-geometry/frontier/negative-fit-masked.json` 与三个正证 |

## Competing Interpretations and Limitations

完全取向附近原表直接并用的风险超过预算。单点 PDM 角密度的坐标效应、全域物理多根及实验噪声的分辨力分别核定。三窗闭段较窄，且 N05 的达标余量很小。旧角组的联合可达性在 \((0.42186,0.426875)\) 未决。稿中保留两项观测的原误差。真实联合误差、清洁峰纯度、跨线曝光转用及控制与目标的原事例关系仍需直接记录，Au 和 Pr 的条件界保留这些限制。

## Extracted Pages

[中文研究报告、独立稿、逐例账本及复算](../../raw/writing/pado/20261201-research/response-profile-study/three-window-common-20261211/README.md)
