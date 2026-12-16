---
type: output
graph-excluded: true
created: 2026-12-02
updated: 2026-12-02
---

# 李智焕实验课同样本验收与选择偏差精读

接续[液闪 PSD 与 GIC 波形](20261202-li-course-psd-replay.md)。本阶段验收是用课程保存数据对账分支、做独立的能损检查、诊断 DSSD 配对多解和共同误差，再用带已知真值的稀疏峰样本验证择窗效应。核心结论、方法和源定位已写回知识层。

| 阶段 | 已完成的检查 | 原件、适用条件和限制 |
| --- | --- | --- |
| 三层硅望远镜 | 质量选门和分支逐 bin 闭合。比较同一样本 PID，回放射程反函数、阻止本领积分、角度和阈值 | [硅望远镜方法页](../../knowledge/sources/li-zhihuan-three-layer-silicon-pid-20261202.md) |
| DSSD | 解码原图并复算条带配对示例。传播同一参考到多路，核对候选过下游门时的归一 | [DSSD 多解方法页](../../knowledge/sources/li-zhihuan-dssd-ambiguity-and-sparse-fits-20261202.md#dssd-共享能标与离散配对) |
| 少计数拟合 | 同谱和独立先导的窗口／本底选择，固定评分阈值，仿真校准后用留出零信号验收 | [窗口与本底方法页](../../knowledge/sources/li-zhihuan-dssd-ambiguity-and-sparse-fits-20261202.md#少计数峰的窗口与本底选择) |

本机回放入口均从仓库根目录运行。

- `python3 tmp/20261202-li-course-silicon/replay.py`。读取首轮的 `si-telescope.html` 和此次四件新原件，输出 `telescope-diagnostics.png`、`same-branch-d3-pid.png`、`ridge-and-geometry.png`、`replay.json`。
- `python3 tmp/20261202-li-course-deep-dssd/validate.py`。从保存输出复核数值，独立做 20 万次共享参考抽样和两个配对反例，写 `results.json`。
- `OPENBLAS_NUM_THREADS=1 python3 tmp/20261202-li-course-deep-lowcount/compare.py`。写 `results.json`、`trials.npz`，逐谱保留失败、候选选择和剖面计算。`python3 tmp/20261202-li-course-deep-lowcount/calibrate_cutoff.py` 用独立的零信号子集检查校准后的评分。

此处停止硅望远镜同位素指认，缺乏原始树、条位置和独立标记。碳-12 数值回放完成，其余核素属于作业 1.2 的后续同位素覆盖。DSSD 的完整协方差和真实配对、弱峰模型迁移到实验符合门谱均保留验证边界。

三组回放完成。四件新增原件、两份已有原件清单、仓库路径与本轮文档语法和 MathML 检查通过，定向知识页结构和原件哈希检查通过。发布检查报告既有 `report-qa-capabilities` 验收失败及另一个报告缺少契约文件，本阶段结果在本地工作树。

下一组细学主题沿课程的上游时钟和下游符合选择推进。首选有源文件或有保存图的多设备时间配准，验证回绕、相对时钟和时间窗稳定性，再用同事件候选比较不同符合窗的保留与伪峰。
