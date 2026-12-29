# 低能核结构研究 Wiki

> `review_status`、`needs_review`、`high_confirmed_by`、`high_confirmed_date` 和人工审核记录均为可选历史信息。它们的有无、取值或变化均不影响检索与排序、置信度、核验优先级、措辞、知识晋升、写作、引用或发布，也不触发用户确认。Codex 自主阅读原件，依据直接证据、来源独立性、误差、适用条件、竞争解释和反证独立判断，发现矛盾时回查并记录修正。

本 Wiki 是面向个人科研工作的可追溯知识库，用于积累文献事实、竞争性物理解读、研究决策和失败经验，并支持 Obsidian 浏览、AI 辅助整理与科研写作。

Wiki 可在不同操作系统和 AI 工具环境中使用。Docker、Obsidian、QMD 和其它工具配置属于使用者本地环境；科学证据、原始资料和不可逆 Git 操作仍按本仓库工作约定处理。

## 当前定位

当前系统是 **硅基研究生 V3.2 · 开放式科研探索（Open-ended Research）**：面向低能核结构研究、由 Codex self-audit 驱动的可追溯 research Wiki。它支持 traceable evidence、L1/L2 学习、课题调查型 L3 和可复现的数据研究型 L4。自主研学与 L4 的长期授权由自治研究工作流维护；正式论文措辞仍回到证据门，ordinary Q&A 保持轻量。

A≈130 是重要研究锚点，研究范围覆盖多个质量区。开放探索的设计、版本演进、兼容性与验收见 [V3.2 架构记录](system/architecture-updates/2026-12-29-open-ended-research.md)，注释标签为 `continuous-research-learning-v3.2`。历次架构和 ¹³¹Ce 试点见[架构索引](system/architecture-updates/README.md)。L0–L4 与数据授权由[自治研究工作流](system/workflows/autonomous-research.md)维护。论文级主张须从来源页回到原件、定位与反证，按[论文证据门](system/paper-evidence-gate.md)核验。

单独发送 `$research-go` 即可[一键启动开放科研探索](USER_GUIDE.md#一键启动开放科研探索)，也可附题目、数据路径或时限。系统从开放问题和关联项目选题，按竞争预测安排检验。新一轮会回查已执行的检验、异常、共同前提与待补输入。续研会先核对在途作业和产物。

普通证据问答使用 `$wiki-evidence-query`。只需讨论假设或设计最小检验时，可用 `$wiki-research`。进入开放探索后，总控调用[专业能力索引](.agents/skills/research-go/resources.md)和[轮次手册](.agents/skills/research-go/rounds.md)，沿[证据驱动研究循环](knowledge/methods/evidence-driven-research-cycle.md)记录判断与修正。

## 研究范围与“一核两翼”专家架构

按[核结构专家工作准则](system/nuclear-structure-expert-protocol.md)核对模型条件、实验响应、独立性和未观察到的伴随信号。

知识库聚焦于低能原子核结构与在束 $\gamma$ 谱学，确立**“一核两翼、有所专长”**的专家体系：

1. **核心专长（Primary Core）：三轴非轴对称形变与集体激发动力学**
   - 三轴转子模型（Davydov-Filippov 刚性转子、Wilets-Jean $\gamma$-软核、PRM、TAC/3D-TAC、TPSM）；
   - 摆动运动（Wobbling mode）：横向与纵向摆动微观声子动力学、倾斜进动（TiP）与摆动的竞争判据；
   - 核手征性（Chiral doublet bands）：奇奇核与奇 A 核中的手征对称性自发破缺、非平面转动三脚架几何；
   - 四极形状不变量与电荷闭合（$q_2, q_3, \cos(3\gamma)$）；
   - 高自旋超形变（TSD）、带交叉与旋称反转。

2. **前沿交叉翼（Wing 1）：空间反射不对称性与八极关联**
   - $\Delta l=3, \Delta j=3$ 轨道相干耦合、交替宇称带、奇 A 核宇称双重态；
   - 内禀电偶极矩 $|D_0|$ 提取与增强 $E1$ 跃迁机制；
   - 手征性与八极空间反射对称性的联立自发破缺。

3. **热点拓展翼（Wing 2）：同核异能态、弱相互作用衰变与微观壳演化**
   - Seniority 代数方案半满壳 $B(E2)$ 相消与 $K$-isomers 阻碍因子 $f_\nu$；
   - Gamow-Teller $\beta$ 衰变与轴矢量耦合常数淬灭 $(g_A/g_V)_{\text{eff}}$、$\beta$ 缓发粒子发射、无中微子双贝塔衰变（$0\nu\beta\beta$）；
   - Otsuka 单极张量力驱动的壳结构演化、重离子熔合反应动力学与超重核合成。

4. **六大多区全景坐标**：覆盖全核素图上的六大三轴形变与集体演化典型区（$A \approx 60, 80, 100, 130, 160, 190$）。

## 推荐阅读入口

| 需要了解的内容 | 入口 |
| --- | --- |
| Wiki、Obsidian 和日常使用方法 | [USER_GUIDE.md](USER_GUIDE.md) |
| 详细使用说明、术语和示例提示词 | [USER_GUIDE_DETAIL.md](USER_GUIDE_DETAIL.md) |
| 已有核素、能带和主题 | [knowledge/index.md](knowledge/index.md) |
| 知识库规模和健康状态 | [knowledge/overview.md](knowledge/overview.md) |
| 尚未解决的科研问题 | [knowledge/questions.md](knowledge/questions.md) |
| 当前阶段计划和用户备忘 | [PLAN.md](PLAN.md) |
| 已完成学习计划的历史归档（按需） | [system/archives/30-day-learning-20261115.md](system/archives/30-day-learning-20261115.md) |
| 最近一次 Agent 执行交接 | [system/handoff.md](system/handoff.md) |
| 摄入论文 | [system/workflows/ingest.md](system/workflows/ingest.md) |
| 查询知识库 | [system/workflows/query.md](system/workflows/query.md) |
| 跨来源综合与反向检验 | [system/workflows/reflect.md](system/workflows/reflect.md) |
| 原文定位、按缺口补读与筛选反馈 | [system/workflows/literature-learning.md](system/workflows/literature-learning.md) |
| Agent 开发、日志检索与回归验收 | [system/workflows/agent-engineering.md](system/workflows/agent-engineering.md) |
| L0–L4 科研自治、每周自测与数据授权 | [system/workflows/autonomous-research.md](system/workflows/autonomous-research.md) |
| Agent 能力采用、hook 与 farmer 恢复 | [system/agent-capability-adoption.md](system/agent-capability-adoption.md) |
| 用 `$wiki-evolution` 从 GitHub 学习 Agent 技能与 hook | [system/agent-capability-upgrade.md](system/agent-capability-upgrade.md) |
| 自动检查 | [system/workflows/lint.md](system/workflows/lint.md) |
| 字段、页面类型和命名规则 | [system/schema.md](system/schema.md) |
| 术语和禁止混并的概念 | [system/vocabulary.md](system/vocabulary.md) |
| Zotero 连接方式 | [system/zotero-integration.md](system/zotero-integration.md) |
| 置信度依据与矛盾修正 | [system/evidence-policy.md](system/evidence-policy.md) |
| 论文级证据门 | [system/paper-evidence-gate.md](system/paper-evidence-gate.md) |
| 系统核查清单 | [check.md](check.md) |

## 学术手稿与期刊投稿包 (Scientific Manuscripts & Writing)

- **博士论文前置章节研究稿（LaTeX）**：
  [`raw/writing/gpt/A130/`](raw/writing/gpt/A130/README.md)。
  [LaTeX入口](raw/writing/gpt/A130/these_2023_template/these_template/Thesis.tex)与
  [PDF预览](raw/writing/gpt/A130/these_2023_template/these_template/Thesis.pdf)
  当前稿包含五章39节、附录A–F和19组Python矢量图，共374页；
  已完成原件/公式条件核查、整稿编译与代表页视觉检查，不含个人实验成果。
- **束流申请与 proposal 初稿**：[`raw/proposal/`](raw/proposal/README.md)，独立于执行任务计划，允许随 Git 提交与推送。
- **当前聚焦候选稿：奇 Ba 四极指标的自旋通道重分配**：
  [`raw/writing/gpt/odd-ba-quadrupole-closure/`](raw/writing/gpt/odd-ba-quadrupole-closure/)。
  [英文 PDF](raw/writing/gpt/odd-ba-quadrupole-closure/main.pdf)、
  [LaTeX 源码](raw/writing/gpt/odd-ba-quadrupole-closure/main.tex)和
  [可复现数据／代码](raw/writing/gpt/odd-ba-quadrupole-closure/data/)均有明确模型与经验边界；
  具体修订及投稿就绪状态以该目录 README 为准，未提交期刊。
- **历史综合稿，已撤回为失败案例／素材**：
  [`raw/writing/gpt/a130-triaxial/`](raw/writing/gpt/a130-triaxial/)。
  不作为当前论文结构、可靠数值或投稿就绪的依据。

日常主要浏览 `knowledge/`：它是 Wiki 的长期知识大脑，保存 source、实体、方法、模型、project、synthesis 和可复用研究矩阵。六类目录的唯一落点与漂移检查见 [`system/path-contract.md`](system/path-contract.md)。`raw/` 只保存原始材料，`system/` 保存规则与执行交接，`outputs/` 只保存日报、周报、审计、回执、调度状态和 `outputs/plans/` 任务计划书。输出中产生的可复用知识必须同步写入 `knowledge/`，不能只留在日报或计划书里。

推荐流程：

```text
Zotero Wiki Inbox
→ PDF 放入 raw/papers
→ Agent 摄入
→ Codex self-audit 与证据回链
→ Codex 对照独立证据与反证，核实冲突并记录修正
→ synthesis 跨来源综合
→ knowledge 固化可复用知识；outputs 形成文章、报告、计划或汇报
→ lint
→ Git commit/push
```

日常任务显式暂存本轮文件，核对暂存清单后执行一次合并检查。

```bash
python3 system/scripts/wiki_automation_preflight.py --staged --lint
```

含 Git 忽略的归档清单时改用 `--lint -- PATH ...`，列出全部任务文件。提交后执行 `python3 system/scripts/git/git20260905.py --push-pending`，逐个发布已完成的提交。只有明确全库维护才用 `--full`。具体范围见[检查清单](check.md)。

会话 hook 与 farmer 的显式检查命令见
[`system/scripts/README.md`](system/scripts/README.md)。

## Repository information

文献摄入推荐按“一篇摄入 → 本地 WIP → Agent 证据核验 → final → 再摄入下一篇”串行推进，以减少共享知识页重叠。确需并行时可保留多个 pending WIP，但写入前必须检查文件 overlap，并选择合并、依赖或暂缓共享文件。

- Canonical repository: [Gitee `chx6/silicon_graduate`](https://gitee.com/chx6/silicon_graduate)
- GitHub 若存在仅作为 Gitee 镜像，不承担本库维护或 CI。
- Citation: [`CITATION.cff`](CITATION.cff)
- License: [`LICENSE`](LICENSE)
- Disclaimer: [`DISCLAIMER.md`](DISCLAIMER.md)
- Contributions: [`CONTRIBUTING.md`](CONTRIBUTING.md)

## README、PLAN 与 handoff

- `README.md` 是稳定、简洁的 Wiki 入口，不保存大量阶段性待办。
- `PLAN.md` 是用户拥有和维护的宏观阶段计划、个人好奇心备忘和研究方向草稿，不是执行日志或 cite-key 文献清单。
- `system/handoff.md` 是 Agent 的执行交接，记录最近完成事项、具体状态、文件修改、未解决问题和下一步。

Agent 只在任务涉及阶段计划、研究优先级、文献选择方向、项目建立、长期探索或多步骤知识库建设等场景时读取 `PLAN.md`；普通小任务以 handoff 恢复执行状态。`PLAN.md` 管方向和好奇心，`system/handoff.md` 管状态和交接细节。

若三者存在冲突，当前用户明确指令永远最高；方向与优先级以 `PLAN.md` 为准，最近执行事实与交接细节以 `system/handoff.md` 为准。无法分类时，Agent 应停止并询问用户。

## Agent 使用规则

所有科研工作均须遵守[科学数据处理原则](AGENTS.md#科学数据处理原则)。严禁为美化图形或迎合预期结论而修改数据。原始数据缺失时须明确报告，并区分原始结果、数值投影等派生结果、统计结果与绘图显示变换。

Agent 必须遵循 [AGENTS.md](AGENTS.md)，按规定读取启动文件，保护用户已有修改和 `raw/` 原始证据，不得以猜测补写事实或擅自覆盖 `PLAN.md`。
