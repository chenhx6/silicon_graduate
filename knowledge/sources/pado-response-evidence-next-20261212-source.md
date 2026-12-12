---
type: source
title: "单点 P–ADO 三核原实测响应的条件精度界"
title_original: "Conditional response and strict precision bounds for three P–ADO nuclei"
aliases: [Se joint calibration E2 threshold, Pr 813 all Gaussian correlations, Au 462 gate-ring exposure]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "Se joint confidence projection and Pr/Au measured-response bounds, 2026-12-12"
year: 2026
citation_key: PADOThreeNucleiResponse20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/manifest.json"
raw_sha256: "fa8d1a0485e206e8a775dabe69b6271aa5e4f29e371c32c8ba8e6ccc69d72848"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se-finite-calibration-20261212-source, pado-se-joint-control-20261212-source, pado-composite-belt-20261212-source, biswas-2026-o6-like-80se-polarization-mixing, lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au]
tags: [pado, mixing-ratio, se80, pr135, au187, confidence-coverage, identifiability]
---

# 单点 P–ADO 三核原实测响应的条件精度界

## Summary

固定每条跃迁的原两观测、误差、角组并保留完整离散高斯取向。新证书将 Se 783.5 的有限纯 E2 校准独立高斯投影收紧到 E2 主导侧，给 Pr 813.2 的条件清洁门连续响应族完整共同相关的严格上界，并提出可核验的 Au 462.01 有限外包充分条件。Se 419.1 另得到候选门触发份额下限。原零相关注入复算仍为 4 档可达、36 档排除。

## Bibliographic Record

Se 的两组目标和纯 E2 控制见 Biswas 等刊补 PDF 第 16 页表 I，门候选和分选见 PDF 第 3–4 页及主文图 1。Pr 原极角和目标见 Lv 等主文 PDF 第 3 页表 1、刊补 PDF 第 1 页式 (1)、第 3 页图 4 和第 5 页表 1。Au 见 Guo 等主文 PDF 第 3 页图 3(b)、刊补 PDF 第 1–3 页及图 1(h,i,k,l)，Urban 原级联资料仅核峰身份。 [原件定位和图文报告](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/README.md)

## Scope and Reading Depth

Se 783.5 以两条独立纯 E2 控制的原逆方差合并、共同拟议清洁末端门及单位增益为条件。Pr 证书使用同一组正有序曝光在固定参考态、竞争态回代，目标上界只读取原目标两项量。Au 证明是在近臂残留和两角臂门环总变差的条件族内外包原置信集合。Se 419.1 用原偏振的正态边缘约束候选门的混合份额。各实际清洁门、权重和联合误差仍待原分选核定。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| RN-1 | Se 783.5 采用 $\chi^2_4\le4.72$ 的接受域。割线支撑面证得 $[-1.001,-0.94]$ 连续排除，合并旧全域得外包 $[-7.50,-1.001]$，覆盖至少 68.27480%。严格正权的 $\delta=-1.004$ 可行，联合残差 4.69319892，允许约 50.20% 的 E2 份额。 | conditional-model-result | directed-supporting-plane-proof-and-independent-replay | [分界证书和回代](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/se-pooled/README.md) |
| RN-2 | Pr 813.2 所证 11 维固定有序权族，对于任何共同已知高斯相关（含奇异端点），原 $\pm0.10$ 严格成功至多 53.0472%。另给独立 726.0 的压力测试上界为 57.0549%。 | conditional-model-result | exact-support-line-and-repeated-power-envelope | [原误差重复界](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/pr813/README.md) |
| RN-3 | Au 462.01 门环总变差至多 0.20、环内权偏离至多 2%、剩余增益至少 0.97、近分母残留至多 5% 时，原高斯边缘矩形外包为 $[-39,+0.07]$，纯 E2 角比严格大于 0.660。展示峰心分辨率不足以独立核定残留。 | source-located-plus-conditional-model-result | ring-exposure-separation-and-raster-window-audit | [响应与显示谱审计](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/au462/README.md) |
| RN-4 | Se 419.1 在刊表负小幅比支和清洁末端点环模型中，只添加一个中间方向的偏振小于 0.166。按原偏振一维单侧约 68.27% 界，若混合成分须达到原偏振，两个中间方向都被选择的事件至少贡献原近臂待测峰强度的 2.9369%。 | conditional-model-result | directed-fourier-and-bernstein-bound | [三光子证书及份额](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/se419/README.md) |

| RN-5 | 保持 Se 原边缘误差及同一候选曝光和取向，若目标相关为 $+0.041$、两控制仍独立，则 M1 占优态 $-0.999$ 的联合残差为 4.71793365，进入 4.72 阈值及原任意依赖边缘建域。 | conditional-model-result | directed-dependence-sensitivity-witness | [相关敏感性见证](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/se-pooled/dependence-witness.json) |

## Competing Interpretations and Limitations

Se 的置信投影可定主导多极，原 20% 幅比精度仍受同律双解限制。Pr 条件上的低功效不等同于已核实真实响应。Au 曝光条件在原刊公开信息中尚未达到可核定程度，外包允许正小幅比和负幅比。Se 419.1 的触发份额不能从全采集硬件多重性直接推得。原 O09 两态在冻结输入下同律，原全套严格验收仍未通过。新版报告只加条件证据，冻结问题、原始数据与逐线主台账保留。

## Extracted Pages

[续研报告 PDF](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/report.pdf) · [逐线增量和复算](../../raw/writing/pado/20261201-research/response-profile-study/response-evidence-next-20261212/README.md) · [交付回执](../../outputs/plans/20261212-pado-response-evidence-next/acceptance.md)
