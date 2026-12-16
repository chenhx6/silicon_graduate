# 硅基研究生如何调用已有知识、查补证据和维护书目

2026-12-16 · 初步评估与实施计划 · 待用户审阅

**目标**　让在本 Wiki 内工作的联网 Codex 先调用已有专业知识，说明这些知识如何影响判断，按缺口核验和补充证据，并让以后写作能直接找到原件、定位和稳定的引用键。

**范围**　以本次用户确认的六步研究过程为规格，面向当前 OpenAI 订阅下的 Codex。沿用 Python 3、Markdown、SQLite、现有 QMD CLI 和原件目录。实施从用户审阅通过后开始。根目录 `PLAN.md` 由用户维护。

## 一、希望在下一次研究中看到什么

假设用户问「给定一条跃迁的线偏振和两个角组的计数比，精度提高后能唯一确定混合比吗？」这个问题没有给论文名，也没有说“查 Wiki”。合格的研究过程如下。

| 步骤 | Codex 的具体动作 | 可以检查的结果 |
| --- | --- | --- |
| 了解已有知识 | 用中文问题、P–ADO、混合比、取向宽度等找到项目、方法和已有反例 | 打开相关段落，找出哪些条件已经检验过 |
| 复用 | 从旧研究提取几何、符号、宽度假设和多解案例 | 把保留全部分支列入计算，指出哪些旧结果必须重算 |
| 核验原文 | 从 source 回到与本次符号、公式或数据有关的原页 | 给出实际版本、页或公式及与当前输入的对应关系 |
| 识别缺口 | 判断是缺实验输入、缺理论依据、存在冲突，还是需要查新 | 缺角组权重时做条件分析，明确还需什么测量信息 |
| 定向补充 | 针对未解决的问题检索，外部候选下载前按身份再查本地 | 记录新增证据改变了哪项判断，保留反例和同源关系 |
| 沉淀 | 授权研究中更新项目、方法或来源页及书目 | 下一个新会话用改写过的问题能找回本轮结果和适用条件 |

第一处回放入口是 [P–ADO 项目页](../../knowledge/projects/sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction.md) 和 [已有研究循环](../../knowledge/methods/evidence-driven-research-cycle.md)。实施时由评测者冻结当日段落、来源和适用条件，避免把此处示例写死为检索答案。

**验收看研究判断。** 回答应能指出「已有哪个结果，适用条件是什么，因此这次采取什么行动」。列出命中文档、打开首页、附上若干引用都只能证明发现过材料。允许复查后推翻旧结论，需指出新旧证据的差异。无相关积累时明确已查范围，直接进入探索。

## 二、初评与设计取舍

本轮只读盘点取自活动工作树，含其他任务正在编辑的页面。以下数字用于设计，实施前在同一快照重测。

| 观察 | 对实施的约束 |
| --- | --- |
| 12 月 3 日回放中，首次 Yamazaki 网搜早于该论文来源页查询。Droste 原件路径已出现后仍有题名搜索 | 入口要在提出研究问题时生效。区分复用、查新、必要核验和重复发现 |
| `knowledge/` 有 2,298 份 Markdown，其中 1,270 份 source、422 份研究笔记。`qmd status` 显示 1,611 份、1,036 份待嵌入 | 先核对 collection 实际根目录、路径差集和内容版本。总数差不能直接当漏检量。新页当次即可用文本检索 |
| 馆藏快照内部日期为 11 月 7 日。[Taras 与 Matas 1970](../../knowledge/sources/taras-matas-1970-unresolved-gamma-polarimetry.md) 原件和哈希吻合，按 DOI 曾返回 missing | 索引空结果需查实时 source 和原件。将该 DOI 固定为漏检回归样例 |
| [馆藏脚本](../../system/scripts/local_literature_archive.py) 的 refresh 与 inventory 共用扫描入口。查询先加载约 259 MiB 的 JSON，关键词采用全词匹配 | 提示钩子避免同步加载全部馆藏。按路径更新须先证明其结果与完整清点一致，防止缩小扫描范围丢掉旧条目 |
| 自动 Bib 有 524 个不同键。按[现有导出解析器](../../system/scripts/wiki_citation_key.py)复算，496 页缺键或空键，另有 13 页被解析为字符串 `null`。排除它后有 761 个不同键，239 个未见于 Bib，旧 Bib 有 2 键未在来源键集找到 | 先审计和兼容旧键，再切换导出。239 是键集差，含内部研究材料，不能作为应补论文数 |

**推荐复用现有工具，增加一个统一入口。** 单改提示词无法修复旧索引和书目。全量新建向量库或常驻检索服务会增加维护成本，先以固定任务比较增益。使用 `rg` 直查、QMD 召回、Wiki 链接追踪、馆藏身份查询，各自保留可独立核查的证据。QMD 只覆盖 `knowledge/**/*.md`。

借鉴两项现成机制。

- [QMD 官方实现](https://github.com/tobi/qmd) 将关键词和语义排名按名次融合。这里先用精确身份查找，再把中文、英文及别名拆为小查询，各自召回。主题查询按名次合并，筛选后沿 Wiki 关系回读。用对照实验决定语义扩展是否值得默认启用。
- [OpenAI 官方 Hooks 文档](https://developers.openai.com/codex/hooks/) 给出 UserPromptSubmit 注入上下文、Stop 收尾检查的接口及托管 WebSearch 的限制。当前 CLI 为 0.178.0，[项目配置](../../.codex/hooks.json) 已有文档 QA。实测信任状态、事件负载、上下文是否到达、续接及子任务覆盖后启用。检索顺序靠前置提示、取证动作和事后回放共同落实。可控下载器可在写文件前执行强制查重，托管网页搜索仍可能绕过项目脚本。

两项资料的本地获取记录位于 `raw/papers/gpt/query/20261216-wiki-knowledge-reuse/manifest.json`。QMD 使用已安装包的 README。OpenAI 页面经浏览工具核读，直接下载返回 HTTP 403，本地仅留访问笔记和响应。

## 三、执行约定和输入输出

### 按问题选择工作量

- 具体 DOI、题名、已知路径直接核对身份、已有学习范围及关联项目。简单问答命中充分的来源页即可回答。
- 方法、计算、调试、写作中出现科学判断时，先读项目或方法中的适用条件、反例、已有程序与来源。普通编程和非研究聊天跳过科研检索。任务中途才出现科学问题时，由 Codex 在该处调用同一入口。
- 新进展、用户指定联网、运行环境要求核验时，先快速取得本地背景，随即开展外部核验。按目的标记查新、版本、勘误、缺件、冲突或指定核验。外部结果可能纠正本地知识，独立性按实验及数据来源判断。
- 研究笔记仅供获准的探索、迁移和综合任务寻找线索，普通问答默认排除。调用失败经验时追到对应知识页及原因。历史审核字段完全退出排序、措辞和采纳判断。`outputs/` 和执行日志只用于过程核对。
- 普通问答按现有规则只读知识层。新原件依归档规则更新可重建缓存。授权研究结束时将可复用结果写入 `knowledge/`，同步来源、索引及书目。已有结果足够时复用原记录。

### 统一入口的拟定接口

以下命令是实施后验收接口。`--root` 默认当前仓库，标准输出为 JSON。

```bash
python3 system/scripts/wiki_lookup.py find --query '线偏振和角分布比能否消除混合比双根' --mode research
python3 system/scripts/wiki_lookup.py find --doi '10.1016/0029-554X(70)90578-1' --mode cite
python3 system/scripts/wiki_refresh.py reconcile --dry-run
python3 system/scripts/wiki_citation_key.py check --root .
```

`find` 接受 `--query`、`--doi`、`--arxiv` 或 `--path`，模式为 `qa`、`research`、`cite`。返回 `scope`、`freshness`、`pages`、`works`、`gaps`。页面项含相对路径、行号、命中理由和上下游链接。作品项含身份依据、版本、原件路径、附件、哈希核查时间、阅读范围、引用键及其导出状态。未经检查的值显式标为 `unknown`。`gaps` 描述观察到的缺件、冲突或索引范围，科学证据是否充分由 Codex 回读后裁决。

默认给出少量高相关段落及一跳来源，按需展开。精确 DOI 或经核实的路径优先，引用文献中提到的 DOI 仅为候选。主题结果去重后，优先保留能解释方法适用性、反例和直接证据的互补段落。新旧结果冲突时并列展示条件。子任务继承问题、已读定位、证据缺口和文件版本，避免重复搜索。

## 四、实施次序和验收

每一步先用隔离样本重现失败，再做最小修改并复跑。每项通过后核对 `git diff --check` 和本步路径。测试生成物在 `tmp/`，生产切换集中在第 6 步。以下文件均相对仓库根目录。

### 1. 先建立研究判断基线

开发前保存一次 `qmd status`、`python3 system/scripts/wiki_citation_key.py audit --root .` 和馆藏 `stats` 输出，并用下面的只读检查复现书目差集。现有 `audit` 会漏计字符串 `null`，因此需同时检查实际解析值。

```python
from pathlib import Path
import re
from system.scripts.wiki_citation_key import _strip_yaml_block

pages = Path("knowledge/sources").glob("*.md")
metadata = [_strip_yaml_block(p.read_text(encoding="utf-8"))[0] for p in pages]
keys = [str(m.get("citation_key") or "").strip() for m in metadata]
source_keys = {key for key in keys if key.lower() not in {"", "null"}}
bib = Path("raw/zotero/wiki-auto-generated.bib").read_text(encoding="utf-8")
exported = set(re.findall(r"(?mi)^@\w+\{([^,\n]+),", bib))
print(len(metadata), keys.count(""), keys.count("null"))
print(len(source_keys - exported), sorted(exported - source_keys))
```

上式用于复现当前导出器的输入格式。正式 `check` 使用能识别多行、嵌套花括号和重复键的 BibTeX 解析器。

- [ ] 新建 `system/tests/fixtures/wiki_lookup_cases.json` 和 `system/tests/test_wiki_lookup.py`。每例存自然问题、允许的等价来源、必须考虑的条件或反例、禁止混用的对象、预期动作。用当前项目和原文定位复核答案依据。冻结输入哈希与评测规则。
- [ ] 共 24 题，每组 4 题，覆盖已知论文、中文机制、跨页综合、代码与写作、馆藏与书目异常、查新及负例。每组留 1 题封存至验收。至少一半跨出 P–ADO，包含寿命、符合本底、形状解释和不同质量区。问题文本隐藏预期页名和键。
- [ ] 在同一快照比较现有流程、实时关键词、关键词加链接、再加语义检索。记录前五项命中、反例召回、首次证据回读耗时、重复获取和实际决策。回放 12 月 3 日时只使用当时已存在的材料。

预期基线能重现至少一个索引遗漏和一个顺序偏差。若历史状态已变，在临时目录构造旧索引加新 source 的样本，实际运行与历史记录分列。

### 2. 先做知识发现，再接入原件

- [ ] 新建 `system/scripts/wiki_lookup.py`，实现 `find(root, *, query='', doi='', arxiv='', path='', mode='qa') -> dict`。读取实时文件、别名、`system/vocabulary.md` 和既有链接，先按标识符与短词组分路检索。对长项目页定位到相关章节，过滤索引页重复命中，限制扩展深度和候选数。
- [ ] 核对 QMD collection 路径，用同一文件的哈希或实时段落验证命中。QMD 超时、旧路径、缺向量均回退实时文本。把新增页和变更页加入候选。使用本机已配置的检索组件，额外模型服务不作为依赖。
- [ ] 复用 `system/scripts/local_literature_archive.py` 的身份和路径校验。在已知 source 处直接追踪 `raw_file` 或 manifest，查不到再限定目录查文件。分开作品、版本、副本、勘误、补件及同一实验的不同发表物。增补 `system/tests/test_local_literature_archive.py`。

`system/tests/test_wiki_lookup.py` 中用临时夹具构造的 `root` 验证以下断言。夹具先建空目录快照，再写入带 DOI 的来源和可读测试 PDF。

```python
result = find(root, doi='10.1016/0029-554X(70)90578-1', mode='cite')
assert result['works'][0]['status'] == 'found-usable'
assert result['works'][0]['match_basis'] == 'live-source-doi'
assert result['works'][0]['citation_status'] == 'missing-key'
```

验收再覆盖 Yamazaki 1967、Taras 1970 两篇不同作品、Droste 1996 与 1999、只有 PDF、只有摘要、原件改名和哈希冲突。命中原件后实际核验相关页，按具体任务判断是否需要外部信息。

### 3. 让变化主动触发更新

- [ ] 新建 `system/scripts/wiki_refresh.py` 和 `system/tests/test_wiki_refresh.py`。实现 `notify(root, paths) -> dict`、`reconcile(root, *, dry_run=False) -> dict`。复用馆藏写锁，在 `.agents/local-literature/` 保存按路径和内容版本去重的待处理记录。事件只接受契约目录内的相对路径。
- [ ] 下载和归档成功、source 写入、知识页修改后，写入方立即调用 `notify`。对人工复制、外部编辑、移入移出，活动期间用文件变化监听或目录签名轮询，实施时先测本机挂载对新建、原位修改和重命名的可见性。默认用会话内有限期轮询与检索前对账，监听失效时按目录分批补扫。会话外改动在下一次启动自动追补。
- [ ] 变更的原件或 manifest 更新馆藏及书目候选。source 变化同步更新作品关联、书目和知识检索。一般知识页变化触发文本索引，合并批次运行 `qmd update`，向量任务独立排队执行 `qmd embed -c nuclear-knowledge`。先验证本机 CLI 参数及 collection。每次更新复查路径、内容和查询结果。
- [ ] 首次全量对账保留原扫描根、accession、人工消歧与全文索引。日常增量重算受影响作品和关联附件。禁止将 `--scan-root` 直接当作对旧目录追加。批量导入合并处理，临时下载、半写文件、文件消失、跨目录移动都需复查。旧路径缺失保留身份及历史引用。
- [ ] 单写者按代次构建临时结果，校验后切换。处理期间新事件留到下一代，失败保留上个完整版本并重试。仅对成功的分项确认完成，查询显示滞后并实时回查。定期在隔离样本比较增量与全量作品集合。

验收在两次 Codex 请求之间复制一份材料，测量发现延迟。已知变更须在下一次相关查询可见。活动会话外部新增目标 60 秒内发现，实测超标先定位挂载和扫描成本。重复事件、两个会话并发、写到一半中断后重跑，均只产生一个有效记录。

### 4. 自动维护论文和报告共用的 BibTeX

- [ ] 修改 `system/scripts/wiki_citation_key.py`，新增只读 `check` 和变更集导出，复用现有键生成与转义函数。新建 `system/tests/test_wiki_citation_key.py`。先输出旧键、缺键、同键异文、同文多键、空值、元数据不足、私有材料和既有稿件引用差集。
- [ ] 首批核查 13 个 `null`、239 个差异键及两个历史键 `heyde_1999_basic-ideas-concepts`、`lin_2017_books-heavy-ion-reactions`。空值统一按缺键处理。追查旧键所指作品与 `.tex`、`.bib`、Markdown 引用，保护已有可用键。多键兼容先保留旧稿可解析性。身份冲突单项隔离，避免影响其他合格条目。
- [ ] **建议导出范围**为身份和书目信息已核实、允许公开的论文、书籍、学位论文及正式数据等。已入馆尚未精读的公开文献也可拥有引用键，由馆藏保存经核验的书目映射；后续新建 source 复用同一键。内部项目、未发表私稿、文件路径、凭据和元数据不足的候选留在本地。书目可引用性与正文证据核验各有依据。
- [ ] 为缺键的合格来源定向补键。确定性消歧并持久保存，保证同一作品在重建缓存及新检出时复用旧键，先读现有 Bib 和 source 映射。仅有馆藏记录的公开条目以已发布 Bib 中的身份字段恢复，身份不足时暂缓。并发时加锁，检测外部修改，旧项消失或键重分配时保留原条目并报差异。
- [ ] 由第 3 步自动触发候选核对。获准的维护任务令通过校验的批次原子更新 `raw/zotero/wiki-auto-generated.bib`。普通只读问答只进入持久待处理队列，在下次授权维护或写作前处理。同步修订 `system/zotero-integration.md` 和相关工作流，明确这一授权边界。保护用户 inbox 和 Zotero 数据库。全库 `sync` 会改写 source，日常事件只处理受影响项。
- [ ] 写作前 `check` 核对正文引用，临时最小文稿用实际 LaTeX 工具链编译，覆盖作者、题名、卷页、DOI、重音、特殊字符及预印本转出版版。相同输入重复导出字节一致。模拟元数据解析失败、并发编辑和写入中断，检查旧文件完好。

通过标准为旧稿既有有效键零丢失、新增键冲突为零、空键为零、合格样本可通过引用编译。历史未解项逐条给出原因。导出更新和 Git 发布按仓库各自流程执行。

### 5. 在联网 Codex 的正常入口落实

- [ ] 在 `AGENTS.md` 启动约定后增加短规则。协调 `.agents/skills/wiki-evidence-query/SKILL.md`、`.agents/skills/local-literature-archive/SKILL.md`、`.agents/skills/wiki-research/SKILL.md`、`.agents/skills/get-paper/SKILL.md` 和 `.agents/skills/research-archive/SKILL.md`，共用 `system/workflows/query.md` 的调用顺序。同步 `system/workflows/local-literature-archive.md`、`system/workflows/literature-access.md`、`system/workflows/research-archive.md`、`check.md` 和 `USER_GUIDE_DETAIL.md`。
- [ ] 在 `.codex/hooks.json` 并列接入 `system/scripts/wiki_lookup_hook.py`，测试文件为 `system/tests/test_wiki_lookup_hook.py`。先以模拟输入和真实受信会话验证事件。UserPromptSubmit 仅查轻量本地候选，注入最多 5 条路径、定位和匹配理由。超时返回短提示，交由 Codex 显式查找。Stop 合并变更并登记重试，保留文档 QA 的独立执行和时限。
- [ ] 在实际可控的下载入口前校验 DOI、题名作者和可用版本，命中完整同版时复用。不同补件、勘误及需要的出版版本允许补齐。并发下载用作品锁，锁内复查，校验临时文件后归档。项目外部工具通过调用前检查和事后回放覆盖。网页检索允许按当次要求及时核验。
- [ ] 在 `tmp/` 保留短期事件摘要，仅含回合标识、候选路径、实际回读定位、联网目的、版本和结果。可用时按本任务的工具记录复核先后。缺日志标为未知，显示候选与实际阅读分别计数。研究判断依据最终回答、代码或工作稿中的可核对变化评估。

一个顺序测试应同时运行两条轨迹。轨迹甲先读 `knowledge/index.md`，网搜已知论文，随后才打开 source。应报「本地核对晚于检索」。轨迹乙先读该论文 source 和目标原页，随后查期刊勘误。应记为「有具体目的的外部核验」。若只能观察到工具名称，无法确认文件和目的，就保留未知。验收以完整记录为分母并单列观察覆盖率，避免漏记抬高合格率。

验收包含中文自然提问、纯代码任务中途需公式、上下文压缩后续接、子任务、用户明确查新及非研究闲聊。测量额外提示耗时，建议热启动第 95 百分位不超过 2 秒。超时改为按需调用，重型工作移出提示钩子。

### 6. 试运行、验收、回退

- [ ] 先影子运行，仅比较结果。用隔离副本重建馆藏和 Bib 候选，核对身份、旧键、来源和现有引用，确认差异后再分批切换知识检索、馆藏更新和书目导出。每步可独立退回旧入口，保留未处理变更。回退以恢复上一版派生索引、停用新增钩子和恢复已验证书目快照为限。
- [ ] 运行 18 道开发题和 6 道封存题，逐例给出首次有效命中、条件判断、证据定位、外部增益、耗时与失败原因。比较相同 Codex 配置下的基线与新流程。保留失败样例，修改后另取新题确认。每组至少一题从新会话开始，验证已沉淀成果能再次改变判断。
- [ ] 建议验收线为已知作品身份及原件样本全对，重复下载、错误合并、私有条目外泄和旧稿失效均为零。对有本地依据的主题题，前五项命中至少 90%，能正确应用或有据排除既往结论至少 85%。适用题按实际分母报分子，封存题逐项列出。必要外部核验和主动查新须全部完成。小样本只支持本轮工程验收。
- [ ] 切换后复盘前 10 个真实研究任务。将检索漏掉、找到了未读、读后误用、索引滞后、联网重复、书目错误分别定位到具体环节。回执放在 `outputs/plans/20261216-wiki-knowledge-reuse/`，科学增量按授权写入知识层。

按步骤逐项运行对应测试模块，最后执行以下联合检查。

```bash
python3 -m unittest system.tests.test_wiki_lookup system.tests.test_local_literature_archive
python3 -m unittest system.tests.test_wiki_refresh system.tests.test_wiki_citation_key
python3 -m unittest system.tests.test_wiki_lookup_hook system.tests.test_documents_qa_hook_paths
python3 system/scripts/wiki_refresh.py reconcile --dry-run
python3 system/scripts/wiki_citation_key.py check --root .
python3 system/scripts/wiki_boundary_check.py --root .
python3 system/scripts/wiki_lint.py --fail-on error
python3 system/scripts/documents_qa.py --changed
git diff --check
```

## 五、审阅时值得确认的两项默认选择

1. **书目覆盖到已核实的公开馆藏。** 这样新论文能在精读前获得稳定键，论文中的具体论断仍回到原页。原始 PDF 仅凭文件名入馆时先排队。若限定只有已建 source 才导出，下载到精读之间就会有一段无法直接引用的时间。
2. **自动更新从已知变更立即触发，手工变更在活动会话观察，跨会话自动补账。** 此方案沿用当前 CLI 工作方式。若需要在 Codex 完全退出期间也实时更新，则需另行引入常驻进程及其维护成本。
