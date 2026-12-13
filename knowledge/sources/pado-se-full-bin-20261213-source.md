---
type: source
title: "单点 P–ADO 的 Se 完整真均值格精度与同环响应"
title_original: "Full true-mean bin precision and the same-ring response in single-point P–ADO"
aliases: [Se full mean bin, Se 1/64 Gaussian band, Se full-bin confidence table]
created: 2026-12-13
updated: 2026-12-13
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Se full-bin directed P–ADO inference and manuscript, 2026-12-13"
year: 2026
citation_key: PADOSeFullMeanBin20261213
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/manifest.json"
raw_sha256: "8146479481ea2806b24c9198e02fbeb1c03d7b2c46ea7352fd8e2a76587a7be2"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-rounded-certificates-20261213-source, pado-se-compton-mask-20261213-source, pado-mean-neighborhood-20261213-source]
tags: [pado, se80, confidence, discrete-readout, correlation]
---

# 单点 P–ADO 的 Se 完整真均值格精度与同环响应

## Summary

在 Se 783.5 清洁三门等保留候选下，仅原 P、角比和原标准误即可在完整真均值印刷格达到原 20% 的逐态严格精度。在允许的同环伴随权不确定时，另给保原误差的幅比范围。原实验的配对、门和联合误差仍需核定。 [中文报告、作者稿与复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/README.md)

## Bibliographic Record

本 Wiki 的单点 P–ADO 研究，2026 年 12 月 13 日复算记录。实测点定位 Biswas 等《Physics Letters B》881，140929，正文 Table 1 和刊补 §II。模型、概率证书和中文稿按本页清单固定。

## Scope and Reading Depth

核正文实验表、刊补的角比与偏振定义、原观测舍入、物理取向全域及固定报告概率。复算独立高斯、两档小相关带、固定正相关竞争态和有限候选响应的并集。三核逐行表沿前轮原数据与相应证书。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SFB-1 | 原 $(P,R_{\mathrm{ADO}})=(0.18,0.46)$，原双标准误 0.03。真均值格 $[0.175,0.185]\times[0.455,0.465]$ 在固定清洁等保留及 $\lvert\rho\rvert\leq1/128$ 下获得覆盖至少 68.27003185%、严格窄报至少 68.36723806%。相同原点确定区间 $[-2.350000,-1.640856]$ 在另一张表的 $1/64$ 相关带下，分别为 68.27001555%、68.28053506%。代表精确拟合 $-1.99762$。 | model-result | directed fit, coverage and repetition certificates | [逐格复算](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/se/README.md) |
| SFB-2 | 325 格拟合外包的加密重放逐字节一致，195 个格严格收紧。备用基准表在 $+1/128$ 有物理欠覆盖态，新表在该态的覆盖约 68.3830%。全域闭片及宽度约束用有理数独立核对。 | model-result | independent numerical audit and global replay | [审查记录](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/review/robust-deeper-audit.md) |
| SFB-3 | 对固定原候选及每个共同正相关 $\rho\in[0.037740,0.038]$，全域覆盖 68.27% 的规则在完整真均值格内的最坏态严格重复至多 68.269990972%。允许随机化，并偏利计算格外的概率。 | model-result | directed upper bound with direct integration check | [规则无关的相关界](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/rho/README.md) |
| SFB-4 | 允许康普顿同环伴随权在 $[0,1]$ 变化，原名义极角及 $3^\circ$ 半孔径候选均给 $[-30/13,-6/5]$ 外包，原两高斯边缘任意联合依赖的覆盖至少 68.29206341%，且该外包包住原闭舍入格全部全局拟合。 | model-result | marginal projection under continuous response uncertainty | [同环权的并集](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/se/README.md#同环伴随权未知时的并集反演) |
| SFB-5 | 同时允许跨环角比尺度在 $[33/40,1]$ 变化，将两个观测的必要条件同时施加到同一组共享馈入。名义极角和 $3^\circ$ 半孔径均给 $[-30/13,-1.05]$ 外包，原误差覆盖至少 68.29206341%，保留负号与 $E2$ 占优。 | model-result | coupled population-polytope exclusion | [归一变化与联立裁剪](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/se/README.md#同环伴随权未知时的并集反演) |
| SFB-6 | 若同一规则须覆盖不同物理态在对称带内可有的不同高斯相关，相关上限 0.036299 已排除完整真均值格的严格验收，规则无关上界为 68.26999881603%。保全部拟合的有限问题在 18 个真态和 25 个竞争态内可通过到半宽 0.02266，覆盖连续物理域的可达半宽仍为 1/64。 | model-result | mixed-correlation dual and finite positive benchmark | [对称带续算](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/rho/robust-band/README.md) |
| SFB-7 | 全其它 Clover 等权偏振、跨环角比臂均值、$3^\circ$ 半孔径候选，同一原点报 $[-1.588,-1.094]$，代表性精确拟合 $-1.34002$。原对称误差和 $\lvert\rho\rvert\leq1/128$ 下，确定表的全域覆盖及完整格逐态严格窄报至少为 68.40936904%、76.09843194%。 | model-result | deterministic moving-fit certificate with independent continuum replay | [全同环固定规则](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/h1/README.md) |

## Competing Interpretations and Limitations

冻结表围绕历史刊载点训练式设计，证明覆盖固定规则在所有物理态的重复应用。若用同一读数选择表、误差律或响应，必须同时验证选择规则。等保留候选的原有序配对、同环权和联合误差尚未从原分选取得。原理论同律反例 O09 仍成立，整数 40 档为 4 可达、36 排除，半整数补充为 13 可达、27 排除，三核原 25 条维持逐行登记。

## Extracted Pages

[Se 原刊 PDF 第 4 页](../../raw/papers/gpt/query/20261119-pdm-delta-broad/10.1016_j.physletb.2026.140929.pdf#page=4) · [刊补估计量 PDF 第 3–4 页](../../raw/papers/gpt/query/20261120-pdm-response-validation/Biswas2026_80Se_supplement.pdf#page=3) · [报告的真均值格与原分选](../../raw/writing/pado/20261201-research/response-profile-study/pado-se-full-bin-20261213/report.pdf#page=6)
