# P–ADO 单点报告交付记录

报告在 `raw/writing/pado/20261201-research/` 本机交付。机器定义见 [contract.json](contract.json)，角色、依赖和验收项见 [生成的 SOP](sop.md)。仓库根目录下设置以下两个变量。

```bash
Q=outputs/plans/20261202-pado-single-point
R=raw/writing/pado/20261201-research
```

## 交接与当前状态

2026-12-02 本地终稿通过契约第 7 版验收。原生 `check` 对 47 项工件做了 82 项检查，全部通过；`verify` 退出 0，问题清单为空。最终运行 ID 为 `3bb00ed12b8e46daadeaa5957ee38ae7`。两次 XeLaTeX 均退出 0，20 项构建身份与两份实际编译记录已绑定。`pdfinfo`、编译日志、100 dpi 渲染清单及逐页记录均为 12 页。四项数值、六项独审主张及 31 件研究归档已对账。最终 PDF、契约与回执的完整 SHA-256 见 `verify.local.json`。

首轮运行 `6d0ec3c9f6d940679b877b0944ef5e4e` 的 `check` 和 `verify` 均退出 1。第 2 页公式的一对伸缩圆括号在 Poppler 的边界框 XML 中导出为两个控制字节。主协调者将公式写成等价的两个分量，重编并重新绑定审核记录。相同检查器从修正版提取到有效 XML，未嵌入字体与越界词均为 0。失败回执保存在该 run ID 的运行历史，`pdf-text-diagnostic.local.json`、`audit-inputs-6d0ec3c9f6d940679b877b0944ef5e4e.local.json` 和对应的 `verify-*.local.json` 保留当时的定位、审核依据和实际退出码。

`system/report-contracts/registry.json` 把本项登记为 `active: false`，对应用户指定的本地研究交付范围。这个选择在检查前确定，独立于验收成败。公共发布预检沿用所有 active 报告的完整核验。该预检的成功或失败均不能给本报告签发回执。报告、原始数据、图、PDF 与日志保存在原目录。视觉页图在 `tmp/`，含实稿定位、观测值、身份或审核意见的本项目记录使用 Git 已忽略的 `*.local.*`。

等候绑定期间用 `python3 "$Q/prepare.py" readiness` 检查契约、生成视图、文件到位情况及 TeX 外部输入。主协调者维护 `analysis/suite_tables.py`，由它从注入与实测 JSON 生成 `analysis/suite-injections.tex`、`analysis/suite-experiments.tex`。主文各包含这两个文件一次，章节、主张和正文数值的定位均在 `report.tex`。最终编译、逐页核查由主协调者执行，收到其绑定信号后才启动交付验收。

## 最终编译与逐页核查

用户在报告目录执行最终编译。以下是单一 `report.tex` 的 XeLaTeX 调用；按实际采用的工具和运行次数记录，保留最后一轮 `report.log`。

```bash
(
  cd "$R" && xelatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode report.tex &&
    xelatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode report.tex
)
```

1. 两次命令执行完毕后保留原日志和 PDF。QA 依据实际编译回报登记 `build-event.local.json` 的 `operator`、`evidence`（执行记录或回报位置）、`cwd`（仓库相对报告目录）、`command`（上述单次 XeLaTeX 参数数组）、`exit_codes`（两次真实退出码）及 `pdf_sha256`。执行 `python3 "$Q/prepare.py" bind-build --event "$Q/build-event.local.json"` 生成 `wiki-report-build-v1` 本地记录。它绑定原始事件、主 TeX、日志、最终 PDF、科学输入 JSON、同输入 PDM 程序、两张表及其生成程序、四幅 PDF 图。`python3 "$Q/prepare.py" hashes compiled` 列出完整 ID 并复算各文件哈希。
2. 将同一份最终 PDF 渲染至全新目录。`render-pages` 输出的 `pdf_sha256` 须与编译记录的 `files.pdf` 相同。保留渲染清单及页图原路径。

   ```bash
   RUN=$(date -u +%Y%m%dT%H%M%SZ)
   python3 system/scripts/report_qa.py render-pages "$R/report.pdf" \
     --output "tmp/20261202-pado-single-point/pages-$RUN" > "$Q/pages-$RUN.local.json"
   ```

3. 从第一页到末页逐张打开 PNG。核读公式、上下标、表头、坐标轴、图例、置信集分支、误差带、图注、引文及分页，留意缺字、重叠和裁切。每页记录 `page`、仓库相对 `path`、`sha256`、实际 `status` 和简短 `observation`。请将真实审核身份、制作身份、清单路径和逐页观察交给 QA。`visual.local.json` 包含 `schema=wiki-report-audit-v1`、`reviewer`、`producer`、`basis`、`scope=visual`、`status`、`files.pdf`、`render_manifest`（原始渲染清单的仓库相对路径）和 `pages`。编译者自己逐页核查时使用 `basis=self-audit`。
4. 版式、正文、输入或图片变动后重新确认所用版本。修版编译产生新 PDF 时，用新目录渲染并对新 PDF 逐页核查。原有运行及发现保留。

## 内容和独立审核

科学输入包括精确根、反演、几何、实验来源、全套注入、三核实测输入与输出、同输入 PDM 和查新记录。每项计算、单点估计工具与表格生成器按真实使用关系登记。四幅图按编号、实际引用文件与相邻图题核对，图 4 绑定 `figures/experimental_suite.pdf` 与“对 25 条登记谱线区分”。主文九个章节及最终 PDF 的同名标题均按实际版本核对。L04 的有符号中心根和完整取向域 95% 投影下端直接对账到原始 JSON 字段。

查新数据指向 `raw/papers/gpt/query/20261202-pado-identifiability/manifest.json`。本机验收调用已有归档检查器对这个 manifest 核对实际文件、字节数和哈希。独审按各条所获版本和 locator 判断支持范围。摘要、索引、未取得全文记录及全文须按各自身份解读。

主协调者在最终报告完成后以 `analysis/archive.py` 生成 `data/manifest.json`。该研究清单属于编译之后的 `archive` 节点，完整验收时核对其自身哈希和各条实际文件。

`cli-boundaries` 单独绑定 `analysis/certified_projection.py`、`analysis/boundary_validation.py` 和 `data/boundary_validation.json`。核对验证 JSON 所用 `inference.json` 的哈希、七个案例、合成接触点及预算耗尽记录。默认 CLI 的 `enclosure.levels` 报告内域、外包络和未判区域。改变外包络模块时重验该节点、相应科学措辞和归档。历史 `estimate` 仍供实验套件使用；若 `point_estimate.py` 变化，按已确认的生成关系重验或重跑实验套件、同输入 PDM 与表格，再核对新哈希。原注入中心及其两档误差数据按自己的输入身份验证。

`matched-pdm` 绑定 `analysis/pdm_suite.py` 和 `data/pdm_suite.json`。检查器按案例键独立配对注入误差场景及可拟合实测线，逐组核对观测中心与误差，再从每个注入的真值及 95% 角最高密度集合重算包含次数。`pdm-counts.local.json` 记录两个总体的大小、重算计数和源文件哈希。确定性注入的真值包含计数与随机重复试验的覆盖率分别措辞。

QA 在实稿到位后填写 `locators.local.json`。`claims` 以六个主张 ID 为键，每项列出 `section`（契约中的章节 ID）和 `quote`（该章实际 TeX 中唯一的实质性原句）。四个 `metrics` 分别为 `root-delta`、`interval-edge`、`pdm-suite-count`、`pdm-covered-95`，逐项列出正文唯一读数的章节与 `prefix`、`suffix`。原生 `metric` 从 `metrics[].source` 读取计算源字段或独立重数结果对账。`expected.local.json` 另记原始精度、数据哈希、分支指针、正文显示与按末位舍入的计算值。

用户派发独立审核。审核者用实际原件或计算输出逐项记录下列内容，交付 QA 时可给出本地记录路径。

| 主张 ID | 直接核对 |
| --- | --- |
| `root-branches` | 根、取向、回代的两项残差、搜索域、纯多极及边界，区分确定性注入和实测点。 |
| `single-point-inference` | 固定前向响应与误差比较估计方法，核对角密度、混合比密度、隐参处理及积分权重。 |
| `uncertainty-meaning` | 区间类型、阈值、连通分支、二维联合区域；有随机重复时核对样本数、生成条件、覆盖率及误差。 |
| `geometry-response` | 同几何与跨几何对照；消去取向的推导条件、分母、有限角接受度和可替代解释。 |
| `experimental-provenance` | 按核素、跃迁、原文页表核对观测、上下误差、角比方向、偏振符号、门和校准；说明各来源的依赖。 |
| `full-suite-coverage` | 两个几何、五个绝对幅值、两个符号组成 20 个注入中心，每中心两种误差，共 40 组。80Se、135Pr、187Au 各条登记输入匹配同身份的输出及条件。 |

`science.local.json` 采用 `wiki-report-audit-v1`，填写实际 `reviewer`、`producer`、`basis=independent`、`scope=scientific`、`status`、`checked_claim_ids`、`evidence_boundary`、`files`。逐项附上审核者、正文定位、原件页表或 JSON 指针、实查结论、剩余边界。多人分工时保留各自覆盖及原记录；由 QA 汇总身份和结论。`python3 "$Q/prepare.py" hashes science-audit` 列出契约要求绑定的文件。哈希须对应审核时查看的版本。

## 执行验收与恢复

以下命令在定稿工作站从仓库根目录执行。`prepare` 从当前实稿和数据重建本地索引与案例清单。`accept` 先逐字节比对，检查实验和计算输入哈希、两份归档清单、构建日志、PDF 标题、编译记录及页图原始清单，再调用原生 `report_qa.py check` 和 `verify`。原生检查覆盖主 TeX 及表格、代码、科学 JSON、归档清单、四图、日志、PDF、独立核验、全页 PNG 和确定性 SOP。

```bash
python3 system/scripts/report_qa.py view "$Q/contract.json" --output "$Q/sop.md"
python3 "$Q/prepare.py" prepare
python3 "$Q/prepare.py" accept
```

`qa.local.json` 是原生 `check` 写出的回执。`verify.local.json` 和 `verify-<run_id>.local.json` 保留实际 `verify` 输出、两次退出码、运行 ID 以及契约、PDF 和回执哈希。也可以单独复验。

```bash
python3 "$Q/prepare.py" verify
python3 system/scripts/report_qa.py verify "$Q/qa.local.json"
```

记录两条原生检查的退出码。验收要求 `check` 退出 0、`status=passed`、`release_allowed=true`，以及对应 `verify` 退出 0、`ok=true`。科学与视觉结论来自各自实际审核者。单独完成 SOP 生成、页图渲染或哈希计算只记相应动作。

中断后先核对最近一份本地回执。若身份已经变化，使用 `--previous` 读取旧回执并生成新的 `changed_artifacts`、`changed_attachments`、`affected_nodes`、`rerun_plan`。每次原生 `check --receipt` 另存不可混用的运行历史 `tmp/report-qa/runs/<run_id>/receipt.json`。保留原有逐页清单、审核意见和验证结果；可按运行 ID 存档 `verify-<run_id>.local.json`。按依赖顺序实际返工，再用本次真实产物重验。

```bash
python3 system/scripts/report_qa.py verify "$Q/qa.local.json"
python3 "$Q/prepare.py" prepare
python3 "$Q/prepare.py" accept
```

其中 `accept` 对已有回执执行 `python3 system/scripts/report_qa.py check "$Q/contract.json" --previous "$Q/qa.local.json" --receipt "$Q/qa.local.json"`，第一次省略 `--previous`。

实验输入变化时回查具体跃迁，重跑实测计算并重建实测表。冻结注入或精确根、反演结果变化时，重跑依赖它们的注入案例并重建注入表。变动涉及成稿时重编、重新绑定 PDF、页图和独审版本。只改变页图时按新清单核对视觉记录。若契约、检查器或页数改变，重新生成 SOP 并执行全量验收。每个遗漏或失败记录其定位、责任节点和真实状态。
