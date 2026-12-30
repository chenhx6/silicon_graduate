---
type: research-note
title: "两个极角下 P-ADO 与 P-DCO 的所有相容分支、误差和 E2 判断"
aliases: [单点似然反演 20261229, 单点反演与离散峰, 同初态参考角比]
created: 2026-12-29
updated: 2026-12-30
status: active
reasoning_status: provisional
created_from: project
evidence_sources: [single-likelihood-20261229-source, p-dco-lm-injection-20261229-source, pado-45-injection-20261226-source, dco-rmi-injection-20261225-source, multipolelm-physical-response-20261227, pdg-2025-statistics, romano-shaikh-2010-identified-set, batlle-2024-inversion-v3, stanley-2026-sampling-calibration-v2, punzi-2005-nuisance-ordering, kerr-1973-fe55-same-state]
raw_file: "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/editions/20261229/manifest.json"
raw_sha256: "c7297648533736a35a885faaead30dadcc977a74ab5d0adc2f782c91d1d18f71"
raw_storage_status: archived-local
archive_required: true
tags: [pado, dco, mixing-ratio, likelihood, magnetic-substates, coverage, wobbling]
---

# 单点似然如何报告有符号混合比

## Research Trigger

在束 γ 阵列只剩两三个可用极角组，实验给同一条跃迁的单线 P 和一个常规角比。先解决有符号混合比 δ 中心与上下误差的可靠报道，再研究为什么同一个观测对应两个或更多参数组，以及能否据此判断带间 E2 占优。用户于 2026-12-29 启动正式研究。项目入口为 [[sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction]]。[研究计划](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/research-plan.md) · [研究报告](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/report.pdf) · [工作簿](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/results.xlsx)

## Grounded Evidence

2026-12-30 补充的图解、基准错配计数与双坐标图册见 [[single-likelihood-20261229-source]] 的「图解版的跨方法复核」。本页的原研究周期与 549 项历史清单对应 2026-12-29 版，新增的图形复核沿用同一批观测。

全部实验条件、初始输入和逐轮证据见 [[single-likelihood-20261229-source]]。A 编号对应 [[pado-45-injection-20261226-source]] 的三组角度，L 编号对应 [[p-dco-lm-injection-20261229-source]]。后者为单线偏振，上游纯拉伸 E2 门，交换角符合强度先作方位平均。角比误差、参考自旋和偏振前的去取向须同时保留。采用 [[multipolelm-physical-response-20261227]] 的发射相位。

1. 取历史有效域，122 个唯一根，111 个双根，6 个三根，1 个四根。55 个观测同时允许严格 E2 与 M1 占优。A065 的 $\delta=5.000^{+0.976}_{-1.569}$ 支持 E2，L006 的两个根为 $0.147280$ 与 $5$，区间贯穿全域。L031 有四个根、两个区间。三例均用 26°/90°。L006 与 L031 分别对应 [[dco-rmi-injection-20261225-source]] 的 C039、C029。
2. 旧全域剖面最高峰在 240 个理论中心上的最大幅比偏差仅约 0.001046。但在 118 个多根观测中，仅平移内部 s 层半步就有 93 个换根，34 个变号。排除 25 个等强注入后，48/93 转到另一占优侧。74 例的某一原 RMI 段含多个根，38 例整份报告只有一段。计算仅比较离散最大点，已有区间仍取原表。[移格对照](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/lattice_comparison.csv)
3. 名义 68.27% 的主法得到 369 个相容段，其中 82 段没有精确中心。删掉这些段会从 12 个未决中误增 2 个 E2、10 个 M1。主法的 9 个 E2 包含 A077，其正负两段都在 E2 侧，相关保护后负端恰达 −1，恢复未决。其余 8 个全部在 26°/90° 的 P-ADO、s=0.3，同时能定号。[无根段核验](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/centerless.csv)
4. 原域 240 例平均总角长，旧 RMI 54.25°，主法 61.78°，同格圆盘 71.91°。在首批 768 个离网均值下，主法期望总角长均值 69.23°、整组覆盖积分最小 71.97%。事后择短反例 A003 在细格只有 67.44% 的整组覆盖。物理灵敏度和误判需在同一设计、同一响应、同一误差模型下比较。
5. 重放 7680 组含噪观测，有 3977 个单精确根、1907 个多精确根、1796 个最近点，后者含 4 个空集。最近点的距离界不保证位置唯一。A068 两次观测的有号角误差分别约 173.14° 和 89.24°，把纯 E2 两端视为同一点后分别为 6.86° 和 89.24°。角度接缝只解释其中一例。

## Provisional Reasoning

### 观测误差和参数测度

在固定观测协方差下，理论响应给出观测均值，似然作为参数的函数可以直接比较。若两个参数点的完整测量分布相同，任意数据上的似然比都为 1。条件计数总量固定、两项概率只经 P 和 R 变化时，也有这一限制。改变未知的曝光、背景、效率或条件样本选择，需要独立证据。参考 [[pdg-2025-statistics]]、[[cousins-linnemann-tucker-2008-on-off-test]] 与 [[cowan-2011-asymptotic-likelihood-formulae]]。

剖面是对干扰参数的优化。要用积分称量分支，需指定测度。令 $x=\arctan\delta$、$s=\sigma/I_{\mathrm{ref}}$，白化后的观测映射为 $F$，正则内点的小误差分支质量与 $\pi(x_i,s_i)/|\det DF_i|$ 成正比。乘绝对雅可比的积分在观测平面按原像数重计。固定角域而把 s 上限放到无穷时，$F$ 一致趋向各向同性点。高斯似然趋向正值，平坦 s 或平坦 log s 均产生发散的尾质量。比较原域的四个测度有 130/240 跨过一半，含 62 个单根。与 [[pado-single-point-20261202-source]] 的既有警示一致。

### 置信集合与信息上限

对每个均值格 B 保留所有可能入格的角箱。设 $d_B$ 为测量格到真均值格的距离，$d_j$ 为到角箱 j 的可达像的最短距离，$d_*$ 为全域距离。主排序为

$$
T_B=\tfrac14 d_B^2+\tfrac34\max_{j\in J(B)}d_j^2-d_*^2.
$$

每格单独校准四角概率和格内余量。接受后同时纳入全组角箱，保留不相连的全部区间。名义表对 154300 个均值格重读得最低保证 68.27113%，前提是给定物理响应及角箱外包有效。用 [[romano-shaikh-2010-identified-set]] 定义整组事件，[[punzi-2005-nuisance-ordering]]、[[batlle-2024-inversion-v3]] 与 [[stanley-2026-sampling-calibration-v2]] 给出排序、逆问题和校准的先例。有限样本计算由本项目完成。

设相反侧一个竞争点相距 d。对满足全域覆盖 c 的完整集合，E2 真态的正确判定概率至多 $\Phi(d-\Phi^{-1}(c))$。若要求单中心分别落入两个互斥成功窗，较弱一端的成功率至多 $\Phi(d/2)$。固定同号 5 与 10，重拟取向后 37/48 个 ADO、48/48 个 DCO 对照有至少一端无法达到 68.27%。按 [[dufour-1997-impossibility-unbounded-confidence-sets]] 的近不可辨识问题核对纯 E2 接缝。本项目沿两侧的正态全变差极限给出两端同时无界的概率下界 $2c-1$。

## Assumptions

- 同宇称降一、实 E2/M1 幅比、点角与单线偏振。高斯磁子态布居和观测误差模型是两项独立假设。P-DCO 的宽度以门初态归一。
- 主表为独立固定正态误差。相关保护要求联合正态且相关系数绝对值不超过 0.5。边缘同时矩形只要求各项高斯边缘，使用并集界。
- 所有精确根按 $\bigl||\delta|-1\bigr|<10^{-8}$ 视为等强。全段判断对闭角箱执行。非空且全在严格同侧时才判对应多极占优。置信度为无条件的整组覆盖。
- 目前的点角和角权不能刻画具体探测器的完整接受度。多次复算共用相同初始输入与相位，不计为独立实验。

## Competing Explanations

宽区间可来自同点多解、弱取向时所有轨迹收缩、正切变换的长尾、仪器误差或取向模型错配。A063 单根仍允许小幅比。A077 两侧异号均支持 E2。L031 三个大根相近，一个小根位于 M1 侧。全顺排圆锥轨迹未普遍限制可达区，L102 的 DCO 角比 1.318179 超过同几何全顺排上限 1.277064。[物理边界](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/envelope_audit.json)

## Transfer Conditions

附加目标线第二个角比时，P 只计一次。若有同初态的另一条纯拉伸 E2，可在原两角组取它的普通 ADO。DCO 可取上游门线自身的普通角比。参考角比标准误差 0.10、独立、共同布居时，二维球与三维球判出 E2 数分别由 ADO 6 至 20、DCO 0 至 12。对应 48 个 E2 注入，参考读数按相同理论中心模拟。

[[kerr-1973-fe55-same-state]] 采用两阶角分布系数比。这里用三个标量构造关于 $(1,\rho_2,\rho_4)$ 的三个齐次方程。只有 P-ADO 的共同初态单线响应可如此消元。前两行对 δ 至多为二次，参考行为常数，故行列式至多四次。须回查布居凸包、秩和强度正性。DCO 还含六、八阶贡献。三观测精确相同也可对应异侧参数点，见 [[single-likelihood-20261229-source]] 的 R12、R15。

## Failure Conditions

只由分支积分质量、单根峰高或事后筛选出发会高估识别能力。使用不同初态布居的参考线，A054 可从 +0.5 被误判为 +1.69135。校准域外、联合分布非高斯、任意更换角权均会破坏原误报解释。实测 ⁸²Kr 的 12 个配对都高于固定目标中心时任意对称布居的参考角比上限，但纳入误差后全部相容。不能把它们当作 12 个独立异常。

## Falsification or Reverse Tests

逐格重算 12 个名义主表，保留 36 份主格、细格及扩域位图验证。用既有独立 6j/9j 实现核对 372 个中心，并以整数多项式判号复查 192 个固定幅比对手。含噪区间全保留。原型与修正链，以及 82 个无根段和 72 个闭域单点控制，见 [本地复算入口](../../raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/README.md)。每轮审核保留实际参与者、已见信息和共同假设。

## Open Questions

- 核对 ¹²⁷Xe 674.4 keV 门线在 148°/90° 的普通 ADO 及 ⁸²Kr 1114.0 keV 在 157°/90° 的普通 ADO。现有表中的 1.05(9) 是后者的 DCO。不能填入 ADO 栏。
- 获取同次选门、峰区与侧窗、效率、实际角组权重和协方差后，再检验参考线与目标线共享取向的条件。1434.3 keV 的几何不对称修正因子移动 0.002 即能改变主法判断，此为敏感性情景。
- E2 光子份额约束带间多极组成。旋称伙伴及其他带结构解释需独立考察。仅凭三条候选线的 P 与角比，不能据此判定 wobbling 归属。

## Promotion or Rejection History

2026-12-29。本次优先报告原域整组区间和同点中心。对称／定向排序、缩带、计数诊断与参考线条件设计保留为比较。结果适用于本页所述反应几何、模型和误差。正式任务的科研循环以本页首个记录块为准，比较历史见 [[sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction]]。

## 可复核的研究记录

```research-cycle
{
  "schema": "wiki-research-cycle-v1",
  "question": "仅用同一跃迁的 P 和一个常规角比，怎样在未知取向下基于似然可靠估计有符号 δ 和上下误差，发现二对一并检验 E2 占优？",
  "exploration": {
    "scope": "2026-12-29 用户明确 $research-go 启动正式研究，承接 research-plan.md。L4 在束 γ 阵列两至三角组，单点 P-ADO 优先或上游拉伸 E2 P-DCO，直接复用已有 Profile-RMI。仅单点不足再试能测准的量，保留所有结果。正式时限由本次会话给定。",
    "deadline": "2026-12-30T07:57:47+00:00",
    "inputs": {
      "plan": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/research-plan.md",
        "sha256": "d2525c2df48a01e57ff064023153cbee22d33c4c2ce59c6b37ada2aedbc4d7ee"
      },
      "ado": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261226/verification.csv",
        "sha256": "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad"
      },
      "adoB": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/results/study_20261226/branches.csv",
        "sha256": "f1ab802bec55d2af08d38c07ebd027728ecfb78a1ba12d275b5b9f72a359acb2"
      },
      "dco": {
        "path": "raw/code/likelihood/outputs/P-DCO/inject/observations.csv",
        "sha256": "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb"
      },
      "dcoT": {
        "path": "raw/code/likelihood/outputs/P-DCO/inject/injection_truth.csv",
        "sha256": "476de375bf261bf00b18f50715bad9c6231e796997c47921446cf4c38e6ca2ac"
      },
      "dcoJ": {
        "path": "raw/code/likelihood/outputs/P-DCO/inject/jobs.json",
        "sha256": "e2c110481d639a8002463cf54de47449a841e2bf70df7597f61e46a7313131b9"
      },
      "dcoB": {
        "path": "raw/code/PDM/analysis/benchmarks/20261225_dco_rmi/branches.csv",
        "sha256": "992e70d1406bb21bbf399bb54bf92794cb7c7c7c829a89439fa5ddc9f52704d8"
      },
      "lm": {
        "path": "raw/code/likelihood/dist/multipolelm-0.1.0.tar.gz",
        "sha256": "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      },
      "oldLR": {
        "path": "raw/writing/pado/20261201-research/response-profile-study/pado-lr-20261216/README.md",
        "sha256": "8dc05c9a8475e3e89f5c3768d506bcbf0565e99e0ffc2ad3e69c76d81e6f4d17"
      },
      "oldB": {
        "path": "raw/writing/pado/20261201-research/response-profile-study/composite-belt-20261212/README.md",
        "sha256": "7ef125cccad023545f570b22c13d824bc7565d603b0ee21777edde989adba9c3"
      },
      "pdg": {
        "path": "raw/papers/gpt/query/20261202-pado-one-sigma/pdg-statistics.pdf",
        "sha256": "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0"
      },
      "mp": {
        "path": "raw/writing/pado/20261224_submitted_v2/material/multipara/report.pdf",
        "sha256": "2cb2f0aeed7e6dca8d0a028869ae64bb72a53ecf08ecaf88fb9f4409024132d3"
      },
      "origin": {
        "path": "raw/code/likelihood/outputs/P-DCO/inject/manifest.json",
        "sha256": "5c5b24272ef2d385bc66296a9acb9ea14a598ebfe43c8ac92cf5bb103a9764b0"
      },
      "aOrigin": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/reports/study_20261226/manifest.json",
        "sha256": "3be4bdc9355c9cc56f936bfa679b572b48813d7b72a04d32075fda6fed6ade49"
      },
      "baseOrigin": {
        "path": "raw/code/PDM/analysis/benchmarks/20261225_dco_rmi/manifest.json",
        "sha256": "723b077de9ed1598b73047ac18b6e85d7144067c86b0424c7a376c3ad8170d18"
      },
      "refs": {
        "path": "raw/papers/gpt/query/20261229-pado-dco-statistics/manifest.json",
        "sha256": "b0ce2eb4601d9a1fa73a25141e356a700c10698082d22f2741aee0cb0ba56f81"
      },
      "ss09": {
        "path": "raw/papers/gpt/query/20261212-confidence-belt-optimal-length/schafer-stark-2009.pdf",
        "sha256": "926d17b7592f920737ad6c73e55ad219457804f080d7f96b16590859ab45b21b"
      },
      "fc": {
        "path": "raw/papers/gpt/query/20261202-pado-one-sigma/feldman-cousins-arxiv.pdf",
        "sha256": "be73bc5d702935aec2135ec5bb00be6a7113b9a17f2bed2b7753ad1ff9c42007"
      },
      "pr": {
        "path": "raw/papers/2022_Lv et al_Evidence against the wobbling nature of low-spin bands in 135Pr.pdf",
        "sha256": "4b87c540bf9da5141fa88ef8f00859162cb08918d56a5da74726c7537df5e26b"
      },
      "prSI": {
        "path": "raw/papers/2022_Lv et al_Evidence against the wobbling nature of low-spin bands in 135Pr supplementary.pdf",
        "sha256": "c25cf17ce10efb2d62fc27a665082df7bffeb30f0044726b2730754b035bf225"
      },
      "kr": {
        "path": "raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf",
        "sha256": "a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906"
      },
      "ea": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/experiment/results/inputs.csv",
        "sha256": "1aa638a2362d9ed1991f93fcf4c410706220a1c346e5de6cd45b3e0d06b2b0e9"
      },
      "ed": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/inputs.csv",
        "sha256": "709adc76e7ed292213d29929f4f96971c563a02bc50e001d800b3f616abd8943"
      },
      "audit": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/analysis/wobbling-20261228/experiment_p_dco/results/angle_audit.csv",
        "sha256": "f1b8f97ae2c13fa68c266938a53b22e3e50c78ed34822ddb785e3e0cbb2333b7"
      },
      "follow": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/followup.json",
        "sha256": "a367cfe94df42afa3c46c7a517dc1be82c779569cb1310be65ad83856362317b"
      },
      "alg": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/belt_audit.json",
        "sha256": "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d"
      },
      "geom": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/geometry_audit.json",
        "sha256": "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef"
      },
      "idset": {
        "path": "raw/papers/gpt/query/20261229-identified-set/manifest.json",
        "sha256": "1260b826fea4b74a95760f612d07d7d23d8bf799ab476bde337afd7a302faa99"
      },
      "xe": {
        "path": "raw/papers/2020_Chakraborty et al_Multiphonon longitudinal wobbling in 127Xe.pdf",
        "sha256": "b04503fce61b249ab1193f395b4276364945d02ced5eac347a5dd2e45df6ea1a"
      },
      "xeSI": {
        "path": "raw/papers/gpt/query/20261119-polarization-delta-collection/10.1016_j.physletb.2020.135854_SI1.pdf",
        "sha256": "408802ce8af1e41ab03e36aab26cd1b2a946c1511d9b9ead94e4df51585b74ae"
      },
      "xeOld": {
        "path": "raw/papers/gpt/query/20261119-polarization-delta-collection/10.1007_s13538-017-0513-0.pdf",
        "sha256": "af90377efe934ff989686b014857b018d2dbe27a4865a8a1fa81594e3ddbc466"
      },
      "krSI": {
        "path": "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf",
        "sha256": "155a31894ca99620e11734af05f00b565c255a184ae075ec30e5e3354575d25f"
      },
      "krPaper": {
        "path": "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf",
        "sha256": "f2f4f7d0c0f4b38e7bb1f55f3e6675da4f3b581e1b2a5994bcd33f48648a7db3"
      },
      "cov": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/correlation_protocol.json",
        "sha256": "f704c94aeac7d0b9d9a2d90d1a4b1791a0fdf66c320571e3e3ab3dde6ed71696"
      },
      "count": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/count_protocol.json",
        "sha256": "cb4a60d9b192331ec29b4e453e7fb1ecc4b08dc0be5dbe8186bc2ba5a878ad7d"
      },
      "cowan": {
        "path": "raw/papers/gpt/learning-daily/20261102-poisson-audit/cowan-et-al-1007.1727v3.pdf",
        "sha256": "618783cfea3355b83423609bde70a4b085762353ffc4386cda2621de295df6dd"
      },
      "clt": {
        "path": "raw/papers/gpt/query/20261203-li-course-sparse-inference/cousins-linnemann-tucker-on-off.pdf",
        "sha256": "a5b51117114b5dbd68a8d06f93d0223730c9fbcb2de84505e45b6500a3b741db"
      },
      "kerr": {
        "path": "raw/papers/gpt/query/20261229-same-state/manifest.json",
        "sha256": "c5ef5acce03e7ae03ffc931b06e28d2360236dd1b4948c6c078e51cfd5133e94"
      },
      "calref": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/reference_protocol.json",
        "sha256": "18dc6117999c0f9d8f33dec175acbd8ec1a5941efdd74b03ac41e473130d136e"
      },
      "arm": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/arm_audit.json",
        "sha256": "4b9423d7e45118c969f5b4c0d17159f7f0229bd06ac28dbc27b4f7618c9e7394"
      },
      "angleRef": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/experiment_review.json",
        "sha256": "66393ca2bf3f43d7f9555e372ce555e95aea474e99d46b2ec2c168aa450ab8e5"
      },
      "tar": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/target_protocol.json",
        "sha256": "5c74b5778e5c3c0f3755f912dceda4323fea9fdbff456eb35ecab2c63b91fd6e"
      },
      "oldPDM": {
        "path": "raw/writing/pado/20261201-research/data/pdm_suite.json",
        "sha256": "9fbe795ff717f590b4f5c3fb94752dd8deed78739d47aa7ca53ae4ec32419e15"
      },
      "measure": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/measure_protocol.json",
        "sha256": "23d524cd8648df20d01bd04efb4c6b5d7327bcd969558013adb36e5da0a955c7"
      },
      "shape": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/shape_protocol.json",
        "sha256": "ed302c184e75a96ea19bbfe0e74df49a6f831cfe01575dcbf40103cb07ca7135"
      },
      "referenceID": {
        "path": "knowledge/sources/multipolelm-physical-response-20261227.md",
        "sha256": "466a61a00f66274c8c9e7fad7123229511f42138f06d1b82a790b19095e732d8"
      },
      "aim": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/prioritized_protocol.json",
        "sha256": "fc92584a4e9b480ed04d028912baf3d31eecba5f780cdf73ec20a545fe2633d0"
      },
      "e2": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/e2_check.json",
        "sha256": "bc0c420602bb178fd9ec8074c50fdca5537072a8cfcddce0499d3c28c7b5cbd4"
      },
      "yam": {
        "path": "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/multipolarity/angular distribution/ADO/1967_Yamazaki_Tables of coefficients for angular distribution of gamma rays from aligned.pdf",
        "sha256": "e807782c580a0313ee3763f56df1dd424e5c97925d70e3d30a79a8b534c81f70"
      },
      "droste": {
        "path": "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/multipolarity/mixing ratio/1996_Droste et al_PDCO Polarizational-directional correlation from oriented nuclei.pdf",
        "sha256": "dbfd6796aafc53693b446533c89094a14427e25624321bc16a6edae1b5d84247"
      },
      "taras": {
        "path": "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/multipolarity/mixing ratio/1971_Taras_Gamma-Ray Linear Polarization and Angular Distribution Formulas in Terms of Phase-Defined Reduced Ma.pdf",
        "sha256": "151e8a5274e3f9f510f3884a0e5e20a0ca8c9d883d609fe18ab7b4fb669e8a5d"
      },
      "starosta": {
        "path": "raw/papers/gpt/learning-daily/20260920-PREPLAN-high-spin-library/multipolarity/mixing ratio/1999_Starosta et al_Experimental test of the polarization direction correlation method (PDCO).pdf",
        "sha256": "883fdd7b08831efefe25f5df610e84b95bb1acbcd7b8e7f684b1a1b31bf8030b"
      },
      "rankobs": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/elimination_protocol.json",
        "sha256": "af6c8a934b51802b1c7045e2e4ecb40668965cb20bf937247b0b0c10b981f7bf"
      },
      "support": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/shape_check.json",
        "sha256": "7344960e9261654a3ff35fc68bc8640860ac4aeb2d2475880116e220e975b66b"
      },
      "window": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/ref_windows.json",
        "sha256": "8a6532d4fa9db6e20445db23a9b0e709cd14051a7c28d8dc0203177519c8e8e6"
      },
      "matched": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/kr_reference.csv",
        "sha256": "bbace024a00b0ff63198295e0724e04354202e37e23476799bff75b8dc31b932"
      },
      "peaktest": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/shape_limits.json",
        "sha256": "d52511534d1db298548fb83b585cbfe76bda95ee76e8cd419abadfc7839b92b3"
      },
      "pap": {
        "path": "raw/writing/pado/20261201-research/precision/manifest.json",
        "sha256": "e8994230fff66cb0d79c0f1841708b9a399145548ac586b2f2d652f07f9aebca"
      },
      "dc1": {
        "path": "raw/writing/pado/20261201-research/response-profile-study/pado-coupled-20261216/manifest.json",
        "sha256": "c20d221a4e0ca3a50cfa31909a3514fbaf702ceedd8b7170abc21e4a32fc95c6"
      },
      "centerrep": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/center_refit/center_trial_audit.json",
        "sha256": "ee78a6861035737daafa41c130b83d72151efcc5d2d36ffd3c1986d95302fdb1"
      },
      "precision": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/precision_protocol.json",
        "sha256": "85c87774d463e5602b66ce0a1c59c99c2b5867b60593f0b3adb020f4a02b29f8"
      },
      "lattice": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/lattice_protocol.json",
        "sha256": "96696988a5a38143e6a039bbe9a149d7bf783dbd78c35d1e68fc7a8db787f340"
      },
      "allroots": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/roots.csv",
        "sha256": "91c25b519fb71b686ce6f3d5dc25ecdda55854f255bb2a3995032f47d23990bb"
      },
      "original": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/baseline.csv",
        "sha256": "e139c7e5d49b675c5aef9864cf62501a9ec5bb96b50d0b104e7cf82bad6c4720"
      },
      "fixed": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/observations.csv",
        "sha256": "e7e57594bef8b1e1aafc975decb1dc6cd24ea0fa1004dd4adc944344cdda5885"
      },
      "h8bin": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/H8-estimator.zip",
        "sha256": "0d85fbacecf90a063f6dbe6f0518ff406a5ce331cff51050800e729293f31e40"
      },
      "proofext": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/proof_unrestricted.csv",
        "sha256": "479f713f0fd425c8079e6e262d21a891124363d957f89c7437e081d0df1dc925"
      },
      "check4": {
        "path": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/cli_verification.json",
        "sha256": "a111107d9f164ed8c1c722f863bf9cbcdf8ff7889f79cdcb9ed7a9d5996c1acc"
      }
    },
    "mechanisms": [
      "几何折叠",
      "误差分配",
      "弱取向收缩",
      "计数与角组"
    ],
    "methods": [
      "似然全根与独立回代",
      "有限样本似然检验反演",
      "截面极值与近邻功效",
      "条件残差与分支重拟合"
    ],
    "control": {
      "state": "finish",
      "reason": "已完成用户指定的开放研究。18 项实算均有直接产物和独立核查。240 个中心及 369 个相容段核对完成，12 张名义主表重建一致。19 页报告、22 张工作表、CLI、549 项来源与结果清单和交付回执均已复核。信号分布相同的根无法由该观测唯一区分。下一步会改变具体实测结论的输入是同源纯 E2 普通角比、逐门事件、标定及协方差，现有文献缺测。没有可追加的独立实验数据；按已达到的研究与交付目标结束本轮。"
    }
  },
  "hypotheses": [
    {
      "id": "H1",
      "claim": "连续似然的全局等优中心可以跨越 E2 与 M1 两侧，即使旧剖面只报一个连通段和一个峰。",
      "alternative": "该段只有单个中心，宽度完全由弱取向误差或 δ 坐标放大产生。",
      "prediction": "Herschel 与 Hypatia 的抽查提示 L006 另有小正根，分支段数不能计根。",
      "falsifier": "精确分母、相位、支持域核对后 L006 只剩大幅比根，或重耦合回代不闭合。",
      "minimum_check": "先以观测和几何枚举全部连续等优中心并回代，再接真值、旧分支和新 45°/90° 输入。",
      "null_value": "给出网格峰、等优根、单支展宽的可操作区别。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "几何折叠",
        "observable": "有符号中心、共同观测与各根取向",
        "method": "似然全根与独立回代",
        "task": "model",
        "value": "discriminate",
        "cost": 1,
        "requires": [
          "ado",
          "dco",
          "dcoJ",
          "lm",
          "adoB",
          "dcoB",
          "dcoT",
          "mp"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      }
    },
    {
      "id": "H2",
      "claim": "用观测空间的有限样本似然排序及整组根覆盖，可以缩短二维置信域的投影且控制误判。",
      "alternative": "曲率和分支交叉消耗全部可得精度，未校准的 RMI 宽度优势主要来自欠覆盖。",
      "prediction": "Sagan 提议的联合校准在 26° P-ADO 的正则情形有望比二维投影缩短 10% 以上，L006 仍不可判 E2。",
      "falsifier": "整组覆盖低于名义值或可辨识例中没有稳定的宽度收益。",
      "minimum_check": "固定 68.27% 工作覆盖，开发可逐点验证的联合分支接受域，完整比较中心、端点、占优与独立重复样本。",
      "null_value": "即使无法同时改善，量化误差棒、覆盖及物理辨识度的代价。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "误差分配",
        "observable": "中心、上下误差、整组覆盖、定号与跨占优",
        "method": "有限样本似然检验反演",
        "task": "statistics",
        "value": "discriminate",
        "cost": 2,
        "requires": [
          "ado",
          "dco",
          "dcoJ",
          "lm",
          "dcoT",
          "adoB",
          "dcoB",
          "pdg",
          "refs",
          "ss09",
          "fc",
          "oldLR",
          "oldB"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      }
    },
    {
      "id": "H3",
      "claim": "宽区间和混合比多重解可以分别受全顺排边界外伸与弱取向响应收缩控制。",
      "alternative": "角度重参数化或有限扫描端点即可解释两者。",
      "prediction": "固定 s 轨迹可伸出全顺排曲线，C039 的一个弱取向截面足以落入单位圆内。",
      "falsifier": "逐方向、逐前提核验后 P=0 截面没有越界见证，或者指定弱取向整轨超出单位圆。",
      "minimum_check": "核对全顺排及弱取向极限、多个上限、固定截面极值和共用高斯误差律下的不可辨识界。",
      "null_value": "约束能从边界和无噪声中心推广的物理解释。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "弱取向收缩",
        "observable": "极限曲线、竞争分支距离和占优上界",
        "method": "截面极值与近邻功效",
        "task": "model",
        "value": "discriminate",
        "cost": 3,
        "requires": [
          "mp",
          "ado",
          "dco",
          "lm",
          "dcoT",
          "pdg"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      }
    },
    {
      "id": "H4",
      "claim": "单点失效时同线增加一个可测角比能消除部分跨占优解，同时保留弱取向下的根本精度限制。",
      "alternative": "增益来自重复计入 P 或忽略误差、效率和有限计数。",
      "prediction": "Hypatia 给出的 O09 在 26° 的附加量可区分点对，C039 对所有两角比组合仍存在纯 M1 近邻。",
      "falsifier": "保留共同 P 并重优化所有取向后，阳性对照无增益或阴性对照消失。",
      "minimum_check": "在单点不足的设计中，以最多三个极角合并两个常规角比；比较共享分母及计数惩罚，读原实验可行性。",
      "null_value": "给出无需增加第三角组和需要实际计数证据的边界。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "计数与角组",
        "observable": "同一条线的 P、两角比、区分力",
        "method": "条件残差与分支重拟合",
        "task": "data",
        "value": "discriminate",
        "cost": 4,
        "requires": [
          "ado",
          "dco",
          "lm",
          "dcoT",
          "mp",
          "pdg"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      }
    },
    {
      "id": "H5",
      "claim": "联合反演中多个均值格的投影会重复保留相同根组，可在原数据法则下回收部分过覆盖。",
      "alternative": "联合带已接近可用极限，再删会低于逐态覆盖或造成大量破碎区间。",
      "prediction": "按观测格统一校准的局部似然阈值能保住全部根并缩短平均角长，效果由独立新观测检查。",
      "falsifier": "有漏根、整组概率下界不足或离网角长无改善。",
      "minimum_check": "按固定相对似然层剔除投影冗余，每层所有并列项共同检验，回读每个均值格并用新种子验证。",
      "null_value": "量化重复投影的代价，失败时沿用主法。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "联合区间投影冗余",
        "observable": "同均值全根覆盖与区间宽度",
        "method": "角箱置信集合的共同覆盖校准",
        "task": "statistics",
        "value": "discriminate",
        "cost": 1,
        "requires": [
          "alg",
          "lm",
          "follow",
          "idset",
          "ado",
          "dco"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H2"
    },
    {
      "id": "H6",
      "claim": "观测误差相关性会改变既有统计解释，可以对有界相关统一校准。",
      "alternative": "误差相关对最差覆盖无影响，或保护相关代价吞没区间宽度收益。",
      "prediction": "未知相关的反例在扩充误差族后可恢复覆盖，部分定号或占优判断会变为未定。",
      "falsifier": "给出有界族内漏盖反例，或反例无法复现。",
      "minimum_check": "检验协方差压力样本，构造固定相关范围的保护版本，独立验算四角概率与格间误差。",
      "null_value": "给出可用的误差模型条件与缺测时的保守处理。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "相关误差",
        "observable": "共同误差下的全根概率",
        "method": "观测分布族检验反演",
        "task": "statistics",
        "value": "discriminate",
        "cost": 2,
        "requires": [
          "alg",
          "pdg",
          "lm",
          "refs",
          "ado",
          "dco"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H2"
    },
    {
      "id": "H7",
      "claim": "额外角比的实际用途取决于有效探测权、门序与共同误差。",
      "alternative": "代理角组和统计假设都不影响判定。",
      "prediction": "82Kr 的 362.4 keV 留一角能够解释另一读数但占优决定敏感；135Pr 的环权变化可能改变区间。",
      "falsifier": "所有已核输入允许的响应给出相同分支结论并满足精度。",
      "minimum_check": "回查原文 P 与角比各自门条件、实测上下误差。用 82Kr 实测作名义预测检验，以 135Pr 检查合环响应与非对称不确定度。",
      "null_value": "明确只凭两项读数的实测迁移边界和所缺增量。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "真实谱仪门及权重",
        "observable": "P 与常规角比实测",
        "method": "逐线条件回代与留角",
        "task": "data",
        "value": "discriminate",
        "cost": 3,
        "requires": [
          "pr",
          "prSI",
          "kr",
          "ea",
          "ed",
          "audit",
          "lm",
          "alg"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H4"
    },
    {
      "id": "H8",
      "claim": "当实测中心落到可达域外时，补入全局最近点和相容区间能避免误报唯一的精确反演。",
      "alternative": "局部求根失败或扫描边界可能产生伪中心和错误选支。",
      "prediction": "在离网、近折叠、像外和边界输入仍可解释中心来源，保留全部区间。",
      "falsifier": "可行更优解与已报中心的距离差超界，漏掉同点根或读数无法复现。",
      "minimum_check": "交付单点入口，测试额外噪声流与边界，明确集合、峰及约束极小点的区别。",
      "null_value": "给出实用方法适用范围及可核查计算入口。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "像外拟合",
        "observable": "单条线的有符号中心和上下端点",
        "method": "有界连续优化和实测接口回放",
        "task": "model",
        "value": "discriminate",
        "cost": 4,
        "requires": [
          "lm",
          "alg",
          "geom",
          "ado",
          "dco"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H1"
    },
    {
      "id": "H9",
      "claim": "改变观测噪声分布会改变近邻排序，但无法解除相同均值在相同条件计数律下的跨占优重合。",
      "alternative": "高斯形状是导致多支和宽区间的主要原因。",
      "prediction": "在给定等效率、无本底及冻结条件总数下，精确重合仍重合，非线性比值的局部差异在远离峰时变大。",
      "falsifier": "固定同一个观测响应和总数条件仍给两等均值不同的似然，或近邻边界比较出现广泛翻转。",
      "minimum_check": "保留实测条件之外的范围说明，仅以合成中心匹配局部曲率的两个条件二项分布比较最小预期偏差和原高斯，检验 55 个同点对照。",
      "null_value": "给出统计变化可影响和不能影响的部分。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "测量分布形状",
        "observable": "计数近似与竞争解距离",
        "method": "期望条件二项对数似然",
        "task": "statistics",
        "value": "discriminate",
        "cost": 5,
        "requires": [
          "count",
          "clt",
          "cowan",
          "geom",
          "ado",
          "dco",
          "lm"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H6"
    },
    {
      "id": "H10",
      "claim": "面向 E2 判据的单侧似然检验可补足双侧区间的灵敏度，给出包含误判概率的独立读数。",
      "alternative": "增益依赖事后选方向、空集或错误地把小角长当作占优。",
      "prediction": "预先检验所有 |δ|≤1 的最不利高斯联合误判，在高取向的若干例仍可区分；L006 必不可高置信拒绝。",
      "falsifier": "在名义空假设存在超标或确切同点下拒绝；未对全部取向作一致保护。",
      "minimum_check": "固定检验方向，以所有对侧角箱的观测格离散距离作排序，最大化全域误报率，核查功效和与区间判定的差别。",
      "null_value": "指明哪些 E2 判断能支持、哪些只能作候选，保持原区间为主输出。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "定向物理检验",
        "observable": "E2 占优误报与功效",
        "method": "复合假设检验",
        "task": "statistics",
        "value": "discriminate",
        "cost": 6,
        "requires": [
          "geom",
          "lm",
          "ado",
          "dco",
          "pdg",
          "refs",
          "idset"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H3"
    },
    {
      "id": "H11",
      "claim": "相同布居的纯拉伸 E2 参考线仅需已有两角就能为单点不足处提供信息。",
      "alternative": "同源性、取向不一致或统计不足会抹去优势，已知取向也未必解除异侧竞争。",
      "prediction": "在部分跨侧重合中重拟合后可排除对侧，也存在即使已知取向仍不充分的样本。",
      "falsifier": "现实精度所有增益都消失，或额外约束相当于重复使用相同 P。",
      "minimum_check": "先核 Kr 表 II 的同能级数据，再比较两角下单臂、同源参考角比与已知宽度极限。仅按名义吻合判断可行性，核选门与相关性。",
      "null_value": "报告参考线适用边界和不能通过加测解决的案例。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3",
          "Kerr MSc 1973 印刷页 24、27",
          "Rahaman 2026 Table II"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "同初态取向约束",
        "observable": "已知纯 E2 参考线的普通角比",
        "method": "附加参考角比联合反演",
        "task": "model",
        "value": "discriminate",
        "cost": 8,
        "requires": [
          "calref",
          "kerr",
          "kr",
          "lm",
          "ado",
          "dco",
          "geom",
          "arm",
          "angleRef"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H4"
    },
    {
      "id": "H12",
      "claim": "去除单一高斯布居约束，即使仍要求轴对称且随 |m| 递减，也可能出现新跨占优同点。",
      "alternative": "旧跨侧现象均由取向范围或测量噪声决定。",
      "prediction": "在完整参数域与固定观测下能给出至少一个高斯布居以外的同点异侧见证。",
      "falsifier": "满足非负和递减条件的集合在全部样本不增添异侧同点。",
      "minimum_check": "对 240 个中心检验均匀磁子态前缀的凸包可行性，与已扩域高斯结果比较；回代实际布居见证。",
      "null_value": "区分模型限定的可识别性与仅由观测量带来的辨别力。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3",
          "multipolelm-physical-response-20261227 PR10"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "布居形状约束",
        "observable": "不依赖实测张量的对侧相容性",
        "method": "非负线性约束的反演",
        "task": "model",
        "value": "discriminate",
        "cost": 9,
        "requires": [
          "shape",
          "ado",
          "dco",
          "lm",
          "geom",
          "mp",
          "referenceID"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H3"
    },
    {
      "id": "H13",
      "claim": "积分测度或隐含的取向截止会改变推断的相对权重，即使精确中心集固定。",
      "alternative": "似然的坐标变换已唯一规定了分支相对概率。",
      "prediction": "部分输入的 E2 质量在两种归一化之间越过一半，且平坦 s 先验无界时不正规。",
      "falsifier": "所有权重对约定都相同，或在相同数据下平坦 s 尾积分可收敛。",
      "minimum_check": "按预设的四种测度和上限在全部固定中心作积分，另查正则根局部极限，明确剖面与权重的来源。",
      "null_value": "给出不存在参数无关分支概率的具体例子与量级，限制其物理解释。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3",
          "pado-single-point-20261202-source PS26-3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "积分测度",
        "observable": "相同观测下的 E2 质量与同点支权",
        "method": "归一化与小误差分支权重",
        "task": "statistics",
        "value": "discriminate",
        "cost": 7,
        "requires": [
          "measure",
          "ado",
          "dco",
          "lm",
          "oldPDM",
          "geom",
          "pdg"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H9"
    },
    {
      "id": "H14",
      "claim": "在整组覆盖的似然排序中同时顾及占优边界，可以避免把方向检验强行附加到主区间。",
      "alternative": "增益以误判、显著加宽或失去原有符号信息为代价。",
      "prediction": "至少一些原来区间跨界的 E2 注入可由完整集合证明，误判率和总长度需同时量化。",
      "falsifier": "预定方向无增益，或连续域误报超过界。",
      "minimum_check": "对每一真均值格把对侧复合似然差加入排序，重新校准后查位图整组覆盖、刻度稳定性和全新的离网工作特性。",
      "null_value": "明确将占优目标与中心和误差同时优化的代价。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "定向物理检验",
        "observable": "完整集合角长、占优和误判",
        "method": "含占优边界的联合似然排序",
        "task": "statistics",
        "value": "discriminate",
        "cost": 10,
        "requires": [
          "aim",
          "alg",
          "e2",
          "geom",
          "lm",
          "ado",
          "dco",
          "tar"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H10"
    },
    {
      "id": "H15",
      "claim": "仅用单线 P、混合线角比和同初态纯 E2 角比，可以把任意轴对称布居对 ADO 的影响消至一个低次方程。",
      "alternative": "消元含非物理根、额外投影秩或退化，不能自动指认混合比；实测同门取向不一致。",
      "prediction": "P-ADO 三个约束有至多四次的必要条件；普通上游 P-DCO 可能含高阶而失效。",
      "falsifier": "与非负布居连续反演发生真实矛盾，或依赖未测统计张量。",
      "minimum_check": "查实际角矩阵秩、独立求根与布居可行性；复查 82Kr 同初态读数、等强点和各向同性。",
      "null_value": "界定哪一种角比可以在同样的角组数下约束取向，哪些条件下仍只给集合。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "same initial state polarization alignment independent mixing ratios angular distribution pure E2 reference",
          "同初态 纯 E2 普通角比 混合比 取向消元"
        ],
        "closest_work": [
          "Kerr MSc 1973 pp.24,27",
          "Yamazaki 1967 Eqs.1–11",
          "Taras 1971",
          "multipoleLM 0.1.0 H12"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "同初态取向约束",
        "observable": "额外普通参考角比",
        "method": "有限秩消元和布居可行性",
        "task": "model",
        "value": "discriminate",
        "cost": 11,
        "requires": [
          "rankobs",
          "support",
          "window",
          "kerr",
          "matched",
          "lm",
          "ado",
          "dco",
          "yam",
          "taras",
          "droste",
          "starosta",
          "kr",
          "krSI",
          "peaktest"
        ],
        "assumptions": [
          "两角组单线 P、混合角比、同初态纯 E2 角比",
          "点角，副级联接受度与供给相同",
          "放宽高斯布居，保留发射相位",
          "逐根核对布居非负性"
        ]
      },
      "parent": "H12"
    },
    {
      "id": "H16",
      "claim": "仅能判 E2 占优时，有符号幅度精度和电四极份额精度可以相差很大。",
      "alternative": "误差全来自混合角在纯 E2 接缝两侧的显示方式。",
      "prediction": "精确别名提供与估计量形式无关的选支上限；±5、±10 近邻有严格精度限制，圆周和有号坐标的风险数量级不同。",
      "falsifier": "在同分布点对恢复同时唯一识别，或近邻量化与原始回放证据矛盾。",
      "minimum_check": "固定观测误差，比较同幅反号、同号 5 和 10 的受限最邻点，核对绝对损失下界与已有 7680 次回放的两种角误差。",
      "null_value": "量化可报道的物理量，给出单一中心在何种精度下原则上无法普遍识别。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3",
          "PAP-2, pado-precision-20261203",
          "DC-1 pado-coupled-20261216"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "中心识别精度",
        "observable": "有符号幅比和光子份额",
        "method": "同分布多点与高斯近邻损失界",
        "task": "statistics",
        "value": "discriminate",
        "cost": 12,
        "requires": [
          "precision",
          "centerrep",
          "pap",
          "dc1",
          "ado",
          "dco",
          "lm",
          "geom"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H8"
    },
    {
      "id": "H17",
      "claim": "所有历史全域最高峰命中注入，可能依赖注入取向恰在原网格上。",
      "alternative": "最高峰与注入一致在网格平移下仍稳定，来自响应本身。",
      "prediction": "相同观测下平移半步取向网格即可改变部分最佳离散解与占优侧别。",
      "falsifier": "保持历史步长和域边缘后所有最高峰均停留在同一精确根附近。",
      "minimum_check": "复用旧全域表，仅对有多根的点比较固定平移的最大值。每设计抽一个原网格点核查，不重算整批 RMI 区间。",
      "null_value": "把中心命中与网格位置偏好分开，为已有虚拟注入验证补充数值条件。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3",
          "pado-45-injection-20261226",
          "dco-rmi-injection-20261225"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "网格对齐",
        "observable": "离散极大值的分支与侧别",
        "method": "离散最优点的全域包围与平移",
        "task": "statistics",
        "value": "discriminate",
        "cost": 4,
        "requires": [
          "ado",
          "dco",
          "lm",
          "lattice",
          "allroots",
          "original",
          "fixed"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H1"
    },
    {
      "id": "H18",
      "claim": "扩域中全顺排、纯 E2 与各向同性属于闭域极限，浮点正算后仅枚举内部根可能给出虚假的有限精度。",
      "alternative": "所有这些边界都能由已有内部公共根或最近点自动识别。",
      "prediction": "把闭域极限逐边回代并单列舍入见证可发现若干内部求解未明示的分支，同时 240 个原输入无变化。",
      "falsifier": "回代不满足给定误差限，或额外检测改动任何原域结论。",
      "minimum_check": "核对 12 种几何的全顺排、纯 E2、等强和各向同性测试，保留闭域数值见证及内部根；重放原 240 例和原 CLI 回归。",
      "null_value": "说明极限处的分支和舍入解释。",
      "novelty": {
        "status": "bounded-search",
        "limits": "仅核查项目原件、公开方法与所列反例，未作穷尽检索或首创判断",
        "queries": [
          "P-ADO P-DCO 似然 取向 双根",
          "constrained inverse problems Neyman confidence nuisance parameters"
        ],
        "closest_work": [
          "pado-composite-belt-20261212",
          "pado-lr-20261216",
          "Punzi 2005",
          "Batlle et al. arXiv:2310.02461v3"
        ],
        "searched_at": "2026-12-29"
      },
      "route": {
        "context": "20261229 计划，multipoleLM 0.1.0，5 或 11/2 降一，E2/M1 发射相位，P90 与单一角比，上游 E2 时首态归一，点角及方位平均，原误差",
        "mechanism": "像外拟合",
        "observable": "扩域中心与极限见证",
        "method": "闭域边缘代数排查",
        "task": "model",
        "value": "discriminate",
        "cost": 3,
        "requires": [
          "h8bin",
          "proofext",
          "check4",
          "lm",
          "fixed"
        ],
        "assumptions": [
          "单线偏振",
          "名义轴对称高斯布居",
          "分支全保留",
          "P-ADO 与 P-DCO 角比误差分别 0.05 与 0.10"
        ]
      },
      "parent": "H8"
    }
  ],
  "cycles": [
    {
      "id": "plan-H1",
      "hypothesis_id": "H1",
      "action": {
        "state": "planned",
        "description": "先以观测和几何枚举全部连续等优中心并回代，再接真值、旧分支和新 45°/90° 输入。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "先以观测和几何枚举全部连续等优中心并回代，再接真值、旧分支和新 45°/90° 输入。"
    },
    {
      "id": "plan-H2",
      "hypothesis_id": "H2",
      "action": {
        "state": "planned",
        "description": "固定 68.27% 工作覆盖，开发可逐点验证的联合分支接受域，完整比较中心、端点、占优与独立重复样本。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "固定 68.27% 工作覆盖，开发可逐点验证的联合分支接受域，完整比较中心、端点、占优与独立重复样本。"
    },
    {
      "id": "plan-H3",
      "hypothesis_id": "H3",
      "action": {
        "state": "planned",
        "description": "核对全顺排及弱取向极限、多个上限、固定截面极值和共用高斯误差律下的不可辨识界。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "核对全顺排及弱取向极限、多个上限、固定截面极值和共用高斯误差律下的不可辨识界。"
    },
    {
      "id": "plan-H4",
      "hypothesis_id": "H4",
      "action": {
        "state": "planned",
        "description": "在单点不足的设计中，以最多三个极角合并两个常规角比；比较共享分母及计数惩罚，读原实验可行性。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "在单点不足的设计中，以最多三个极角合并两个常规角比；比较共享分母及计数惩罚，读原实验可行性。"
    },
    {
      "id": "R1",
      "hypothesis_id": "H1",
      "evidence": [
        {
          "source_id": "p-dco-lm-injection-20261229-source",
          "locator": "observations.csv L006/L031 与 jobs.json，results/roots.csv 170–171、211–214",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        },
        {
          "source_id": "pado-45-injection-20261226-source",
          "locator": "verification.csv 120 行和旧 branches.csv，results/centers.csv、control.json 实际域",
          "lineage": "Upload-20261226",
          "kind": "model-result"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "对已存双精度通道作整数消元，6j/9j 及 17 方位回代 372 根；首态、符号、几何和布居相同，验证算法而非实验。"
      },
      "belief_revision": "旧单一网格峰不足以代表全部等优中心。实际支持域 366 根；一至四根 122/111/6/1，55 例跨占优。L031 把原二对一问题扩展为四对一。已核 ADO 实际端点 −88.99 至 +88.98，域内根数未变。",
      "next_action": "按完整根组校准区间，压力检验 L031 与 A048 的小扰动，比较覆盖与角长。",
      "validation": {
        "input_sha256": "e7e57594bef8b1e1aafc975decb1dc6cd24ea0fa1004dd4adc944344cdda5885",
        "evaluator_sha256": "a5404db1064a1b7d0cfef0f951dcdbec9df88031c3b264b41d1648e178171544",
        "baseline_evaluator_sha256": "a5404db1064a1b7d0cfef0f951dcdbec9df88031c3b264b41d1648e178171544",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c0e0-f644-7b50-9a42-9a6a8420803a",
          "locator": "roots.csv 211–214；roots.py；对照 LM 重耦合公式",
          "finding": "另用 Sylvester 隔离及 L031 非消元检查，四根均为正强度；等强点须保留浮点容差。",
          "next_check": "用未参与设计的观测检验区间",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c0e0-fb4e-70e2-8487-27da00aa56a1",
          "locator": "control.json；perturbations.csv；旧 C029/C039",
          "finding": "匹配编号不可用行序；同点根数不等于相容段数，L031 的 P 减 0.002 只剩两支。",
          "next_check": "加入含噪样本及无精确根观测",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "先以观测和几何枚举全部连续等优中心并回代，再接真值、旧分支和新 45°/90° 输入。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/root_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "d8182241c7d0c6fc6b265058b19b28b2a90a16c2bb9b3486e7993e6aea6c7408",
      "input_ids": [
        "ado",
        "adoB",
        "dco",
        "dcoB",
        "dcoJ",
        "dcoT",
        "lm",
        "mp"
      ],
      "input_hashes": [
        "2cb2f0aeed7e6dca8d0a028869ae64bb72a53ecf08ecaf88fb9f4409024132d3",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "476de375bf261bf00b18f50715bad9c6231e796997c47921446cf4c38e6ca2ac",
        "992e70d1406bb21bbf399bb54bf92794cb7c7c7c829a89439fa5ddc9f52704d8",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "e2c110481d639a8002463cf54de47449a841e2bf70df7597f61e46a7313131b9",
        "f1ab802bec55d2af08d38c07ebd027728ecfb78a1ba12d275b5b9f72a359acb2",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 1,
      "run_id": "pd-lm-20261229-roots"
    },
    {
      "id": "R2",
      "hypothesis_id": "H2",
      "evidence": [
        {
          "source_id": "p-dco-lm-injection-20261229-source",
          "locator": "results/proof_belts.csv、proof_refined.csv；联合校准 154300 和 608019 个均值格",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        },
        {
          "source_id": "pado-45-injection-20261226-source",
          "locator": "results/summary_belts.csv、confirmation.csv、repeats.csv；protocol.json",
          "lineage": "两套确定中心；另取 768 个离网设计与新随机流",
          "kind": "model-result"
        },
        {
          "source_id": "pado-lr-20261216-source",
          "locator": "原报告 §固定临界值，今次 rmi_coverage_bounds.csv 与 weak_coverage_bounds.csv",
          "lineage": "同响应下不同取向域，独立高斯假设",
          "kind": "task-inference"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "观测格的四角积分与插值界，独立以有理正态积分下界回读位图；验证双精度几何实现。768 新设计同一物理响应，非独立实测。"
      },
      "belief_revision": "联合根的置信集合可校准。26° ADO 40 点相对同格圆盘的平均角长缩短 21.66%。768 新均值的全根覆盖积分最低 71.97%，预定主法平均 79.34%，但比旧 RMI 宽，P-DCO 确定中心 E2 占优判定仍为 0/48。已纠正 s 接近 2 时浮点比较漏根。",
      "next_action": "查极限、分支距离和方法无关的判断上界。检验在整组覆盖约束下扣除投影重叠造成的冗余，避免按数据挑最短。",
      "validation": {
        "input_sha256": "75489872c30d9eb7a46190dff46a30d048c1b914115ebc079b8e42acc8bfc03b",
        "evaluator_sha256": "f9ca20ff76b5de631793dfb9d7f7baa68e6c2bd4673325b2962ae7d65183e81c",
        "baseline_evaluator_sha256": "f9ca20ff76b5de631793dfb9d7f7baa68e6c2bd4673325b2962ae7d65183e81c",
        "scope": "independent-check",
        "development_ids": [
          "ADO120",
          "DCO120",
          "H1-roots"
        ],
        "confirmation_ids": [
          "LHS-7292601-768",
          "normal-stream-7292601-4096"
        ],
        "confirmation_used_for_selection": false,
        "independence_basis": "protocol.json 事先规定分层离网参数、读数噪声种子和权重，未用这些点调参。验证是新参数与噪声流的数值检验，工作物理与高斯模型同源。"
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c0eb-c78f-77c1-86f3-245ce6df2a86",
          "locator": "belt.py、calibrate.cpp、boundary_sentinel.csv",
          "finding": "复核 17442576 个微块和位图，s 边界转浮点丢根反例已用 t 高精度界修正。",
          "next_check": "验证扩域、临界读数与分辨率",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c0ec-7288-7e01-9841-b3b8e09dd9e7",
          "locator": "stress_belts.csv、proof_belts.csv、proof_unrestricted.csv",
          "finding": "四角概率支持联合校准，V07-1-17 数据后择短使覆盖降为 65.81%，A060 报 E2 后覆盖只有 49.27%。",
          "next_check": "比较相同覆盖约束下的宽度与错误判别，标注相关应力。",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "固定 68.27% 工作覆盖，开发可逐点验证的联合分支接受域，完整比较中心、端点、占优与独立重复样本。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/belt_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
      "input_ids": [
        "ado",
        "adoB",
        "dco",
        "dcoB",
        "dcoJ",
        "dcoT",
        "fc",
        "lm",
        "oldB",
        "oldLR",
        "pdg",
        "refs",
        "ss09"
      ],
      "input_hashes": [
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "476de375bf261bf00b18f50715bad9c6231e796997c47921446cf4c38e6ca2ac",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "7ef125cccad023545f570b22c13d824bc7565d603b0ee21777edde989adba9c3",
        "8dc05c9a8475e3e89f5c3768d506bcbf0565e99e0ffc2ad3e69c76d81e6f4d17",
        "926d17b7592f920737ad6c73e55ad219457804f080d7f96b16590859ab45b21b",
        "992e70d1406bb21bbf399bb54bf92794cb7c7c7c829a89439fa5ddc9f52704d8",
        "b0ce2eb4601d9a1fa73a25141e356a700c10698082d22f2741aee0cb0ba56f81",
        "be73bc5d702935aec2135ec5bb00be6a7113b9a17f2bed2b7753ad1ff9c42007",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "e2c110481d639a8002463cf54de47449a841e2bf70df7597f61e46a7313131b9",
        "f1ab802bec55d2af08d38c07ebd027728ecfb78a1ba12d275b5b9f72a359acb2",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 2,
      "run_id": "pd-lm-20261229-belt"
    },
    {
      "id": "R3",
      "hypothesis_id": "H3",
      "evidence": [
        {
          "source_id": "pado-multipara-20261227-source",
          "locator": "results/limits.csv、envelope.csv 与 exterior_arcs.csv，全顺排 P=0 充分检查及全弧复核",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        },
        {
          "source_id": "p-dco-lm-injection-20261229-source",
          "locator": "results/opposition.csv L006,L031,L102,L021；geometry_audit.json；envelope_audit.json",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "192 个非等强竞争点以重耦合独立回代，距离最大差 7.0e-15。整数多项式整圆判号；全弧分段内 3042 个点与直接极化方程核对。功效界限于共同协方差。"
      },
      "belief_revision": "全顺排并非普遍外包，P=0 只给充分见证。L102 反例触发八次多项式全轨检验。上限单条轨迹足以容纳全混合比的有 ADO 4 和 DCO 8 例，扩至各向同性极限为7与10。DCO 的48个 E2 真态中25个跨占优同点，47个有竞争点把正确 E2 判定的重复功效上界限制在 68.27% 以下。",
      "next_action": "严格限制最多三个角组，联合角比只计一次 P，重拟合对侧整支并测试计数与相关敏感性。",
      "validation": {
        "input_sha256": "e7e57594bef8b1e1aafc975decb1dc6cd24ea0fa1004dd4adc944344cdda5885",
        "evaluator_sha256": "5057d25f6d19a5618b1786045decb96ced4e6c60f217e7fd2e864fc8425d4be7",
        "baseline_evaluator_sha256": "5057d25f6d19a5618b1786045decb96ced4e6c60f217e7fd2e864fc8425d4be7",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c0ff-f474-7523-b220-1616a347f7bf",
          "locator": "geometry.py、limits.csv 第64行、opposition.csv L006",
          "finding": "独立磁子态求和核对 240 个 H 值，复得 4/8 个整轨见证；L031 暴露 P=0 漏检。",
          "next_check": "全弧消元与实物接受度",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c0ff-fa20-79a3-8dae-35e5923ade2e",
          "locator": "opposition.csv L014 与 L021，separation.py、L102 角比",
          "finding": "47/48 通过。改变协方差结论改变；L102 的 R 超出全顺排最大值。",
          "next_check": "复核相关假设、全角包络及第三角组",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "核对全顺排及弱取向极限、多个上限、固定截面极值和共用高斯误差律下的不可辨识界。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/envelope_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "5907cb115cefb89f3e4aa01c2787711aaaae123bf87b7ef483ebbc09ecd6dc74",
      "input_ids": [
        "ado",
        "dco",
        "dcoT",
        "lm",
        "mp",
        "pdg"
      ],
      "input_hashes": [
        "2cb2f0aeed7e6dca8d0a028869ae64bb72a53ecf08ecaf88fb9f4409024132d3",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "476de375bf261bf00b18f50715bad9c6231e796997c47921446cf4c38e6ca2ac",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 3,
      "run_id": "pd-lm-20261229-geometry"
    },
    {
      "id": "R4",
      "hypothesis_id": "H4",
      "evidence": [
        {
          "source_id": "p-dco-lm-injection-20261229-source",
          "locator": "arms.csv 522、542 行；arm_controls.csv 6 行，L006+L101",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        },
        {
          "source_id": "pado-45-injection-20261226-source",
          "locator": "arms.csv 85、105、125、145 行；arm_covariance.csv，A065+A107",
          "lineage": "Upload-20261226",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "只计一次 P，共同 s 全局重拟合。576 个非等强对手以 6j/9j 复算，距离最大差 1.45e−14。另核 96 项不等的分母贡献，计数假设待核。"
      },
      "belief_revision": "条件 68.27% 高斯球对侧排除，在含 26° 的双 ADO 下从 6/16 到 8/16，新增两例本已是单根。DCO 任意组合均为 0/16，L006+L101 重拟合后距离仅 0.185。增益需与最佳单臂比较。",
      "next_action": "以实际 82Kr 读数检查留一角、协方差和门响应；在不改变观测条件下继续减少置信带的投影冗余。",
      "validation": {
        "input_sha256": "3c36048b3ba28b63e9481db540aba497b945eccfd665f66d5846dcce7d7ae5e0",
        "evaluator_sha256": "dc96938353a5e75b10b43e658c1150ac779da36acc9f7f36ff4004c985e602e9",
        "baseline_evaluator_sha256": "dc96938353a5e75b10b43e658c1150ac779da36acc9f7f36ff4004c985e602e9",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c10c-6b25-7f70-acf0-cea40a9f1f60",
          "locator": "arm_audit.json；arm_covariance_audit.json",
          "finding": "先前共同分母的等绝对方差仅为压力模型，需核实真实分母贡献。另取同一相对分母误差后 96 项判据不变。",
          "next_check": "保留关联模型假设、实测原始计数待核。",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c10c-6f7c-7a41-9a76-875d1813ecb4",
          "locator": "Rahaman 2026 表 II；Lv 2022 图 2 及补件；angle_audit.csv 63-64",
          "finding": "名义 584 门存疑，两个角比的联合推断对很小相关性敏感。135Pr 合环角比不能拆成两次测量。",
          "next_check": "逐一留角验证和几何权重压力检验",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "在单点不足的设计中，以最多三个极角合并两个常规角比；比较共享分母及计数惩罚，读原实验可行性。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/arm_covariance_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "af390b68da442d045e9583d30db46e125dc29cdb6dfc2d316ad0a59a6554c076",
      "input_ids": [
        "ado",
        "dco",
        "dcoT",
        "lm",
        "mp",
        "pdg"
      ],
      "input_hashes": [
        "2cb2f0aeed7e6dca8d0a028869ae64bb72a53ecf08ecaf88fb9f4409024132d3",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "476de375bf261bf00b18f50715bad9c6231e796997c47921446cf4c38e6ca2ac",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 4,
      "run_id": "pd-lm-20261229-angles"
    },
    {
      "id": "plan-H5",
      "hypothesis_id": "H5",
      "action": {
        "state": "planned",
        "description": "按固定相对似然层剔除投影冗余，每层所有并列项共同检验，回读每个均值格并用新种子验证。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "按固定相对似然层剔除投影冗余，每层所有并列项共同检验，回读每个均值格并用新种子验证。"
    },
    {
      "id": "plan-H6",
      "hypothesis_id": "H6",
      "action": {
        "state": "planned",
        "description": "检验协方差压力样本，构造固定相关范围的保护版本，独立验算四角概率与格间误差。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "检验协方差压力样本，构造固定相关范围的保护版本，独立验算四角概率与格间误差。"
    },
    {
      "id": "plan-H7",
      "hypothesis_id": "H7",
      "action": {
        "state": "planned",
        "description": "回查原文 P 与角比各自门条件、实测上下误差。用 82Kr 实测作名义预测检验，以 135Pr 检查合环响应与非对称不确定度。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "回查原文 P 与角比各自门条件、实测上下误差。用 82Kr 实测作名义预测检验，以 135Pr 检查合环响应与非对称不确定度。"
    },
    {
      "id": "plan-H8",
      "hypothesis_id": "H8",
      "action": {
        "state": "planned",
        "description": "交付单点入口，测试额外噪声流与边界，明确集合、峰及约束极小点的区别。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "交付单点入口，测试额外噪声流与边界，明确集合、峰及约束极小点的区别。"
    },
    {
      "id": "R5",
      "hypothesis_id": "H5",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-heldout",
          "locator": "results/recovery_audit.json，confirmation_2.csv 与 pruning_stress.json；W08-1-11、W06-0-25、W09-1-18",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "12 张主分辨率与 3 张细格逐文件重读、整数概率审计，独立新 768 个均值格积分。数值方法交叉核对，共用响应。"
      },
      "belief_revision": "二次校准把新 768 点平均角长从 69.19° 收至 67.74°，但错误报 E2 从 1.30% 增至 2.00%。W08-1-11 出现小于等于 0.5° 的总长度时整组均漏，且极短事件对分辨率敏感。平局整体保护不能推出逐像素最优。保留主法。",
      "next_action": "检查真实相关误差及条件适用性，拒绝逐观测择短。",
      "validation": {
        "input_sha256": "a367cfe94df42afa3c46c7a517dc1be82c779569cb1310be65ad83856362317b",
        "evaluator_sha256": "5bd64f461fe148d765ed368b6a86a9003d0908435e39c64c3cd9aaa6847b4374",
        "baseline_evaluator_sha256": "5bd64f461fe148d765ed368b6a86a9003d0908435e39c64c3cd9aaa6847b4374",
        "scope": "independent-check",
        "development_ids": [
          "ADO120",
          "DCO120",
          "LHS-7292601-768"
        ],
        "confirmation_ids": [
          "LHS-7292602-768"
        ],
        "confirmation_used_for_selection": false,
        "independence_basis": "H5 使用新种子和新均值，二次表的排序与平局规则在观测前固定。相同的核响应模型。事后抽出的三项最坏例只用于诊断。"
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c118-ba70-7c01-9b12-cca9afbf6250",
          "locator": "results/compact/DCO_5_26.npz；reclaim.cpp",
          "finding": "平局合计保护有效，某个像素可单删不能推出全部同分事件都可删。",
          "next_check": "复核极窄区间与细格",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c118-be0e-7840-8857-e499e0cdc200",
          "locator": "results/confirmation_2.csv 1669 行，pruning_stress.json",
          "finding": "W08-1-11 极短概率 6.25%，条件全根覆盖为 0。W06-0-25 在相关 0.5 时只有 63.73%。",
          "next_check": "检验相关误差，避免采用数据后择短规则",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "按固定相对似然层剔除投影冗余，每层所有并列项共同检验，回读每个均值格并用新种子验证。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/pruning_stress.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "53495c6f737f10b26f2d1069ef89f01b4fd4510aa15bb6f7b552df3ebb9e449d",
      "input_ids": [
        "ado",
        "alg",
        "dco",
        "follow",
        "idset",
        "lm"
      ],
      "input_hashes": [
        "1260b826fea4b74a95760f612d07d7d23d8bf799ab476bde337afd7a302faa99",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
        "a367cfe94df42afa3c46c7a517dc1be82c779569cb1310be65ad83856362317b",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 1,
      "run_id": "pd-lm-20261229-recalibrate"
    },
    {
      "id": "R6",
      "hypothesis_id": "H6",
      "evidence": [
        {
          "source_id": "p-dco-lm-injection-20261229-source",
          "locator": "correlation_certificate.csv、rho_counterexamples.csv、copula_audit.json",
          "kind": "model-result",
          "lineage": "multipoleLM-0.1.0"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "连续相关族区间界，21 个节点四角概率由 Hermite 展开与条件正态积分交叉核对；复查最终位图，非完全有向浮点证明。"
      },
      "belief_revision": "固定边缘联合高斯且相关系数绝对值至多0.5时，节点并集保护恢复名义覆盖。DCO 5.5→4.5，26°例独立法误用可降至66.36%。即使零相关且两边缘均为正态，特殊依赖结构也会使保护表覆盖降至62.60%。仅知边缘时改用矩形。",
      "next_action": "有真实对称误差时比较三类假设的占优决定；非对称输入只作原误差的条件诊断。",
      "validation": {
        "input_sha256": "f704c94aeac7d0b9d9a2d90d1a4b1791a0fdf66c320571e3e3ab3dde6ed71696",
        "evaluator_sha256": "7e1f2f6b094bd2dd8cc9ec450e126ff895c054e9c94f10aa423f4990b98ce2d2",
        "baseline_evaluator_sha256": "7e1f2f6b094bd2dd8cc9ec450e126ff895c054e9c94f10aa423f4990b98ce2d2",
        "scope": "exploratory",
        "development_ids": [
          "ADO120",
          "DCO120",
          "LHS-7292601-768",
          "rho-screen"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c123-0aaa-7451-a00d-f05c39f68c49",
          "locator": "correlation_certificate.csv 第86行、copula.py",
          "finding": "最弱格独立复核一致。节点并集须取最大临界值；只知正态边缘和零相关不足以承诺联合正态。",
          "next_check": "明确位图与临界值字段语义",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c123-0dca-71b2-9b80-ceed81f11b08",
          "locator": "correlation_stress.csv、rho_counterexamples.csv 第20行",
          "finding": "区间内插值必需，相关边界之外及非高斯 copula 会失效。",
          "next_check": "原事件与有效协方差需单独核查",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "检验协方差压力样本，构造固定相关范围的保护版本，独立验算四角概率与格间误差。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/copula_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "b17d8faf68ed26cda771c5a76f9941958dbc29a44f19fb63c83c97deaa321efc",
      "input_ids": [
        "ado",
        "alg",
        "dco",
        "lm",
        "pdg",
        "refs"
      ],
      "input_hashes": [
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "b0ce2eb4601d9a1fa73a25141e356a700c10698082d22f2741aee0cb0ba56f81",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 2,
      "run_id": "pd-lm-20261229-correlated"
    },
    {
      "id": "plan-H9",
      "hypothesis_id": "H9",
      "action": {
        "state": "planned",
        "description": "保留实测条件之外的范围说明，仅以合成中心匹配局部曲率的两个条件二项分布比较最小预期偏差和原高斯，检验 55 个同点对照。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "保留实测条件之外的范围说明，仅以合成中心匹配局部曲率的两个条件二项分布比较最小预期偏差和原高斯，检验 55 个同点对照。"
    },
    {
      "id": "plan-H10",
      "hypothesis_id": "H10",
      "action": {
        "state": "planned",
        "description": "固定检验方向，以所有对侧角箱的观测格离散距离作排序，最大化全域误报率，核查功效和与区间判定的差别。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "固定检验方向，以所有对侧角箱的观测格离散距离作排序，最大化全域误报率，核查功效和与区间判定的差别。"
    },
    {
      "id": "R7",
      "hypothesis_id": "H7",
      "evidence": [
        {
          "source_id": "rahaman-2026-82kr-negative-parity-octupole",
          "locator": "PDF 2–5 式(1)–(5)及表 II，Kr 362.4、1399.8、1434.3；experiment_stress.csv",
          "lineage": "INGA-82Kr 2025/2026",
          "kind": "direct-report"
        },
        {
          "source_id": "lv-2022-evidence-against-wobbling-135pr",
          "locator": "主文表1及补件第1、4页，Pr_sensitivity.csv",
          "lineage": "JUROGAM-II",
          "kind": "direct-report"
        },
        {
          "source_id": "chakraborty-2020-multiphonon-longitudinal-wobbling-127xe",
          "locator": "表1、图3及补表1，experimental_lines.csv 483.4 keV",
          "lineage": "INGA-Xe",
          "kind": "direct-report"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "direct-source",
        "scope": "核原刊 P、R、角序、门及上下侧误差；名义几何采用多套条件响应。82Kr 584 keV 上游门是假设；Pr 有效组权和原始事件协方差未知。"
      },
      "belief_revision": "82Kr TW1 的 1399.8 和 1434.3、127Xe 483.4 在名义单点反演下均得到负中心和跨 −1 集合；Pr 747.3 环权和测量分布选择会改变判断。Kr 362.4 留一角预报近，但 0.1 的假设相关可使三维球判据翻转。",
      "next_action": "补强像外拟合和边界处理，明确实测模型的核验范围。",
      "validation": {
        "input_sha256": "a2db1275949ee97a11db3a71314fcac3a4030d0fe86d161c268f750409f4d9be",
        "evaluator_sha256": "c3967e08738c9b2eb02671650ac2b219d1d02b4d75faaf69e341108134975784",
        "baseline_evaluator_sha256": "c3967e08738c9b2eb02671650ac2b219d1d02b4d75faaf69e341108134975784",
        "scope": "exploratory",
        "development_ids": [
          "Kr26",
          "Pr22",
          "Xe20"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c131-c0a8-71a3-9138-ceb9f260142a",
          "locator": "原件 Kr26 表 II、Kr25 补件、Xe 图 3 与补表 1",
          "finding": "三条跨带线另以重耦合复核并检查 δ=−0.95 的可行见证，文献 δ 与观测同源。",
          "next_check": "核原始计数张量与实际门。",
          "exposure": "已读实测输入、方案和待核输出；另以原件复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "published-tables-P-and-R"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c131-c59d-76c0-939b-a3a791cdbeeb",
          "locator": "Pr_sensitivity.csv、experiment_audit.json",
          "finding": "Pr 747.3 权重 1:2 时无精确根，区间非空。Kr 140° 有无精确中心的远支。",
          "next_check": "检验无精确根情况下的受限极大似然，保留相容段。",
          "exposure": "已读实测输入、方案和待核输出；另以原件复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "published-tables-P-and-R"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "回查原文 P 与角比各自门条件、实测上下误差。用 82Kr 实测作名义预测检验，以 135Pr 检查合环响应与非对称不确定度。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/experiment_review.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "66393ca2bf3f43d7f9555e372ce555e95aea474e99d46b2ec2c168aa450ab8e5",
      "input_ids": [
        "alg",
        "audit",
        "ea",
        "ed",
        "kr",
        "lm",
        "pr",
        "prSI"
      ],
      "input_hashes": [
        "1aa638a2362d9ed1991f93fcf4c410706220a1c346e5de6cd45b3e0d06b2b0e9",
        "4b87c540bf9da5141fa88ef8f00859162cb08918d56a5da74726c7537df5e26b",
        "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
        "709adc76e7ed292213d29929f4f96971c563a02bc50e001d800b3f616abd8943",
        "a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906",
        "c25cf17ce10efb2d62fc27a665082df7bffeb30f0044726b2730754b035bf225",
        "f1b8f97ae2c13fa68c266938a53b22e3e50c78ed34822ddb785e3e0cbb2333b7",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 3,
      "run_id": "pd-lm-20261229-experiment"
    },
    {
      "id": "R8",
      "hypothesis_id": "H8",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-center",
          "locator": "center_refit/center_trial_audit.json、centers_conditional.csv；cli_examples.json 边界、无根、各向同性与误差入口",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "全部 7680 次重放和拟合目标误差界；逐一复查 93 个初版难点与命令接口。物理响应同源，像外只保证最优距离差，不能证明位置唯一。"
      },
      "belief_revision": "含噪时 3977 次单根、1907 次多根、1796 次只有约束最小残差。初版 84 次未能界定距离，加入方向支撑后全数达到 0.0001；四次空集保留。修复边界舍入、各向同性连续族与不同误差入口；单个中心无法概括全部结果。",
      "next_action": "用条件计数模型甄别高斯近似的影响，保留同点根组及像外警示。",
      "validation": {
        "input_sha256": "12dde5f416138b3bf201ddd61ac3beb7dcf49d5fd416219a318918d028b9ee97",
        "evaluator_sha256": "4b23c42470dc251d3a2716a487d840c8b390453a8bdccc682459994a1edcf19c",
        "baseline_evaluator_sha256": "4b23c42470dc251d3a2716a487d840c8b390453a8bdccc682459994a1edcf19c",
        "scope": "internal-recovery",
        "development_ids": [
          "fixed-240",
          "noise-7292603"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c140-01c3-7f43-9678-59c2a956f707",
          "locator": "estimate.py、cli_examples.json、center_refit",
          "finding": "各向同性极限可和有限根并存。对 t=1 恒等式和像外极限加入检测，保留不稳候选。",
          "next_check": "理想极限和恰好秩亏须单独解释",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c13f-fce3-7240-bc0e-350fc81cb4d1",
          "locator": "center_trials_summary.csv、centers_conditional.csv",
          "finding": "单候选要区分单个精确根和受限极值，实测误差不可套用旧表。",
          "next_check": "核协方差与选择后误判风险",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "交付单点入口，测试额外噪声流与边界，明确集合、峰及约束极小点的区别。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/cli_verification.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "a111107d9f164ed8c1c722f863bf9cbcdf8ff7889f79cdcb9ed7a9d5996c1acc",
      "input_ids": [
        "ado",
        "alg",
        "dco",
        "geom",
        "lm"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 4,
      "run_id": "pd-lm-20261229-single-CLI"
    },
    {
      "id": "R9",
      "hypothesis_id": "H9",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-counts",
          "locator": "count_audit.json、count_check.json、count_edges.json。Kr 原刊式 3–5 及表 II。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "三档假设响应，576 个竞争态以独立重耦合和十进制 KL 复核，差小于 1.7e−14。另作整数反例，全部 798532 对联合结果分别以分档高精度算法和直接求和复核。"
      },
      "belief_revision": "固定名义中心时，55 个跨占优同点仍重合。三档计数律均有 63/192 例在单位距离排除对侧，未翻转。边缘构造反例的二项尾概率 0.31815 和连续高斯盘决策不同。Kr 1434.3 的 a 增加 0.002 在两档格触发变化，属条件敏感性。",
      "next_action": "按预定方向校准 E2 复合检验。实测改判需原始计数、背景、效率及重复使用事件的协方差。",
      "validation": {
        "input_sha256": "cb4a60d9b192331ec29b4e453e7fb1ecc4b08dc0be5dbe8186bc2ba5a878ad7d",
        "evaluator_sha256": "029c74036f34e06614ff9442ef2084592f7a2fde6bc0b0aa24f0ee80a5253bd9",
        "baseline_evaluator_sha256": "029c74036f34e06614ff9442ef2084592f7a2fde6bc0b0aa24f0ee80a5253bd9",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c157-98da-7e63-866a-d23223a3320b",
          "locator": "count_likelihood.py、count_contrasts.csv 第 55 行",
          "finding": "曲率匹配，平局另列。A105 两误差同比增为 1.75 后单位判据会翻转。",
          "next_check": "区分期望损失与检验反演",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c157-9bd4-7782-a841-568781c871c0",
          "locator": "count_edges.json，Kr26 式 3–5",
          "finding": "A091 移动 0.0654 个标准误会翻转；整数例和校准微扰亦可翻转。",
          "next_check": "获取 1434.3 的峰窗、侧带与校准协方差",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "保留实测条件之外的范围说明，仅以合成中心匹配局部曲率的两个条件二项分布比较最小预期偏差和原高斯，检验 55 个同点对照。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/count_edges.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "de7210380fe849c027e970696d86437f07e6dec2b59289b00539efb7f6e8c4d5",
      "input_ids": [
        "ado",
        "clt",
        "count",
        "cowan",
        "dco",
        "geom",
        "lm"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "618783cfea3355b83423609bde70a4b085762353ffc4386cda2621de295df6dd",
        "a5b51117114b5dbd68a8d06f93d0223730c9fbcb2de84505e45b6500a3b741db",
        "cb4a60d9b192331ec29b4e453e7fb1ecc4b08dc0be5dbe8186bc2ba5a878ad7d",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 5,
      "run_id": "pd-lm-20261229-counts"
    },
    {
      "id": "R10",
      "hypothesis_id": "H10",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-target",
          "locator": "e2_calibration.csv、e2_audit.json、e2_check.csv、selection_audit.json、selection_limits.json。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "30 张表的 60 个校准，以有理上界核查格角和插值，另作 CDF 积分及物理零假设见证复核。两档最大上界 0.049997656 与 0.317221582。"
      },
      "belief_revision": "主格确定中心在 5% 下只有 A065，31.73% 下 ADO 14/48、DCO 4/48，但不能据此改判原完整区间。A075 在筛过 E2 后再次用 5% 检验条件误报 27.40%。订正将样本 null_max 当全域界的风险。",
      "next_action": "在整组校准内纳入占优边界，另查积分测度、取向形状和同初态角比。",
      "validation": {
        "input_sha256": "5c74b5778e5c3c0f3755f912dceda4323fea9fdbff456eb35ecab2c63b91fd6e",
        "evaluator_sha256": "a8994d1534bef2ee0396a18d3ad2ee9a85d67c46111067ba1170f53a3feaa4dd",
        "baseline_evaluator_sha256": "a8994d1534bef2ee0396a18d3ad2ee9a85d67c46111067ba1170f53a3feaa4dd",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c161-db7e-7bc1-9d4e-059f133125fc",
          "locator": "tail_bounds.py、e2_calibration.csv 及 selection_limits.json",
          "finding": "独立积分与校准相符。域外 s=3、相关 0.5、选网格会破坏原读数。",
          "next_check": "复核域外和共同误差",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c161-deba-7190-86f5-641a356a363e",
          "locator": "e2_nesting.csv、e2_selection.csv 与 Kr1434.3",
          "finding": "5% 拒绝区没有新增格；31.73% 拒绝与完整占优互不包含，有选择误判。",
          "next_check": "单列方向诊断及实际完整区间",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "固定检验方向，以所有对侧角箱的观测格离散距离作排序，最大化全域误报率，核查功效和与区间判定的差别。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/selection_limits.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "58f807e2857dde850a381d7d4c8c47299826ca7f391c03c33e623045ec7cc449",
      "input_ids": [
        "ado",
        "dco",
        "geom",
        "idset",
        "lm",
        "pdg",
        "refs"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "1260b826fea4b74a95760f612d07d7d23d8bf799ab476bde337afd7a302faa99",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "b0ce2eb4601d9a1fa73a25141e356a700c10698082d22f2741aee0cb0ba56f81",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 6,
      "run_id": "pd-lm-20261229-target-E2"
    },
    {
      "id": "plan-H11",
      "hypothesis_id": "H11",
      "action": {
        "state": "planned",
        "description": "先核 Kr 表 II 的同能级数据，再比较两角下单臂、同源参考角比与已知宽度极限。仅按名义吻合判断可行性，核选门与相关性。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "先核 Kr 表 II 的同能级数据，再比较两角下单臂、同源参考角比与已知宽度极限。仅按名义吻合判断可行性，核选门与相关性。"
    },
    {
      "id": "plan-H12",
      "hypothesis_id": "H12",
      "action": {
        "state": "planned",
        "description": "对 240 个中心检验均匀磁子态前缀的凸包可行性，与已扩域高斯结果比较；回代实际布居见证。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "对 240 个中心检验均匀磁子态前缀的凸包可行性，与已扩域高斯结果比较；回代实际布居见证。"
    },
    {
      "id": "plan-H13",
      "hypothesis_id": "H13",
      "action": {
        "state": "planned",
        "description": "按预设的四种测度和上限在全部固定中心作积分，另查正则根局部极限，明确剖面与权重的来源。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "按预设的四种测度和上限在全部固定中心作积分，另查正则根局部极限，明确剖面与权重的来源。"
    },
    {
      "id": "plan-H14",
      "hypothesis_id": "H14",
      "action": {
        "state": "planned",
        "description": "对每一真均值格把对侧复合似然差加入排序，重新校准后查位图整组覆盖、刻度稳定性和全新的离网工作特性。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "对每一真均值格把对侧复合似然差加入排序，重新校准后查位图整组覆盖、刻度稳定性和全新的离网工作特性。"
    },
    {
      "id": "R13",
      "hypothesis_id": "H13",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-measure",
          "locator": "measure_scope.json、measure_check.json、weight_compare.csv、local_by_cap.csv 及早期 measure_v1。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "366 个原域根用复步微分核验雅可比，另按幅比和对数宽度重积分 6 例；最大差 1.68e−6。修复 4 个扩域新增根的 48 条标签，重算全表积分逐值相同。"
      },
      "belief_revision": "同一似然改用四种测度，原域 130/240 的 E2 质量跨一半，其中 62 个单根。均匀 x 与均匀 δ 就有 85 例。平坦 s 或 log s 扩到无穷不正规。雅可比面积按原像重计，A072 积分 9.679574 超过 2π。",
      "next_action": "转向两角组可实测的同初态参考线和布居形状检验，不把积分质量当分支真概率或区间覆盖。",
      "validation": {
        "input_sha256": "23d524cd8648df20d01bd04efb4c6b5d7327bcd969558013adb36e5da0a955c7",
        "evaluator_sha256": "67fe7c7ff580347dbd4996419a4dcdff217f7c3f23faf4e504ee9b8fb4ec39c3",
        "baseline_evaluator_sha256": "67fe7c7ff580347dbd4996419a4dcdff217f7c3f23faf4e504ee9b8fb4ec39c3",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c167-d4ac-74b2-b76b-a5be5a01eb98",
          "locator": "measure.py 及 measure_scope.json",
          "finding": "原程序给全部上限复用原域根数。按上限重新计算，A014 等增加 M1 支。等强点局部质量取一半。",
          "next_check": "写清截止域，事先说明测度选择依据",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c167-d0d2-72e2-a3f6-bab145890946",
          "locator": "A072、L006、L031，measure.csv 与 local_limit.csv",
          "finding": "面积逐支累计，有限误差与小误差下的相对质量不同。A010 截止敏感。",
          "next_check": "检验真实的可区分观测",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "按预设的四种测度和上限在全部固定中心作积分，另查正则根局部极限，明确剖面与权重的来源。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/measure_scope.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "21b67d40c71c438ec4eb97cc9a94195e546593aeb29be837825736cfca67f438",
      "input_ids": [
        "ado",
        "dco",
        "geom",
        "lm",
        "measure",
        "oldPDM",
        "pdg"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "23d524cd8648df20d01bd04efb4c6b5d7327bcd969558013adb36e5da0a955c7",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "68ca3dcbec959e7e29d68561ade3026235ac88302721a287e0e31b3e3c8098d0",
        "9fbe795ff717f590b4f5c3fb94752dd8deed78739d47aa7ca53ae4ec32419e15",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 7,
      "run_id": "pd-lm-20261229-measure"
    },
    {
      "id": "R11",
      "hypothesis_id": "H11",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-reference",
          "locator": "ref_windows.json → ref_stress.json、reference_ranges.json、ref_precision.json、kr_ref_check.json、reference_audit.json。Kr26 表 II，Kr25 补表 II，Xe20 补表与 Kerr 1973 论文印刷页 24、27。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "同初态 E2 或上游门线本身的普通角比。576 个对手重耦合复核，720 例三维球投影内外侧别一致。额外核对 12 个实测参考配对、4 个暂定及角比相关性和取向失配。"
      },
      "belief_revision": "参考角比标准误 0.10 的条件设计把 ADO 的 E2 判出数由 6 提到 20/48，DCO 由 0 到 12/48，均在 s=0.3。Kr 的 12 对中 12 个参考中心偏高，同源性待验。Xe 674.4 与 Kr 1114.0 普通角比尚缺，给出条件可判范围。",
      "next_action": "检验单一高斯布居限制。共享取向要核共同事件选择、供给级联、角权及协方差。",
      "validation": {
        "input_sha256": "18dc6117999c0f9d8f33dec175acbd8ec1a5941efdd74b03ac41e473130d136e",
        "evaluator_sha256": "66c79c1e29f17c816548fba3accd025e2a399f932445dfc518f974f4732a65eb",
        "baseline_evaluator_sha256": "66c79c1e29f17c816548fba3accd025e2a399f932445dfc518f974f4732a65eb",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c16e-cff7-71d1-9137-cefe554407cc",
          "locator": "reference.csv、ref_stress.csv 和 ref_extrema.csv",
          "finding": "所有参考响应在名义域递减。A047 在相关性 +0.25 或参考宽度偏高 0.01 时恢复跨侧。",
          "next_check": "严格区分已知取向的二维球与三维球精度极限",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c16e-d2c1-7b73-bf88-160ebb0787a1",
          "locator": "kr_reference.csv、kr_ref_tentative.csv、hypothetical_ref.csv",
          "finding": "584 同能双线，1114 表项是 DCO。Kr 1399.8 同宽度 δ=−0.9 见证仍相容，246.5 和 378.0 对参考线敏感。",
          "next_check": "向实际门记录核对，缺席的参考 ADO 只能作条件设计",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "先核 Kr 表 II 的同能级数据，再比较两角下单臂、同源参考角比与已知宽度极限。仅按名义吻合判断可行性，核选门与相关性。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/ref_windows.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "8a6532d4fa9db6e20445db23a9b0e709cd14051a7c28d8dc0203177519c8e8e6",
      "input_ids": [
        "ado",
        "angleRef",
        "arm",
        "calref",
        "dco",
        "geom",
        "kerr",
        "kr",
        "lm"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "18dc6117999c0f9d8f33dec175acbd8ec1a5941efdd74b03ac41e473130d136e",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "4b9423d7e45118c969f5b4c0d17159f7f0229bd06ac28dbc27b4f7618c9e7394",
        "66393ca2bf3f43d7f9555e372ce555e95aea474e99d46b2ec2c168aa450ab8e5",
        "a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906",
        "c5ef5acce03e7ae03ffc931b06e28d2360236dd1b4948c6c078e51cfd5133e94",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 8,
      "run_id": "pd-lm-20261229-reference"
    },
    {
      "id": "R12",
      "hypothesis_id": "H12",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-population",
          "locator": "shape_limits.json、shape_check.json、shape_{fixed,measured}.csv、shape_witnesses.csv。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "对称递减磁子态前缀消元，独立重耦合和 LP 7696 个检验无分歧。67 个非等强跨侧见证回代最大偏差 4.45e−16。修正等强标签、各向同性及全顺排数值边界，120 个边界例通过，1504 行逐行重放。"
      },
      "belief_revision": "以扩域高斯为基准，192 个非等强中心的严格跨侧由 59 增到 67。新增 8 个原 E2 注入。加入参考后三个精确观测也有 26° 和 Kr 仿真反例。12 对已发表 Kr 参考控制的三中心都无精确解，有误差后全部相容。",
      "next_action": "用有限秩解析消元界定何时可脱离高斯反演；按实测不确定度和共享制备条件检查适用性。",
      "validation": {
        "input_sha256": "ed302c184e75a96ea19bbfe0e74df49a6f831cfe01575dcbf40103cb07ca7135",
        "evaluator_sha256": "ed934f4687d22152ee15641216f58298e4c7457de0150037d6aeb6fcc386c66d",
        "baseline_evaluator_sha256": "ed934f4687d22152ee15641216f58298e4c7457de0150037d6aeb6fcc386c66d",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c17a-883c-7020-89ba-3e60d20aa6a6",
          "locator": "shape_limits.py、A075 附近 −0.9 三观测",
          "finding": "等强浮点误标 20 条，均匀极限和全顺排边缘需要分开处理。匹配矩形临界值后再比较。",
          "next_check": "补齐退化与分支反例",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c17a-8c49-7770-9be8-b92c3f826e86",
          "locator": "Kr1399.8 和假设参考 1.378，shape_limits.json",
          "finding": "两种双高斯混合分别给 δ=−1.16167 与 −0.95574。三中心相同不能确保选支。",
          "next_check": "核实际参考线及测量选择",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "对 240 个中心检验均匀磁子态前缀的凸包可行性，与已扩域高斯结果比较；回代实际布居见证。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/shape_limits.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "d52511534d1db298548fb83b585cbfe76bda95ee76e8cd419abadfc7839b92b3",
      "input_ids": [
        "ado",
        "dco",
        "geom",
        "lm",
        "mp",
        "referenceID",
        "shape"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "2cb2f0aeed7e6dca8d0a028869ae64bb72a53ecf08ecaf88fb9f4409024132d3",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "466a61a00f66274c8c9e7fad7123229511f42138f06d1b82a790b19095e732d8",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "ed302c184e75a96ea19bbfe0e74df49a6f831cfe01575dcbf40103cb07ca7135",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 9,
      "run_id": "pd-lm-20261229-population"
    },
    {
      "id": "plan-H15",
      "hypothesis_id": "H15",
      "action": {
        "state": "planned",
        "description": "查实际角矩阵秩、独立求根与布居可行性；复查 82Kr 同初态读数、等强点和各向同性。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "查实际角矩阵秩、独立求根与布居可行性；复查 82Kr 同初态读数、等强点和各向同性。"
    },
    {
      "id": "R14",
      "hypothesis_id": "H14",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-priority",
          "locator": "priority_revision.json、priority_audit.json、priority_proof_{belts,refined,measured}.csv、confirmation_3.csv 及 priority_kr.csv。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "修正正 45° 侧的闭箱标记，31 张表重新校准并逐文件比对。名义格 220 个真格和 9043 个对称排序像素受影响，定向和主法位图逐字节相同。校准后用有理概率下界重读。"
      },
      "belief_revision": "原格主法判 E2 为 9，定向为 12，均只有 8 个同时定号。新 768 点积分，定向 E2 真判 12.69% 到 17.18%，误判 1.27% 到 2.39%，不替换主法。Kr1434.3 定向仅越过一个角格，受舍入影响。",
      "next_action": "核对同源 E2 角比能否消去布居形状，量化单中心精度的不可辨识性。",
      "validation": {
        "input_sha256": "fc92584a4e9b480ed04d028912baf3d31eecba5f780cdf73ec20a545fe2633d0",
        "evaluator_sha256": "6b5a555ea845f42559c8e287572b50a6ce1ee88e76f3fbb51e6abd7fd3b2bb8a",
        "baseline_evaluator_sha256": "6b5a555ea845f42559c8e287572b50a6ce1ee88e76f3fbb51e6abd7fd3b2bb8a",
        "scope": "independent-check",
        "development_ids": [
          "fixed-240",
          "H10-direction"
        ],
        "confirmation_ids": [
          "latin-7292604"
        ],
        "confirmation_used_for_selection": false,
        "independence_basis": "误差、两种排序以及 7292604 拉丁超立方预先固定。全组积分，未依结果选择排序。首轮见过确认样本后查出对称版闭角箱端点错位，按原协议修正并复算同一组，修正版不是再一次盲验。共享物理响应。"
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c185-751d-7f01-8f2e-9022c7abac65",
          "locator": "priority.py、priority_revision.csv",
          "finding": "对称原型正 45° 漏标一格，已按两端闭区间重算。原格 6905 个对称临界值变化。",
          "next_check": "核回读和固定条件的风险代价",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c185-70b5-7dc2-a452-18fcb4dfcfc6",
          "locator": "A003、priority_select.csv、confirmation_3.csv",
          "finding": "A003 逐观测择短三法联合覆盖降到 67.436%。新增 E2 判定触边且未定号。",
          "next_check": "不能逐观测择短或择向",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "对每一真均值格把对侧复合似然差加入排序，重新校准后查位图整组覆盖、刻度稳定性和全新的离网工作特性。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/priority_revision.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "f555a117070b32f567a7926e872ff829e1563146f61884fd624b12cfa5b806ab",
      "input_ids": [
        "ado",
        "aim",
        "alg",
        "dco",
        "e2",
        "geom",
        "lm",
        "tar"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "5c74b5778e5c3c0f3755f912dceda4323fea9fdbff456eb35ecab2c63b91fd6e",
        "61b1ac6233a6ab86ffc22822c5766177ff7d223a5ece2e6d4198d3733ed1e34d",
        "bc0c420602bb178fd9ec8074c50fdca5537072a8cfcddce0499d3c28c7b5cbd4",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59",
        "fc92584a4e9b480ed04d028912baf3d31eecba5f780cdf73ec20a545fe2633d0"
      ],
      "spent": 10,
      "run_id": "pd-lm-20261229-dominance"
    },
    {
      "id": "plan-H16",
      "hypothesis_id": "H16",
      "action": {
        "state": "planned",
        "description": "固定观测误差，比较同幅反号、同号 5 和 10 的受限最邻点，核对绝对损失下界与已有 7680 次回放的两种角误差。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "固定观测误差，比较同幅反号、同号 5 和 10 的受限最邻点，核对绝对损失下界与已有 7680 次回放的两种角误差。"
    },
    {
      "id": "R15",
      "hypothesis_id": "H15",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-elimination",
          "locator": "rank_limits.json、shape_comparison.csv、rank_counterexamples.json、elimination_roots.csv、rank_response.csv。Kr 表 II 及需外加假设的参考角比。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "132 个三中心共 296 个候选实根，独立布居锥回代最大角差 1.36e−12 度，4654 个额外 LP 对比相符。秩亏和近合并转可行性包络；全根重放通过。"
      },
      "belief_revision": "同一初态 P-ADO 可用两个极角的三个观测消到四次必要条件。任意对称 94 例唯一，对称递减 108 例。DCO 的高阶贡献使相同消元失效。12 个 Kr 实测配对的三个中心在两类布居下都无公共解，计入误差全相容。假设 Kr1114 ADO=1.48(5)，同一三维球在混合布居下重新容许 M1。",
      "next_action": "用有号角和 E2 份额分别量化单中心信息极限，保留实际可利用参考线、门序和相关性缺口。",
      "validation": {
        "input_sha256": "af6c8a934b51802b1c7045e2e4ecb40668965cb20bf937247b0b0c10b981f7bf",
        "evaluator_sha256": "b0ff5d4a859f5ecc1a4d66b627fde44b7de00f9c943ee670ed9a9306e6930e76",
        "baseline_evaluator_sha256": "b0ff5d4a859f5ecc1a4d66b627fde44b7de00f9c943ee670ed9a9306e6930e76",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c194-622e-7e82-aaee-ffb947285d42",
          "locator": "eliminate.py、rank_limits.py、A054",
          "finding": "已修合根与秩亏的警示和布居包络。A054 误配相同自旋异取向参考线，+0.5 会被唯一解拟为 +1.69135。",
          "next_check": "同源条件不可由自旋相同替代",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c194-6667-7553-bc88-5670ad49649b",
          "locator": "Kr 1399.8 条件例、L102 的高秩分解",
          "finding": "混合布居反例在名义可判窗口仍允许 M1。L102 截掉秩 6、8 误差 0.03135。",
          "next_check": "核实验选门与布居形状的适用性",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "查实际角矩阵秩、独立求根与布居可行性；复查 82Kr 同初态读数、等强点和各向同性。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/rank_limits.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "97eb348f5b8fa961334cef3ec0fde519f7b983ca7b0bc06b2a2d834bd11a462a",
      "input_ids": [
        "ado",
        "dco",
        "droste",
        "kerr",
        "kr",
        "krSI",
        "lm",
        "matched",
        "peaktest",
        "rankobs",
        "starosta",
        "support",
        "taras",
        "window",
        "yam"
      ],
      "input_hashes": [
        "151e8a5274e3f9f510f3884a0e5e20a0ca8c9d883d609fe18ab7b4fb669e8a5d",
        "155a31894ca99620e11734af05f00b565c255a184ae075ec30e5e3354575d25f",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "7344960e9261654a3ff35fc68bc8640860ac4aeb2d2475880116e220e975b66b",
        "883fdd7b08831efefe25f5df610e84b95bb1acbcd7b8e7f684b1a1b31bf8030b",
        "8a6532d4fa9db6e20445db23a9b0e709cd14051a7c28d8dc0203177519c8e8e6",
        "a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906",
        "af6c8a934b51802b1c7045e2e4ecb40668965cb20bf937247b0b0c10b981f7bf",
        "bbace024a00b0ff63198295e0724e04354202e37e23476799bff75b8dc31b932",
        "c5ef5acce03e7ae03ffc931b06e28d2360236dd1b4948c6c078e51cfd5133e94",
        "d52511534d1db298548fb83b585cbfe76bda95ee76e8cd419abadfc7839b92b3",
        "dbfd6796aafc53693b446533c89094a14427e25624321bc16a6edae1b5d84247",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "e807782c580a0313ee3763f56df1dd424e5c97925d70e3d30a79a8b534c81f70",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 11,
      "run_id": "pd-lm-20261229-elimination"
    },
    {
      "id": "R16",
      "hypothesis_id": "H16",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-resolution",
          "locator": "pure_audit.json、resolution_proof.json、amplitude_resolution.csv、center_limits.csv、seam.csv 及 center_refit。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "192 个异幅或异号对手的距离下界用清分母整数多项式全宽判号，见证重耦合。对 7680 个已存拟合结果精确重算两种集合距离。"
      },
      "belief_revision": "同号 5 与 10 允许重拟取向后，最弱成功率上界低于 68.27% 的对照为 ADO 37/48，DCO 48/48。L031 四个不交成功窗至少一态≤25%。有号角与射影角集合误差 90 分位分别为 131.85° 和 59.15°，接缝不能解释全部失辨。",
      "next_action": "整理完整置信集、实测例与令结论改变所需的实验资料，核代码、工作簿、报告和证据链。",
      "validation": {
        "input_sha256": "85c87774d463e5602b66ce0a1c59c99c2b5867b60593f0b3adb020f4a02b29f8",
        "evaluator_sha256": "5297c606ace253c207279fece73fe53a1e44c4fa9fffac08046ac9865eb3732f",
        "baseline_evaluator_sha256": "5297c606ace253c207279fece73fe53a1e44c4fa9fffac08046ac9865eb3732f",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c19e-1749-7cc3-8b87-4ab9999fe924",
          "locator": "resolution_check.py、amplitude_resolution.csv、center_refit",
          "finding": "独立驻点重算 192 项，A027 单根定号仍受限。最近点 1796 含 4 个置信空集。",
          "next_check": "保留较弱真态和不交窗条件",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c19e-1b48-78e0-8eff-c306ebfe082e",
          "locator": "A068 两条回放、A016、A100、L031",
          "finding": "部分大误差只是纯 E2 接缝，另有从 E2 到近纯 M1 的反例。无界 δ 下最坏绝对误差无界。",
          "next_check": "区分中心、份额和置信集的适用范围",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "固定观测误差，比较同幅反号、同号 5 和 10 的受限最邻点，核对绝对损失下界与已有 7680 次回放的两种角误差。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/pure_audit.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "fb49280bc39143a36508b1f578c8b716f89c3a295b9bbc182fe5e88fad11013d",
      "input_ids": [
        "ado",
        "centerrep",
        "dc1",
        "dco",
        "geom",
        "lm",
        "pap",
        "precision"
      ],
      "input_hashes": [
        "0f7891a0c989a1fc3bf0d737213f9fc0955426594ce5844c075cee653cba28ef",
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "85c87774d463e5602b66ce0a1c59c99c2b5867b60593f0b3adb020f4a02b29f8",
        "c20d221a4e0ca3a50cfa31909a3514fbaf702ceedd8b7170abc21e4a32fc95c6",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "e8994230fff66cb0d79c0f1841708b9a399145548ac586b2f2d652f07f9aebca",
        "ee78a6861035737daafa41c130b83d72151efcc5d2d36ffd3c1986d95302fdb1",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 12,
      "run_id": "pd-lm-20261229-resolution"
    },
    {
      "id": "plan-H17",
      "hypothesis_id": "H17",
      "action": {
        "state": "planned",
        "description": "复用旧全域表，仅对有多根的点比较固定平移的最大值。每设计抽一个原网格点核查，不重算整批 RMI 区间。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "复用旧全域表，仅对有多根的点比较固定平移的最大值。每设计抽一个原网格点核查，不重算整批 RMI 区间。"
    },
    {
      "id": "R17",
      "hypothesis_id": "H17",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-lattice",
          "locator": "lattice_check.json、lattice_comparison.csv、lattice_dense_checks.csv、centerless.csv、baseline.csv。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "supports",
      "verification": {
        "basis": "independent-reference",
        "scope": "10 个有多解的设计各抽一个原格对照。364 行以重耦合回代，5 个平移 s 例另作全节点直接遍历。按 x、按 s 或二者合并识别最近根得到同样标签。"
      },
      "belief_revision": "240 个旧全域最高峰的最大注入偏差仅 0.001046，然而 s 内部节点平移 0.001 后，118 多根例中 93 换根、34 变号。排除 25 个等强注入，93 例中 48 个换到异侧。离散标签命中不证明唯一辨识。",
      "next_action": "保留原域与扩域、全部中心和无根段，正式报告补足统计口径、实测反证、复现和发布核验。",
      "validation": {
        "input_sha256": "96696988a5a38143e6a039bbe9a149d7bf783dbd78c35d1e68fc7a8db787f340",
        "evaluator_sha256": "20d16d3f2fa84c32b90528f347ef7ce400bfa3620a485a15ae3cc86dcf4529ce",
        "baseline_evaluator_sha256": "20d16d3f2fa84c32b90528f347ef7ce400bfa3620a485a15ae3cc86dcf4529ce",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c1ce-d09b-75c0-b540-40cab9de1562",
          "locator": "lattice.py 与 lattice_dense_checks.csv",
          "finding": "保留节点中第二距离不应自动推广为全格次优。峰位最优性与各类复核一致。",
          "next_check": "只报告经核验的最高节点，对手由连续根单列",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c1ce-d596-7853-be82-08b1a28cd31c",
          "locator": "原始剖面、A001、A072 和 L006",
          "finding": "三个平移中 16 例始终保留注入根，仍不能排除物理别名。全域最高峰优先来自离散排序，对照注入参数只用于历史匹配和事后评分。",
          "next_check": "明确等强分母和相对高度显示精度",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "复用旧全域表，仅对有多根的点比较固定平移的最大值。每设计抽一个原网格点核查，不重算整批 RMI 区间。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/lattice_check.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "b57642a60bb495a6b8b4e3419ad3297d2eb447f5287d1b5afdf88312ba629dda",
      "input_ids": [
        "ado",
        "allroots",
        "dco",
        "fixed",
        "lattice",
        "lm",
        "original"
      ],
      "input_hashes": [
        "35d2aff6ab7928a7b0b5e94aeb9927042bf5ecad97a2374c7388a505c10b24eb",
        "91c25b519fb71b686ce6f3d5dc25ecdda55854f255bb2a3995032f47d23990bb",
        "96696988a5a38143e6a039bbe9a149d7bf783dbd78c35d1e68fc7a8db787f340",
        "df4f6df4ed6b6b693b160e13d81ef52c6b931b84a37e20e91477831aa98be8ad",
        "e139c7e5d49b675c5aef9864cf62501a9ec5bb96b50d0b104e7cf82bad6c4720",
        "e7e57594bef8b1e1aafc975decb1dc6cd24ea0fa1004dd4adc944344cdda5885",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 4,
      "run_id": "pd-lm-20261229-lattice"
    },
    {
      "id": "plan-H18",
      "hypothesis_id": "H18",
      "action": {
        "state": "planned",
        "description": "核对 12 种几何的全顺排、纯 E2、等强和各向同性测试，保留闭域数值见证及内部根；重放原 240 例和原 CLI 回归。"
      },
      "selection_reason": "待比较可行性、区分能力与已有检验",
      "evidence": [],
      "verification": {
        "basis": "not-performed",
        "scope": "计划"
      },
      "outcome": "not-executed",
      "belief_revision": "计划阶段，保留原判断",
      "next_action": "核对 12 种几何的全顺排、纯 E2、等强和各向同性测试，保留闭域数值见证及内部根；重放原 240 例和原 CLI 回归。"
    },
    {
      "id": "R18",
      "hypothesis_id": "H18",
      "evidence": [
        {
          "source_id": "single-likelihood-20261229-limits",
          "locator": "closed_edges.py、closed_check.json、limit_checks.csv、cli_verification.json、measurement_checks.json。",
          "lineage": "multipoleLM-0.1.0",
          "kind": "model-result"
        }
      ],
      "outcome": "limits",
      "verification": {
        "basis": "independent-reference",
        "scope": "12 种几何的 72 个闭域例和 12 个各向同性例，另加 24 个正负极大有限幅比例和等强回归。240 个固定观测没有额外边缘见证，93 个难点及全部原域 CLI 复核通过。"
      },
      "belief_revision": "舍入产生的极小 t 与极大有限幅比可能代表物理极限。补充边缘回代并单列数值见证。修正改标纯 E2 后的残差和 ±45° 端点份额读数。工作簿及原域报告保持逐箱侧别。",
      "next_action": "封存程序基线，核验研究报告、工作簿、位图和知识记录。实测反演待独立门角与计数证据。",
      "validation": {
        "input_sha256": "0d85fbacecf90a063f6dbe6f0518ff406a5ce331cff51050800e729293f31e40",
        "evaluator_sha256": "07faef2ae070233a19debc6504c495ea502c62aceb041fc19fff6f7e5c582f3e",
        "baseline_evaluator_sha256": "07faef2ae070233a19debc6504c495ea502c62aceb041fc19fff6f7e5c582f3e",
        "scope": "internal-recovery",
        "development_ids": [
          "ADO120",
          "DCO120"
        ],
        "confirmation_ids": [],
        "confirmation_used_for_selection": false
      },
      "reviews": [
        {
          "role": "auditor",
          "actor": "01a2c1e2-3081-7751-9c90-9f0e835c944f",
          "locator": "closed_edges.py 及 closed_check.py",
          "finding": "2×10^11 仍可区别于纯 E2，已用重新标注的射线计算残差，并核 24 例。",
          "next_check": "对新相位与新几何重做边缘检验",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        },
        {
          "role": "skeptic",
          "actor": "01a2c1e2-3430-7472-af93-1ea5e1fd2bbe",
          "locator": "A051、报告第 1、3、4、6、11、17 节",
          "finding": "角度判定正确但 sin²(45°) 浮点略低，已显式设为 0.5 并保留全部区间。",
          "next_check": "从 dominance 读取判断",
          "exposure": "已见主张及局部结果，以原始输入和产物复核",
          "assumptions": [
            "名义物理响应",
            "共同几何"
          ],
          "lineages": [
            "multipoleLM-0.1.0"
          ]
        }
      ],
      "action": {
        "state": "executed",
        "description": "核对 12 种几何的全顺排、纯 E2、等强和各向同性测试，保留闭域数值见证及内部根；重放原 240 例和原 CLI 回归。",
        "artifact": "raw/writing/pado/20261029_review_v1/Likelihood_estimation/random_research/20261229_statistic_research/likelihood/results/closed_check.json"
      },
      "selection_reason": "inspect the existing run before collecting or releasing it",
      "artifact_sha256": "e4897ac2e4035d75b8d43e8ebbb7bd814288791fa1acf1d57f95b90aeef1275c",
      "input_ids": [
        "check4",
        "fixed",
        "h8bin",
        "lm",
        "proofext"
      ],
      "input_hashes": [
        "0d85fbacecf90a063f6dbe6f0518ff406a5ce331cff51050800e729293f31e40",
        "479f713f0fd425c8079e6e262d21a891124363d957f89c7437e081d0df1dc925",
        "a111107d9f164ed8c1c722f863bf9cbcdf8ff7889f79cdcb9ed7a9d5996c1acc",
        "e7e57594bef8b1e1aafc975decb1dc6cd24ea0fa1004dd4adc944344cdda5885",
        "f9a7bc7c0a0de462c20fdac1140e5626ce75eb8351fa153e82d7fe9746c8dd59"
      ],
      "spent": 3,
      "run_id": "pd-lm-20261229-closed-limit"
    }
  ]
}
```
