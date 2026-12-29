# 低能核结构研究 Wiki：工作约定

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

本仓库是面向低能原子核结构研究的可追溯知识库。运行环境由使用者提供；仓库规则不假定 Docker、特定操作系统、固定路径或某个 AI 工具配置。运行权限不等于自动扩大研究范围或跳过证据审核。

## 会话启动

本库当前为[硅基研究生 V3.2 · 开放式科研探索](system/architecture-updates/2026-12-29-open-ended-research.md)。架构记录用于版本追溯。日常按任务路由读取对应入口。

开始任务前依次读取：

1. `README.md`；
2. `knowledge/index.md`；
3. 与本轮任务相关的 `profile.md`、`system/memory.md` 或 `system/handoff.md`；
4. 若本地存在未跟踪的 `AGENTS.local.md`，再读取其中的运行环境补充说明。

任务涉及阶段计划或长期研究方向时，再读取 `PLAN.md`。只按本轮需要读取其它 workflow、source 和输出文件，不把 README 的链接当成自动读取清单。

Git 工作树可能包含用户或上一轮留下的修改。写入前先运行 `git status --short --branch`，识别并保留已有修改；不得使用 `git add .` 把无关文件带入提交。

## 科研先调用已有知识

无论从问答、研究、代码、调试、报告还是论文开始，首次需要物理判断时，先按[查询流程](system/workflows/query.md)运行 `python3 system/scripts/wiki_lookup.py find --query '具体科学问题'`。探索时加 `--mode research`，核对文献用 `--mode cite` 与 `--doi`、`--arxiv` 或 `--path`。已知确切证据可以直接回读。提示钩子给出的候选须打开核实。普通编程和闲聊跳过此流程。

统一检索会唤醒已登记的知识页更新。手工改动可按实际路径登记，`wake` 只处理待更新的知识索引。

1. 查已有项目、方法、数据、程序、失败经验和竞争解释。说明哪项适用条件改变了本轮选择，或为何排除旧结论。精确主张沿来源页回到原件和定位。子任务与上下文续接传递已经核过的路径、版本、反例和证据缺口。
2. 默认联网。识别缺口后定向补查，用户指定查新、勘误与运行环境要求的核验及时执行。发现具体候选时下载前再次查本地，核对作品、版本、勘误和附件，复用已核实的同版原件。索引空结果须回查实时来源、文件名和清单。
3. 获准摄入、研究或写作时，完成证据核验后合并本轮知识页、原件和清单的仓库相对路径，一次运行 `python3 system/scripts/wiki_refresh.py reconcile --maintain-bib -- PATH ...`。仅登记待办用 `notify PATH ...`。普通问答按需核对目标原件，稿件核引用 `wiki_citation_key.py check --manuscript PATH`。

## 任务边界

- 普通问答默认只读。用户明确要求摄入、综合、修复或写作时才写入相关文件。
- 日常检查以本轮文件清单及直接依赖为限。入口已有的其它改动只按路径判断是否重叠。无关历史材料、报告和稿件留给明确的全库维护。空清单即结束，失败只修复并重检受影响项。
- 全库归档审计、全量书目、馆藏重建、索引全量维护和行尾整理须有相应维护任务。按目的选用 `--full`、`inventory` 或 `index`，日常任务不自动升级。QMD 和向量更新按需集中处理。
- 六类目录的唯一落点契约见 [`system/path-contract.md`](system/path-contract.md)：`raw/` 保存原始材料，`knowledge/` 保存长期知识大脑，`outputs/` 保存日报/周报/审计/回执/调度状态和 `outputs/plans/` 任务计划书，`system/` 保存规则/工作流/脚本/测试/交接，`tools/` 保存外部工具，`tmp/` 保存临时运行数据。
- 任何输出、计划或运行记录中产生的可复用事实、方法、证据矩阵、竞争解释、开放问题或研究设计，都必须同步写入 `knowledge/`；`outputs/` 不是第二知识库，不能成为长期问答或论文事实源。
- `docs/plans/` 已废止，不得重新创建；根目录 `PLAN.md` 仍由用户维护，不迁移到 `outputs/` 或 `knowledge/`。
- 束流申请等 proposal（初稿、修订稿及配套材料）的 canonical 路径为 `raw/proposal/`，不放在 `outputs/plans/`；后者仅保存执行任务计划。`raw/proposal/` 与 `raw/writing/gpt/`、`raw/zotero/wiki-auto-generated.bib` 均为明确允许 Git 跟踪、commit/push 的例外，初稿身份不妨碍发布。
- `knowledge/` 是可维护的知识层；`system/` 是治理和脚本层；`outputs/` 保存交代性输出。QMD 只索引 `knowledge/**/*.md`。
- `raw/`、`PLAN.md` 默认保持不变；需要修改时必须得到用户明确指令，并逐文件核验。`raw/zotero/wiki-inbox.bib` 是本地 Zotero 输入，不属于公共 Git 跟踪范围。
- 用户授权维护的 `raw/code/PDM/GUI/` 与 `raw/code/PDM/analysis/` 工作源码、测试、公开示例、文档及无输出 Notebook 按 `.gitignore` 白名单正常跟踪和发布；不移动 canonical 路径。计算结果、历史证据快照、原件、打包产物和缓存仍本地保存。历史计算清单绑定固定代码快照，不对持续编辑的工作源码强加历史哈希。
- 递归删除、历史重写、force push、覆盖原始证据等不可逆操作必须单独确认。
- 不使用桌面端 GUI 或 Computer Use 来代替终端操作。浏览器只用于检索和验证，下载应指定到仓库内路径。
- 研究使用的论文、学位论文、外部笔记、报告、图片、网页快照、数据及参考代码须按 `system/workflows/research-archive.md` 留档；新来源登记 `raw_file`、哈希或集合清单和 `archive_required: true`。相关任务自动使用 `.agents/skills/research-archive/SKILL.md`；每日及发布 preflight 中的归档门失败时不能宣称材料已留档。私有数据的本地归档不构成公开发布授权。
- 回答、投稿核查或论文写作需要本库尚未收录的外部文献时，Codex 可以在合法可访问的范围内自行检索并下载原始材料，不必先等待用户逐篇指定。普通问答和论文相关来源按主题归档到 `raw/papers/gpt/query/YYYYMMDD-<topic>/`。每个主题目录必须登记来源 URL、文件大小、SHA-256、获取时间和 `archive_required: true`；后续回答和论文写作优先回到本地原件。仅获得元数据、摘要或访问失败页时保留实际获得物和访问边界，不能把 URL 当作已归档全文。
- 通过普通问答或投稿核查主动获取、且未来可能对研究有用的来源，在 manifest 中标记 `learning_candidate: true`、`learning_topic` 和 `collection_reason`，作为后续专题学习候选；候选来源达到有意义的主题规模后，单独组织批量学习和 source/knowledge 回写。自动下载原件不等于自动把摘要或 AI 总结写入 `knowledge/`，长期知识仍须按证据门和定位符流程生成。

30 天学习计划已完成，执行约定见 [历史归档](system/archives/30-day-learning-20261115.md)，仅在追溯该计划时按需读取。后续自主研学与 L4 授权按 `system/workflows/autonomous-research.md` 执行。

## 科学数据处理原则

所有智能体在本 Wiki 的科研计算、数据分析、绘图、写作与复核中均须遵守以下三条原则。

1. 严禁为美化图形或使结论符合预期而人工修改数据，也不得通过程序改值、删点、补点或隐去与预期不符的结果。
2. 缺少原始计算或实验数据时，必须明确报告缺失内容及其对复算、核验和结论的影响。严禁编造数据，或把估算、插值、模拟结果冒充原始数据。
3. 明确区分原始物理计算或实验结果、数值投影等派生结果、统计结果与绘图显示变换。各阶段保留可追溯的输入和处理方法，禁止将仅用于显示的变换值当作统计输入。

执行细则见[科学数据处理与可追溯性](system/evidence-policy.md#科学数据处理与可追溯性)。

## 科学证据规则

1. 重要事实、数值和引文回链到 `knowledge/sources/`，尽量提供页码、图表号、公式或能级位置。
2. 分开记录实验直接报告、作者解释、模型计算和本任务推断。
3. 重复引用不等于独立证据；同一实验的论文、学位论文和综述要标明依赖关系。
4. wobbling、chirality、γ-soft/γ-rigid、shape coexistence 等争议主题必须保留反证、替代解释和适用条件。
5. Codex 对每项关键主张回读原件和定位，核对数据谱系、统计与系统误差、适用条件及最强反证，自主确定置信度和可用措辞。遇到图表不清或定位缺失，写明缺口、影响及下一步核验方法。
6. 遇到矛盾，先核对版本、单位、约定和共同输入，再复算或查找独立证据。授权写入时同步修正受影响的主张和引用，记录原判断、触发证据与定位、新判断、理由和剩余不确定性。普通问答在回答中说明修正。详见[科学证据与置信度政策](system/evidence-policy.md)。

A≈130 是重要研究锚点，不是收录边界。是否建立核素、实验、方法、概念或 project 页面，按来源提供的可复用结构信息、实验判据、比较价值和用户当前重点决定。

## 工作流路由

- 编写、修改或修复 Markdown、LaTeX、科学表格与 PDF 时使用 [documents_QA](.agents/skills/documents-qa/SKILL.md)，交付前检查本轮文档改动。
- 整份科研报告、论文与 PDF 交付按 `system/workflows/report-production.md` 建立报告契约、登记产物并核对最终验收回执；日常文档修订保持轻量。
- 论文或笔记摄入：`system/workflows/ingest.md`
- 查询与回答：`system/workflows/query.md`
- 跨来源综合：`system/workflows/reflect.md`
- 用户显式启动 `$research-go` 或恢复其已授权任务时，读取 `.agents/skills/research-go/SKILL.md` 和自治工作流的开放探索入口。单独调用即开始自主选题。按 `.agents/skills/research-go/rounds.md` 用 `wiki_research_go.py` 发现候选、安排检验、收取证据及恢复。讨论、引用与维护命令按原任务处理。
- 核结构问题按 [专家工作准则](system/nuclear-structure-expert-protocol.md)核对观测、模型与竞争解释，专业方法按题目选择。
- 科研选题、竞争假设与可恢复研究：`.agents/skills/wiki-research/SKILL.md`，接入既有自治研究流程；方法页 `knowledge/methods/evidence-driven-research-cycle.md`
- L0–L4 与数据授权：`system/workflows/autonomous-research.md`
- 已完成学习计划追溯（按需）：`system/archives/30-day-learning-20261115.md`
- 定时续跑：`system/workflows/scheduled-continuation.md`
- 健康检查：`system/workflows/lint.md` 和 `check.md`
- 路径契约与漂移检查：`system/path-contract.md`、`system/scripts/wiki_boundary_check.py`
- 开发、审查、长日志定位与结果回放：`system/workflows/agent-engineering.md`
- 原始材料留档：`system/workflows/research-archive.md`、`system/scripts/wiki_archive_gate.py`
- 本地文献发现与获取前预查：`.agents/skills/local-literature-archive/SKILL.md`、`system/workflows/local-literature-archive.md`；智能体内部使用，目录登记不代表学习，不因查询自动修复 source 或原件。

L0–L4、P0/P1 和每周自测只在 `autonomous-research.md` 维护；其它文件只做路由和任务记录。研究型任务应记录问题、证据缺口、停止原因和下一步，不以论文数量代替信息增益。

## Git 与发布

用户已为本 Wiki 建立持续自主 commit/push 授权。按 [H1–H3](check.md#h-git-write-entry--commit--push-preflight) 核对任务路径、直接依赖和暂存区。先运行 `git diff --check -- PATH ...`，显式暂存后核对 `git diff --cached --name-only` 和 `git diff --cached --check`。仅含本任务文件时运行一次 `python3 system/scripts/wiki_automation_preflight.py --staged --lint`。需覆盖 Git 忽略的清单时改用 `--lint -- PATH ...`，列齐本轮文件。该入口合并路径、归档、关联报告和 lint 检查，复用本轮原件哈希。

GitHub 仅作为由 Gitee 同步的镜像，不是本仓库的维护或 CI 入口；不要为本仓库恢复 GitHub remote、Actions 或其它 GitHub 维护链路。

提交后核对实际提交树、路径和交接记录。用 `python3 system/scripts/git/git20260905.py --push-pending` 发布已完成且通过检查的提交。工具获取 `origin/main`，按线性历史从旧到新逐个对固定提交 SHA 做精确 refspec 的 dry-run 和非 force push，每步核对远端。遇 WIP、受保护内容、分叉或推送失败即停，恢复时从已确认的远端位置继续。

认证由 Git 当前环境负责，禁止把 token 写入仓库、日志或脚本。网络或认证失败时保留本地提交并如实记录 `final-not-pushed`，不要改全局凭据、SSL 或 Git 配置。
普通 final commit、治理/工具修改和已通过发布门的内容默认自动 push；当前指令中的“不要 push”“只 commit”“只修改”可覆盖本轮发布。已说明证据边界的科学 partial/stopped 状态可按发布门发布；来源身份、raw/哈希、权限、凭据、危险重叠或 Git 安全问题等未隔离 hard P0 仍必须停在本地。提交后执行 post-commit reconciliation，核对状态、提交文件和 handoff。
Force push、历史重写、已发布标签改写、递归删除、raw 覆盖和其它不可逆操作仍需单独确认；持续 commit/push 授权不扩展到这些动作。当前提交用 branch + subject 作为稳定指针，最终精确 hash 只写入任务回执。

## 通用脚本

仓库脚本统一使用 Python 3，避免依赖单一 shell 或操作系统：

- `system/scripts/clean_knowledge_eol_dirty.py`：检查并清理仅由 LF/CRLF 造成的 tracked knowledge 脏状态；
- `system/scripts/wiki_automation_preflight.py`：检查仓库根目录、配置和受保护 BibTeX 基线；
- `system/scripts/wiki_boundary_check.py`：只读检查六类目录、`outputs/` 分类、已迁移知识页和 QMD collection 边界；
- `system/scripts/update_nature_skills.py`：更新或回退 Nature Skills；
- `system/scripts/git/git20260905.py` 支持显式 manifest 提交和 `--push-pending` 顺序发布。

若提供 `.cmd` 启动器，它只是 Windows 便捷入口；Linux、macOS 和 WSL 可直接运行 `python3 <script>.py`。脚本不得修改用户未授权的 raw、凭据或其它项目。

## 变更记录

必要的任务状态写入 `system/handoff.md`，日志只追加到 `system/log.md`。修改治理规则时同步更新 `check.md` 和相关用户指南；科学页面按 schema 维护结论、证据、修正记录和引用元数据。保留真实用户审核历史，Codex 自审不得记作 `human-reviewed`。
