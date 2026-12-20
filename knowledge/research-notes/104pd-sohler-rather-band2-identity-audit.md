---
type: research-note
title: "104Pd band 2：Sohler 2012与Rather 2014高自旋级联身份审计"
aliases: [104Pd Sohler Rather band2 identity audit]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
reasoning_status: provisional
created_from: "自主续研：补读104Pd原始高自旋谱学并审计Rather 2014 DSAM线路身份"
evidence_sources: [sohler-2012-104pd-high-spin-structure, rather-2014-104pd-antimagnetic-arxiv-full]
promotion_target: antimagnetic-rotation
tags: [104Pd, antimagnetic-rotation, level-scheme, multipolarity, DSAM, side-feeding]
---

# 104Pd band 2：Sohler 2012与Rather 2014高自旋级联身份审计

## Research Trigger

Rather 2014 的 DSAM/AMR 分析使用的 104Pd 高自旋 yrast 级联，是否由此前独立的高自旋谱学充分固定？哪些顶端线路仍依赖后续分析假设？这项检查服务于 104Pd AMR 证据链与 Cd/Pd 早期高自旋实验的优先级排序。

## Grounded Evidence

Sohler 2012 的 Fig. 2 和 Table I 给出正宇称 band 2 的高自旋级联。14+–24+ 的线路可按约 927、1064、1193、1256 和 1365 keV 逐级闭合，顶端 1468 keV 连接到标为 `(26+)` 的 12707 keV 状态。1193 和 1256 keV 被判为 E2，1365 keV 为 quadrupole，1468 keV 因强度不足未定多极性。Sohler 的作者解释是 ν(h11/2)^2 两准中子结构及 h11/2 对齐后的 band 2。

Rather 2014 的 Fig. 1 使用相同的 927、1064、1193、1256、1365 和 1468 keV 线路，对 16+–26+ 做 DSAM。该文把顶端 1468 keV 当作 26+→24+ 并假定其 100% sidefeed，再逐级将高层寿命和 sidefeeding 输入加入全局拟合。

| 线路 | Sohler 2012 | Rather 2014 | 结论 |
|---|---|---|---|
| 927 keV | band 2，16+→14+，E2 | 16+→14+ | 身份连续 |
| 1064 keV | band 2，18+→16+，E2 | 18+→16+ | 身份连续 |
| 1193 keV | band 2，20+→18+，E2 | 20+→18+ | 身份连续 |
| 1256 keV | band 2，22+→20+，E2 | 22+→20+ | 身份连续 |
| 1365 keV | band 2，24+→22+，quadrupole | 24+→22+ | 线路连续，Sohler多极性为 quadrupole |
| 1468 keV | `(26+)`→24+，多极性未定 | 26+→24+，100% sidefeed 顶线 | 顶端为条件连续，不能视为独立 E2确认 |


### ENSDF 与 Macchiavelli 1988 的独立线路来源

NNDC ENSDF 2007 adopted record 的 band D 记录列出 11237 keV `(24+)`、12707 keV `(26+)`，以及 12707→11237 的 1470 keV γ 线。XREF `M` 将该线路关联到 `64Ni(48Ca,6n2pγ)` 的 Macchiavelli 1988 实验。评价表没有填写 1470 keV 多极性，12707 keV 自旋仍带括号。该证据增加了 Sohler 之外的顶端线路来源谱系，但属于评价层转录，不能替代 Macchiavelli 原始 DCO、角关联或偏振数据。

## Provisional Reasoning

能量链连续支持两篇论文研究的是同一 104Pd 正宇称高自旋级联。它不把 Rather 的 AMR 解释倒灌为 Sohler 的结论。Sohler 2012 只给出带身份、DCO/偏振、多极性和 TRS/对齐解释。AMR 解释需要 Rather 2014 的绝对寿命和 B(E2)，而 Rather 的 26+ 顶端有效寿命又依赖 100% sidefeed 假设。

最小结论是，Sohler 2012 已足以支撑 104Pd AMR 级联的 14+–24+ 线路身份。ENSDF 的 Macchiavelli XREF 增加了约 1470 keV 顶端转移的独立来源谱系，但仍不能闭合 26+ 顶端多极性和绝对寿命的独立性。

## Assumptions

- Sohler Fig. 2 的能级值按印刷 keV 整数读取，1365 keV 线路的 11239−9873=1366 keV 差异视为能级取整与跃迁表值之间的 1 keV 差异。
- 两篇论文使用同一核素的相同能量链只证明线路身份连续性，不证明两次采集共享事件、共同系统误差或相同 feeding。
- Rather 2014 的 100% sidefeed 是其 DSAM 分析设定，应与 Sohler 的 1468 keV 多极性未定分开记录。

## Competing Explanations

- **后续 AMR 解释**：Rather 2014 用绝对寿命、B(E2) 下降和半经典模型把 band 2 解释为 AMR。它需要额外的寿命和模型证据。
- **弱形变/两准中子转动解释**：Sohler 2012 用 ν(h11/2)^2、TRS Routhian 和对齐曲线描述 band 2。该解释与 AMR 寿命证据存在模型层级差异，不能由能量链单独裁决。
- **顶端线路误放置或邻线影响**：若 1468 keV 存在邻线、非 E2 分量或不同带连接，26+ 的有效寿命和 B(E2) 会受影响。当前材料没有给出事件级线形协方差来排除这一点。

## Transfer Conditions

可把 Sohler 的能级图、DCO/偏振和 14+–24+ 多极性结果用于核对 Rather 的线路身份。不能把 Sohler 的 TRS 形变参数直接当作 Rather DSAM 的独立输入，也不能把后来的 AMR 标签回写为 Sohler 的作者结论。

只有在同一线路、同一自旋链和明确的 feeding 处理下，才可比较两篇论文的实验层证据。跨到 110Cd、106Cd 或其它 Pd/Cd 核素时，需要重新核对反应道、带身份、寿命方法和数据独立性。

## Failure Conditions

以下情况会阻止把 26+ 顶端写成独立确认：1468 keV 多极性仍未测定，顶端存在未建模邻线，Rather 的 100% sidefeed 灵敏度未给出，或 DSAM stopping/feeding 系统项无法与线路身份分离。它们不影响 14+–24+ 能量链已经完成的条件核对。

## Falsification or Reverse Tests

1. 取得 1468 keV 的独立 DCO、线偏振或更高统计角谱，检验其 quadrupole/E2 性质。
2. 在不同门组合下重做 1468 keV 净峰和线形，报告邻线、背景、门宽和峰形协方差。
3. 获得 Rather 2014 的原始角谱、全局拟合输入和顶端 sidefeed 扫描，检查 26+ 有效寿命对 100% sidefeed 假设的敏感性。
4. 用独立高自旋实验重复 24+–26+ 连接，比较其能量、强度和多极性，而不是只复用同一实验谱系。

## Open Questions

- 1468 keV 顶线能否找到独立多极性或可公开复算的线形资料？
- Rather 2014 的 26+ 有效寿命在放松 100% sidefeed 后的置信域是什么？
- 104Pd 的两空穴半经典模型与四空穴 PNC 模型能否在相同带身份和四极矩归一化下比较？

## Research Decision

这项检查产生了实质信息增益，修正了“Rather 2014 高自旋级联身份已完全由前置谱学固定”的过强表述。下一步优先级为获取 Macchiavelli 1988 原始图表，或重建 1468/1470 keV 顶端的独立多极性/线形证据。J(2) 在 20+ 附近的峰值仍须和上述线路身份、DSAM 共享输入分开讨论。

## Promotion or Rejection History

2026-12-20：接受“14+–24+ band 2 线路身份已由 Sohler 2012 的能级图与多极性证据支持”的条件性判断。拒绝“1468 keV 顶线与 26+ 身份已由前置谱学独立确认”的表述，保留 Rather 2014 的 100% sidefeed 和 DSAM 共享输入缺口。
