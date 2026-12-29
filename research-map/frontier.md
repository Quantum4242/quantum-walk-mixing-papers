# Research priorities and transferable methods

[Research map](README.md) · [Teams and attribution](sources.md) · [中文](frontier.zh-CN.md)

2026-12-30 · Ranking considers the precision of the original question, falsifiable intermediate goals, transfer across families and overlap risk. Suggested targets are editorial judgments. Each entry separates published questions, reported results and proposed restrictions.

| Rank | Problem | Minimum useful result | Overlap risk |
|---|---|---|---|
| 1 | Integrality on abelian Cayley graphs [G10](evidence.md#g10) | All dimensions over the field of five elements, or an exact counterexample | High, check the Cao papers first |
| 2 | Exact attainment for random-time averages [F11](evidence.md#f11) | A separation on simple graphs or a transferable equivalence | Medium, specify allowed times |
| 3 | From [F12](evidence.md#f12) to Mullin’s root-of-unity question [F09](evidence.md#f09) | Finite order at every mixing time for an infinite family, or a counterexample | High, separate existence from universality |
| 4 | Approximation on odd prime-power cycles [C11](evidence.md#c11) | Rigorous C₂₇ certificate leading to an infinite family | High, explicitly named |
| 5 | Minimum support and horizon [T07](evidence.md#t07) | Matching bounds in one infinite family | Small instances crowded |

## 1　Integrality over the field of five elements

**Original question**　Godsil–Zhan [§12 questions 2–4](https://arxiv.org/pdf/1504.00721#page=30) distinguish nonlinear connection sets, integrality and rationality of mixing times. Question 3 suggests the five-element field. [Cao–Luo Theorem 1.1](https://arxiv.org/html/2612.38598v1) reports a cyclic-group classification. Neither the linear restriction in [G03](evidence.md#g03) nor [C10](evidence.md#c10) covers arbitrary symmetric connection sets in higher dimension over this field.

**Suggested target**　Let $G=\mathbb F_5^d$ with a generating set $S=-S$ excluding zero. Prove that global IUM forces $2S=S$, or exhibit a mixing example that violates this condition. By [T11](evidence.md#t11), integrality means invariance under all nonzero scalars. Here $-1$ and $2$ generate the required action. Combined with the linear restriction in [G03](evidence.md#g03), a positive result would rule out the entire five-element family.

**Transfer**　A punctured line has two opposite pairs. The obstruction sought is a line contributing exactly one pair. The real character sums lie in $\mathbb Q(\sqrt5)$. Write every nonzero-shift autocorrelation on the dual group as a Laurent equation in at most two basis frequencies. If the spectrum is nonintegral, the nonzero integral valency makes its rational rank two. Using the common-factor arguments of [C05](evidence.md#c05), [C06](evidence.md#c06) and [C10](evidence.md#c10) requires disclosing the [T02](evidence.md#t02) input.

**Using the general criterion**　[F12](evidence.md#f12) reports a test for each algebraic input. Zero trace makes the rational spans of the gaps and the eigenvalues coincide. Thus the nonintegral branch has just two phase variables in every dimension $d$. Group shift autocorrelations by direction and try to rule out common nonunit factors already between two groups. If any survive, rule out reciprocal factors whose real half-angle polynomial takes both strict signs. A common factor alone does not establish a real mixing time.

**Bottleneck**　The cyclic proof isolates a prime-power divisor and exploits a local Galois action. A high-dimensional shift meets many lines and extremal monomials can coincide. First allow one incomplete line, then all incomplete lines in a common plane, with arbitrary complete lines elsewhere. Flat Fourier magnitudes for freely assigned phases still require a common real time realizing those phases.

## 2　The boundary of exact random-time averaging

**Suggested problem**　Extract a falsifiable question from [F11](evidence.md#f11). For a finite connected simple graph, suppose a sequence of time laws gives mean mixing matrices tending to $J/n$. Must one law attain $J/n$? Each law must work for all starting sites. All nonnegative times are allowed. This is an editorial specialization without a separate source number.

**Eliminate easy regimes first**　Let $M(t)$ be the entrywise probability matrix and $K$ its closed convex orbit hull. By [T01](evidence.md#t01) every actual barycenter has a finite representation at actual times. Commensurate gaps give a compact orbit and exact attainment. In the relative interior of $K$, enclose the target in a finite polytope and approximate its vertices by actual orbit points while retaining containment. The remaining candidates lie on the relative boundary for nonperiodic walks. [L05](evidence.md#l05) already separates the notions with signed weights, which leaves the simple-graph restriction essential.

**Discriminant**　Find $W$ with $h(t)=\langle W,M(t)-J/n\rangle\ge0$. Every exact law is concentrated on actual zeros of $h$. If none exist, a separation still needs membership of the target in the closed convex hull. Merely showing $\inf h=0$ is insufficient. Prioritize nonintegral graphs with several spectral levels and enough symmetry to compress observables. Check [G05](evidence.md#g05) before entering the strongly regular case. [T09](evidence.md#t09) supplies the exposed-face language, while [C12](evidence.md#c12) and [P17](evidence.md#p17) give constructive routes under strict slack.

**Available tool and missing result**　[T12](evidence.md#t12) gives the precedent for restricting representing measures by zeros of nonnegative functions. [F12](evidence.md#f12) takes closures of actual orbits after each restriction. Intersecting the original closure with a hyperplane first may retain points never hit by real times. The paper reports a decision for each algebraic input with at most $n^2$ strict dimension drops. The target here is a structural result across simple graphs or an explicit simple-graph separation.

## 3　From existence to constraints on all mixing times

**Scope of 3.3**　[The original question](https://arxiv.org/pdf/2404.02236#page=11) requests necessary and sufficient spectral conditions without a specific time. [F12](evidence.md#f12) uses all endpoint probability residuals at one positive time for finite algebraic Hermitian inputs, including ordinary simple graphs. The paper tests transverse zeros of common reciprocal factors. The [public Lean statement](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/blob/v1.0.0/reproduction/src/IntegratedQuantumSchanuel.lean) uses both strict signs of the real half-angle polynomial. This matches the question in scope. Independent assessment remains outstanding. [L03](evidence.md#l03) gives local structure under additional support hypotheses.

**Next target**　Phase compatibility in [T04](evidence.md#t04) and [C07](evidence.md#c07) controls approximation. [T02](evidence.md#t02) and [T03](evidence.md#t03) supply the transcendence and factor methods. Start with nontrivial integral simple graphs. For $g$ the gcd of absolute nonzero eigenvalues, write all residuals in $z=\exp(ig\tau)$. Prove that every common root on the unit circle is a root of unity, or find a graph violating the conclusion. In association schemes of bounded adjacency-algebra dimension, ask whether projector constraints force the relevant irreducible factors to be cyclotomic. Finding one feasible root, a period or one known mixing time leaves other roots uncontrolled.

**Question and identifier**　[Physics Commons PC-91354](https://github.com/OpenRSI-Foundation/physics-commons/issues/13195#issuecomment-8199925918) uses the operator formulation. The root-of-unity question [F09](evidence.md#f09) is equivalent to $U(m\tau)=I$ for some positive integer $m$. Periodicity at an unrelated time is insufficient. Keep the diagonal zero. The claw mixes at $2\pi/(3\sqrt3)$ and returns at three times that instant. The mixing time itself can be an irrational multiple of π.

## 4　Approximation on odd prime powers

**Public starting point**　[Cao–Zhu §6](https://arxiv.org/pdf/2607.04207#page=17) identifies failure of their construction at higher powers and singles out C₂₇. [Balani §9](https://arxiv.org/pdf/2612.33602#page=9) already characterizes approximation by common zeros on a unit torus. [C09](evidence.md#c09) uses transcendence in addition to finite fibres for the exact exclusion. Finiteness alone cannot exclude approximation.

**Testable target**　On C₂₇ impose reflection symmetry, unit product on each three-element coset and vanishing nonzero-shift autocorrelations simultaneously. A positive certificate must respect all integer relations, or directly give algebraic phases in the basis coordinates of [C07](evidence.md#c07). A negative certificate could use polynomial identities or real algebraic infeasibility. See [C04](evidence.md#c04) for the identity approach. Searching roots of unity of bounded order cannot certify exclusion. The transferable part is the interaction of coset blocks and autocorrelations at order $p^a$.

**Prior work**　[T13](evidence.md#t13) supplies prime-length finiteness. [C09](evidence.md#c09) carries constrained finiteness to prime powers. For approximation, ask if the fibre contains a unimodular point satisfying the full relation lattice.

## 5　Sampling resources and experimental constraints

The first two rows concern the unweighted adjacency path P₈. The remaining rows span several graph families and protocols.

| Resource | Public evidence | Remaining distinction |
|---|---|---|
| Free support | [P08](evidence.md#p08) reports nine positive times. [P09](evidence.md#p09) reports a lower bound of five. | [P10](evidence.md#p10) establishes existence of a minimum. Its numerical value remains undetermined. |
| Horizon $[0,T]$ | [P09](evidence.md#p09) reports a unique nine-point law at first feasibility including 0. | More time or excluding 0 changes the optimization. |
| Prescribed grid | [P14](evidence.md#p14) gives algebraic-step grid existence. [P05](evidence.md#p05) has an explicit 91-point example. | Atom count does not control the last readout time. |
| Clock uncertainty | [P18](evidence.md#p18) treats several delays simultaneously. | Choosing a different law per delay changes the quantifiers. |
| Repeated measurements | [F04](evidence.md#f04) and [L09](evidence.md#l09) count rounds, total time and error. | Rounds are distinct from single-readout support. |

**Priority project**　For the upper bound on cycles in [C12](evidence.md#c12), seek a matching order lower bound or a sublinear construction on an infinite family. Determine which moments the projector products force and bound the lowest rank over all compatible positive semidefinite completions. A particular arbitrary completion cannot supply the lower bound. [T08](evidence.md#t08) describes the one-frequency moment body. [T09](evidence.md#t09) separates worst-case and target-specific support. Several frequencies require an extension argument for truncated positivity. [T10](evidence.md#t10) cautions against inferring a finite semidefinite representation from semialgebraicity alone.

**When can rank determine the minimum number of times?**　Choose an independent gap basis and retain unknown moments in a rectangular frequency box. If every feasible completion has rank at least $r$, any finite actual law needs at least $r$ atoms. For the converse use [T14](evidence.md#t14). A positive semidefinite multilevel Toeplitz completion of rank $r$ below every side length determines $r$ unique torus nodes and positive weights. Check each node against the real-time orbit. If all pass, the bound is tight. An unreachable node rules out that completion only. Other minimum-rank completions must still be considered.

**From support to horizons**　Select a family with quantifiable interior slack in [P14](evidence.md#p14), [P17](evidence.md#p17) or [P21](evidence.md#p21). In the observable space estimate a relative inradius $\rho$ about the target in a finite phase polytope and a Lipschitz bound $L$ for the readout. With $L\delta<\rho$, perturbing the vertices within the same affine hull retains containment and allows exact reweighting. Use [T15](evidence.md#t15) to bound the time to enter each $\delta$-neighbourhood. Supply the frequency normalization and finite-scale Diophantine constants. Dimension growth can destroy the bound. If $\rho=0$, return to the restricted orbit in §2.

## Secondary targets

- **From 4.1 to 4.6.** For the rank-two Cesàro families in [F13](evidence.md#f13) ask if a chosen law can reduce the rank to one, equivalently $J/n$. Compress the Schur products of projectors at each common gap and check which observables survive outside the low-dimensional Cesàro image. The row structure in [F15](evidence.md#f15) concerns the long-time mean. This extension is an editorial proposal distinct from A57.
- **Feedback cost.** Following the existence reports [L10](evidence.md#l10) [L11](evidence.md#l11), require nonnegative walk times and control worst-input expected steps and total evolution time separately. [L12](evidence.md#l12) gives a star benchmark. Inspect where projection conjugations need time reversal.
- **Path products with one clock.** Between the equal-prime obstruction [X01](evidence.md#x01) and distinct-prime construction [X02](evidence.md#x02), classify pairs of odd prime-power moduli. Track the intersection of spectral fields and common frequencies. Pairwise feasibility fails to imply joint feasibility in [X03](evidence.md#x03).
- **Physical couplings.** [L08](evidence.md#l08) allows freely adjustable positive real circulant weights. Fix a geometric decay law and total coupling strength, then study the Fourier target or the weaker flat-modulus target. Specify phase shifters, tunable parameters and evolution time.
- **Unweighted irregular graphs.** For [G12](evidence.md#g12) seek new families outside synchronized products, or exclusion in a recognizable class. The local twin obstruction [L02](evidence.md#l02) gives an initial filter.

These priorities reflect only the public evidence mapped here. Recheck the original problem, citation trail and recent public commits before claiming a new result.
