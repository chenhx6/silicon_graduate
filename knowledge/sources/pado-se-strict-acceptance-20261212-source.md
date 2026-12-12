---
type: source
title: "⁸⁰Se 的严格逐态精度与固定终端门双解"
title_original: "Strict pointwise precision and fixed terminal-gate aliases for 80Se"
aliases: [Se 783.5 refined strict repeat, terminal gated Se aliases, Se centre adaptive rule]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se centre-adaptive strict inversion and fixed terminal gate aliases, 2026-12-12"
year: 2026
citation_key: PADOSeStrictAndGate20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/manifest.json"
raw_sha256: "419b8ebc651b88f0f97cb8f4f70567d606719240bba3ea3fa865293385574a3c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-center-precision-20261212-source, pado-se-fiber-precision-20261212-source, pado-composite-belt-20261212-source, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, se80, mixing-ratio, confidence-coverage, identical-likelihood]
---

# ⁸⁰Se 的严格逐态精度与固定终端门双解

**相干迹修订。** 本快照的 E1 角比核对未观测的中间 E2 光子作迹时遗漏了同一个光子磁量子数通道内的相干项。SSA-5 的原曝光和取向回代数值由 [[pado-se-joint-control-20261212-source]] 取代。修正后重求的共同曝光仍允许这两个目标精确解，E1 角比精确复现，偏振落在其原误差范围内。直接两光子的目标与纯 E2 控制证书沿本快照核验。

## Summary

固定 Se 783.5 的原观测和误差，在条件单光子模型下用保覆盖的中心调整规则核证各组半宽 4.875° 的原点同均值族逐态严格精度。另在清洁终端门双光子核中，给出通过同两个纯 E2 控制而目标仍精确双解的固定响应。664.5 纯 E1 原角比也能与双解共存。统计可达条件与真实分选响应分开。

## Bibliographic Record

本轮采用 Biswas 等，*Physics Letters B* **881**, 140929 (2026)，主文图 1、表 1 和刊补第 3–4、16 页。候选有序探测对口径与原 14 台极角照配，方位候选见 `gate-inputs.json`，对照同装置分选的 $^{79}$Se 与同次 $^{82}$Kr 论文。反演的连续域、原误差工作口径及原 40 档范围见唯一冻结定义。 [原件定位和双光子核](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/gate-audit.md)

## Scope and Reading Depth

目标保持 $(P,R)=(0.18,0.46)$、两个原误差 0.03 和 $90^\circ/157^\circ/90^\circ$。$\sigma/I_i$ 遍历全部高斯布居，含完全与平坦取向端点。统计规则的覆盖条件为共同独立高斯。真终端门见证的曝光和臂间增益在两个相容真态之间固定。控制只用于校准响应。三核实际逐对曝光未获得。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SSA-1 | 原各组角中心、独立任意非负角权各半宽 4.875°，同一保中心规则给全域覆盖至少 68.27002%，原点同均值各生成态严格重复至少 68.36609%。同一次全部成功的下界 66.42396%。这轮对各 5° 给当前下界 68.24297%。 | conditional-model-result | certified-one-sided-masks-and-continuous-exact-fits | [逐态区间及概率](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/strict4875.json) |
| SSA-2 | 原点固定观测格的全精确中心外包 $[-1.62026,-1.45868]$，规则的单点置信集合外包 $[-1.75229,-1.32665]$。原点自身的真生成幅比域外包 $[-1.620,-1.468]$，二者用途不同。 | conditional-model-result | directed-readback-of-one-point | [原点读表](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/point-result.json) |
| SSA-3 | 6° 的逐态裁剪对偶即使加入窗内中心冲突，放松上界的逐态下确界仍夹在 68.44200%–68.47143%。没有证实严格逐态可达，方法限制来自只约束一个真态的成功函数和精确中心。 | mathematical-model-limit | clipped-density-dual-certificate | [上界的下限证明](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/upper-clip.md) |
| SSA-4 | 两条零自旋纯 E2 控制共用清洁终端门可预测同一 $(P,R)=(0.39,1.69)$。在同一固定 $K=1$ 响应、各臂对权比小于 160 时，目标的 $\delta=-2.75,-1.82$ 均原样回代，同律下各态严格成功至多 31.73%。 | conditional-model-result | exact-linear-exposure-and-helicity-check | [终端门原件](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/gate-audit.md) · [较低曝光对比见证](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/gate-contrast.json) |
| SSA-5 | 在同样两条纯 E2 控制和目标双解约束下，另有一个固定 $K=1$ 的正权见证同时精确给 664.5 纯 E1 的原 ADO 0.58。此见证该线取向 $\sigma/I_i\simeq0.386779$，各臂对权比小于 165，未使用 E1 偏振作为共同约束。 | conditional-model-result | independent-branch-kernel-and-fixed-response-contraction | [E1 交叉控制](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/cross-edge.json) |

## Competing Interpretations and Limitations

任意正角权的统计证书属于单光子响应。清洁终端门见证未确认是实际采集的响应，也不证明所有满足纯控制的曝光都有双解。表列对比是存在性上界，尚无真实逐对净峰、平坦曝光或原偏振与 ADO 的掩码对应。原 $5\to4$ 共 40 档逐字节重放，仍为 4 档可达、36 档排除。实验点的条件结果保持独立，原全套严格验收尚未通过。

## Extracted Pages

[本轮图文说明与复算](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/README.md) · [精确双解和精度窗图](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/gate-windows.pdf) · [原件和代码清单](../../raw/writing/pado/20261201-research/response-profile-study/se-strict-acceptance-20261212/manifest.json)
