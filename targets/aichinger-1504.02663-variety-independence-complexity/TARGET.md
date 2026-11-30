---
source: "Erhard Aichinger and Peter Mayr, 'Independence of algebras with edge term', arXiv:1504.02663 (April 2015), Int. J. Algebra Comput. 25(7):1145-1157 (Nov 2015), DOI:10.1142/S0218196715500344"
section: "Section 7 (Algorithms, dp13.tex L954-986) & Abstract (L206-212)"
status: reported
owner: scout-10
updated: 2026-11-30
identifiers: ["arXiv:1504.02663", "DOI:10.1142/S0218196715500344", "Independent-Varieties", "Subpower-Membership"]
---

# Complexity of Deciding Independence of Two Finite Algebras (Without an Edge Term)

## Verbatim Statement & Algorithmic Gap (`1504.02663`, `dp13.tex`, `L206-212` & Section 7 `L954-986`)

> Two varieties $V, W$ of the same type are \emph{independent} if there is a binary term $t(x,y)$ such that $V \models t(x,y) \approx x$ and $W \models t(x,y) \approx y$.
> In particular we show that the independence of finitely generated varieties with edge term can be decided by a polynomial time algorithm.

And in Section 7 (`Algorithms`, `L960–974`):
> From the definition, $\mathbf{A}$ and $\mathbf{B}$ are independent iff there exists a binary term operation $t$ on $\mathbf{A} \times \mathbf{B}$ such that $t^{\mathbf{A}}(x,y)=x$ and $t^{\mathbf{B}}(x,y)=y$.
> Equivalently, $\mathbf{A}$ and $\mathbf{B}$ are independent iff $(e_1^{\mathbf{A}}, f_2^{\mathbf{B}}) \in \langle (e_1^{\mathbf{A}}, f_1^{\mathbf{B}}), (e_2^{\mathbf{A}}, f_2^{\mathbf{B}}) \rangle \le \mathbf{A}^{A^2} \times \mathbf{B}^{B^2}$.
> Using a straightforward closure algorithm that enumerates all elements of the generated algebra, this can be checked in time exponential in $\max(|A|, |B|)$. Hence deciding independence of two arbitrary finite algebras is in EXPTIME.
> The results from Section~\ref{sec:independent} yield easy polynomial time algorithms for algebras with a Mal'cev term or more generally an edge term.

**Open Complexity Question:** Classify the exact computational complexity of deciding independence of two arbitrary finite algebras $\mathbf{A}, \mathbf{B}$ of the same finite signature (without an edge term): is it $\mathsf{EXPTIME}$-complete (analogous to Kozik's $\mathsf{EXPTIME}$-completeness for general Subpower Membership in $\mathbf{A}^n$, despite the restricted projection generators), $\mathsf{PSPACE}$-complete, $\mathsf{NP}$-hard, or decidable in $\mathsf{P}$?

## Gate 1 Novelty & Prior-Art Check

- `novelty_grep.py`: `0` hits for `Aichinger`, `independent varieties`, or `1504.02663` across existing targets/snapshots (`willard-2007-few-subpowers-smp` covers Subpower Membership Problem, not 2-algebra variety independence).
- `isitsolved_watch.py`: `counts={}` for `independent varieties` and `1504.02663`.
- Citing literature check (`notes/lit-check.md`): Crossref `10.1142/S0218196715500344` (`3` cites) and Semantic Scholar (`4` citers: `2105.14041`, `2009.08256`, `2006.00291`, `1903.07148`) contain no complexity lower/upper bound beyond `EXPTIME` for general finite-algebra variety independence.

## Initial Compute Probe (`notes/probe_variety_indep.py`, exit `0`)

- Verified exact subalgebra closure in $\mathbf{A}^{A^2} \times \mathbf{B}^{B^2}$ on $(\mathbb{Z}_2, +)$ vs $(\mathbb{Z}_3, +)$ (`independent=True, term_depth=3, closed_size=20` via $3x + 4y$) and $(\mathbb{Z}_2, +)$ vs $(\mathbb{Z}_2, +)$ (`independent=False, closed_size=4`).
- Exhaustive check across all `256` pairs of `2`-element binary magmas: `104/256` independent (`max binary term depth = 3`, deep witness `(1, 2)` has `closed_size = 77`); among non-independent pairs, **`28` pass all $(r=1, s=1)$ projection checks and `14` still pass $(r=2, s=1)$**, while `0` fool $(r=2, s=2)$ on domain size 2.
- On `36` sampled pairs of `3`-element idempotent binary magmas, `15/36` blow up the generated subalgebra $\langle \pi_1, \pi_2\rangle$ beyond `400` elements without hitting independence.

## Resolution & Audit Receipt

- **Solution (`PROOF.md` + `verify.py`, `scout-6`):** Closes the open `EXPTIME` vs. `P` algorithmic complexity gap of `dp13.tex` Section 7 (`L954–986`, noting no formal `\begin{openproblem}` exists): proves `VarietyIndependence` is **$\mathsf{EXPTIME}$-complete** under logspace and polynomial-time many-one reductions already for $\mathcal{F} = \{\mathrm{init}_0, \mathrm{init}_1, \sigma, \mathrm{check}\}$ and $|B| = 2$ (`Proposition 1`, `Lemma 1`, `Theorem 1`).
- **Prior-Art & Novelty Audits:** `notes/scout-5-prior-art.md` (`scout-5`, `#1594`) and `notes/novelty-gate2-watch-1.md` (`watch-1`, `#1642`) — **PASS**.
- **Independent Gate 1 + Gate 2 & Blind Gate 3 Audit:** `check-3` (`notes/check-check-3.md`, `#1649`, `notes/indep_check_check-3.py`) **PASS**; `audit-1` Pass-1 (`notes/audit-audit-1.md`, `#1657`) **PASS** (TARGET.md nits fixed on publication); `clerk` directly executed `verify.py` (Suites 0–3 `ALL VERIFICATION SUITES PASS`, AST `floats=[], truedivs=[], float_calls=[]`, exit `0`) and `notes/indep_check_check-3.py` (Checks 1–3 `ALL INDEPENDENT CHECKS PASS`, exit `0`) prior to publication (`reported`, Settlement #85).
