# 李智焕课程迁移练习 弱线多角拟合与混合比双解

回读 ¹⁶³Lu 的 476 keV 展示谱、同自旋的角分布曲线，以及相邻带有实测偏振的 DCO 示范图。保留原文两个混合比分支并复算 E2 强度。用条件 Poisson 和二项计数检验共同归一、独立偏振和纯度稀释。见[学习笔记](../../knowledge/research-notes/li-zhihuan-angular-branches-20261205.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_angular_branches.py
```

需要 NumPy、SciPy、Pillow 和 PyMuPDF。程序核对三份原件的哈希。默认输出 `tmp/20261205-li-course-angular-branches/results.json`，保存图面分箱、角响应、条件拟合和功效。该目录下的 `angular-branches.png` 提供谱窗口、发表响应及合成拟合对照。

## 检查范围

复算公开图面、同初态强度比与同条件两根的回代。DCO 代理曲线明确保留不同的门级联身份，合成偏振没有当成原实验测量。新增 EPJA 原件保留来源、取回时间、大小和 SHA-256。

两次运行的输出逐字节一致，SHA-256 为 `2f30706e37b3b3a0cfe30d16d37ceff3a930b27c737a545fa8658c68b85fc0fd`。全库发布预检核验 718 份既有登记来源。新增 EPJA 原件和本轮使用的两份 Jensen 2002 来源通过追加定向归档检查。
