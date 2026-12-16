# 李智焕实验课条件符合效率复算

本轮在公开保存的 EURICA prompt、random 矩阵上，复算 867、1005、1213 三条馈入的共同伙伴双比，用 1112 的替代路径作对照。另用 Kulp 的三个固定门强度积比较课程门谱，并在独立模拟标签集合上验证逐路分母。证据、适用条件和实验步骤见 [条件符合效率笔记](../../knowledge/research-notes/li-zhihuan-conditional-coincidence-20261203.md)。

## 重放与检查

- 复用进阶 5.1 HTML 的 ROOT 载荷解析及先前归档的 DDEP、Kulp 原件。两份矩阵均定位到第 8253 行。逐事件 `eurica.root` 仍未取得。
- 从仓库根目录运行 `python3 tmp/20261203-li-course-conditional-coincidence/replay.py`。可由同目录 `results.json` 查 24 种窗口和随机归一设置、三组共同伙伴门谱比及两档留出模拟。重跑 JSON 逐字节一致，峰盒转置逐项核对。
- Agent 独立回查 Kulp §III 与表 I、II 的输入和已发表数据范围。角系数的留出数值来自六探测位置模拟，仅用来诊断门接受度错配。

缺逐路对、逐能量与逐时差的联合记录，公开数据只支持合并后的条件产额诊断。后续把同批事例的双向标签和角组曝光接到 RADO 或 DCO。

## 交付状态

文档 QA、公式渲染、定向 Wiki schema 和链接、相关原件哈希及路径边界均已通过。生命周期 hook 的全库增量归档子进程超过 30 秒限时，相关原件的定向检查已独立通过。注册报告发布门仍标记 `report-qa-capabilities` 回执失败，课程成果留在本地工作树。
