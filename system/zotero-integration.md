---
type: system-integration
graph-excluded: true
updated: 2026-12-16
---

# Zotero 轻量连接约定

## 职责

- Zotero：书目、Collection、附件关系和人工标注的主库。
- `raw/papers/`：当前准备摄入的精选 PDF。
- `knowledge/sources/`：经过核验并可被 Wiki 引用的来源页。
- [本地文献馆藏](workflows/local-literature-archive.md)：智能体内部发现原件、核对版本与
  附件，只读关联 source 与 citation key；目录登记不表示阅读或书目已导出。

## 为什么不直接操作 zotero.sqlite

运行中的数据库会被 Zotero 锁定；SQLite 内部 schema 不是本项目的稳定接口。Agent 不解除锁、不写数据库，也不以数据库备份替代 Zotero 本身。

## 当前书目入口

`raw/zotero/wiki-auto-generated.bib` 是论文和报告共用的自动书目，
由下面的脚本流程维护，可供用户按自己的Zotero工作方式导入或引用。
摄入时通过DOI、题名、作者年份和已有citation key核对身份；存在真实Zotero item
key时再关联，不把Zotero登记设为学习前提。

旧 `raw/zotero/wiki-inbox.bib` 入口已废弃，不重建；如本地仍有用户维护的历史
inbox/JSON或其它导出，只读核对，不覆盖、不迁移。Agent不直接操作Zotero数据库或私有附件。

## 当前状态

- 2026-07-01 曾记录 `Wiki Inbox`、旧inbox导出和一条样例记录；这些是历史配置，
  不代表当前入口或馆藏数量。
- 来源未在Zotero登记时仍可从PDF摄入；缺少Zotero身份时不编造 `zotero_item_key`
  或 `zotero_uri`。`citation_key` 可由既有 Wiki 脚本生成，不以存在 Zotero 条目为前提。

## 自动书目衔接

日常按本轮来源或当前稿件维护。授权摄入优先用 `wiki_refresh.py reconcile --maintain-bib -- PATH ...` 一次完成。单独核查或维护时可按目的选用以下命令。

```bash
python3 system/scripts/wiki_citation_key.py check --source knowledge/sources/example.md
python3 system/scripts/wiki_citation_key.py check --manuscript PATH
python3 system/scripts/wiki_citation_key.py update --staged
```

`--source` 和 `--manuscript` 可重复。省略范围时选取 Git 可见的变动来源。共享自动 Bib 用于身份去重和旧键保护。历史孤立键、全部稿件与全部来源的比较只在显式 `--full` 下进行。

命令向标准输出返回 JSON。`source_only` 和 `bib_only` 比较运行前的键集，`missing_key` 包含空键与 `null`。`decisions` 按来源文件名排序，从 1 编号，再依次列出馆藏记录。`summary` 汇总各项原因。`added` 包含新导出的已有键和新分配键，后者另列于 `assigned`。`updated` 记录从预印本升级的旧键。`aliases` 保留同文多键，`conflicts` 标出同键异文。`written` 表示是否实际写入。`update --dry-run` 只预览。

- `check --manuscript PATH` 读取指定稿件或目录的 TeX、Markdown 与配套 Bib。`cited_missing_from_auto` 给出引用与自动书目的差集。`cited_unresolved_after` 再扣除候选增量和范围内其它 Bib 的键。`manuscript_errors` 记录读取或解析失败数。交付以单稿编译为准。
- `update` 仅维护 `raw/zotero/wiki-auto-generated.bib`。同目录临时锁串行化维护任务，写前复核原文件内容，临时文件落盘后原子替换。输入结构错误、自动 Bib 重复键或非法键、锁冲突及写入失败以非零状态退出。单项身份冲突、缺字段和私有材料保留原因，其余可独立导出。旧键失去来源关联时仍保留原条目。已有键先按 DOI 或 arXiv 号复用，同一 arXiv 的正式出版版可沿用预印本键。无标识符的来源按题名、年份和作者匹配。旧版本年份不同的书保留各自身份。
- 可对两条命令重复传入 `--catalog PATH`，读取 JSON 数组或含 `files`、`works` 数组的清单。每条公开作品须显式声明 `public: true`、`identity_verified: true`、`bibliography_verified: true`，并提供 `source_type`、`authors`、`title_original` 或 `title`、`year`、有效 `doi` 或 `arxiv`，以及期刊名、出版社或授予单位等相应字段。已有 `citation_key` 可选。只导出书目字段。路径、附件、私稿和凭据禁止进入书目。新 source 可从已发布 Bib 恢复同一作品的键。
- 来源页也可使用上述三项核验声明。缺少声明的历史期刊论文仅在具备原题、作者、年份、期刊、DOI、`archive_required: true` 和原件哈希时进入新增核对。脚本复算本地原件 SHA-256，在 PDF 前三页（需 `pdftotext`）或 TeX、XML、JSON 中匹配 DOI 或足够长的规范化原题。无法匹配的记录暂缓。条目可用性与论文具体论断的证据核验分别判断。

`export` 兼容增量更新。`audit`、`fill`、`sync` 需显式 `--full`。后两者会修改来源页，只在明确授权时使用。已发布的自动 Bib 保留旧键。

## 来源页映射

| Zotero/Better BibTeX | Source frontmatter |
|---|---|
| item key | `zotero_item_key` |
| citation key | `citation_key` |
| select link | `zotero_uri` |
| attachment path | `library_file` |
| DOI | `doi` |

## 标注

第一版不自动同步 1260 条历史标注。后续先选一篇论文试验“Zotero 标注 → Markdown 摘录 → source 页定位”，验证不会丢页码、颜色语义和批注作者后再扩大。
