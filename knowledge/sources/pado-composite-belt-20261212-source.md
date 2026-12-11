---
type: source
title: "单点 P–ADO 的全取向置信反演与定量精度边界"
title_original: "Full-alignment confidence inversion and precision limits for one P–ADO point"
aliases: [PADO composite confidence belt, PADO unknown Gaussian correlation disk, single-point signed mixing ratio]
created: 2026-12-12
updated: 2026-12-12
status: active
review_status: unreviewed
source_type: reproducible-research-calculation
reading_depth: read
canonical_source: "December 12 P–ADO composite-belt delivery"
year: 2026
citation_key: PADOCompositeBelt20261212
raw_file: "raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/manifest.json"
raw_sha256: "f6508a429bbb58091511a44f307caf3a49b07fb271d4e88285803fd840e832b9"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-frontier-au-control-20261212-source, pado-frozen-alias-replay-20261210-source, pdm-two-geometry-recovery-20261125-source]
tags: [pado, mixing-ratio, alignment, confidence-coverage, identifiability]
---

# 单点 P–ADO 的全取向置信反演与定量精度边界

## Summary

给定同一跃迁的 $P,R_{\mathrm{ADO}}$、原标准误和实验响应，遍历完整离散高斯取向。以全局最小残差估计有符号的 $E2/M1$ 幅比，保留并列中心。通过观测接受域反演得到约 68.27% 的一维置信集合。固定零相关时，可按预先定义的参考分布减小期望集合长度。原 40 档中 4 档严格定量可达，36 档对任一逐态达标规则不可达。联合高斯相关未知时，标准化圆盘对全部相关系数保覆盖。原 O09 的两个物理态有相同观测律，符号和主导多极均相反，因而原全套定量验收不可达。

## Bibliographic Record

2026 年 12 月 12 日冻结输入的中文报告、独立中文论文稿和计算台账。报告第 1–2 节给操作流程及零相关结果，第 3 节给相关未知的覆盖，第 4 节给同律反例，第 5 节给实测响应边界。论文第 3.1 与第 4 节提供全域保根和概率上限。三核对照回到 Biswas 等刊补表 I、Lv 等刊补图 4 与表 1，以及 Guo 等图 3 和刊补图 1。纯多极控制用于核验实验响应。

## Scope and Reading Depth

限定在同一条跃迁的 $P,R_{\mathrm{ADO}}$ 一对观测。保留两原几何、两档原对称误差、全部 40 档注入、14 条名义混合实测线和 11 项控制或缺项。用无优化器逐字节重放验证四张注入表和十四张实测表。证书只支持逐例声明的统计律和实验响应。实测标准误有按原始两侧幅度平均的口径，Au 462 keV 输入为图读。名义反演不直接比较未经换算的文献相位。

## Key Results

| ID | 主张 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| CB-1 | 在零相关联合高斯工作律下，四张固定共用表在完整参数域覆盖至少 68.27119%。$26^\circ/90^\circ$、P10、$\delta_0=+0.10$ 的原点给中心 $+0.10$ 和 $[+0.0625,+0.125]$，严格重复成功至少 76.67545%。同批共用表其余 39 档未达到严格重复门槛。 | model-result | verified-frozen-computation | `summary.json` 的 `common_by_tier`，`independent-review/README.md` 第 41–54 行，`certificates/no-optimizer-replay-summary.json` |
| CB-2 | 当误差联合高斯而相关未知时，固定标准化圆盘在整个 $[-1,1]$ 上最少覆盖 68.27%。只知两个正态边缘时，同一圆盘的锐覆盖下限为 43.2025%，可用漏盖预算校准矩形。 | mathematical-result | analytic-and-independent-review | `paper.tex` 第 2 节，`certificates/unknown-gaussian-correlation-disk.json` |
| CB-3 | 原 O09 的 $(\delta,s)=(+5,0.30)$ 与约 $(-0.464358,1.105469)$ 精确同观测。共同误差律下任何逐态达标的规则给出正支原窄窗的概率至多 31.73%，至少以 36.54% 的概率同时纳入两根。 | mathematical-result | certified-counterexample | `o09-directional/README.md` 同点证书，`paper.tex` 第 4 节 |
| CB-4 | 具有共同正定高斯协方差的窗外竞争态在 Mahalanobis 距离 $d$ 处时，目标态窄报概率至多 $\Phi[\Phi^{-1}(1-c)+d]$。严格重复要达到 $c$，每个竞争态须相距至少 $2\Phi^{-1}(c)$。 | mathematical-result | normal-shift-bound | `paper.tex` 第 3.1 与第 4 节，高斯似然比半空间 |
| CB-5 | 原 N07 P10 在闭相关段 $[-0.31192,-0.3118642]$ 由三窗共用表核证达到原精度，原点给约 $[+0.40244141,+0.59902344]$、中心 $+0.5$。十进制目标的规则无关排除自 $-0.311863548$ 起，未舍入的一倍标准差目标自 $-0.311791213$ 起。 | model-result | interval-and-dual-certification | `n07-bridge/bridge-receipt.json`、`fine-coverage.json` 和 `fine-centers.json` |
| CB-6 | Se 783.5 keV 在名义响应下的中心约为 $-1.58645$，未知高斯相关圆盘外包约 $[-1.78325,-1.41966]$。Se 419.1 keV 的名义结果与原刊补给出的主导多极不同。Pr 813.2 keV 通用圆盘内证跨过多极占优边界，尽管零相关表在其一侧。 | model-result | conditional-response-comparison | `acceptance-matrix.json` 逐线字段、`report.tex` 第 5 节和 Se/Pr 控制证书 |
| CB-7 | 原零相关连续高斯工作律下，固定分档流程可同时通过 O06 P10、N05 P10、N06 P10、N06 P20；同一档内只读一张预定表。四者严格重复下界分别为 70.0320%、71.3297%、91.1424%、74.7649%。其余 36 个原注入的严格重复概率上界低于 68.27%。P20 的固定矩形在两项读数四舍五入到 0.001 后仍通过，覆盖及严格重复下界分别为 68.3339%、70.3702%。 | model-result | interval-and-dual-certification | `same-input/original-40-reconciliation.json`，`same-input/p20-rectangles.json` 和 `same-input/apply_design.py` |
| CB-8 | 两原几何的 3584 档跨自旋与取向检验中，3358 档由一个窗外竞争态排除严格精度。归一化单光子响应在 $s\ge3.33$ 时，两档原误差的严格重复率至多 68.23652%、67.51002%。 | mathematical-result | analytic-and-directed-replay | `spin-power/README.md` 和 `spin-power/certificate.json` |
| CB-9 | PDM 式角密度的同输入 68.27% 质量集合在 O02 两档原点和各 320 次复算中均漏掉真值 $-5$；P20 的原点角密度峰约为 $-0.54862$。该角密度质量与逐态覆盖有各自的检验口径。 | model-result | finite-simulation-and-grid-check | `same-input/pdm-replay.json`、`same-input/README.md` |
| CB-10 | 原误差下按两位小数报告重新校准，原零相关高斯律的四个可达档仍通过，统一覆盖至少 68.40012%。旧 N06 P20 规则直接转用的严格重复率约 20.25422%。按实际舍入格重新校准后，N06 P20 的严格重复率至少 83.49170%。原 36 档排除适用于舍入规则。 | model-result | certified-frozen-replay | `journal-npr/rounded-decimals/README.md` 及三表、连续覆盖和保中心审计 |
| CB-11 | 独立转换原刊的 Au 462.1 keV 一倍标准误换算带与名义 P–ADO 较大负幅比支重叠。名义中心的预测转换量高于原刊转换中心约 3.97 个转换标准误。 | model-comparison | fixed-response-external-diagnostic | [[rupnik-1998-au187-conversion-coefficients]] 表 II，`journal-npr/au-conversion-check.json` |
| CB-12 | O09 的三个角组分别允许固定非负角权在 $90^\circ$、$125^\circ$、$90^\circ$ 附近各偏离至 $6^\circ$。按这些权重生成的 $+5$ 原真态存在 $-0.9<\delta<-0.1$ 的精确等观测态。 | model-result | continuous-degree-certificate | `journal-npr/finite-aperture/results.json` 的绕数和分段方向 |
| CB-13 | Se 783.5 keV 的清洁近角共享计数包络允许相关随态变化。原名义响应下 $Q\le0.218$ 给中心约 $-1.586446$、区间 $[-1.758035,-1.439718]$、全域覆盖 68.30180% 以上和严格重复 68.47644% 以上。$Q\le0.230$ 也给 68.27134% 以上的严格重复率。两套的 $\max(a,a^{-1})\le1.03$。 | model-result | conditional-continuous-domain-certificate | `journal-npr/se-covariance-envelope/results.json` 的两套原点、相关界及格概率 |

## Competing Interpretations and Limitations

集合宽度、中心及重复精度分别检查。按读数择短表会欠覆盖；相关未知时，零相关表的覆盖保证不延续。正文的精确反演以离散高斯布居、给定角组响应和所列误差律为条件。原分选净峰、曝光权和联合误差尚不足以核定三核全部实际响应。整数和半整数的已知折叠见证纳入台账。原严格定量目标保留在唯一课题定义内，模型可辨识性限制由 O09 原反例确立。

## Extracted Pages

[工作目录总入口](../../raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/README.md) · [逐例复算](../../raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/acceptance-matrix.json) · [验收记录](../../outputs/plans/20261212-pado-composite-belt/acceptance.md)

[期刊投稿稿、LaTeX 与独立复算附件](../../raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/journal-npr/README.md)
