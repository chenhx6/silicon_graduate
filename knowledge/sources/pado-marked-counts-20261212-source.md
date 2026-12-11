---
type: source
title: "单点 P–ADO 的固定计数界与半整数自旋解析反演"
title_original: "Fixed-count bounds and analytic half-integer-spin inversion for one P–ADO point"
aliases: [PADO marked Poisson counts, O09 scalar partner gates, 135Pr polarimetry readback]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 12 P–ADO marked photon count and Pr readback study"
year: 2026
citation_key: PADOMarkedCounts20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/manifest.json"
raw_sha256: "71a7b0579c0423d4732026970331e562f709cbdf7ee34c20142b6cd851bb1a83"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-state-dependent-likelihood-20261212-source, pado-composite-belt-20261212-source, lv-2022-evidence-against-wobbling-135pr, herzan-2015-193bi-spectroscopy]
tags: [pado, mixing-ratio, identifiability, poisson-counts, coincidence-gates]
---

# 单点 P–ADO 的固定计数界与半整数自旋解析反演

## Summary

固定单光子探测下，O09 点角的两态完整计数同律。允许有限角接受度、允许标量边缘伙伴门带来的状态依赖共享，或对近角共享逐态在全可行域任意变化，均得到适用范围明确的排除证书。原刊精度的双读数在后一个泊松族中未达到 68.27% 严格重复。Pr 813.2 keV 的独立图读用来校验近完全反相关的假设，其证据来自处理后显示谱。对 $3/2\to1/2$，解析地用射线方向求 $\delta$，原 P10 误差下新增一个严格重复通过的半整数自旋正例。

## Bibliographic Record

本 Wiki 的复算集合。O09 物理输入见 [[pado-composite-belt-20261212-source]]。数学底本为 L. Leskelä, *IEEE Transactions on Information Theory* **70**, 9084–9101 (2024)，DOI `10.1109/TIT.2024.3472448`，使用印 9088 页定理 7、印 9090 页第 VI-C 节。Pr 原件为 Lv 等，*Physics Letters B* **824**, 136840 (2022) 的刊补与 arXiv:2106.04879v2 作者 EPS。 [Leskelä 刊版](../../raw/papers/gpt/query/20261212-pado-poisson-process/leskela-2024-journal.pdf#page=6) · [197Au ENSDF 采纳表，第 4 页两个低自旋方向](../../raw/papers/gpt/query/20261212-au197-spin-half/nndc-197au-adopted.pdf#page=4)

## Scope and Reading Depth

重放原 O09 收录的两组误差，不指定取向，使用既有等中心根与有限接受度绕数证书。比较同一固定单光子标记、含纯 E2 伙伴的固定标量边缘门，以及原合成泊松率下任意近角共享。原实测阅读涉及 Se 783.5 keV 的角组和 Pr 813.2 keV 的刊补图 4、与该图同源的作者 EPS、刊表及偏振校准。Au 只核近能控制的已有双响应界和原发布数据范围。谱窗积分有直接图读证据，真净峰、真实事件交集和协方差仍待核验。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MC-1 | O09 在原点角、固定单光子探测与远角无偏振总计数下，共同读数锁定完整近角偏振态。令未观测产额匹配 ADO 总率，完整计数同律，正支严格成功至多 31.73%。 | mathematical-result | fixed-kernel-equality | [点角推导](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/README.md#1-固定标记的物理同律与有限接受度) |
| MC-2 | 三角组各允许 6° 支撑半宽。两近角接受各自与偏振标签无关且 $Q\ge0.218,k\le1.3$，即使保留理想近角标记，原两误差档严格重复仍分别至多 61.52660% 和 55.48279%。 | conditional-model-result | continuous-aperture-and-poisson-information-certificate | [物理核及计数预算](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/capacity.json) |
| MC-3 | O09 的 $Q=0.4$ 原合成计数率下，两散射通道均可任意共享到近角分母。$P$ 舍入到两位小数，甚至保留精确 $Y$ 时，两档任意竞争律的总变差至多 0.33954618、0.16096269，严格成功至多 65.68462%、47.82627%。 | mathematical-result | continuous-all-sharing-splits-certificate | [Charlier 级数和分流证书](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/uniform-sharing.json) |
| MC-4 | 原待测端接纯 E2 $4\to2$ 伙伴。固定方向的边缘门为标量时，交集仍可改变共享份额。一个固定角帽布局两态总共享相差约 5.18 个百分点。任意这类固定角标记、$0<Q\le1$、$a=k=1$ 时，完整四计数上的正支严格成功最多为 58.51924%、52.92983%。 | conditional-model-result | independent-cascade-calculation-and-continuous-bound | [伙伴角门推导与结果](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/partner-gate.md) |
| MC-5 | Pr 813.2 keV 的刊补图 4 在 [811,816) keV 两个显示积分约 9586、9522。刊图作者版 EPS 逐道差小于 0.30。有效信号量按每类 6900–12000 的敏感性范围，并假定近角清洁共享、远角独立以及信号与剩余误差不相关，总 $\lvert\rho\rvert$ 至多 0.875494。 | source-readback-and-conditional-model-result | figure-vector-extraction-and-counting-control | [Pr 刊图、峰窗灵敏度和误差证书](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/pr-peak-trace.json) |
| MC-6 | 同宇称 $1/2\to3/2$ 可以混合，轴对称单光子模式下对任意 $s,\delta$ 均为 $(P,R)=(0,1)$。对全可混合整数和半整数自旋，弱取向的完整泊松标记受亲和度界约束。原计数定标 $Q\ge0.4,k=1$ 时，两档充分排除始于 $s=3.9919,3.7801$。 | mathematical-result | algebraic-and-directed-replay | [跨自旋计数界](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/weak-alignment.json) |
| MC-7 | 对 $3/2\to1/2$，主线解析地用射线方向消去取向，原两几何、误差和 $s_0=0.30$ 补充 40 档均回到真中心。另在 $26^\circ$ P10、$\delta_0=+0.5$、$s_0\simeq0.4114$ 得原点 $+0.500^{+0.050}_{-0.040}$、全取向覆盖至少 68.34093%、严格重复至少 71.54267%。 | mathematical-result-and-model-check | analytic-inversion-and-certified-repeat-probability | [解析正例](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/rank-two-ray.md) |

## Competing Interpretations and Limitations

点角同律需要没有携带新物理信息的伙伴门，或实际标记只依赖待测光子。标量伙伴边缘门本身不会保证交集标量。两种读数具备任意保存精度时，已知状态依赖共享可以在合成例中泄露部分计数，见 [[pado-state-dependent-likelihood-20261212-source]]。新的两位小数全分流界以记录机制、原合成率与近角独占共享为条件。实际谱线的本底扣除、重计、增益误差与门选择可改变整个采样律。Pr 窗口积分不能代替净峰拟合或事例重合记录。原 40 档工作模型的 4/36 结论及三核名义定量结果仍按 [[pado-composite-belt-20261212-source]]。

## Extracted Pages

[带图续研、推导和复算命令](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/README.md) · [有限计数信息图](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/count-information.pdf) · [原件与代码清单](../../raw/writing/pado/20261201-research/response-profile-study/marked-counts-20261212/manifest.json)
