# 李智焕课程迁移练习 低计数偏振的标定与同能污染

复算 EXILL 两次采集的无偏振零点及 AGATA 346.9、356.6 keV 两线的净面积换算。用精确反例和合成两向计数检验侧窗、污染伴随门、方向效率和传递率。证据和实操流程见[学习笔记](../../knowledge/research-notes/li-zhihuan-polarization-controls-20261205.md)。

## 复算入口

```bash
OPENBLAS_NUM_THREADS=1 python3 system/scripts/replay_li_course_polarization_controls.py
```

需要 NumPy、SciPy 与 PyMuPDF。程序检查 EXILL 和 AGATA 归档 PDF 的 SHA-256，回读 EXILL 图 7 的中心曲线和虚线廊，并以 AGATA 印刷净面积复算三种归一。默认输出 `tmp/20261205-li-course-polarization-controls/results.json`。同目录的 `polarization-controls.png` 是实测标定和重复注入的对比图。

## 检查范围

合成两方向原计数、背景窗和伴随门按独立样本生成，每个偏振符号 128 次。拟合比较的是倾向，未据此采用排除阈值。实测证据缺逐事件与两向原计数，无法把模拟中观察到的偏好率赋给真实弱线。

两次复算的输出逐字节一致，SHA-256 为 `016163db7a3ba66ee5709a47b3e9342de30852f4915e8a6826583b4cf61e78d8`。三份定向证据通过归档哈希检查。
