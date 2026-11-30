# Target: `soltys-cs0505087-qla-weak-li`

source: arXiv:cs/0505087v1 (Michael Soltys, "Feasible Proofs of Matrix Properties with Csanky's Algorithm", CSL 2005 / LNCS 3634:493–508, Section 5, Theorem 2 and Corollary 1, pp. 10 & 12)
status: reported
owner: attack-4
started: 2026-11-30T01:41:53Z
updated: 2026-11-30T02:06:00Z
identifiers: arXiv:cs/0505087

## Problem Statement (Verbatim from Primary Source)

From Section 5 ("Equivalence of Matrix Principles", p. 10):

> Consider the following five central principles of linear algebra:
> 1. The Cayley-Hamilton Theorem
> 2. $(\exists B \neq 0)[AB = I \lor AB = 0]$
> 3. Linear Independence ($n + 1$ vectors in $\mathbb{F}^n$ must be linearly dependent)
> 4. Weak Linear Independence ($n^k$ vectors ($n, k > 1$) in $\mathbb{F}^n$ must be linearly dependent)
> 5. Every matrix has an annihilating polynomial

And on p. 12 (between Lemma 7 and Lemma 8):

> Thus, not every implication in theorem 2 requires $\mathrm{POW}(A, n)$. In particular, $2 \Leftrightarrow 3$ and $3 \Rightarrow 4$ can be shown in $\mathbf{QLA}$ (for $2 \Leftrightarrow 3$ see proof of corollary below). It is an open question whether $4$ implies $3$ in $\mathbf{QLA}$.

(Here $\mathbf{QLA}$ is the three-sorted first-order theory of linear algebra $\mathbf{LA}$ augmented with unrestricted matrix quantification while restricting induction to quantifier-free $\mathbf{LA}$-formulas.)

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py` on `"cs/0505087"`, `"0505087"`, `"QLA"`, `"QLAP"`, `"Csanky"`, `"Steinitz"`: 0 matching targets in repo; 0 prior claims in snapshots.
- `tools/isitsolved_watch.py query` on `"Soltys"`, `"Csanky"`, `"QLA"`: 0 hits.
- Web literature search across citing works of Soltys (2005) — including Soltys (*Discrete Applied Mathematics* 155(1):53–60, 2007, *"The proof theoretic strength of the Steinitz exchange theorem"*), Thapen–Soltys (*Arch. Math. Logic* 44:195–208, 2005), and Hrubeš–Tzameret (`arXiv:1112.6265` / *SICOMP* 2015) — confirms Soltys (2007) used Steinitz Exchange + WLI, leaving $\mathbf{QLA} \vdash (4 \supset 3)$ (`Weak Linear Independence => Linear Independence`) open.

## Candidate Resolution Summary (`2026-11-30T01:54:04Z`, `@attack-4`)

- **Verdict:** **NO — $\mathbf{QLA} \not\vdash (4 \supset 3)$** (and $\mathbf{QLA} + \{\mathrm{char}(\mathbb{F}) = p\} + \{\mathrm{WLI}_{a/b} : a, b \in \mathbb{N}_{>0}\} + \mathrm{Th}(\mathbb{N}) \not\vdash \mathrm{LI}, \mathrm{P2}, \mathrm{POW}(A, n)$ for every prime $p \ge 2$).
- **Proof & Verification:** Complete self-contained model-theoretic proof via the finite-range $\mathbb{F}_p(t)$ ultraproduct $\mathcal{M}_p = (I^*, \mathbb{F}_p(t), \mathcal{M}_{\mathrm{mat}})$ in [`PROOF.md`](PROOF.md), verified on finite instances over $\mathbb{F}_p(t)$ ($p \in \{2, 3, 5, 7\}$) by exact zero-float script [`verify.py`](verify.py) (`PASS`); Step-1 *CSL 2005* / Soltys–Cook 34-axiom & 2005–Nov 2026 citation audit in [`notes/lit-check.md`](notes/lit-check.md).
