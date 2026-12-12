---
type: source
title: "Se 纯线有限校准误差与单点 P–ADO 的条件精度"
title_original: "Finite pure-control uncertainty and conditional single-point P–ADO precision"
aliases: [Se 783 finite four-controls, PADO cap58, Au 462 reciprocal exposure]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se fixed true-control window and noisy calibration contrast, with reciprocal Au check, 2026-12-12"
year: 2026
citation_key: PADONoisyCalibration20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/manifest.json"
raw_sha256: "56f775a86f9985eb59671638f53752bcef1065321a5472653e20cf2f885f320e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-joint-exposure-frontier-20261212-source, pado-se-calibration-window-necessity-20261212-source, pado-se-cap60-cell-calibration-20261212-source, biswas-2026-o6-like-80se-polarization-mixing, pado-au462-both-signs-20261212-source]
tags: [pado, mixing-ratio, detector-response, confidence-coverage, identifiability, se80, au187]
---

# Se 纯线有限校准误差与单点 P–ADO 的条件精度

## Summary

同一候选清洁门与全离散高斯取向，在四纯线固定真窗下可将 Se 783.5 的全域正证推进到曝光上限 58。将四条纯线原误差纳入抽样后，40 倍内存在原两目标均值精确相同的窗外参数，联合功效上界远低于验收。Au 462.01 对称配对保留率候选也可同时保留异号幅比。原问题和目标两数保持。

## Bibliographic Record

Biswas 等，Phys. Lett. B 881, 140929 (2026)，主文图 1 给 665.8 keV 展示门，刊补式 (2) 和表 I（PDF 第 16 页）给原测量对及四条纯控。Guo 等，Phys. Lett. B 828, 137010 (2022)，刊补图 1(h,i) 定位 313 keV 翼窗及 316+400 keV 合谱。Urban 2020 学位论文表 3.1、图 3.11 与 3.15 定位独立 AFRODITE 级联及 471 keV 峰区。Pr 原量和门序沿 Lv 等主文表 1、刊补图 3。

## Scope and Reading Depth

Se 使用目标两项原标准误 0.03、40/33 候选点槽与共同臂间增益 1。条件置信表只读取目标两项。联合反例可以额外读取随机纯线校准，保持各标准误和声明的十维共同高斯统计模型。全部母态取向独立遍历规定的离散高斯范围，有符号射影幅比含纯 E2。Au 响应用候选的全正对称配对保留率，原实际净峰与联合误差仍缺。三核 25 条台账对账逐行，名义反演与实际响应核定分开。 [报告与完整档案](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/README.md)

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| JNC-1 | Se 固定真窗的曝光上限 58 下，连续原点区间 $[-2.420399,-1.776001]$，全域覆盖至少 69.80000%，严格重复至少 69.10906%。原两位小数完整舍入表报 $[-2.395199,-1.807601]$，严格重复至少 68.78389%。两表均重放连续参数域。 | conditional-model-result | directed-parameter-coverage-and-independent-cell-audit | [58 倍和舍入证书](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/se58/README.md) |
| JNC-2 | 若原控线误差进入抽样且真窗不固定，臂内权比低于 40 的 $-2.071398$、$-1.65$、$-2.487$ 精确同目标均值。联合独立原高斯误差、允许程序读取四控时，严格重复至多 45.12241%。若只读目标两量，至多 31.73%。另有相对中心向上相差 28.068% 的同点竞争态 $-1.49$。 | conditional-model-result | directed-two-rival-dual-and-separate-quadrature | [联合反例、观测球与复算](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/finite-calibration/README.md) |
| JNC-3 | 用原纯控标准误作独立验证，固定窗界在可行 Se 锚点上的新校准启用率至多 31.56592%。为区分特定同点对，控线单独改善的必要信息量也有界。 | conditional-model-result | directed-normal-test-and-exact-physical-rival | [窗验证设计](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/finite-calibration/validation-design.json) · [必要量](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/finite-calibration/forecast.json) |
| JNC-4 | Au 462.01 在全正且互换角色时配对保留率对称的候选响应中，原误差矩形仍容纳 $-0.15,+0.012$。固定候选原点的 $\pm0.10$ 严格重复对任意共同高斯相关至多 40.01767%。 | conditional-model-result | directed-gated-response-and-independent-angular-replay | [Au 翼窗和对称响应](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/au462/README.md) |
| JNC-5 | 三核原数据逐行对账 25 条，其中 14 条名义混合反演、10 条纯控和一条目标偏振缺项。原整数主网格 4 可达、36 排除，补充半整数 13/27。 | evidence-reconciliation | hashed-original-input-and-proof-references | [原实验逐行台账](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/experimental-audit.json) |

## Competing Interpretations and Limitations

固定窗按真纯控响应筛选候选族，随机读数与真均值不同。反例可通过预先设置的观测球，不能解释为某个窗外幅比已由实验单独测出。相同两目标真均值的回代用候选曝光，真实逐对响应待原始数据。现有条件证据不改变原严格全套未通过状态。

## Extracted Pages

[补充报告](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/report.pdf) · [更新的中文期刊作者稿](../../raw/writing/pado/20261201-research/response-profile-study/joint-exposure-noisy-controls-20261212/journal-npr-revision/README.md) · [完整质量验收](../../outputs/plans/20261212-pado-noisy-controls/acceptance.md)
