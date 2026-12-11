---
type: source
title: "Se 783.5 冻结曲线管的下界和 N06 数值报告保护"
title_original: "Frozen-tube repeat lower bound for Se 783.5 and a numerical report guard for N06"
aliases: [Se 783.5 zero-correlation tube, N06 repeat numerical guard]
created: 2026-12-11
updated: 2026-12-11
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 11 frozen repeat audit computational addendum"
year: 2026
citation_key: PADORepeatFollowup20261211
raw_file: "raw/writing/pado/20261201-research/response-profile-study/repeat-audit-followup-20261211/manifest.json"
raw_sha256: "e5657ec0b2e6f853e500b9aa1000822f22f447b3a97f627c8e713e68dd2eef11"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-repeat-audit-20261211-source, pado-joint-validation-20261211-source, pado-gaussian-sweep-20261211-source]
tags: [pado, 80se, mixing-ratio, alignment, frequentist-coverage]
---

# Se 783.5 冻结曲线管的下界和 N06 数值报告保护

## Summary

Se 783.5 原两项误差不变，在固定名义单光子响应和已知零相关中，冻结数学曲线管严格重复至少 73.75893%。N06 P10 经逐格中心并入与数值外包校验后，可执行规则严格重复至少 70.39177%。N01 P10 另有一张可保护未知带内相关的共用规则。前版图文和本次续证并列保存。

## Bibliographic Record

2026-12-11 计算附记。Se 实验读数和角组来自 Biswas 等，Phys. Lett. B 881, 140929 (2026)，PDF 4 表 1；同刊补 PDF 16 表 I。书目与反演证据沿 [[pado-repeat-audit-20261211-source]]。

## Scope and Reading Depth

按原真值窗、逐次全域中心的绝对和相对宽度、精确根及纯 $E2$ 全域检查两个未被原冻结规则排除的案例。复算完整数字与闭格掩码，原实验门响应与实际协方差留在证据边界。

## Key Results

| ID | 结论 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRF-1 | Se 783.5 的全域曲线管在名义已知零相关时，严格重复概率下界 73.75893%，原账本算法上界约 83.0049%。原中心为 $-1.586446$，原点外包约 $[-1.752674,-1.442254]$。4648 个闭格同时通过真值纳入、全中心纳入及宽度检查，按向外有理端点执行数值规则。 | model-result | direct-computation | `se783-tube.json` 的 `bound`、`counts`、`convex_response_image` |
| PRF-2 | N06 P10 的闭格数值保护窗可外包数学扫掠和全部拟合中心。10,565 个格的每个端点对所有拟合中心的宽度均小于 0.10，故可执行报告继承 70.39177% 的中心并入正式下界。 | model-result | direct-computation | `n06-numerical-guard.json`、`n06_envelope.py` |
| PRF-3 | 已知零相关冻结数学规则的 54 行结果已补足两条正例及其余 52 行的原算法专项排除。原全套仍由 O09 反号同点方法无关地排除。 | model-result | direct-computation | `acceptance-matrix.json` 的 `frozen_rule_followup_20261211` |
| PRF-4 | N01 P10 的共用表在 $[-0.993,-0.9735]$ 保持覆盖，在 $[-0.993,-0.9738]$ 严格重复至少 68.30123%。原三张子带表任一直接转用均有欠覆盖反例。共用表在 $-0.9735$ 的严格重复上界为 68.24849%。 | model-result | direct-computation | `n01-combined/certificate.json` 的 `common_rule`、`baseline_mergers`，`n01-combined/endpoint.json` |

## Competing Interpretations and Limitations

Se 曲线管已给出固定名义响应的一维覆盖及重复精度。两个真实符合响应候选仍可对同一个 Se 原读数组合给出不同有符号幅比，因此不能将名义点角结果用作已经核验的实测数值。Se 与 N06 均另有可执行的有限深度闭格保护，原点与已核验的数值外包取交。格外返回完整射影域。

## Extracted Pages

[续证说明、算例及运行入口](../../raw/writing/pado/20261201-research/response-profile-study/repeat-audit-followup-20261211/README.md) · [前一版报告和期刊稿](../../raw/writing/pado/20261201-research/response-profile-study/frozen-rule-audit-20261211/README.md)
