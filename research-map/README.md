# Uniform mixing in continuous-time quantum walks

[Paper index](../README.md) · [中文](README.zh-CN.md) · [Evidence register](evidence.md) · [Structured records](claims.json)

**[Research priorities and transferable methods](frontier.md) · [Teams, attribution and search record](sources.md)**

2026-12-30 · Global snapshot of public research. Browse by [family](evidence.md#families), [question](evidence.md#questions), [method](evidence.md#methods), [status](evidence.md#status), [evidence](evidence.md#evidence) or [researcher](evidence.md#authors-accounts-and-projects). Each entry links to sources and, where located, code, reviews or corrections.

## Research priorities

| Problem | Boundary of current results | Target |
|---|---|---|
| [Godsil–Zhan §12 Q3](evidence.md#g10) | [Circulants have a reported classification](evidence.md#c10). Linear connections have additional restrictions. | Prove integrality for mixing Cayley graphs on vector spaces over the field of five elements, or find a nonintegral simple counterexample. |
| [Coutinho–Guo 4.6](evidence.md#f11) | [QWM-06](evidence.md#f12) reports a finite exact feasibility test for uniform targets. There are low-dimensional moments on [SRGs](evidence.md#g05). Unattainable boundary points in a [signed model](evidence.md#l05). | Characterize when approximate random-time uniformity on ordinary simple graphs lifts to exact sampling. |
| [Mullin 3.1](evidence.md#f09) · [PC-91354](https://github.com/OpenRSI-Foundation/physics-commons/issues/13195) | [F12](evidence.md#f12) reports an answer to the existence question [F10](evidence.md#f10) (Coutinho–Guo 3.3), pending independent review. | Establish finite order at every mixing time or find a simple-graph counterexample. |
| [Cao–Zhu §6](evidence.md#c11) | Odd primes and their squares work approximately. Even cycles of order ≥6 have an error floor. | Decide approximate instantaneous mixing for C₂₇, then odd prime powers. |
| [Viren §7](evidence.md#t07) | Feasibility, number of times and observation window differ. | Separate minimum free support, prescribed grids and earliest readout horizon. |

## Family cross-check

The default model uses simple unweighted graphs, adjacency evolution and one common time or law for all starts. Approximation means arbitrary accuracy. Every entry inherits the hypotheses and evidence of its source.

| Family | Instantaneous | Approximate instantaneous | Exact random-time average |
|---|---|---|---|
| [Paths P_N, N≥3](evidence.md#p19) | No | No | [For q=N+1 exclude multiples of 15 or 21 and multiples of 6 with q≥12](evidence.md#p14) |
| [Cycles C_n](evidence.md#c06) | Only 3, 4 in the formal reports | [Even orders only 4. Odd primes and squares of odd primes work. Further odd cases require review.](evidence.md#c11) | [All, ≤⌊n/2⌋+1 times](evidence.md#c12) |
| [Complete graphs, n≥2](evidence.md#f02) | 2, 3, 4 | Same by periodicity | [2, 3, 4](evidence.md#f08) |
| [Strongly regular graphs](evidence.md#g04) | Correction proposed in a preprint | Separate integral and nonintegral spectra | [At most two times reported for attainable averages, connected noncomplete case](evidence.md#g05) |
| [Cartesian products](evidence.md#x01) | Common clock | Simultaneous approximation | [Feasible marginals may be incompatible](evidence.md#x03) |
| [Paired affine planes, signed weights](evidence.md#l05) | q<4A | q≤4A | q<4A, with q≤4A for approximate averages |

The fixed [Cesàro limit](evidence.md#f06) is uniform only on K₂ among simple graphs of order ≥2. [Repeated measurement](evidence.md#f04) changes the process and is tracked separately.

**Adjacent questions**　For ranks of the Cesàro mean see [F13](evidence.md#f13) [F14](evidence.md#f14) [F15](evidence.md#f15). With intermediate measurements, see the reported protocols on paths of unbounded diameter [L10](evidence.md#l10) [L11](evidence.md#l11) and the star step lower bound [L12](evidence.md#l12). One-shot conclusions in the table are unchanged.

## Reading the evidence

J denotes a journal or proceedings, P a preprint and R another public record. X tracks computational evidence, L reported formalization and V external reading or checks. The tags are independent. A formal theorem can cover only part of a paper. External reading need not entail peer review. Original corrections govern. A dash indicates no matching code located.

J on F10 and F11 refers to the original questions. See [F12](evidence.md#f12) for evidence about the proposed answers. The [priorities page](frontier.md) explains the ranking. Entries track claims, so several can cite one paper.

AI-assisted synthesis of public sources. Edit [claims.json](claims.json) and run `python3 research-map/build.py` to refresh both registers.
