---
type: self-test
date: 2026-12-20
title: 自主研学收束审计与下一阶段学习边界
status: completed
research_mode: continuation-audit
---

# 自主研学收束审计

## Selection audit

- 本轮类型为 `continuation-audit`，不计入新的 weekly-learning 槽位。
- 温故范围覆盖五个仍有高风险的既有问题：⁸²Kr 2172 keV 分支、TW2 1269/1271 keV 邻线、QB2 16⁺寿命与侧馈、¹³¹Xe 794.6/794.8 keV 版本冲突、¹⁹⁰Tl 1095 keV 宇称与多极性冲突。
- 本轮没有扩大到新核素。候选动作按“是否可能改变当前判断”筛选，优先检查原始逐门数据、局部峰形、联合协方差和未公开评价输入。
- 核心来源指纹沿用本轮已经核验的 Meyer 1983、Hrynkiewicz 1970、Goswamy 1994、Krane 2011、Rajbanshi 2021/2024/2025、Lönnroth 1983、Banik 2020、Chakraborty 2023、Madiba 2008 和 Pal 2025。依赖同一采集的论文按同一谱系处理。

## 复核结果

### ⁸²Kr 2172 keV

- 四组历史同母态分支比仍为 Meyer 约 4.67、Hrynkiewicz 约 1.87、Nino 约 1.49、Rajbanshi 2021 约 0.16。
- Meyer 1983 已发表的 2656→1474 邻级分量只占 1395.14 keV 峰约 3.6%，不能解释与其它来源的整体方向翻转。
- Goswamy 1994 的边际表列只证明 214.8+1180.1→1395.2 是合理求和候选。直接 1395.2 面积和求和面积不能由表列唯一分解。
- Krane 2011 的至少 80% 求和比例具有几何、源距和布居特异性，不能迁移为其它采集的固定修正。
- Raman、Hsu–Wu、Liukkonen 和 Sooch 的完整原件仍未取得。它们是最高价值的外部材料候选，但当前访问边界不足以继续原文学习。

### ⁸²Kr TW2 与 QB2

- 1269.0 keV 与 1271.1 keV 在能级身份上仍为不同跃迁，间距约 2.1 keV。
- Digital INGA 的典型在束 FWHM 和 Saha 2016 的响应代理只说明邻线混合在数量级上相容，不能给出实际混入比例、峰面积协方差或 1271.1 keV 的唯一分支。
- 1271.1 keV 的 DCO 条件仍允许两个混合比分支。缺少本次采集的局部峰形、逐门净峰和偏振/混合比信息。
- QB2 的 16⁺结果仍是有效寿命上限和并列馈入条件下的模型输出。四条高能上馈线不能当作四次独立寿命测量，14⁺和 16⁺侧馈含外推成分。

### ¹³¹Xe 与 ¹⁹⁰Tl

- ¹³¹Xe 的 Lönnroth 1983、2006 adopted 和 2023 XUNDL 支持负宇称/M1 或 M1,E2 谱系。Banik 2020 的 E1/正宇称版本仍然存在，且没有正式勘误或联合响应来裁决冲突。
- ¹⁹⁰Tl 的 Madiba 2008 与 Pal 2025 是不同实验的竞争指认。当前简化响应合同对 11⁺和 11⁻候选退化，不能替代逐探测器、逐角度和逐门的原始计数模型。

## 方法层学习边界

独立方法审查认为当前库内已经覆盖 DCO 双根、偏振基本量、低计数统计、DSAM 基础、真符合求和和来源谱系。真正仍有价值的学习内容集中在整合层。

1. 响应感知的多峰、门谱和共享协方差联合拟合。
2. DCO、角分布、IPDCO 和取向 nuisance 的联合剖面。
3. DSAM/LINESHAPE 的 stopping、侧馈、共享门谱和模型协方差合同。
4. 直接峰、真符合求和、邻峰和门拓扑的事件级联合模型。
5. 转换电子、γ强度、角分布和偏振的联合多极性推断。
6. 以 experiment lineage、共享校准和共同 nuisance 为节点的证据去重规则。

这些内容会提高后续数据到手后的分析能力，当前没有公开原始输入可以让它们立即解决五条主线。因此继续泛读综述的预期信息增益低于取得逐门原始数据、局部峰形、完整 LINESHAPE 输入或评价工作表。

## 验证与回放

- `python3 system/scripts/kr82_e2_branch_comparison.py` 运行成功，四组历史分支比和 Meyer 邻级敏感性与既有回执一致。
- `python3 system/scripts/kr82_2148_summing_identifiability.py` 运行成功，重申边际表列不能识别直接 1395.2 keV 面积。
- `python3 system/scripts/kr82_digital_inga_resolution_boundary.py` 运行成功，重申其结果是 `conditional-proxy`，不是实测混入率。
- `python3 system/scripts/wiki_boundary_check.py --root . --skip-qmd` 通过，未发现目录契约或 outputs 分类问题。
- `python3 -B -m unittest discover -s system/tests -p 'test_*' -q` 通过，969 个测试全部通过。运行中仅出现 SciPy 的弃用警告，没有测试失败。

## L3/L4 状态与停止原因

- 五条主线继续保持 `active-L3` 或 `blocked-needs-source` 的边界状态，不能晋升为已裁决结论。
- 本轮不进入新的 L4。缺少事件级数据、逐门净峰、真实响应矩阵、LINES​​HAPE 输入和联合协方差。
- 停止原因是证据饱和与外部材料缺失。继续公开搜索主要会重复已有谱系，不能替代缺失的原始输入。
- 若后续取得四篇 ⁸²Kr 历史原文、逐门事件数据、局部峰形或评价工作表，应重新开启对应 P0。否则当前研究可视为达到足够收束程度。

## Durable knowledge delta

本轮没有新的物理事实需要写入 `knowledge/`。新增内容是对已有结论、脚本回放和方法缺口的收束审计，避免把“需要联合响应模型”误写成“需要继续泛读更多论文”。

## Git 状态

- 保留用户已有未暂存修改
  - `raw/writing/gpt/A130/these_2023_template/these_template/Tex/Frontinfo.tex`
  - `raw/writing/gpt/A130/these_2023_template/these_template/Thesis.pdf`
- 本轮新增文件仅为本收束审计报告。未修改 `raw/`、`PLAN.md` 或用户已有文件。
