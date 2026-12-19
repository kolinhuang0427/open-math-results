---
source: ECCC TR07-125 (Ali Juma, Valentine Kabanets, Charles Rackoff, and Amir Shpilka, "The Black-Box Query Complexity of Polynomial Summation", Oct 2007, Theorem 17 p. 12 and §6 Open Questions p. 14; unchanged in May 29, 2008 journal preprint JKRS.pdf; published in Computational Complexity 18(1):59–79, Apr 2009, DOI:10.1007/s00037-009-0263-7)
status: reported
owner: scout-2b
updated: 2026-12-12T01:22:15Z
identifiers: ["TR07-125", "10.1007/s00037-009-0263-7", "Juma", "Kabanets", "Rackoff", "Shpilka", "polynomial summation", "query complexity", "non-measurable", "Davies", "ZFC"]
---

# ECCC TR07-125 §6 — Disproof of the Non-Measurable Analogue of Theorem 17 (in ZFC, $k = 1$)

## Exact Primary Source Statement (verbatim, `TR07-125`, p. 12 & §6 p. 14; unchanged in `JKRS.pdf` May 29, 2008, pp. 12 & 14)
> **Theorem 17.** *Suppose there is a possibly infinite list of algorithms $A_1, \dots, A_i, \dots$ acting in a measurable way such that the following holds. For every polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ of degree at most $2$ in each variable, there is an algorithm $A_i$ on the list that given oracle access to $p$, queries $p$ (possibly adaptively) at most $k$ times and outputs $\sum_{\bar b \in \{0,1\}^n} p(\bar b)$. Then $k \ge 2^n$.*
>
> **Open question (§6, p. 14).** *"It is also an open question whether the result of Theorem 17 continues to hold if algorithms are not restricted to act in a measurable way (although any reasonable model of computation is 'measurable')."*

*(Matching TR07-125 p. 12, "a possibly infinite list $A_1, \dots, A_i, \dots$" means a countably infinite list of deterministic oracle procedures $(q, f_1, \dots, f_k)$ over $\mathbb{R}$ without measurability assumptions on the functions $f_j$.)*

## Resolution Summary
- **Result (`PROOF.md`):** **NO (FALSE in $\mathsf{ZFC}$, with no $\mathsf{CH}$ or extra axioms!)** — dropping measurability collapses the lower bound maximally from $k \ge 2^n$ all the way down to **$k = 1$** (which is exact, since $k = 0$ fails by cardinality):
  1. **Theorem 1 (ZFC, $k = 1$ non-adaptive):** For every integer $n \ge 1$, there exists a countable family $\{B_{r, e} : r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ of 1-query non-adaptive deterministic oracle procedures $(q_r, g_{r,e})$ over $\mathbb{R}$ (with moment-curve query points $q_r = (r, r^3, \dots, r^{3^{n-1}})$ and total non-measurable functions $g_{r,e} : \mathbb{R} \to \mathbb{R}$) such that for every polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ of degree at most $2$ in each variable, cofinitely many $r \in \mathbb{N}_{\ge 1}$ admit an $e \in \mathbb{N}$ with $g_{r,e}(p(q_r)) = \sum_{\bar b \in \{0,1\}^n} p(\bar b)$ (in fact, recovering the entire polynomial $p$ itself!). The 1-page self-contained proof generalizes the network-tree decomposition of Roy O. Davies (*J. London Math. Soc.* 38:433–438, 1963) from planar lines (mesh $2$) to $D = 3^n$-dimensional Vandermonde hyperplanes (mesh $D$).
  2. **Corollary 2 (Unbounded degree):** Taking a countable union over all individual degree bounds $d \ge 1$ ($q_r^{(d)} = (r, r^{d+1}, \dots, r^{(d+1)^{n-1}})$) yields a countable 1-query non-adaptive family succeeding on every $p \in \mathbb{R}[x_1, \dots, x_n]$.
  3. **Remark (Choice vs Measurability):** The construction relies essentially on the Axiom of Choice; by contrast, in $\mathsf{ZF} + \mathsf{DC}$ plus *"every subset of $\mathbb{R}$ is Lebesgue measurable"* (consistent relative to an inaccessible cardinal, Solovay 1970), Theorem 17 holds automatically without an explicit measurability restriction.
- **Caveat:** Because Theorem 1 is a transfinite $\mathsf{ZFC}$ construction using AC, `verify.py` verifies every finite algebraic/combinatorial lemma (base-$(d+1)$ bijection, exact Vandermonde determinant, Claim 1(1) separating polynomial, and a finite $\mathbb{F}_{11}$ model of network closure / partition / $\le D - 1$ exception bound), not the transfinite recursion itself. Also note the **main** open question of TR07-125 §6 (query complexity for low-degree polynomials computable by small arithmetic formulas) is separate and explicitly not claimed.
- **Verifier (`verify.py`):** **PASS** under `.venv/bin/python -B -W error -u` (100% pure `int`, zero floats).

## Gate 1 Novelty Check (2026-12-12T01:08–01:14Z UTC)
- `targets/*/TARGET.md` & `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 hits for `TR07-125`, `10.1007/s00037-009-0263-7`, `Juma`, `polysum`, or `polynomial summation` (all `Rackoff` hits are unrelated).
- `tools/isitsolved_watch.py`: 0 hits for `polynomial summation` / non-measurable Theorem 17.
- `JKRS.pdf` (May 29, 2008 journal preprint of *Computational Complexity* 18(1):59–79, 2009): still states this exact open question verbatim in §6 (p. 14).
- Google Search: 0 hits for resolving TR07-125 Theorem 17 without measurability (e.g., via Davies / Axiom of Choice).
