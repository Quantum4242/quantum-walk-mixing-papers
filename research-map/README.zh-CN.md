# 连续时间量子行走均匀混合研究地图

[论文索引](../README.zh-CN.md) · [English](README.md) · [证据目录](evidence.zh-CN.md) · [结构化记录](claims.json)

**[优先攻关问题与方法迁移](frontier.zh-CN.md) · [团队、归属与检索记录](sources.zh-CN.md)**

2026-12-30 · 全球公开研究快照。按 [图族](evidence.zh-CN.md#图族)、[问题](evidence.zh-CN.md#问题)、[方法](evidence.zh-CN.md#方法)、[状态](evidence.zh-CN.md#结论状态)、[证据](evidence.zh-CN.md#证据)、[研究者](evidence.zh-CN.md#研究者账号与项目) 检索。每条记录保留原文与已定位的代码、审读或更正。

## 哪些问题值得继续

| 优先问题 | 已知边界 | 下一步可判定的目标 |
|---|---|---|
| [Godsil–Zhan §12 Q3](evidence.zh-CN.md#g10) | [循环图已有分类稿](evidence.zh-CN.md#c10)，线性连接集有额外限制 | 在五元向量空间上证明瞬时混合迫使整谱，或给非整谱简单图反例 |
| [Coutinho–Guo 4.6](evidence.zh-CN.md#f11) | [QWM-06](evidence.zh-CN.md#f12) 报告均匀目标的有限精确可行性判定，[强正则图](evidence.zh-CN.md#g05)有低维矩方法，[带符号模型](evidence.zh-CN.md#l05)存在边界不可达 | 刻画普通简单图上近似随机平均何时可精确实现 |
| [Mullin 3.1](evidence.zh-CN.md#f09) · [PC-91354](https://github.com/OpenRSI-Foundation/physics-commons/issues/13195) | [F12](evidence.zh-CN.md#f12) 报告回答 [F10](evidence.zh-CN.md#f10) 的存在性问题（Coutinho–Guo 3.3），仍待独立审查 | 对所有混合时刻，证明演化算符必有有限阶，或给普通简单图反例 |
| [Cao–Zhu §6](evidence.zh-CN.md#c11) | 奇素数和素数平方可近似，偶环 n≥6 有误差下界 | 先判 C₂₇ 的近似瞬时混合，再推广到奇素数幂 |
| [Viren §7](evidence.zh-CN.md#t07) | 存在性、点数、窗口是三个目标 | 区分自由时刻最小支持、指定网格和最短读出窗口 |

## 图族交叉表

默认普通无权简单图、邻接演化和同一时刻或分布作用于所有起点。近似指对任意正误差可达。✓ 与 × 仅在相应来源的假设和证据范围内成立。

| 图族 | 瞬时 | 近似瞬时 | 随机时间精确平均 |
|---|---|---|---|
| [路径 P_N，N≥3](evidence.zh-CN.md#p19) | × | × | [令 q=N+1，排除 q 为 15、21 的倍数或 q≥12 且为 6 的倍数](evidence.zh-CN.md#p14) |
| [环 C_n](evidence.zh-CN.md#c06) | 仅 3、4，有形式化报告 | [偶阶仅 4，奇素数与其平方可行，其余逐项待查](evidence.zh-CN.md#c11) | [全体可行，至多 ⌊n/2⌋+1 点](evidence.zh-CN.md#c12) |
| [完全图，n≥2](evidence.zh-CN.md#f02) | 2、3、4 | 同左，周期性 | [2、3、4](evidence.zh-CN.md#f08) |
| [强正则图](evidence.zh-CN.md#g04) | 预印本提出更正 | 须区分整谱与非整谱 | [连通非完全图，可行时报告至多两点](evidence.zh-CN.md#g05) |
| [笛卡尔积](evidence.zh-CN.md#x01) | 要求因子共时 | 要求共同逼近 | [边缘可行仍可能联合失败](evidence.zh-CN.md#x03) |
| [成对能谱仿射平面，带符号权](evidence.zh-CN.md#l05) | q<4A | q≤4A | q<4A，近似平均放宽至 q≤4A |

固定长时间 [Cesàro 平均](evidence.zh-CN.md#f06)单列，普通简单图至少二阶时仅 K₂ 均匀。[测量后再演化](evidence.zh-CN.md#f04)允许改变过程，也另列。

**相邻问题**　固定长时间平均矩阵的秩见 [F13](evidence.zh-CN.md#f13) [F14](evidence.zh-CN.md#f14) [F15](evidence.zh-CN.md#f15)。允许中间测量后，大直径路径有停步协议报告 [L10](evidence.zh-CN.md#l10) [L11](evidence.zh-CN.md#l11)，星图的步数下界见 [L12](evidence.zh-CN.md#l12)。它们不改变上表的单次读出结论。

## 证据使用

J 为期刊或会议，P 为预印本，R 为其他公开记录。X 表示有计算证据，L 表示报告了形式化，V 表示有外部审读或核查。各标记独立，不能据 L 推断整篇论文已认证，也不能据 V 推断期刊评审。原始来源的更正优先。未发现代码的条目标横线。

F10 和 F11 的 J 对应原题出处。后续公开解答的证据见 [F12](evidence.zh-CN.md#f12)。[方法迁移页](frontier.zh-CN.md) 给出研究优先级及判断依据。目录按命题分项，同一论文可对应多条记录。

本地图由 AI 辅助整理，只使用公开材料。更新时修改 [claims.json](claims.json)，运行 `python3 research-map/build.py` 同步两种语言的证据目录。
