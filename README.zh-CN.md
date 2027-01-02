# 量子行走均匀混合研究论文索引

[English](README.md) · 中文 · [机器可读索引](papers.json)

本仓库汇总连续时间量子行走均匀混合、谱算术结构与观测时刻采样方面已公开的 AI 辅助研究。它是论文与复现材料的索引，而非通用分类定理的宣告。各项成果保留在原独立仓库，引用固定版本；不重复上传论文或源码。

## 全球研究地图

[中文地图](research-map/README.zh-CN.md) · [English](research-map/README.md) · [按图族查原文和代码](research-map/evidence.zh-CN.md) · [机器可读记录](research-map/claims.json)

下列本系列论文索引保持独立。研究地图另收录外部论文、公开证明、勘误及开放问题。

## 领域综述

### QWM-S01 — 连续时间量子行走均匀混合的研究进展：图族分类与统一谱方法

综述各类均匀混合、图族分类、谱—相位—矩方法、既有研究成果及开放问题，并含可计算性边界的若干解析推导。

[英文](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/review-en.pdf) · [中文](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/review-zh.pdf) · [版本](https://github.com/Quantum4242/quantum-uniform-mixing-review/releases/tag/v0.4.3) · [DOI](https://doi.org/10.5281/zenodo.25905722) · [复现与审查](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/AUDIT.json) · [仓库](https://github.com/Quantum4242/quantum-uniform-mixing-review)

**状态:** 双语预印本已公开，英文36页、中文31页，105条参考文献、10幅图、9张表。选定数学命题经146项精确代数检查及61项数值恒等式检查；原有成果认证范围逐项注明，综述本身不宣称全量 Lean 认证或期刊同行评审。

## 研究主线

- **图族分类**：路径、环及笛卡尔积上的随机时间均匀平均混合。
- **谱算术与结构判据**：从有理独立谱间隙，到带符号加权仿射平面上的混合阈值及采样刚性。
- **一般判定理论**：瞬时与随机时间均匀混合的有限代数谱判据（QWM-06）。
- **谱结构反例**：具有全局瞬时均匀混合的非整数谱 Cayley 图族（QWM-07）。
- **图族分类**：轮图随机时间均匀平均混合完整分类及强制时钟刚性（QWM-08）。
- **Cayley 图结构判据**：Hamming 商、Walsh 时钟、逆向设计及跨块普通图（QWM-09）。
- **笛卡尔积补图刚性**：全时刻逆定理及混合 Hamming 补图分类（QWM-10）。
- **强积混合与资源**：四种混合及有限预算层数不变性、强积路径全参数分类（QWM-11）。
- **完全二部强积分类**：四种均匀混合及最少固定观测次数（QWM-12）。
- **强积图多重分形与信息尺度**：量子概率奇异谱、对数时间过渡与混合性质区分（QWM-13）。
- **数学工具**：可复用矩阵不等式、精确代数和可检查证明。

## 核心研究论文

### QWM-01 — 开放量子自旋链上均匀平均混合的算术分类

路径图全长度算术分类、预定代数步长网格上的存在性与有限采样支持数上界。

[英文](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/PathUAM-CP529-main-en.pdf) · [中文](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/PathUAM-CP529-main-zh.pdf) · [版本](https://github.com/Quantum4242/path-uniform-mixing-classification/releases/tag/v1.0.1) · [复现与审查](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/REPRODUCIBILITY.md) · [仓库](https://github.com/Quantum4242/path-uniform-mixing-classification)

**状态:** 历史 Lean 生产认证已通过；增强独立内核重放及第三方全新项目重放尚未完成。论文已注明同期重合研究。 CP492 冻结证据记录1209/1209模块、9957项模块及9984项根审计目标（有重叠）。OQP A60 将本成果列为四项候选证明之一；其 Lean verified 徽章对应 Kuprel 的独立形式化，并非本成果。

### QWM-02 — 全体环图上连续时间量子行走的均匀平均混合

全体普通无权环图均存在随机时间 UAM，至多 ⌊n/2⌋+1 个观测时刻，该上界并非最小采样数。

[英文](https://github.com/Quantum4242/cycle-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/cycle-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/cycle-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/cycle-uniform-mixing/actions/runs/51961093053) · [仓库](https://github.com/Quantum4242/cycle-uniform-mixing)

**状态:** 361/361 项目模块独立 GitHub CI 全新编译及官方重放通过，未复用已验证项目对象。OQP #225 维护者通读正文及补充证明、重跑算术检查并独立数值复核；静态核查 Lean 命题，未重新编译。列入 A60 其他图族剩余问题的进展，不是独立 OQP 认证徽章或期刊同行评审。

### QWM-03 — 完全图与完全二部图笛卡尔积上的均匀平均混合

所述完全图、完全二部图的任意无权笛卡尔积分类，以及两因子积的任意正方向权重分类。

[英文](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/download/v1.0.0/product-core-en.pdf) · [中文](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/download/v1.0.0/product-core-zh.pdf) · [版本](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/cartesian-uniform-mixing/blob/7187eebf636bc6a97cc0a6a2cee584f3fb99459f/VERIFICATION.md) · [仓库](https://github.com/Quantum4242/cartesian-uniform-mixing)

**状态:** 49 个 Lean 模块、154 项标准公理审计；本地全新验证及 GitHub 重放通过。 OQP A60 引述本图族成果；该引述不等于独立外部验收或重放。

### QWM-04 — 有理线性独立谱间隙下的局部瞬时均匀混合

有理独立的可见谱间隙情形下的局部瞬时均匀混合分类及同步定理。

[英文](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/download/v1.0.0/independent-mixing-en.pdf) · [中文](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/download/v1.0.0/independent-mixing-zh.pdf) · [版本](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/actions/runs/52450351915) · [仓库](https://github.com/Quantum4242/local-instantaneous-uniform-mixing)

**状态:** 101 个项目源码模块（95 个旧格式及6个接口/链接模块）；GitHub 三项验证通过。局部主分类与同步定理使用已链接的固定版本公开 Schanuel 定理，无新增公理；未全新独立重放1710个上游证明模块。不主张一般全局分类，两个解析构造也未单独形式化。

### QWM-05 — 加权仿射平面量子行走的均匀混合与采样刚性

配对谱带符号加权仿射平面哈密顿量族的四类混合阈值、任意允许时刻集合上的转换及采样刚性。

[英文](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/download/v1.0.0/affine-mixing-en.pdf) · [中文](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/download/v1.0.0/affine-mixing-zh.pdf) · [版本](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/affine-plane-uniform-mixing/actions/runs/52459338210) · [仓库](https://github.com/Quantum4242/affine-plane-uniform-mixing)

**状态:** 52 个 Lean 模块、184 项标准公理审计、两项 CI 通过；部分采样与算术推论仅有解析证明。 52模块修订版 GitHub 第2次运行成功；解析第5节任意秩特征消除显式假设 Schanuel，未端到端 Lean 认证。

### QWM-06 — 有限维代数哈密顿量瞬时与随机时间均匀混合的可判定性

全局瞬时均匀混合（Coutinho–Guo 3.3）及精确 Borel 随机时间均匀混合（4.6 的特定均匀存在性问题）的有限无时间谱判据。

[英文](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/blob/v1.0.0/reproduction/VERIFICATION.md) · [仓库](https://github.com/Quantum4242/quantum-uniform-mixing-decidability)

**状态:** 80 个本地模块全新构建与单模块内核重放通过、276 项标准公理审计及 21 个随机时间精确案例通过；复用已构建外部依赖，未进行全部外部依赖独立重放或同行评审。 链接判定定理使用已公开具名 Schanuel 证明，无新增公理；完整上游重放不在此次认证范围内。Python 原型不等同于已形式化的一般量词消去求解器。

### QWM-07 — 具有瞬时均匀混合的非整数谱 Cayley 图

对任意素数 p≥5 构造连通无权 Cayley 图族，在 2π/p² 时刻实现瞬时均匀混合且具有无理邻接特征值及无限阶演化特征相位。否定 Mullin 9.1.1、Godsil–Zhan Q3 与 Coutinho–Guo OP 3.1（PC-91354）。

[英文](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/download/v1.0.0/cayley-en.pdf) · [中文](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/download/v1.0.0/cayley-zh.pdf) · [版本](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/blob/0469f87c9f67e0ddb5342252c0ba88c8794ad275/VERIFICATION.md) · [仓库](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing)

**状态:** 15 个项目模块本地全新编译和官方 LeanChecker 重放通过，独立 GitHub 全新复验亦通过；仅标准公理。解析推广另行说明，尚无期刊同行评审。 [GitHub 验证](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/actions/runs/52643243255)。

**投稿：** [Physics Commons PC-91354 · #14391](https://github.com/OpenRSI-Foundation/physics-commons/issues/14391)（2026年12月30日以 AI-checked 状态接收并列入贡献记录；领域专家评审待进行，非期刊同行评审）。

### QWM-08 — 轮图上连续时间量子行走的均匀平均混合

全体普通邻接轮图 W_n=K_1∨C_n（n≥3 为外环顶点数）具有全局随机时间均匀平均混合当且仅当 n≠4。任意等待下界后至多 ⌊n/2⌋+1 个正观测时刻；精确采样分布集中于离散中心时钟，排除无原子分布；W_4 存在显式 1/20 偏差下界。

[英文](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-en.pdf) · [中文](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-zh.pdf) · [数学补充证明](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-supplement.pdf) · [版本](https://github.com/Quantum4242/wheel-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/wheel-uniform-mixing/blob/ba106bfb8638238c9ea61abb77fb36851768fd54/VERIFICATION.md) · [仓库](https://github.com/Quantum4242/wheel-uniform-mixing)

**状态:** 680 个模块、64,304 行 Lean 源码；固定上游依赖下全新本地编译与官方 LeanChecker 全量重放通过。先前 GitHub CI 因运行器终止中断，不声称 CI 通过；尚无期刊同行评审。 OQP A60 引述轮图成果，该引述不代表独立外部验收或重跑证明。

### QWM-09 — Hamming 商图与指数四凯莱图的均匀混合

Hamming 自然时钟零陪集判据；低密度商及独立方向的全时刻分类、二进制 Walsh 置换时钟、秩一逆向设计、跨块普通图两点随机混合最小支持。未宣称解决一般结构性 Q2 或 Q4。

[英文](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/paper-en.pdf) · [中文](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/paper-zh.pdf) · [原发行版 v1.0.0](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/355bc823b7ee55742e378cb5a446f890dd003bce/verification/ACCEPTANCE.md) · [仓库](https://github.com/Quantum4242/hamming-cayley-uniform-mixing)

[通用判据验证补充](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/supplement/relation-criterion/README.md)

**状态:** 148 个项目模块（98个新研究模块）分阶段清洁编译和官方 LeanChecker 重放通过；728 项标准公理报告（其中485项新研究报告）。复用固定 Mathlib 缓存，解析补充另行标明，尚无期刊同行评审。 2027年1月1日修订版在正文明确给出通用联合关系码判据和四类混合归约；复用 QWM-06，另附此前认证的14个适配模块（75项标准公理报告）及其验证边界。

### QWM-10 — 笛卡尔积补图的时钟刚性与均匀混合

正则图笛卡尔积补图的全实时间逆定理；混合 Hamming 补图四种混合形式的完整分类；精确与近似采样刚性及重复因子障碍。

[英文](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/blob/9d0a6c40f77450150c95c098bc22832c3b69407d/FORMALIZATION.md) · [仓库](https://github.com/Quantum4242/cartesian-complement-uniform-mixing)

**状态:** 72 个项目模块（70个新研究模块）清洁编译和官方 LeanChecker 重放通过，338 项标准公理报告。复用固定 Mathlib 缓存；另一条算术证明路线为解析补充，尚无期刊同行评审。

### QWM-11 — 四环强积图的均匀混合与读出资源

任意正层数四环强积的四种均匀混合及固定近似支持预算不变性；强积路径全参数分类、精确时钟刚性及有限谱饱和判据。最优等待时间指数与锐阶采样折中为解析证明。

[英文](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/blob/1936128a00a19f2a51b5ffbfe6a838cb7e2179cd/formal/ENDPOINTS.md) · [仓库](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing)

**状态:** 148 个项目模块，13,864 行 Lean 源码（含复用模块）；固定 Mathlib 缓存下全新本地编译及官方 LeanChecker 重放通过，536 项公理报告仅涉及标准公理。独立 GitHub CI 全新编译和内核重放亦通过，尚无期刊同行评审。 [GitHub 验证](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/actions/runs/52968684516)。

### QWM-12 — 完全二部图强积中的均匀混合与观测次数

任意非空有限完全二部图强积四种均匀混合的完整分类与最少固定近似观测次数；因子边际、非单位根路径对饱和、爪图强积幂及九类禁子积。

[英文](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/blob/19111c60a41c0afef2cd6030450733f5e0045bc8/formal/ENDPOINTS.md) · [仓库](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing)

**状态:** 189个模块全新本地编译及官方内核重放通过，739项标准公理报告；41个新增模块，148个冻结复用模块。路径对精确否定显式使用经典 Gelfond–Schneider 特例，预算总定理无此前提。独立公开 GitHub CI 全新编译与内核重放亦通过（189模块、739项标准公理报告），尚无期刊同行评审。 外部 Gelfond–Schneider 定理本身未在此证明包认证。 [GitHub 验证](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/actions/runs/52990865750)。

### QWM-13 — 强积图的量子概率多重分形与对数时间信息尺度

普通强积图真实长期位置概率的共享相位表示、Rényi 维数、谱秩回返律、四环完整符号奇异谱、概率与信息观测量的对数时间高斯过渡，以及多重分形谱相同而四种混合可行性相反的普通匹配耦合图族。

[英文](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/download/v1.0.0/paper-zh.pdf) · [版本](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/tag/v1.0.0) · [复现与审查](https://github.com/Quantum4242/strong-power-quantum-multifractals/blob/f4da352ab09661d62e801a9a28a02a88f258c24c/verification/CI-REPORT.md) · [仓库](https://github.com/Quantum4242/strong-power-quantum-multifractals)

**状态:** 七组编号主定理及四环显式符号奇异谱在所述假设下已形式化；332/332 固定源码（331 个研究模块及1个复用依赖）全新编译和官方 LeanChecker 独立重放通过，1299 项项目标准公理报告及2项单独固定 Matveev 依赖标准公理报告通过。额外解析/计算补充有明确边界，无期刊同行评审。 固定验证报告记录全新 CI 运行53111258244、任务164465506438成功完成。

## 外部平台记录

[OQP A60](https://openquantumproblems.com/p/A60) · [OQP 贡献及审查列表](https://openquantumproblems.com/contributors) · [环图提交及维护者意见 #225](https://github.com/jpbruneton/open_quantum_problems/issues/225) · [Physics Commons PC-91354 接收决定 #14391](https://github.com/OpenRSI-Foundation/physics-commons/issues/14391)。

最新公开 GitHub 发行标签：QWM-01 为 v1.0.1；QWM-02–13 为 v1.0.0，QWM-09 另链接1月1日固定提交修订稿；QWM-R01 学术归属更正版为 v1.1.1。发行版、仓库验证、平台收录或接收、专家评审及期刊发表是不同状态。以上记录不证明期刊或独立领域专家验收；没有外部记录链接者的外部验收状态未核实。

## 相关数学成果

### QWM-R01 — 实正交矩阵最大元素绝对值的锐下界

正交矩阵相干性界、会议矩阵刚性及量子行走应用的独立形式化与解析研究。

[英文](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/download/v1.1.1/main.pdf) · [中文](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/download/v1.1.1/main.zh-CN.pdf) · [版本](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/tag/v1.1.1) · [复现与审查](https://github.com/Quantum4242/orthogonal-matrix-coherence/blob/v1.1.1/ATTRIBUTION.md) · [仓库](https://github.com/Quantum4242/orthogonal-matrix-coherence)

**状态:** 归属更正注明 Lluis Eriksson 的在先重合数学结论，不主张重合成果首创；保留先前版本已验证的 3 个 Lean 模块。

## 历史研究记录

### QWM-H01 — 八格点量子链的显式读出协议

半整数网格上的17时刻显式读出；明确引用在先存在性与支持数上界。

[英文](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/paper/proof.en.md) · [中文](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/paper/P8-quantum-walk.pdf) · [版本](https://github.com/Quantum4242/P8-explicit-readout) · [复现与审查](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/records/prior-art.md) · [仓库](https://github.com/Quantum4242/P8-explicit-readout)

**状态:** 计算机辅助数学证书，未经过 Lean 形式化。

### QWM-H02 — 十九格点路径图上的均匀平均混合

2000 以下的 91 个非负整数读出时刻及独立相位环面证明。

[英文](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/paper/paper-en.pdf) · [中文](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/paper/paper-zh.pdf) · [版本](https://github.com/Quantum4242/P19-uniform-mixing) · [复现与审查](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/records/formalization.md) · [仓库](https://github.com/Quantum4242/P19-uniform-mixing)

**状态:** 精确区间证书；仅部分 Lean 形式化，完整矩阵证明编译未获确认。

## 学术与复现说明

- UAM 指由选定的观测时刻概率分布得到的均匀平均；它与单时刻瞬时均匀混合、固定的长时间 Cesàro 平均不同。
- 所列为公开研究预印本、可复现证明或研究札记，不代表期刊同行评审。形式化、计算证书与解析推论分别注明；以各原仓库最新勘误及核验记录为准。
- 引用请使用每篇论文的原始标题和明确版本。已知在先、同期和重合成果在原文中注明；欢迎有依据的纠错。
- 本索引作为轻量主页，仅收录已经公开的材料。后续只在形成实质性、完整且审查通过的研究成果时加入新论文。各原仓库的许可独立生效。

最近核对：2027-01-01。
