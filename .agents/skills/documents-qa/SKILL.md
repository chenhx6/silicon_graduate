---
name: documents-qa
description: 当用户要求编写、修改、校订、修复、预览或交付科学文档、Markdown、LaTeX、公式、表格、README、科研报告、教材或 PDF 时使用。也用于乱码、公式不渲染、表格错列、GitHub 预览和 Pandoc/XeLaTeX 编译问题。其他写作技能参与时照样使用。
---

# documents_QA

1. 阅读[格式约定](references/markdown-latex-style.md)，在写作过程中检查实际新增、修改的文档。首要检查 Markdown 表格中的竖线、列数及公式渲染，同时检查编码、控制字符和转义错误。
2. 表格内的绝对值用 `\lvert` 和 `\rvert`，条件关系用 `\mid`。单元格中的字面竖线写成 `\|`，包括行内代码及 Wiki 链接别名。逐行核对列含义、内容归属和源行号。
3. 对目标文件运行 `python3 system/scripts/documents_qa.py PATH ...`。含公式的 Markdown 加 `--render`，检查 Pandoc 的 MathML 转换。生成文档、`raw/writing/gpt/` 和 `raw/proposal/` 的目标文件加 `--delivery`。检查指定文件可用 `--format json` 取得定位。
4. 日常钩子按[增量规则](references/qa-rules.md)比较回合前后的文档内容，跳过相同内容。发现新问题时修复可确定的格式错误并复查，最多两轮。保留原意、数据和编号。遇到符号歧义时核实上下文，列明仍需处理的文件、行号和原因。
5. TeX、论文和 PDF 交付时沿用原模板编译，核对字体、缺字、公式、表格、图注、分页、遮挡及溢出。整份报告的交付验收另按[报告生产流程](../../../system/workflows/report-production.md)和[报告契约](references/report-contracts.md)执行。
