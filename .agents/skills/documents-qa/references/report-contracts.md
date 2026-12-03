# 报告契约、验收与定向返工

对整份科研报告、论文或 PDF 交付，先建立版本化契约，再生产和核验。普通 README、短文修订和问答沿原有轻量语法检查，不强制建立报告。

## 入口与真源

机器真源采用 `wiki-report-contract-v1`。支持 JSON；JSON 本身也是 YAML 子集。`.yaml`/`.yml` 的普通 YAML 语法在本机有 PyYAML 时可读，缺少依赖时明确返回工具异常，不自行安装。完整可执行实例见 `outputs/plans/20261201-report-qa-capabilities/pilot/contract.json`。

```bash
python3 system/scripts/report_qa.py view PATH/contract.json --output outputs/reports/TOPIC/sop.md
python3 system/scripts/report_qa.py check PATH/contract.json --receipt outputs/reports/TOPIC/qa.json
python3 system/scripts/report_qa.py verify outputs/reports/TOPIC/qa.json
```

`view` 只写契约指定的 generated 产物；已有的非生成文档不会被覆盖。报告结构 `sections` 与执行图 `nodes` 分开定义，通过稳定 ID 关联。Markdown 是确定性生成视图，禁止手改；内容或定义更新后重建，再检查逐字节一致性。

## 契约字段

| 字段 | 定义 |
| --- | --- |
| schema / id / version / title | 版本化协议、稳定报告 ID、版本和标题 |
| artifacts | `id/path/kind`；输入、代码、图表、正文、生成视图、审计记录、构建日志与 PDF 的精确路径 |
| nodes | `id/reader_question/metric_ids/evidence_ids/presentation/acceptance/depends_on/owner/inputs/outputs` |
| sections | `id/parent/title/artifact/heading/node_ids`；parent 可为空，报告树与任务图各自无环 |
| metrics | 定义、分子、分母、粒度、时间窗、缺失规则、单位、数值来源与显示精度 |
| checks | 稳定 `id/type/artifact`，默认 required；按下表声明可复核断言 |
| view_artifact | generated 人读视图的 artifact ID |

节点输出有唯一生产者，消费者显式依赖生产节点。重复 ID、未知引用、循环依赖、缺规格和覆盖漂移均为失败。报告主张、图表和验收覆盖是否完整，仍由 Agent 对实际文稿逐项核对，不把形式齐全当作科学完整。

## 检查类型

| type | 关键字段与检查 |
| --- | --- |
| headings | `headings`；声明标题各出现一次。sections 中的每个 heading 也必须唯一出现 |
| count | `heading`、`declared.prefix/suffix`；同一节的项目数与正文声明对账 |
| metric | `metric_id`、`selector.prefix/suffix`；与输入 JSON 的直接值或分子/分母重算结果比较 |
| references | 默认检查 GFM 可用的 HTML a id/name 与 `(#anchor)` 的唯一性/闭合；Pandoc 属性锚点需显式 anchor_style=pandoc；可声明 figures 的 artifact、label |
| claim | `needle/kind/sources/limitations/alternative/audit_id`；source 有 artifact/locator/lineage，必须对应必需的科学核验记录 |
| audit | `scope/targets`；检查绑定实际文件哈希的 Agent 核验记录，科学核验列 claim_ids，视觉核验列 pages |
| render | 对 Markdown 执行实际 Pandoc/MathML 检查；TeX 使用 PDF 和 build-log 检查，不伪称已渲染 |
| pdf | 检查实际 PDF 的页数、字体嵌入、可提取文字和页面边界；可声明 pages/min_font_pt |
| build-log | 检查编译/溢出/缺字错误，绑定 build record 和对应源文件、日志与 PDF 的实际哈希 |

字面选择器用固定 prefix/suffix 提取数值，默认必须恰好出现一次，多个位置各建检查；不使用无限制正则或执行表达式。数值来源的 `source` 包含 artifact 和 JSON pointer：直接值用 `pointer`，比值用 `numerator_pointer/denominator_pointer/scale`。分母为零或输入缺失时显示 missing_label，不能填零。单位与显示位置绑定；历史纠错数字只作为相应快照的回归，不建立全局替换。

语法检查在契约内直接覆盖 generated 产物和显式登记的工作源文件。原始材料只读；任意 shell、TeX 编译命令、安装器或契约动作都不会由检查器自动执行。

## Agent 科学与视觉核验

核验 JSON 使用 `wiki-report-audit-v1`，包含 `reviewer/producer/basis/scope/status/files`；files 是 artifact ID 到实际 SHA-256 的映射。basis 为 self-audit 或 independent；同一执行身份不能声称 independent。默认允许 Agent self-audit；审核历史不构成准入门。

科学核验还需 `checked_claim_ids/evidence_boundary`。Agent 必须直接查看相应原件、定位、单位、误差与竞争解释；检查器只能核对范围和身份，不能证明原文理解或物理结论正确。

视觉核验需逐页 `page/path/sha256/status`，覆盖 PDF 检查声明的全部页数，并绑定实际 PDF 和 PNG。先实际渲染：

```bash
python3 system/scripts/report_qa.py render-pages outputs/reports/TOPIC/report.pdf --output tmp/TOPIC/pages-RUN
```

将页图路径登记为仓库相对路径。对生成的每页图像逐一查看，检查公式、表格、图例、遮挡、裁切和分页后记录结果；看过的页数与实际页数闭合。机器的文字边界/字体检查不能代替这一过程。原项目如何编译仍按其模板与已授权命令执行，编译结果登记 `wiki-report-build-v1` 的 exit_code 和 files；该记录用于身份追溯，Agent 仍核对实际构建命令及日志。

## 注册、hook 与发布

将需要报告级交付门的当前报告显式登记到 `system/report-contracts/registry.json`：reports 每项为 `id/contract/receipt/active`。报告契约和回执分别保存，禁止回执覆盖输入或产物。

`UserPromptSubmit` 和 `Stop` 保存已注册报告的输入与产物快照，也能发现只涉及数据或图件的变动。快检将结果写入 `tmp/documents-qa/hooks/`，跳过的 PDF 或渲染检查保持 `not_checked`。已有完整回执通过版本比对后可以复用。交付时运行完整 `check` 以写入注册的回执路径。

报告交付时运行完整 check 和 verify。发布 preflight 对所有 active 注册报告检查回执、契约、检查器/渲染工具版本、全部产物及页图身份；有失败、未检查或工具异常时不能声称该报告通过。归档门、Git 门和科学证据规则继续独立执行。

## 恢复、返工与复盘

```bash
python3 system/scripts/report_qa.py check PATH/contract.json --previous outputs/reports/TOPIC/qa.json --receipt outputs/reports/TOPIC/qa.json
python3 system/scripts/report_qa.py summary tmp/report-qa/runs/RUN1/receipt.json tmp/report-qa/runs/RUN2/receipt.json
```

对变化输入/产物计算受影响节点的依赖闭包，输出有序 rerun_plan，包含责任角色与应重验检查。契约或评测器改变时全部节点重新核验；未变动作可保持不重做。检查器不执行重跑任务，Agent 按清单实际执行并再次验收。

每次写验收回执同时保存独立运行历史。summary 去重 run_id，按契约、评测器及输入身份区分比较范围，统计状态、首次通过、重复缺陷和耗时；未观测的 Token 或人工耗时为 null。复盘后把确认的缺陷加入测试；修改规则后用固定反例和正常样例回归，再发布新版本。

报告归档后可将注册项 active 设为 false，历史产物和回执保留。active 表示当前交付责任范围，不能用修改该标记掩盖仍在交付的失败报告。
