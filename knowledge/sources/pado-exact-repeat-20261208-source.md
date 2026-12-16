---
type: source
title: "单点 P–ADO 续研：全域精确根、原点窄区间与重复精度"
title_original: "单点 P–ADO 反演续研：精确分支、原点精度与重复精度"
aliases: [PADO exact fibers and repeat precision, 单点混合比精确根与重复精度]
created: 2026-12-08
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
year: 2026
canonical_source: "Wiki P–ADO exact fibers and repeat precision, 2026-12-08"
citation_key: PADOExactRepeat20261208
raw_file: "raw/writing/pado/20261201-research/next/manifest.json"
raw_sha256: "a8cd1ec7ba6d5f4957a5ad940ec17dbb38c993800367f37a0782218ce821a1e0"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-frontier-20261208-source, pado-fold-common-noise-region-20261208, pado-precision-acceptance-20261208-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, biswas-2026-o6-like-80se-polarization-mixing]
tags: [pado, mixing-ratio, exact-fiber, confidence-set, detector-response]
---

# 单点 P–ADO 续研：全域精确根、原点窄区间与重复精度

## Bibliographic Record

2026 年 12 月 8 日研究复算。冻结原观测值、工作误差、角组与离散高斯取向模型。保存独立精确代数实现、输运界、三条谱线的局部置信规则和两条纯级联的探测器对控制。编译版中文期刊稿与研究报告分别留档。

## Scope and Reading Depth

一个 $P,\ R_{\mathrm{ADO}}$ 观测对，原完整取向 $s=\sigma/I_i\in[0,\infty]$。沿用原 40 个注入、两种原几何、原误差和预定精度半宽；按同一初末态的原角组讨论。实验采用已发表两项误差的冻结对称化。重复功效证书区分联合高斯与仅知正态边缘、确定性与随机化，并用最坏依赖检查。三条新窄窗的设计使用已知案例；逐例计数不外推到通用反演。

## Summary

两组角度的 20 个原中心共对应 25 个有限参数对。逐点精确反演和重复精度分别列在下表。

## Key Results

| ID | 证据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PRX-1 | 原 125°/90° 有五个双根中心 O01、O02、O08、O09、O10，原 26°/90° 十个中心各一根。两个几何的 20 个不同原中心共 25 个有限精确参数对。O08 两根近于 $+1$；其余四个的另一根跨精度窗口。 | model-result | direct | `physics/results.json` 的 `center_cases`，两套响应独立螺旋度消元和全域根隔离 |
| PRX-2 | $5\to4$ 纯 $E2$ 的二阶系数恰为零，四阶纯多极观测像是线段。固定射线近各向同性时，125° 可有有限幅值和远幅值两支，26° 任一固定射线上最多一支。检查原网格的 80 个纯 $E2$ 尾和 80 个各向同性判定。 | model-result | direct | `physics/results.json` 的 `near_isotropy`、`center_cases/*/pure_E2_support` |
| PRX-3 | 原 Pr 450.2 和 Se 338.5 的短侧带分别给 $[-0.38404,-0.23559]$ 和 $[-0.22803,-0.06372]$，边缘依赖任意时覆盖下界约 68.2936%。Pr 747.3 的命名触发原点为 $[-0.63038,-0.43039]$，覆盖下界 68.6885%。 | model-result | direct | `interval/results.json`，`records`，Pr 表 1、Se 补充表 I |
| PRX-4 | Pr 747.3 在名义拟合态，固定触发严格重复精度至少 18.0479%。在 256 个等概率条的输运配对中认证 173 对的全部或等分子块有窗外精确分支。任何逐次完整保留精确分支的规则（含内部独立随机化）最坏精度至多 32.421875%。 | task-inference | direct | `interval/pr747-image-certificate.json` 的 `certified_pairs`、`exact_branch_retaining_success_upper` |
| PRX-5 | 对原两档 $+0.1$ 注入，任意正态边缘依赖下的确定性最坏精度 P10 为 84.1389% 至 87.0%，P20 为 59.6019% 至 63.5%。P20 的新半平面保护随机触发达到至少 63.9305%，并保留全域精确逆像。 | model-result | direct | `power/results.json` 的 `cases`；`power/candidate.json` |
| PRX-6 | Se 812.8、1207.6 keV 的纯 0→2→0 级联在干净下游门、157° 等间隔三台、不同对等曝光且仅排除自身时有 $R_\theta\le1.17233$，两原值分别高出 4.21 和 2.99 个标准差。排除整个目标环时存在约 1.469 的点角见证，在 812.8 的原角比误差内。 | model-result | direct | `experiment/pair-results.json`；Biswas 主文图 1(b)、补充材料表 I；Ramayya 1967 第 V 节独立核检查 |

## Competing Interpretations and Limitations

精确根定义在名义响应上。Pr 747.3 的窄区间是一个已知原点的固定触发结果；较早的独立高斯上界与这里的最坏耦合上界使用不同统计条件。实测需核查原极角、同门曝光和 Compton 分析器响应。Se 同次两纯线的残差不合并成显著性，也不对不同门路径的混合线作响应转移。原 O09 的异号精确分支在允许的共同采样律下不可由任何单点程序择一，因此原全套验收未通过。

## Extracted Pages

［[中文研究报告](../../raw/writing/pado/20261201-research/next/report.pdf) · [期刊修订稿](../../raw/writing/pado/20261201-research/next/paper.pdf) · [54 行冻结输入的逐例证据](../../raw/writing/pado/20261201-research/next/acceptance-matrix.json) · [执行入口](../../raw/writing/pado/20261201-research/next/README.md)］
