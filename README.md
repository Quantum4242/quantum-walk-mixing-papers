# Quantum Walk Uniform Mixing — Research Paper Index

English · [中文](README.zh-CN.md) · [Machine-readable index](papers.json)

A curated index of publicly released AI-assisted research on continuous-time quantum-walk uniform mixing, spectral arithmetic, and observation-time sampling. This is a bibliography and reproducibility guide, not a claim of an unrestricted classification theorem. Each entry links to the original, independently maintained repository and a fixed paper edition; no manuscripts or proof packages are duplicated here.

## Global research map

[English map](research-map/README.md) · [中文](research-map/README.zh-CN.md) · [Sources and code by graph family](research-map/evidence.md) · [Machine-readable records](research-map/claims.json)

The series index below remains independent. The map also tracks external papers, public proof projects, corrections and open questions.

## Research review

### QWM-S01 — Uniform Mixing in Continuous-Time Quantum Walks: Graph Classifications and a Unified Spectral Framework

Field-wide review of mixing notions, graph-family classifications, spectral–phase–moment tools, research results and open problems, including selected analytic deductions on decidability boundaries.

[English](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/review-en.pdf) · [中文](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/review-zh.pdf) · [Edition](https://github.com/Quantum4242/quantum-uniform-mixing-review/releases/tag/v0.4.3) · [DOI](https://doi.org/10.5281/zenodo.25905722) · [Verification / provenance](https://github.com/Quantum4242/quantum-uniform-mixing-review/blob/60c0faf7d439ea8b62eeb3adec842aaacbaa56d6/AUDIT.json) · [Repository](https://github.com/Quantum4242/quantum-uniform-mixing-review)

**Status:** Public bilingual research preprint, 36 English and 31 Chinese pages; 105 references, 10 figures, 9 tables per language. Selected claims reviewed, 146 exact algebraic and 61 numerical identity checks; individual prior formalization scopes cited, no blanket Lean certificate or journal peer review.

## Research themes

- **Graph-family classification:** random-time uniform average mixing on paths, cycles, and Cartesian products.
- **Spectral arithmetic and structure:** rationally independent spectral gaps, weighted affine-plane mixing thresholds, and sampling rigidity.
- **General decision theory:** finite algebraic spectral tests for instantaneous and random-time uniform mixing (QWM-06).
- **Spectral counterexamples:** nonintegral Cayley graph families with exact global instantaneous mixing (QWM-07).
- **Graph-family classification:** complete wheel-graph random-time uniform average mixing and sampling-clock rigidity (QWM-08).
- **Structural Cayley criteria:** Hamming quotients, Walsh clocks, inverse design and coupled ordinary graphs (QWM-09).
- **Complement product rigidity:** all-time converse and mixed Hamming complement classification (QWM-10).
- **Strong-product mixing and resources:** depth-invariant four-mode mixing and finite readout budgets, all-depth path classification (QWM-11).
- **Complete bipartite strong-product classification:** four mixing modes and sharp observation budgets (QWM-12).
- **Strong-power multifractals and information scaling:** probability singularity spectra, logarithmic-time crossovers and mixing discrimination (QWM-13).
- **Mathematical tools:** reusable matrix inequalities, exact algebra, and checkable proofs.

## Core research papers

### QWM-01 — Arithmetic Classification of Uniform Average Mixing on Open Quantum Spin Chains

All-length arithmetic classification for paths; prescribed algebraic-step grid existence and a finite support upper bound.

[English](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/PathUAM-CP529-main-en.pdf) · [中文](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/PathUAM-CP529-main-zh.pdf) · [Edition](https://github.com/Quantum4242/path-uniform-mixing-classification/releases/tag/v1.0.1) · [Verification / provenance](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/REPRODUCIBILITY.md) · [Repository](https://github.com/Quantum4242/path-uniform-mixing-classification)

**Status:** Historical Lean production certification completed; enhanced independent kernel replay and third-party fresh-project replay remain incomplete. Credits contemporaneous overlapping work. Frozen CP492 evidence records 1,209/1,209 modules, 9,957 module and 9,984 root audit targets (overlapping). OQP A60 lists this as one of four claimed proofs; its Lean-verified badge refers to Kuprel's separate development, not this one.

### QWM-02 — Uniform Average Mixing of Continuous-Time Quantum Walks on All Cycle Graphs

Every ordinary cycle admits random-time UAM; at most floor(n/2)+1 observation times. This is an upper bound, not a minimum.

[English](https://github.com/Quantum4242/cycle-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/cycle-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/cycle-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/cycle-uniform-mixing/actions/runs/51961093053) · [Repository](https://github.com/Quantum4242/cycle-uniform-mixing)

**Status:** 361/361 project modules freshly compiled and officially replayed on standalone CI with zero checked-object reuse. OQP #225 records maintainer review of the full manuscript/supplement, arithmetic rerun and independent numerical checks; Lean statements inspected, build not rerun externally. Listed as progress on the residual graph-family question of A60, not a separate OQP verification badge or journal peer review.

### QWM-03 — Uniform Average Mixing on Cartesian Products of Complete and Complete Bipartite Graphs

Classification of arbitrary unweighted Cartesian products in the stated families, and arbitrary positive direction weights for their two-factor products.

[English](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/download/v1.0.0/product-core-en.pdf) · [中文](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/download/v1.0.0/product-core-zh.pdf) · [Edition](https://github.com/Quantum4242/cartesian-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/cartesian-uniform-mixing/blob/7187eebf636bc6a97cc0a6a2cee584f3fb99459f/VERIFICATION.md) · [Repository](https://github.com/Quantum4242/cartesian-uniform-mixing)

**Status:** 49 Lean modules, 154 standard-only axiom reports; fresh local and standalone GitHub replays passed. OQP A60 references this graph-family result; no separate external acceptance or replay is established by that mention.

### QWM-04 — Local Instantaneous Uniform Mixing with Rationally Independent Spectral Gaps

Local instantaneous uniform mixing classification in the rationally independent supported-gap sector, including synchronization.

[English](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/download/v1.0.0/independent-mixing-en.pdf) · [中文](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/download/v1.0.0/independent-mixing-zh.pdf) · [Edition](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/local-instantaneous-uniform-mixing/actions/runs/52450351915) · [Repository](https://github.com/Quantum4242/local-instantaneous-uniform-mixing)

**Status:** 101 custom source modules (95 legacy, six interfaces/linking); three GitHub verification jobs passed. Main local classification and synchronization formalized with the pinned published Schanuel theorem linked; no new axiom, no new independent replay of the entire 1,710-module upstream proof. Unrestricted global classification and separate formalization of two analytic example families are not claimed.

### QWM-05 — Uniform Mixing and Sampling Rigidity in Weighted Affine-Plane Quantum Walks

Four-way exact/approximate, instantaneous/random-time mixing thresholds for a paired-spectrum signed weighted affine-plane family, admissible-time-set transfer, and sampling rigidity.

[English](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/download/v1.0.0/affine-mixing-en.pdf) · [中文](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/download/v1.0.0/affine-mixing-zh.pdf) · [Edition](https://github.com/Quantum4242/affine-plane-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/affine-plane-uniform-mixing/actions/runs/52459338210) · [Repository](https://github.com/Quantum4242/affine-plane-uniform-mixing)

**Status:** 52 Lean modules; 184 standard-only axiom reports; both CI jobs passed. Additional protocol/arithmetic corollaries are analytic. The 52-module revision's GitHub run #2 succeeded; analytic Section 5's arbitrary-rank character exclusion explicitly assumes Schanuel and is not end-to-end Lean verified.

### QWM-06 — Decidability of Instantaneous and Random-Time Uniform Mixing for Finite Algebraic Hamiltonians

Finite time-independent spectral decisions for global instantaneous uniform mixing (Coutinho–Guo 3.3) and exact Borel-law random-time uniform mixing (a specific target in 4.6).

[English](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/quantum-uniform-mixing-decidability/blob/v1.0.0/reproduction/VERIFICATION.md) · [Repository](https://github.com/Quantum4242/quantum-uniform-mixing-decidability)

**Status:** 80 local modules freshly compiled and individually replayed; 276 standard-only axiom reports and 21 exact random-time cases. Pinned external dependencies reused; no whole-upstream independent replay or peer review. The linked decision theorem uses the named published Schanuel proof, without adding an axiom; full upstream replay remains outside this verification. The Python prototype is not a formally verified general QE solver.

### QWM-07 — Nonintegral Cayley Graphs with Instantaneous Uniform Mixing

Explicit connected unweighted Cayley graph family on elementary abelian groups of every prime exponent p≥5, mixing at 2π/p² with an irrational adjacency eigenvalue and an infinite-order propagator eigenphase. Counterexamples to Mullin 9.1.1, Godsil–Zhan Q3 and Coutinho–Guo OP 3.1 (PC-91354).

[English](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/download/v1.0.0/cayley-en.pdf) · [中文](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/download/v1.0.0/cayley-zh.pdf) · [Edition](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/blob/0469f87c9f67e0ddb5342252c0ba88c8794ad275/VERIFICATION.md) · [Repository](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing)

**Status:** 15 project modules passed fresh local builds and official LeanChecker replay; standalone GitHub replay also passed. Standard axioms only; analytic extensions marked separately; no journal peer review. [GitHub replay](https://github.com/Quantum4242/nonintegral-cayley-uniform-mixing/actions/runs/52643243255).

**Submission:** [Physics Commons PC-91354 · #14391](https://github.com/OpenRSI-Foundation/physics-commons/issues/14391) (accepted 30 December 2026 as AI-checked with contributor credit; expert evaluation pending; not journal peer review).

### QWM-08 — Uniform Average Mixing of Continuous-Time Quantum Walks on Wheel Graphs

All ordinary adjacency wheels W_n=K_1∨C_n admit global random-time uniform average mixing exactly when n≠4 (n≥3 rim vertices). At most floor(n/2)+1 positive observation times after any prescribed bound; exact laws supported on the discrete hub clock; no atomless exact law; explicit 1/20 error-gap obstruction for W_4.

[English](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-en.pdf) · [中文](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-zh.pdf) · [Mathematical supplement](https://github.com/Quantum4242/wheel-uniform-mixing/releases/download/v1.0.0/wheel-supplement.pdf) · [Edition](https://github.com/Quantum4242/wheel-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/wheel-uniform-mixing/blob/ba106bfb8638238c9ea61abb77fb36851768fd54/VERIFICATION.md) · [Repository](https://github.com/Quantum4242/wheel-uniform-mixing)

**Status:** 680 modules, 64,304 Lean source lines; complete fresh local compilation and stock LeanChecker replay passed with pinned upstream dependencies. Prior GitHub CI stopped on runner termination; no successful CI claim. No journal peer review. OQP A60 references the wheel result, without a separate acceptance or externally rerun proof established by that mention.

### QWM-09 — Uniform mixing on Hamming quotients and exponent-four Cayley graphs

Natural Hamming zero-coset criterion; all-time low-density quotient and independent-direction classifications, dyadic Walsh permutation clocks, rank-one inverse design and coupled ordinary graphs with a two-time sampling minimum. No unrestricted structural Q2 or general Q4 claim.

[English](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/paper-en.pdf) · [中文](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/paper-zh.pdf) · [Original release v1.0.0](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/355bc823b7ee55742e378cb5a446f890dd003bce/verification/ACCEPTANCE.md) · [Repository](https://github.com/Quantum4242/hamming-cayley-uniform-mixing)

[Relation criterion supplement](https://github.com/Quantum4242/hamming-cayley-uniform-mixing/blob/60fb7b7a7acf4f0a1c1452546d9837e45a9fdbc5/supplement/relation-criterion/README.md)

**Status:** 148 project modules (98 research modules), staged clean compilation and stock LeanChecker replay passed; 728 standard-only reports, including 485 research reports. Pinned Mathlib caches reused. Analytic supplements marked separately; not journal peer review. The 1 January 2027 manuscript revision explicitly states the general joint relation-code criterion and four-mode bridge; QWM-06 is reused, and the separately archived 14 adapter modules (75 standard-only reports) retain their recorded verification boundaries.

### QWM-10 — Clock rigidity and uniform mixing of complements of Cartesian products

All-real-time complement converse for regular Cartesian products; four-mode classification of mixed Hamming complements; exact and approximate law rigidity and repeated-factor obstructions.

[English](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/cartesian-complement-uniform-mixing/blob/9d0a6c40f77450150c95c098bc22832c3b69407d/FORMALIZATION.md) · [Repository](https://github.com/Quantum4242/cartesian-complement-uniform-mixing)

**Status:** 72 project modules (70 research modules), clean compilation and stock LeanChecker replay passed; 338 standard-only research axiom reports. Pinned Mathlib caches reused; alternative arithmetic route is analytic; not journal peer review.

### QWM-11 — Uniform Mixing and Readout Resources on Strong Products with Four-Cycles

Four-mode and fixed approximate-support invariance at every positive strong-product depth; all-depth path classification, exact clock rigidity and finite spectral saturation. Optimal waiting-time exponents and sharp finite-support tradeoffs are analytic.

[English](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/blob/1936128a00a19f2a51b5ffbfe6a838cb7e2179cd/formal/ENDPOINTS.md) · [Repository](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing)

**Status:** 148 project modules, 13,864 Lean source lines (including reused modules); fresh local compilation and official LeanChecker replay passed with 536 standard-only axiom reports. Pinned Mathlib cache reused; independent GitHub CI clean compilation and kernel replay also passed. No journal peer review. [GitHub replay](https://github.com/Quantum4242/four-cycle-strong-product-uniform-mixing/actions/runs/52968684516).

### QWM-12 — Uniform Mixing and Observation Budgets in Strong Products of Complete Bipartite Graphs

Full four-mode classification for arbitrary nonempty strong products of complete bipartite graphs and sharp least fixed approximate observation budgets; factor marginals, non-torsion path-pair saturation, claw powers, and nine forbidden subproducts.

[English](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/blob/19111c60a41c0afef2cd6030450733f5e0045bc8/formal/ENDPOINTS.md) · [Repository](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing)

**Status:** 189 modules from a new local output directory compiled and officially replayed, 739 standard axiom reports; 41 new modules and 148 frozen reused modules. Exact P3 strong P3 exclusion explicitly uses the classical Gelfond–Schneider special case; the budget endpoint has no such premise. Independent public GitHub CI fresh compilation and kernel replay also passed (189 modules, 739 standard-only reports); no journal peer review. The external Gelfond–Schneider theorem itself is not certified in this bundle. [GitHub verification](https://github.com/Quantum4242/complete-bipartite-strong-product-uniform-mixing/actions/runs/52990865750).

### QWM-13 — Multifractal quantum probabilities and logarithmic-time information scaling on strong graph powers

Exact shared-phase representation of actual long-time position probabilities on strong graph powers; Rényi dimensions, spectral-rank return law, full C4 symbolic singularity spectrum, logarithmic-time Gaussian crossover of probability and information observables, and ordinary matching-coupled families with identical multifractal spectra but opposite four-mode mixing feasibility.

[English](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/download/v1.0.0/paper-en.pdf) · [中文](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/download/v1.0.0/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/strong-power-quantum-multifractals/releases/tag/v1.0.0) · [Verification / provenance](https://github.com/Quantum4242/strong-power-quantum-multifractals/blob/f4da352ab09661d62e801a9a28a02a88f258c24c/verification/CI-REPORT.md) · [Repository](https://github.com/Quantum4242/strong-power-quantum-multifractals)

**Status:** Seven numbered main theorem families and explicit C4 symbolic spectrum formally verified under their stated hypotheses. 332/332 pinned sources (331 research modules and one reused dependency) freshly compiled and independently replayed by official LeanChecker, 1,299 standard project axiom reports plus 2 standard-only reports for the separately pinned external Matveev result. Additional analytic/computational supplements are explicitly delimited; no journal peer review. Clean CI run 53111258244, job 164465506438, completed successfully, as documented in the pinned report.

## External platform records

[OQP A60](https://openquantumproblems.com/p/A60) · [OQP contributor/review listing](https://openquantumproblems.com/contributors) · [Cycle submission and maintainer review #225](https://github.com/jpbruneton/open_quantum_problems/issues/225) · [Physics Commons PC-91354 decision #14391](https://github.com/OpenRSI-Foundation/physics-commons/issues/14391).

The latest public GitHub release tag for QWM-01 is v1.0.1; QWM-02–13 use v1.0.0. QWM-09 links a separately pinned 1 January revision. QWM-R01's attribution correction is v1.1.1. Release, repository verification, platform listing or acceptance, expert review and journal publication are distinct. No journal acceptance or independent expert acceptance is established by these records; where no external record is linked, status remains unverified.

## Related mathematical work

### QWM-R01 — Sharp Entrywise Bounds for Real Orthogonal Matrices

Independent matrix-level formalization of coherence bounds, conference-matrix rigidity and analytic quantum-walk applications.

[English](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/download/v1.1.1/main.pdf) · [中文](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/download/v1.1.1/main.zh-CN.pdf) · [Edition](https://github.com/Quantum4242/orthogonal-matrix-coherence/releases/tag/v1.1.1) · [Verification / provenance](https://github.com/Quantum4242/orthogonal-matrix-coherence/blob/v1.1.1/ATTRIBUTION.md) · [Repository](https://github.com/Quantum4242/orthogonal-matrix-coherence)

**Status:** Prior-work correction credits Lluis Eriksson's earlier overlapping mathematical results. No originality claim for overlap; 3 Lean modules from the prior verified edition.

## Earlier research notes

### QWM-H01 — An explicit 17-time sampling law for uniform average mixing on the eight-vertex path

Explicit half-integer 17-time readout; prior existence and support upper bound credited.

[English](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/paper/proof.en.md) · [中文](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/paper/P8-quantum-walk.pdf) · [Edition](https://github.com/Quantum4242/P8-explicit-readout) · [Verification / provenance](https://github.com/Quantum4242/P8-explicit-readout/blob/01979252c88551039cec7228d3103c142c8c09e5/records/prior-art.md) · [Repository](https://github.com/Quantum4242/P8-explicit-readout)

**Status:** Computer-assisted certificates; not Lean-formalized.

### QWM-H02 — Uniform average mixing on the nineteen-vertex path

91 distinct nonnegative integer readout times below 2000; separate phase-torus proof.

[English](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/paper/paper-en.pdf) · [中文](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/paper/paper-zh.pdf) · [Edition](https://github.com/Quantum4242/P19-uniform-mixing) · [Verification / provenance](https://github.com/Quantum4242/P19-uniform-mixing/blob/ae1640fdb84f90356b72a155a3c99a7062fe49d6/records/formalization.md) · [Repository](https://github.com/Quantum4242/P19-uniform-mixing)

**Status:** Exact interval certificates; partial Lean formalization only, no confirmed full matrix proof build.

## Scientific and reproducibility notes

- UAM here means a uniform average under a chosen observation-time probability law. It is distinct from instantaneous uniform mixing and the fixed long-time Cesàro average.
- Entries are public research preprints, reproducibility packages, or working notes, not journal peer-reviewed papers. Formalized theorems, computational certificates, and analytic corollaries have distinct status; the original repositories govern corrections and verification boundaries.
- Cite the original paper title and a specific edition. Prior and contemporaneous overlapping work is credited in the individual manuscripts. Evidence-based corrections are welcome.
- This lightweight index only links to public materials. New papers are added after substantial coherent progress and a satisfactory provenance, proof, and reproducibility review. The original repositories retain their own licenses.

Last checked: 2027-01-01.
