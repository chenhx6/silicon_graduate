# 低能核结构 Wiki 使用指南

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

这套 Wiki 面向熔合蒸发反应和低能原子核结构研究。Obsidian 是人的浏览、审阅和写作界面；Agent 负责摄入、交叉引用、综合、检查与维护；Markdown 文件是双方共享的长期记忆。

当前系统是 硅基研究生 V3.1 · 开放式科研探索（Open-ended Research）：由 Codex 自主核验的低能核结构研究 Wiki。普通授权摄入/综合任务运行 L2 闭环，高价值问题可进入 L3；自主研学与 L4 长期授权见自治研究工作流，研究结论仍按数据身份、可复现分析和失败检查校准。ordinary Q&A 保持轻量。A≈130 是当前研究锚点，不是收录边界。详细架构见 [architecture updates](system/architecture-updates/README.md)。Wiki 的收录范围有限。具体科学判断由 Codex 回读原件并核对反证。

本文件是快速使用指南。需要了解目录层级、证据术语、自主核验、project、写作准备和可复制提示词时，请查看 [USER_GUIDE_DETAIL.md](USER_GUIDE_DETAIL.md)。

## Ubuntu 24.04 与 WSL2 部署

在完整仓库的根目录运行 `bash setup.sh`。安装完成后重新打开 Bash，运行 `bash setup.sh --check` 可复查环境。日常安装 Python 包使用 `python -m pip install 包名`。首次启动 Codex 时按提示登录并用 `/hooks` 核对项目钩子。

历史复算按[原件归档流程](system/workflows/research-archive.md)核对输入版本。旧清单引用的题设可通过[版本登记](system/archives/input-versions.json)定位到保留原哈希的快照。

## 1. 目录怎么理解

```text
raw/         原始论文、手稿、笔记、图像和数据；默认由你管理，Agent 仅管理约定的 gpt 文献入口
knowledge/   Wiki 的长期知识大脑：source、核素/能带、实验、方法、模型、project、synthesis 和可复用研究矩阵
system/      schema、模板、流程、记忆、日志和交接状态
outputs/     日报、周报、审计、回执、调度状态和任务计划书（含 outputs/plans/）；不作为长期知识检索层
tools/       外部工具和服务适配层
tmp/         临时运行数据、缓存和 scratch；不保存唯一知识
```

PDF 渲染图、OCR 文本及 worker 中间件统一落到本机的 `tmp/<task>/`。路径检查会提示误写到 Wiki 根目录的常见临时产物。

六类目录的唯一落点、禁止迁移方向和输出知识回写规则见
[`system/path-contract.md`](system/path-contract.md)。任何输出中出现的可复用知识都必须同步进入
`knowledge/`；每天的 `Durable knowledge delta` 不能只指向日报。

束流申请等 proposal 统一保存在 [`raw/proposal/`](raw/proposal/README.md)，包括初稿、修订稿和配套材料，并允许 commit/push，便于远端恢复和继续写作。执行任务计划仍放在 `outputs/plans/`。申请书中的可复用科学依据回链 `knowledge/`，初稿不代表已提交、获批或获得实验结果。

`raw/code/PDM/GUI/` 和 `raw/code/PDM/analysis/` 中维护的软件源码、测试、公开示例、文档及无输出 Notebook 是正常 Git 内容，按精确白名单发布，不改原路径。数组、计算结果、历史快照、安装包和缓存不上传。历史计算的清单应绑定当时的固定代码快照，而不是把正在开发的源码当成不可变原件；迁移引用时保留旧清单与原哈希，不能用当前版本冒充旧版本。

组会及学术交流的 PPT/PDF、预览和制作回执保存在 `outputs/reports/`。报告回链 `raw/` 中的原始材料，可复用科学结论写入 `knowledge/`；报告本身不作为独立事实源。

论文、学位论文、外部笔记、网页、图片和数据须保留可再次查看的 `raw/` 原件；
图片及其配套快照归入 `raw/figures/gpt/learning-daily/`。来源页登记文件路径和
SHA-256，多文件用 `manifest.json`。日常预检核对本轮来源和清单引用的原件及附件，缺档或哈希不符会失败。历史归档由全库维护盘点。详见
[研究材料留档](system/workflows/research-archive.md)。个人资料和未发表数据仍只保留本地。

Agent 在找文献或获取原件前，按 [本地文献馆藏](system/workflows/local-literature-archive.md)
先核对已有材料、实际版本和附件；这是内部研究能力，无需用户操作检索界面。
目录登记不代表已学习，也不改变原件或既有阅读记录。

你可以直接描述物理问题。Codex 会先找我们已有的方法、反例和数据，核对适用条件，
再针对缺口联网查证。手动加入文献后由会话观察和下次对账更新馆藏，已核实的公开
条目在授权维护时进入共用书目。详见[知识检索与引用](USER_GUIDE_DETAIL.md#6-how-to-ask-knowledge-questions--如何提问)。

同一会议卷中的不同章可共用原件 PDF。章级来源以 `raw_pdf_pages`
记录从 1 起的 PDF 页段，保留各自的作品标识，并使用相同的原件哈希。

Git 中保存长期知识、可复用脚本、整理后的数据表和正式回执；原文全文、带全文摘录的
worker 输出、编译缓存、机器运行日志及未公开演示稿保留在本地，不因基线整理而上传。
`.gitignore` 不删除这些材料，也不隐藏已跟踪文件的修改或删除；这类历史改动会单独说明，
不会为制造“干净工作树”而强行恢复或提交。最新交付以回执注明的文件为准，历史表格不代表当前状态。

最重要的入口：

- `PLAN.md`：你维护的宏观阶段计划、个人好奇心与研究方向草稿；
- `knowledge/index.md`：知识导航；
- `knowledge/overview.md`：健康概览；
- `knowledge/questions.md`：开放科研问题；
- `system/handoff.md`：最近任务做到哪里、改了什么、下一步是什么；

Wiki 可在不同操作系统和 AI 工具环境中使用；`.codex/`、`.obsidian/` 和个人运行参数属于本地配置，不随公共仓库分发。任务仍需遵守证据规则、raw 保护和不可逆操作确认，且不依赖桌面端 GUI 或 Computer Use。

### 一键启动开放科研探索

单独发送 `$research-go` 即手动启动本次 L4。系统从 PLAN、项目、近期进展和失败经验中自主选题，开启科研脑暴、任务编排、持续研究和数据分析。可直接附加题目、数据路径、时间或限制，无需组合其他命令。

```text
$research-go
$research-go 从当前项目的异常出发，寻找可以推翻已有解释的反例
$research-go 数据=<Wiki 内路径>，只分析这批数据，持续探索两小时
```

每行可单独发送。启动简报说明范围、首个动作及实际 Goal 和调度状态。可随时说“暂停并保存进度”“继续昨天的 research-go”“改为只研究统计问题”或“结束并总结”。续研核对原授权、时限、实际产物与未完成动作。原生工具缺席时在当前会话执行，跨会话续接依赖可用调度或用户再次发起。

需要了解可用的核结构专长时，可查[专业能力索引](.agents/skills/research-go/resources.md)。例如，询问 ¹³⁵Pr 摆动指认时，系统会提示相应专著、争议项目和谱学判据。涉及角分布或混合比时，再连到原始实验、几何与统计条件以及可复用的计算工具。只需给出问题，无需指定技能名。

V3.1 由当前会话调用[轮次手册](.agents/skills/research-go/rounds.md)中的本地工具。自由选题从问题页及其直接关联的项目寻找分歧、异常和未决项。不同机制可以共用一次检验，同时保留各自的预测。得到负结果后优先考虑尚未检验的机制或方法。研究人员可以从交接给出的项目页回看原判断、触发证据、失败路线和重新开展研究所需的条件。

程序测试通过后继续评价科学问题。出现反例、负结果或共同盲区时可转向；缺数据时保留缺口并推进其他可验证工作。结束时说明判断如何变化、余下的竞争解释及复活条件。详见[启动技能](.agents/skills/research-go/SKILL.md)和[自治工作流](system/workflows/autonomous-research.md#开放探索入口)。

### 从问题到可检验研究

使用 `$brainstorm $wiki-research 比较这个核结构解释与最强替代机制，选一项能改变判断的最小检验`。已有材料足以开始时直接调查；缺信息只追问会改变当前选择的问题。研究会保留来源依赖、查新范围、失败路线、空结果价值与恢复点；普通问答仍保持轻量。

计算研究可要求“固定输入、几何/相位和评测规则，区分开发与确认材料，说明同源恢复能证明什么”。完成记录检查不等于物理结论已成立；直接原件、误差与竞争解释决定结论强度。入口见 [wiki-research](.agents/skills/wiki-research/SKILL.md) 和 [研究循环方法](knowledge/methods/evidence-driven-research-cycle.md)。

### 科研自治入口

完整 L0–L4、每周自测、P0/P1 和数据权限只在 [autonomous-research workflow](system/workflows/autonomous-research.md) 维护。常用触发示例：`摄入 <文献>` 默认完成 L0–L2；`开始 L3 研究：<问题>` 启动课题调查。用户已授权后续自主研学与 L4 研究；具体执行依当前任务范围、数据使用授权和证据要求推进。每周自测有实质变化时先建立本地 WIP 和集中 P0/P1 报告，完成实际发布检查后自主发布，不等待人工审核。

30 天学习计划已完成，原课程、固定作息和逐日计数要求已归入 [历史约定](system/archives/30-day-learning-20261115.md)，不作为日常启动要求。旧日报、回执、原件和知识页保持可追溯；追溯旧课程时再按需读取。

授权研究任务中，Codex自主获取应读正文、SI及必要附件/数据/代码等资源并核验；用户既有授权覆盖的普通资源选择不重复确认。可复用知识写入 `knowledge/`，报告和执行交代写入 `outputs/`。
- `system/log.md`：只追加的操作历史；
- `check.md`：系统与科学质量检查。

`PLAN.md` 管“接下来可能想去哪里”，`system/handoff.md` 管“上一次任务停在哪里”。Agent 不会把 PLAN 当作 cite-key 文献清单、执行日志或必须立即执行的待办；普通小任务不强制读取 PLAN，涉及阶段计划、研究优先级、文献选择方向、项目建立、长期探索或多步骤知识库建设时才会读取。

## 2. 在 Obsidian 中打开

1. 在 Obsidian 选择“打开本地仓库作为库”。
2. 选择 clone 后的整个仓库目录，不要只选择 `knowledge/`。
3. 这样可以同时看到证据、知识、治理规则和输出，但日常主要浏览 `knowledge/`。

推荐启用的核心功能：

- Backlinks；
- Outgoing links；
- Graph view；
- Properties；
- Templates；
- Search。

当前 vault 已启用 Dataview。它用于列出页面元数据，不替代 Markdown 正文和 Git 中可读的静态索引。

建议把附件目录设为 `raw/figures/`。Agent 获取的研究图片写入其下约定的
`gpt/learning-daily/` 子树，用户或 Obsidian 的既有附件保留原位置。

### 图谱过滤

在 Graph view 的 Filters 中使用：

```text
-path:"raw" -path:"system" -path:"outputs" -path:"share_message"
```

这样图谱主要显示核素、能带、概念、模型、观测量和来源之间的科研关系。

Dataview 插件程序本体位于 `.obsidian/plugins/`，不进入 Git；启用清单和核心 Obsidian 配置可以进入 Git。Zotero Integration 等其他社区插件应在轻量流程稳定后再引入，避免插件配置反客为主。

### Dataview 常用查询

可在个人工作台按最近更新时间查看来源与阅读深度。

````markdown
```dataview
TABLE reading_depth, citation_key, updated
FROM "knowledge/sources"
SORT updated DESC
```
````

查看某个核素的带页：

````markdown
```dataview
TABLE band_label, parity, spin_range, interpretation_status
FROM "knowledge/bands"
WHERE nucleus = "137nd"
SORT file.name ASC
```
````

## 3. 日常摄入论文

### 从 Zotero 选论文

1. 在 Zotero 建立 Collection：`Wiki Inbox`。
2. 把准备精读的论文加入该 Collection。
3. 将对应 PDF 复制到 `raw/papers/`。
4. 告诉 Agent：

```text
摄入 raw/papers/论文名.pdf。先检查重复和 Zotero 元数据，
列出拟创建或更新的页面，再开始写入。
```

一次处理一篇。不要把整个 Zotero 库批量倒进来。

需要 Agent 查找新文献时采用 Nature-first 路由：先以结构化学术检索核对 DOI、作者、年份和期刊，再补查 Google Scholar（不通时用学术镜像），最后由下载技能直接写入 `raw/papers/gpt/learning-daily/YYYYMMDD-DAYn-topic/`；普通问答、投稿核查或论文写作临时补齐的来源使用 `raw/papers/gpt/query/YYYYMMDD-<topic>/`，例如 `raw/papers/gpt/query/20261103-pado-dco-review/`。notes/theses/data/reports 使用对应的 `raw/<type>/gpt/learning-daily/`。候选 PDF 通过首页、DOI、页数、文件签名、SHA-256 与重复检查后直接归档，不再经过 `_incoming`。书目只追加到 `raw/zotero/gpt.bib`。允许下载文件，但 Agent 必须显式指定 Wiki 目标路径；无法控制目标路径、会默认落入外部 Downloads 的浏览器下载交给用户处理。未来可能用于专题学习的来源在 manifest 中标记 `learning_candidate`、`learning_topic` 和 `collection_reason`；这不表示已经读完或写入知识层。APS/PRC 或 Scholar 出现验证码或真人验证时，由你在原标签页完成后再让 Codex 继续。

Web of Science 已接入检索启动配置：从 `raw/personal/.env` 读取 `WEB_OF_SCIENCE_API_KEY_Institutional_Member_Plan`（优先，5/s 5000/day）和 `WEB_OF_SCIENCE_API_KEY_Free_Trial_Plan`（fallback，1/s 50/day），在新会话中加载。用途是文献检索、书目信息及权限范围内的引用信息；全文继续走出版商或公开版本。仅 Starter API 可用，Expanded 未订阅。配置与调用说明见 [文献检索与访问配置](system/workflows/literature-access.md)。

2026-10-26 已补配 Elsevier：密钥从 `raw/personal/.env` 接入检索插件，并同步到本机下载器及 pybliometrics 私有配置；已实测文章元数据、目标论文 PDF 接口及 Scopus 检索均返回 200，权限范围以目标及接口为限。Paper Search 下载目录现使用 `raw/papers/gpt/learning-daily/YYYYMMDD-DAYn-topic/`，新会话加载。具体参数与更新凭据的方法见上述文献访问说明。

日常摄入按以下闭环执行：

1. 你提供一篇新论文或指定 `raw/papers/` 中的新文件；
2. Codex 读取原文，建立或更新 source 页；
3. Codex 按 schema 更新相关 nucleus、band、concept、observable、model、experiment 和必要的 synthesis 页面；
4. Codex 在最终复盘中列出修改文件、新增 claims、self-audit 结果、缺失原始文献和竞争解释；
5. Codex 自行完成 source 页和关键 claims 的研究核查；用户不需要在本批次逐项审核；
6. 后续问答或论文写作需要使用具体 claim 时，再完成直接来源、locator、适用条件和竞争解释核验；论文级最终措辞由 Agent 根据证据自主确定，不要求先全面审核整页。

### 摄入后 Codex 自审什么

- 实验事实是否与作者解释分开；
- 能级、自旋宇称、跃迁能量和单位是否正确；
- 图号、表号、页码等 locator 是否足够；
- 组态、wobbling、chiral、γ-soft/γ-rigid 是否保留候选或争议状态；
- Agent 拟合并的概念是否真的物理等价；
- 直接依据是否独立，统计与系统误差、适用条件和反证是否足以改变结论。

Codex 对每个主张按[证据政策](system/evidence-policy.md)独立定级。发现矛盾时核对原件、版本、单位和共同输入，必要时复算。修正记录写明原判断、触发证据及位置、理由、新判断和剩余分歧。普通问答直接解释修正，授权写入时同步更新受影响的主张和引用。

### 本地 WIP 检查点

每日持续学习把内容写回与 Git 发布分轨：发布门失败不等于学习失败，但根目录、配置/sentinel、BibTeX 基线和 dirty/raw overlap 不安全时必须 safe-suspend；完整 H1/H2/H3 通过后才 commit/push。

普通文献摄入像研究生自行读文献：Codex 逐篇完成全文回查、locator/claim kind、证据分层、竞争解释与 P0/P1 self-audit。长任务可保留一个本地 rolling `WIP ingest:`；完成且没有技术 hard P0 时 amend 为 final，并按仓库的持续 ingest 授权完成 H3、fresh fetch、精确 refspec dry-run 和非 force push。科学 partial/stopped 状态不单独阻止 final/push；页面是否 `human-reviewed`、论文 claim 是否准入分别由真实用户事件和 paper evidence gate 决定。独立 project、synthesis、跨来源研究结论也由 Codex self-audit 后收尾，不主动要求用户审核。

反馈涉及科学判断时，Codex 回读对应原件并按证据处理。仅对归属明确的本任务本地 WIP 使用 `git commit --amend`。普通研究由 Codex self-audit 后直接收尾；技术 hard P0、检查失败或远端异常时保留本地 WIP。你已授予持续自主 commit/push：通过 H3、lint、远端 ancestry 和精确 refspec dry-run 后，Codex 默认自动发布。同一分支不累积多个 active WIP。当前指令中的“不要 push”“只 commit”“只修改”可覆盖本轮发布。若确实不希望任何本地 commit，请明确写“禁止本地 WIP commit”。

多篇文献仍逐篇摄入并优先在同一主题 rolling WIP 中连续完成，以减少 nucleus、concept、project、synthesis、index 等共享页重叠；不再逐篇等待人工审核。存在多个 pending WIP 时仍需按文件 overlap 处理：无重叠可独立；同一范围继续并 amend 原 WIP；依赖未 final 内容时记录 dependent WIP；共享文件无法安全隔离时暂缓修改。Codex 会把中断、未隔离 hard P0、未 push checkpoint 或 push 状态 uncertain 的短恢复索引记录到 `system/wip-queue.md`，Active handoff 只保留最近一次活动。

仅在专门处理行尾问题时运行清理工具，先用 `--dry-run` 查看范围。

```bash
python3 system/scripts/clean_knowledge_eol_dirty.py
python3 system/scripts/clean_knowledge_eol_dirty.py --dry-run
```

脚本只清理未暂存且可证明为 LF/CRLF-only 的 tracked `knowledge/**/*.md`；普通行尾空格、Markdown 双空格和 Tab 都视为 substantive 并保留。脚本不触碰 staged 内容、不处理其它目录，并保留 substantive/mixed 状态。exit code `1` 只表示仍需由 Codex 按授权范围、入口 baseline 和 WIP 归属分类；完全属于当前授权任务的 substantive diff 不会因此被无条件阻断。

`system/review-history.md` 只追溯真实结束的用户审核轮次，保留原意和范围。Codex 自审记录实际证据和修正。审核记录本身不触发 WIP、刷新、提交或推送。用户对工作范围和发布的明确指令优先，详见[反馈与历史记录](system/workflows/ingest.md#72-用户反馈与历史记录)。

普通问答、跨来源比较、研究讨论和早期草稿默认采用 evidence-calibrated ordinary mode：Codex 会基于当前已有证据给出最佳可支持答案，区分事实、作者解释、模型结果、综合判断和暂时推断。已核实的 Wiki 页面名称和行号链接直接放在它所支持的句子后面，方便立即核对；默认不再在末尾重复列出同一批证据页。一般专业背景不要求每句附链接；知识库未覆盖时仍可补充稳定的一般专业背景，但会说明它不是 Wiki-grounded 或 externally verified evidence。重要但 Wiki 尚无直接证据的判断会在出现位置说明。原文核查、论文级审查或 strict paper mode 按需补充 citation key、原件、精确定位和核查依据。Wiki 正文仍保留 Obsidian Wikilink，也不会为了改变打开界面而修改证据页或制造 Git diff。打开证据页可能让 `knowledge/*.md` 显示 modified；Codex 会在每次 commit/push preflight 中区分授权修改与 LF/CRLF-only dirty 状态，后者确认无实质差异后清理，存在实质差异时停止并要求用户确认。用户也应避免使用 `git add .`。论文或投稿核查、正式引用、直接来源或原文引文、精确 locator、关键科学 claim 确认时才进入严格的 paper evidence mode；普通争议讨论本身不自动触发 strict mode。

## 4. Zotero 轻量连接

当前推荐 Zotero 继续作为书目和标注主库，不直接读写运行中的 `zotero.sqlite`。

Better BibTeX 可将 `Wiki Inbox` 自动导出为 BibTeX/Better BibTeX JSON。具体约定见 `system/zotero-integration.md`。来源页预留：

- `zotero_item_key`
- `citation_key`
- `zotero_uri`
- `library_file`

没有导出元数据时也可摄入，Agent 会从 PDF 和文件名提取信息并标记待核对项。

当前自动导出文件为 `raw/zotero/wiki-inbox.bib`，由 Zotero/Better BibTeX 更新，Agent 只读且不会暂存。把新论文加入 `Wiki Inbox` 后，应确认该文件出现对应 citation key，再请求摄入。Agent 自主获取并验证的书目单独写入 `raw/zotero/gpt.bib`，不得覆盖或合并回 `wiki-inbox.bib`。

截至 2026-07-02，`wiki-inbox.bib` 的 9 条记录通过 DOI、题名和文件名覆盖 `raw/papers/` 中的 9 个 PDF；现有 7 个 source 页均可唯一匹配 citation key。citation key 缺失主要影响未来 BibTeX 写作链稳定性，不表示科学内容错误。

## 5. 如何提问

可显式使用 `$wiki-evidence-query` 进行默认只读、区分证据类型并给出处的核结构知识问答。

`knowledge/research-notes/` 保存少量高价值、尚未成熟的“暂定研究推理”。普通问答默认不把它当作正式证据，也不会自动检索或创建；授权 L2、活跃 L3/L4、reflect/project/synthesis 只有在满足持久化门时才使用，并会标明 provisional 状态、回到原始 source 核查。Codex 依据原始证据和适用范围决定是否晋升，并记录理由与去向。

查询会使用 `system/vocabulary.md` 和页面 aliases 做中英文双向扩展：“壳模型”与 `shell model` 会归一到同一泛称入口；“开门”或 `gate by x keV` 会在 γ 谱学语境中扩展到 coincidence gating。泛称可能对应 CSM、PSM、TPSM 等多个候选时，回答会列出候选，不会擅自合并。

### QMD 本地检索

QMD `2.5.3` 已配置为 `knowledge/` 的本地搜索层。你正常提问即可，不需要每次提醒“使用 qmd”；Agent 会根据问题自动选择：

- 精确核素、作者、DOI、citation key 或术语：`rg` / `qmd search`；
- 近义表达、机制和竞争解释：按需 `qmd vsearch`；
- 高价值跨页综合：执行余量充足时才使用完整 `qmd query`。

索引位于被 Git 忽略的 `.qmd/`，只包含 `knowledge/**/*.md`，不会索引 PDF、`raw/`、系统规则或 Obsidian 工作区。Research notes 暂时仍在同一 collection，但 ordinary Q&A 会按路径/type 排除。你可在仓库根目录检查：

```bash
qmd.cmd status
qmd.cmd search "wobbling signature splitting" -c nuclear-knowledge
```

知识页发生变化后，Agent 应自动运行：

```bash
qmd.cmd update
qmd.cmd embed -c nuclear-knowledge
```

`qmd pull` 是首次下载或修复本地模型的命令，不是 Git pull；当前三类模型已经下载。不要使用 `qmd update --pull`，仓库同步继续由独立 Git 流程处理。QMD 只负责发现候选页面，回答仍必须打开完整页面并回到 source/raw 核验。

示例：

```text
根据知识库，比较 A≈130 区 transverse wobbling 与 signature-partner
解释所依赖的实验判据。区分观测事实、模型结果和作者解释，并给出处。
```

```text
检查 131Xe 的现有页面：哪些观测真正区分 wobbling 与普通 signature splitting？
缺少哪些测量？
```

```text
把 γ-band staggering 对 γ-soft 和 γ-rigid 的判别写成证据矩阵，
同时列出模型前提和可能失效的情况。
```

Agent 应先检索 `knowledge/`，再回到 `knowledge/sources/` 和 `raw/` 核验，不得用模型记忆冒充本库证据。

日常使用边界：

- Wiki 可用于找线索、找判据、找文献和组织问题；
- Wiki 不能替代原文阅读；
- 未完成 claim-specific verification 的相关内容仍可作为 candidate evidence 主动呈现并参与研究讨论、探索性综合和早期草稿，但必须说明来源、已核查位置、证据缺口与核查路径，不能直接写成最终论文结论；
- synthesis 是综合层，不是原始文献；
- 写论文时必须回到 source、raw、精确 locator 和 citation key；
- 对存在竞争解释的主题，必须区分观测事实、实验判据、模型结果、作者解释和综合判断。

## 6. 如何用于科研写作

推荐写作链：

```text
source 页 → nucleus/band/concept/model/observable 页
→ synthesis 证据矩阵 → outputs 中的文章或报告草稿
```

- `source` 保存一篇文献实际说了什么；
- `concept/model/observable` 积累跨文献认识；
- `synthesis` 专门处理证据、反证和竞争解释；
- `outputs` 承载论文段落、综述、报告和幻灯片。

要求 Agent 起草时可使用：

```text
根据 knowledge/synthesis/相关页面起草一节论文。
每个物理判断必须能追到 source 页；知识库未覆盖的引用用 TODO 标记，
不要编造参考文献。
```

论文级文字必须先通过 [system/paper-evidence-gate.md](system/paper-evidence-gate.md)。当前阶段不创建写作 Skill；只预留接口，等 source/synthesis 层、citation key、证据门和至少一个真实 project 闭环稳定后再处理。

Project 可以随具体研究问题、阶段性数据处理结果、证据比较任务或写作目标进入工作流，不必等待固定时间点或全部数据处理完成。

现阶段 Skill 只承担证据型知识问答入口。ingest、reflect、lint 等流程继续使用现有 workflow，等真实使用稳定后再决定是否封装；未来写作 Skill 不在当前阶段创建。

## 7. 会话记忆和版本保护

聊天不是长期记忆。每次实质任务结束后，Agent 应更新：

- `system/handoff.md`
- `system/wip-queue.md`（仅当存在 pending WIP、实际中断或未 push checkpoint）
- `system/log.md`
- `knowledge/index.md`
- 必要时更新 `knowledge/overview.md` 与 `knowledge/questions.md`

每次还必须判断本指南是否需要更新。

Git 只管理 Markdown、规则和小型文本资产。PDF、数据和个人材料默认不进入普通 Git 历史；它们由 Zotero、原始存储和备份负责。

公开主远端仓库为 [Gitee `chx6/silicon_graduate`](https://gitee.com/chx6/silicon_graduate)。GitHub 若存在仅作为 Gitee 镜像，不作为本库维护或 CI 入口。本地 `origin` 应指向：

```bash
git remote set-url origin https://gitee.com/chx6/silicon_graduate
git push -u origin main
```

若 `git remote -v` 已显示 `origin`，不要重复执行 `remote add`。未发表内容、合作材料、审稿材料、个人数据和敏感原始材料应继续留在被忽略的私有目录，不进入公开远端。

### Push 前检查

显式暂存本轮文件后，核对完整的暂存清单，运行一次任务预检。

```bash
git diff --cached --name-only
git diff --cached --check
python3 system/scripts/wiki_automation_preflight.py --staged --lint
```

如果还要检查 Git 忽略的归档清单，改用 `--lint -- PATH ...` 列齐任务路径。提交后核对实际提交文件，运行 `python3 system/scripts/git/git20260905.py --push-pending`。已有多个完成的本地提交时，工具从远端当前提交起按顺序逐个试推、正式推送并确认。中断后重跑同一命令，遇到未完成的 WIP 或历史分叉时停在已确认的位置。

`raw/zotero/wiki-inbox.bib` 仍由 Zotero 管理，不要修改或暂存；认证失败时保留本地提交并记录 `final-not-pushed`。

## 8. 自动 lint

[documents_QA](.agents/skills/documents-qa/SKILL.md) 按本轮文件内容的变化检查 Markdown、LaTeX。重点检查表格竖线转义、列数、公式渲染和乱码。`Stop` 钩子按新增问题触发修复，从 `*-qa.json` 查看本轮结果和工具异常的发生阶段。

同一工作区中，运行 `python3 system/scripts/documents_qa.py --render PATH` 后，`Stop` 会核对文件内容、检查规则和工具版本，复用仍然有效的结果。只做过静态检查的 Markdown 会补查公式渲染。回执的 `execution.reuse` 显示[各类复用次数](.agents/skills/documents-qa/references/qa-rules.md#增量入口)。

预检覆盖本轮直接关联的原件、清单和报告。日常摄入用 `python3 system/scripts/wiki_refresh.py reconcile --maintain-bib -- PATH ...` 合并更新目标知识页、馆藏和书目。检查某一稿件的引用时指定 `--manuscript PATH`。

整份报告使用 [报告生产流程](system/workflows/report-production.md)：先声明章节、节点、口径、证据和产物，再登记到 `system/report-contracts/registry.json`。生成物与授权的工作写作文件可以显式检查：

```bash
python3 system/scripts/documents_qa.py --delivery outputs/reports/TOPIC/report.md
python3 system/scripts/report_qa.py view PATH/contract.json --output outputs/reports/TOPIC/sop.md
python3 system/scripts/report_qa.py check PATH/contract.json --receipt outputs/reports/TOPIC/qa.json
python3 system/scripts/report_qa.py verify outputs/reports/TOPIC/qa.json
```

完整实例与字段说明见 [报告契约](.agents/skills/documents-qa/references/report-contracts.md)。重跑时用 `--previous` 获取定向返工清单；hook 的两轮修复预算耗尽仍保留原失败状态。最终 PDF 另做实际构建、全页渲染与 Agent 逐页核验，记录实际检查范围。

需要单独排查时，`python3 system/scripts/wiki_lint.py -- PATH ...` 检查指定文件，`--staged` 选择暂存区，`--changed` 选择 Git 可见改动。日常已通过合并检查的文件可直接复用结果。查看 `SUMMARY` 中的范围、页面数、哈希数和错误数。完整检查用 `python3 system/scripts/wiki_automation_preflight.py --full --lint`。

自动检查包括：

- Markdown frontmatter、必需字段、type 和目录对应；
- slug、aliases、index 覆盖和 Wikilink；
- source PDF 路径与 SHA-256；
- 核素 A/Z/N、元素 Z；
- 可解析的 `(beam,xn)` 熔合蒸发反应道守恒；
- 主张的 locator、`claim_kind` 和来源的 `raw_file`、citation key 等字段；
- `raw/` 工作树变化和知识页是否被 Git 忽略。

需要更严格或机器可读输出时：

```bash
python3 system/scripts/wiki_lint.py --staged --fail-on warning
python3 system/scripts/wiki_lint.py --full --format json --output outputs/lint-report.json
```

自动 lint 不判断“某带是否真的属于 wobbling/chiral”这类科学结论，也不会自动合并或改写页面。维护远端为 Gitee，GitHub 镜像不运行本库维护工作流；由于 PDF 不进入公开远端，云端缺少 PDF 时只报告 warning；完整哈希核验应在本机运行。

`GOVERNANCE` 行列出结构缺口。缺 locator 或 `claim_kind` 为 error，缺 citation key 为 warning。旧页面和主张的审核计数仅供追溯，不能据此生成核验队列。Codex 按原始证据评定 `confidence`，包括 `high` 在内的所有等级均可省略确认人和日期。

## 9. 定时续跑与无人值守任务

Codex 中的定时续跑不是 Windows 任务计划程序，也不能仅靠“额度在某时刷新”自动恢复。它依赖相应的本地调度链路在到期时真正消费任务；电脑休眠、应用退出或后台进程被挂起时可能不运行，但应用保持开启、电脑持续接电且不休眠也不构成执行保证。

建议按以下方式使用：

- 1 小时内、继续当前线程的短等待可以使用 heartbeat，但应保持 Codex 与电脑可用；
- 超过 1 小时的等待优先使用面向工作区的独立调度；它仍不是远端执行保证，除非已明确配置远端常驻环境；
- 配额刷新只恢复可用额度，不会主动唤醒会话；
- 一次性任务在界面中必须显示为一次，而不是“每天”；若界面表达有歧义，不应启用；
- 到期后先查看运行回执和实际产物。没有运行记录时，应按“未触发”处理，不能把预定时间当作完成证据。

对本知识库，最稳妥的长等待方案是：Agent 先保存未完成状态、精确续跑命令和下一步到 `system/handoff.md`；额度刷新后由你发送“继续”，再从 handoff 恢复。只有在已经验证常驻调度环境时，才适合承诺无人值守执行。

如果 Codex 判断剩余上下文、token、5 小时额度或执行余量不足以稳定完成任务，会进入 safe suspend：停止扩大修改范围，检查 Git 状态和 diff，把已完成/未完成事项、修改文件、风险及可直接使用的续跑提示词写入 handoff，然后请你在额度刷新后发送“继续”。大量 Markdown diff 场景会优先创建仅保存在本地的 WIP checkpoint，暂停本轮自动 push，以减少持续文件扫描和 CPU 占用；已有同任务 WIP 时通过 amend 更新，不创建第二个。这不会让原任务自动睡眠或原地恢复，也不会自动创建 automation。

## 10. 常用指令

针对已归档的 PDF，可以让 Agent 按问题定位原页，读完首批命中后按证据缺口补查。大型文献候选池已有筛选反馈时，也可以更新阅读顺序并回放比较两种顺序。[文献学习用法](system/workflows/literature-learning.md)

```text
在已归档的 Casarella 和 Ayangeakaa 学位论文中，定位 DSAM 停止本领误差的原页。先查估计过程，再核对误差是否已经计入寿命结果。
```

工具开发或审查时，可以先找最小完整的改动，再用短预览查看测试结果、按关键词回到原始日志，或对上次结果重放断言。[Agent 开发与验收命令](system/workflows/agent-engineering.md)

在 Codex App 中打开 Wiki 项目，输入 `$wiki-evolution` 并加一个想改善的环节。技能会在 GitHub 查找相关项目、下载固定版本的原文件供阅读，并在有合适证据时整合一项本地改进。加上“只调研”可只获取候选和评估。

```text
$wiki-evolution 找能改进文献精读交接的 Agent 技能，有合适的就整合。
$wiki-evolution 调研 GitHub 上的 Agent hook 如何检查误改；只调研。
$wiki-evolution 看看 OWNER/REPO 的 SKILL.md 有哪些做法可以用到 Wiki。
```

```text
按 check.md 检查本次改动，不自动合并科学概念。
```

```text
更新 handoff，写清本次完成内容、未解决问题和下一步。
```

```text
检查 USER_GUIDE、AGENTS、schema、templates 是否需要同步。
```

```text
做一次反向检验：主动寻找反证、替代解释和证据依赖关系。
```

## 11. 跨设备数据分析与 Python 工具箱

如果你将本仓库拉取（`git pull`）到实验现场采集机、离线分析工作站或个人电脑上，用于实际实验数据处理，本库提供了一套完全独立的纯 Python 科学计算工具链，无需安装 Mathematica 或商业闭源软件：

- **主分析程序**：`system/scripts/analysis/nuclear_analyzer.py`（提供 120+ 个在束谱学专用子命令）；
- **详细使用说明**：详见 [system/scripts/analysis/README.md](system/scripts/analysis/README.md)；
- **快速验证**：在新设备上拉取后，运行以下命令即可自检全部 130+ 个物理分析算法是否正常工作：
  ```bash
  python3 system/scripts/analysis/nuclear_analyzer.py selftest
  ```
- **主要实验功能**：
  - **死时间与堆积修正**：不可扩展型与可扩展型公式校正、脉冲注入（Pulser）活时间分析；
  - **数字脉冲处理**：Shockley-Ramo 电荷收集、数字梯形滤波（Jordanov 递归）、移动窗口反褶积（MWD）、自适应基线恢复（BLR）与数字恒比定时（CFD）；
  - **在束角关联与偏振**：DCO/ADO 比值曲面计算、Clover 康普顿线偏振不对称度反演、$\delta(E2/M1)$ 混合比双根剖面似然比（Profile Likelihood）联合仲裁；
  - **核态皮秒寿命反演**：反冲距离多普勒频移法（RDDS / 活塞法 Plunger）微分衰减曲线法（DDCM）、多普勒频移衰减法（DSAM）结合 ZBL 全能区电子/核慢化截面反演；
  - **集体模式检验**：三轴转子 Davydov-Filippov 模型、横向/纵向摆动模式、核手征双重带 Koike-Starosta-Hamamoto 选择定则与 Grodner $g$ 因子相等性裁决。
