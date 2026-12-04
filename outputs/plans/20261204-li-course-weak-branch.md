# 李智焕课程迁移练习 弱带间分支及上限

完成 ¹⁰⁰Ru 四幅门谱和六组薄靶／厚靶表值的对账，复算 ¹⁶³Lu 同一初态的带内、带外绝对强度及 $Q_t$，核查 TSD3 的真实上限及另一采集的混合比双解。用整数窗口的合成计数演练分支上限和覆盖。科学证据与迁移步骤见[学习笔记](../../knowledge/research-notes/li-zhihuan-weak-branch-20261204.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_weak_branch.py
```

程序核对四份本地原件的哈希。需要 NumPy、SciPy 与 PyMuPDF。默认输出 `tmp/20261204-li-course-weak-branch/results.json`，保存 ¹⁰⁰Ru 发表谱箱值、分支对账、¹⁶³Lu 强度和四极矩、合成上限及枚举覆盖。

## 检查范围

公开图面检查到两种能窗的四组阶梯箱。强度复算检验总率、跨分支归一和 $Q_t$ 所用角动量系数。绝对强度重建明确使用两支和忽略转换的条件。未取得逐事件数据、作者完整出射分母及联合似然。

两次运行的输出逐字节一致，SHA-256 为 `3db0720fe4fd93c43b5b4e09b0b52a74fb5d44044f60d197340cac02a188045d`。定向归档核验 ¹⁰⁰Ru 和 ¹⁶³Lu 的来源及原件。全库发布预检核验 718 份来源页。谱图和覆盖核查图保存在同一临时目录的 `weak-branch-replay.png`。
