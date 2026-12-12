---
type: source
title: "单点 P–ADO 的相同观测竞争解与有限校准"
title_original: "Single-point P–ADO inference with equal observation laws and finite response calibration"
aliases: [single-point PADO same ten means, Se783 cap60 correlation, Au376 seven gates, O09 count law]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "PADO common calibration aliases and precision, 2026-12-12"
year: 2026
citation_key: PADOCommonCalibrationAliases20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/manifest.json"
raw_sha256: "bfe88c55b3c2c9477ded0203258268104f815ef7b55070cf5678674247fef733"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-cap59-coverage-20261212-source, pado-joint-noisy-controls-20261212-source, pado-o09-fixed-center-aperture-20261212-source, pado-marked-counts-20261212-source, pado-se-original-sort-audit-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, se80, au187, identifiability, detector-response]
---

# 单点 P–ADO 的相同观测竞争解与有限校准

## Summary

保持原目标两项、标准误、角组及完整离散高斯取向。Se 783.5 keV 的 60 倍固定真窗正证覆盖独立误差与小相关闭带。使用原误差随机标定时，两套 59 倍相同观测反例证明真响应窗是实质前提。Au 376 七门补充响应转用检验。O09 的固定单光子泊松标记模型可在未知绝对产额下严格等分布。

## Bibliographic Record

Biswas 等 Phys. Lett. B **881**, 140929 (2026)，主文图 1、补式 (2)、补表 I。Guo 等 Phys. Lett. B **828**, 137010 (2022)，Fig. 3(a) 与刊补 Fig. 1，Urban 学位论文图 3.1 与表 3.1。原注入 O09 沿冻结 $5\to4$、$125^\circ/90^\circ$ 和两档原误差。

## Scope and Reading Depth

Se 取清洁 665.8 候选末端门、40/33 有序槽、同近臂权和单位臂间增益。固定真窗条件下目标表只读原两量。带误差纯线的联合球为响应诊断。Au 的谱线份额与门权为声明模型。O09 停止实验只作理论灵敏度检验。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CCA-1 | 四纯控真窗、连续目标独立高斯、曝光比至多 60 时，原点报 $[-2.420399,-1.784201]$。全域覆盖至少 68.27005924%，逐原点态严格重复至少 68.30242158%。全部原点联合中心在 $[-2.180,-2.035]$。各态相关可在 $[-0.025,0.025]$ 变化时，同表的相应下界为 68.27218689%、68.27072658%。 | conditional-model-result | cross-checked-directed-continuous-coverage | [连续独立证书](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/se60/README.md) · [相关闭带](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/se60-correlation/README.md) |
| CCA-2 | 随机纯控模型下，59 倍内可找 $-1.2865984,-1.9310410$，原两目标与四控制的八个均值全部相同。共同加性误差时，每态严格成功至多 31.73%。固定一套曝光和同一纯控取向时，也有约 $-1.2793896,-1.7916454$ 的双解，较小幅值态相对半宽小于 40.03908% 时仍有同一上界。 | conditional-model-result | exact-weight-system-and-equal-laws | [十均值](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/certificate.json) · [同一曝光](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/fixed-exposure.json) |
| CCA-3 | 59 倍候选族的 68.27% 合并和未合并纯控联合球分别给 $(-3.95,-1.12)$、$(-4.50,-1.04)$ 的幅比外包。$-3.60,-1.20$ 都能精确生成原目标读数且进入两球。两点纯控预测各自不同。 | conditional-model-result | interval-checked-membership-and-Bernstein-closed-support | [幅比投影](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/finite-calibration/README.md) |
| CCA-4 | Au 376.0 keV 近角展示谱在半像素模型下给两门占比至少 0.534216，比各门等接受率和只纳入一个 471 成员的候选上限 0.512535 高。不同门接受率的正权示例同时复现两臂展示范围和原点。在声明候选族中，原 $\pm0.10$ 严格重复至多 57.4876%。 | conditional-model-result | candidate-cascade-closure-and-directed-power | [七门重放](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/au376/README.md) |
| CCA-5 | 固定目标标记核下，各计数均值只依赖 $P,R_{\mathrm{ADO}}$ 和绝对产额乘近角强度。O09 的绝对产额可相对缩放为约 0.891736 以匹配整组计数律。依赖停止预算反转的两态正例说明即使两个边缘和误差完全相同，已知的不同数据律仍可能增加信息。实际数据不能由固定误差条识别该律。 | mathematical-and-model-result | exact-rate-factorization-and-count-diagnostics | [计数层的同律与替代律](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/count-law/README.md) |

## Competing Interpretations and Limitations

原主网格仍 4 可达、36 排除，补充半整数 13 可达、27 排除。实验原刊 25 条对账沿已冻结名单。真实 Se、Pr、Au 分选和误差联合律仍未核定。条件证书不能直接指认三核实际幅比的新增定量值。原生目标保持进行。

## Extracted Pages

[中文图文报告、作者稿及统计复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-common-calibration-aliases-20261212/README.md) · [文档验收](../../outputs/plans/20261212-pado-common-calibration/acceptance.md)
