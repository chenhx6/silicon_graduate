---
type: research-note
title: "原 125°/90° 单点 P–ADO 的精确共同区与原噪声概率"
aliases: ["P–ADO 原噪声双解区", "PADO fold strip probability"]
created: 2026-12-08
updated: 2026-12-08
status: active
review_status: unreviewed
reasoning_status: provisional
created_from: project
promotion_target:
evidence_sources: [pado-precision-acceptance-20261208-source, pado-solution-20261208-source]
raw_file: "raw/writing/pado/20261201-research/frontier/folds/manifest.json"
raw_sha256: "42503aaaafb71eb73f568918581681a23212c2a998278076895e39f5a79f0d6b"
raw_storage_status: archived-local
archive_required: true
tags: [pado, mixing-ratio, identifiability, discrete-alignment, gaussian-noise]
---

# 原 125°/90° 单点 P–ADO 的精确共同区与原噪声概率

## Research Trigger

上轮只证明中心附近有小正面积。当前检验重复测量产生两支精度窗严格分离的精确解的频率。［[[pado-precision-acceptance-20261208-source]]］

## Grounded Evidence

原题使用同线的一对 $P,R_{\mathrm{ADO}}$，取原 $5\to4$、$125^\circ/90^\circ$ 角比与 $90^\circ$ 偏振，采用完整离散高斯 $s=\sigma/I_i$。O01、O02、O09、O10 是指定注入，生成 $\delta_0=-10,-5,+5,+10$，均取 $s_0=0.30$。P10 与 P20 的边缘标准差分别是 $(0.10,0.05)$ 和 $(0.20,0.05)$。本页承接 [[pado-precision-acceptance-20261208-source]] 的小中心方框。［[本轮证明与复算](../../raw/writing/pado/20261201-research/frontier/folds/README.md) · [输入与产物清单](../../raw/writing/pado/20261201-research/frontier/folds/manifest.json)］

## Provisional Reasoning

共用 $90^\circ$ 分母使 $P=S/B$、$R=A/B$。对 $t=\exp[-1/(2I_i^2s^2)]$，分母的 Bernstein 系数为正。固定 $\delta$ 和 $R$ 后，角比方程的 Bernstein 系数一次变号，两个端点严格异号，给出 $(0,1)$ 内唯一简单的 $t(\delta,R)$。每段以 $V=P-\beta(R-R_{\mathrm{ref}})$ 的端点区间结合中间值定理包围两支共同像。对整条参数带计算 $[\delta-h(\delta),\delta+h(\delta)]$ 的包络，能证明不同观测下取出的任意一对跨带窗口也都严格不交。概率将每段条件偏振正态质量的最小值乘以该段 $R$ 的精确边缘质量下界，再作求和。［[逐段证书](../../raw/writing/pado/20261201-research/frontier/folds/certificate.json)］

| 主张 | 结果 | claim_kind | evidence_level | source_independence | confidence | locator |
| --- | --- | --- | --- | --- | --- | --- |
| 同号幅值分离 | O01/O02 两带的成功窗间隙至少 0.01999。零相关精确双解概率下界 P10 为 3.214%、3.369%，P20 为 1.702%、1.780%。 | model-result | direct | single | high | JSON `O01`/`O02` 的 `global_precision_gap_lower` 和 `noise` |
| 异号双解 | O09/O10 的两带成功窗间隙至少 1.60499。零相关精确双解概率下界 P10 为 40.375%、43.283%，P20 为 22.063%、26.916%。 | model-result | direct | single | high | JSON `O09`/`O10` 的 `global_precision_gap_lower` 和 `noise` |
| 额外要求主导多极相反 | P10 零相关概率下界为 33.192%、26.221%。O09 原中心在该证书内。O10 原中心的两根均属 E2 占优，异主导频率来自噪声移动后的观测。 | model-result | direct | single | high | JSON `opposite_dominance_control` 与冻结的 `stored_other_delta_s` |

固定生成态的成功窗与竞争带中任意根的成功窗也严格分离。

## Assumptions

使用原组的共同分母和完全离散的轴对称高斯布居。噪声是固定边缘标准差的联合正态。主表取零相关，另验五个固定相关点。

## Competing Explanations

双精确根概率描述模型内歧义。若算法始终偏好某个符号或幅值，误判率、幅值命中率和覆盖率由该算法的规则与重复数据共同决定。

## Transfer Conditions

其它角组要核验共用分母和角比固定后的连续根。实测频率还依赖同门响应和真实联合误差。

## Failure Conditions

主证书异号首段受有限正 $\delta$ 的完全取向边界限制。异主导控制的 78 个低 $R$ 段未获得端点包围。［[失败段与相邻方框试值](../../raw/writing/pado/20261201-research/frontier/folds/README.md)］

## Falsification or Reverse Tests

按冻结哈希重放证书。小测试用独立浮点求根回代各例三个斜带，并用条件正态数值积分检查所画区域的概率包围。

## Open Questions

完整双解事件的上界、带外共同区及全相关域的一致下界仍未确定。

## Human Review

无用户审核记录。

## Promotion or Rejection History

2026-12-08 以四个模型注入的直接证书登记，保留为 `provisional`。
