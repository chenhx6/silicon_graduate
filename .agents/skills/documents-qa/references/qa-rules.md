# 检查与验收

## 增量入口

日常钩子检查根目录和 `.agents/skills/`、`knowledge/`、`system/`、`outputs/`、`raw/writing/gpt/`、`raw/proposal/` 中的 Markdown 与 TeX 文档。自动发现使用文件系统，优先用 `rg` 遵循忽略规则。单独执行 `documents_qa.py PATH ...` 可核查指定文档的全部问题。命令行 `--changed` 和 `--all` 供显式按 Git 范围检查。

| 规则 | 检查范围 |
| --- | --- |
| `ENCODING`、`BEL`、`CONTROL_CHAR` | UTF-8 严格解码及位置。U+FFFD 需对照原件。 |
| `TEX_FRAGMENT_A` | 字面 `\a` 碎片，保留 `\alpha` 和 `\approx`。 |
| `MATH_UNCLOSED`、`MATH_UNOPENED`、`MATH_NESTED_DOLLAR`、`MATH_BRACE` | 常见数学定界符与分组。围栏、行内代码和 HTML 注释作为 Markdown 上下文处理。 |
| `TEX_TAB_ESCAPE`、`TEX_DOUBLE_SUBSCRIPT` | 查找有 TeX 上下文的制表符残片和明显的连续下标。 |
| `TABLE_HEADER`、`TABLE_ROW` | 直接核对源码列数，可发现解析器已丢弃的内容。核对单元格内容归属。 |
| `MATH_RENDER` | `--render` 调用 Pandoc，用 GFM 的源位置定位无法转成 MathML 的公式。用户宏和实现差异需按目标渲染器核对。 |

`UserPromptSubmit` 记录文档版本。首次在 `tmp/documents-qa/hooks/documents.sqlite` 建立压缩的本地对照内容，后续只为新增或文件属性改变的文档读取内容。`Stop` 用版本信息筛选候选，再用 SHA-256 跳过字节相同的文件。

显式命令和 `Stop` 在同一工作区的 `tmp/documents-qa/passed.sqlite` 共享逐文件通过记录。复用前核对相对路径、内容 SHA-256、检查范围、检查脚本、规则文件、Python 和 Pandoc 身份。缓存保留七天，按批写入。缓存缺失、损坏或不可用时直接执行检查。跳过的文件、失败项和工具异常不能生成通过记录。

| 已完成的检查 | 后续如何复用 |
| --- | --- |
| 整篇静态检查 | 复用表格、公式结构和编码结果。Markdown 仍须完成所需的公式渲染。 |
| 显式 `--render` 全文检查 | 同一版本的 Markdown 可跳过静态与渲染检查。TeX 的日常检查范围为源码语法。 |
| `Stop` 增量检查 | 完整通过的静态检查可跨入口复用。增量渲染另绑定起始版本，全文渲染仍需独立覆盖所有公式。 |

Markdown 增量渲染按段落比较公式，保留表格及多行公式上下文，只将新增或变化的公式段落交给 Pandoc，并将诊断映射回原文行号。两个入口都将 `math` 围栏作为块公式处理。渲染工具不可用时单列工具异常，仍报告可定位的表格和语法问题。同一回合重复触发 `Stop` 时可复用同版本的诊断。

显式命令的 `--format json` 输出含 `reuse`，钩子回执在 `execution.reuse` 记录计数。`full` 表示复用本次所需的全部检查，`static` 表示仅复用静态检查，`delta` 与 `turn` 分别表示复用相同起始版本的增量结果与当轮已有诊断。命中缓存的变化文件仍列入 `files`。

只有发现问题时才按需检查旧版本，比较代码、理由、行内容及出现次数，行号移动的旧问题计为 `inherited_issues`。新增问题最多触发两轮修复。`*-issues.json` 保存阻塞诊断，`*-qa.json` 记录本轮结果，空回合静默结束。并行回合使用各自起始版本，被替换的旧内容在七天后随缓存更新清理。

两个事件各有 35 秒工作预算。耗尽预算时，hook 结束工作进程，在 Codex 的 45 秒命令限时内返回工具异常和中断阶段，并尝试保存带 `execution` 计时的回执。启动失败的回执可供结束事件引用。

完整报告按[报告契约验收](report-contracts.md)生成交付回执。正式交付和发布时核对其对应的输入、工具和产物。新会话按 Codex 的项目信任流程核准项目钩子。测试入口为 `python3 -m unittest system.tests.test_documents_qa system.tests.test_documents_qa_hook_paths -v`。

## 社区工具与适用边界

- `markdownlint-cli2` 通过 glob 或精确路径调用 `markdownlint`，支持依配置增删规则、自定义规则和输出 formatter。`MD056`/`MD058` 以 micromark 已识别的表格为输入。头行错列时可能没有表格节点。用已安装的 CLI 和[精简配置](.markdownlint-cli2.jsonc)做旁路检查。初始化或 hook 不需要 Node。

  ```bash
  markdownlint-cli2 --config .agents/skills/documents-qa/references/.markdownlint-cli2.jsonc --no-globs README.md
  ```

- `unified`、`remark`、`remark-gfm` 和 `remark-math` 可保留 AST 节点的源码位置，把 `code`、`inlineCode` 与数学节点区分开。对缺少闭合符的流式数学，解析器有时仍生成数学节点，有时仅生成正文。边界诊断仍要回到源码。GitHub 的 `cmark-gfm` 表格夹具适合对照转义、超列及整表退化为段落的情况。
- KaTeX 的 `renderToString` 支持 `throwOnError` 和严格选项，MathJax TeX 输入支持格式化错误的回调，两者的宏、扩展和支持命令不同。`rehype-katex`、`rehype-mathjax` 适合已有 rehype 流程。本库已有 Pandoc/XeLaTeX，按目标使用 GFM/MathML 和最终 PDF，避免让日常检查额外加载 JavaScript 渲染栈。
- ChkTeX 可辅助找原生 LaTeX 常见排版错误。`pre-commit` 的变更路径过滤值得复用，项目已由 Codex 的本轮钩子处理增量。`mdformat` 等重排工具适合独立的格式迁移。本库历史文档修复以最小 diff 为准。

## 最终渲染

Markdown 选代表文档按 GFM 实际渲染，检查数学节点和表格的行列及关键文本。可访问已发布 GitHub 页面时，再核对其 MathJax 显示。Obsidian 扩展需要用本地阅读视图另外确认。仅有离线渲染时应标明。

交付 PDF 或修改重点公式文档时沿用原模板、编译命令、中文字体和数学字体。已有 Pandoc 环境可用以下命令检查适用的 Markdown。

```bash
pandoc --from=markdown+wikilinks_title_after_pipe --columns=72 --standalone --to=latex \
  -V fontfamily=fontspec -V mainfont='DejaVu Serif' -V monofont='DejaVu Sans Mono' \
  -V CJKmainfont='Noto Serif CJK SC' -V mathfont='Latin Modern Math' \
  INPUT.md -o tmp/documents-qa/preview.tex
xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
  -output-directory=tmp/documents-qa tmp/documents-qa/preview.tex
```

按编译日志再运行 XeLaTeX，直至表格列宽、目录与引用稳定。用编译日志核对缺字、未知命令和溢出。用 `pdffonts`、`pdfinfo` 和 `pdftotext -layout` 核对字体嵌入、页数和关键文字。抽看公式、表格和分页页面，发现字形缺失或内容被裁切时修复后重编。保留原生 LaTeX 项目的已有编译和验收流程。
