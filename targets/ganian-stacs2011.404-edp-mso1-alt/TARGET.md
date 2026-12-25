---
slug: ganian-stacs2011.404-edp-mso1-alt
title: "Fixed quantifier alternation depth MSO_1 description of k edge-disjoint paths"
source: "R. Ganian, P. Hliněný, and J. Obdržálek, 'Clique-width: When Hard Does Not Mean Impossible', STACS 2011, LIPIcs vol. 9, pp. 404–415, doi:10.4230/LIPIcs.STACS.2011.404, §4 Question 19 (p. 414)"
doi: "10.4230/LIPIcs.STACS.2011.404"
vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.404/LIPIcs.STACS.2011.404.pdf"
license: "CC-BY-NC-ND 3.0"
venue: "STACS 2011 (LIPIcs vol. 9, pure OA VoR, CC-BY-NC-ND 3.0)"
age_years: 15.8
status: reported
answer: "YES"
owner: scout-1
created: 2026-12-25T08:11:17Z
updated: 2026-12-25T12:19:17Z
---

# Target: Fixed Quantifier Alternation Depth in MSO₁ for `k` Edge-Disjoint Paths

## Exact Open Problem

From Robert Ganian, Petr Hliněný, and Jan Obdržálek, *"Clique-width: When Hard Does Not Mean Impossible"*, *28th Symposium on Theoretical Aspects of Computer Science (STACS'11)*, LIPIcs vol. 9, pp. 404–415, 2011 ([`doi:10.4230/LIPIcs.STACS.2011.404`](https://doi.org/10.4230/LIPIcs.STACS.2011.404), pure OA VoR), Section 4 (*Edge-disjoint paths*), **Question 19** (p. 414):

> *"Notice that the $\mathrm{MSO}_1$ formula $\pi_k$ constructed in the proof of Theorem 17 has quantifier alternation depth growing with $k$. Therefore the worst-case runtime estimate of Corollary 18 coming from [3] has a tower-exponential dependency on the parameter $k$. The question thus is whether an $\mathrm{MSO}_1$ description of the $k$ edge-disjoint paths problem is possible with fixed quantifier alternation depth. (An ad-hoc estimate of the Myhill–Nerode congruence classes of the problem suggests this might be true.)"*

In Theorem 17 / Corollary 18, $G$ is a finite simple digraph (with binary predicate `arc`) or finite simple undirected graph (with binary predicate `edge`), $k \ge 1$ is fixed, and the free vertex variables are $s_1, t_1, \dots, s_k, t_k$.

## Answer Summary

**`YES`**, for both directed simple digraphs and undirected simple graphs, under **both** definitions of quantifier alternation depth (MSO set-quantifier alternation depth and full mixed FO+MSO quantifier alternation depth):

- **Directed simple digraphs** ($\Phi_k^{\mathrm{dir}}$): uses $C_{\mathrm{dir}} = k(k-1)+1$ color sets and $k^3 + k + 1$ existentially quantified vertex sets (zero edge-set variables), with prenex prefix
  $$\exists(\text{sets})\;\forall(\text{sets, verts})\;\exists(\text{sets, verts})\;\forall(\text{verts})\;\psi_{\mathrm{QF}},$$
  giving **full alternation depth $4$** ($\Sigma_4$) and **set-quantifier alternation depth $3$** ($\Sigma_3^{\mathrm{MSO}}$) for every $k \ge 1$.
- **Undirected simple graphs** ($\Phi_k^{\mathrm{und}}$): uses $C_{\mathrm{und}} = 2k(2k-1)+1$ color sets and $4k^3 + 2k^2 + 1$ existentially quantified vertex sets (zero edge-set variables), with prenex prefix
  $$\exists(\text{sets})\;\forall(\text{sets, verts})\;\exists(\text{verts})\;\psi_{\mathrm{QF}},$$
  giving **full alternation depth $3$** ($\Sigma_3$) and **set-quantifier alternation depth $2$** ($\Sigma_2^{\mathrm{MSO}}$) for every $k \ge 1$.

(For $k = 0$, the tautology $\top$ has depth $0$.)

## Key Idea

In a **total-length-minimal** tuple of $k$ pairwise edge-disjoint simple $s_i$–$t_i$ paths $(P_1, \dots, P_k)$, every forward chord $(u, w)$ of $P_i$ (or any chord $\{u, w\}$ in the undirected case) must already belong to $H = \bigcup_{j=1}^k P_j$; otherwise shortcutting $P_i$ along it would strictly decrease $\sum_{j=1}^k |E(P_j)|$. Because $H$ has maximum in- and out-degree at most $k$ (resp. degree at most $2k$), a bounded proper coloring $\mathrm{col}: V \to [C]$ separating vertices with a common in-neighbor (resp. common neighbor) in $H$ lets $\mathrm{MSO}_1$ guess a vertex-set encoding $E_i(x, y)$ of each $P_i$ that retains all true path edges and **zero** forward chords (resp. zero chords at all). In the undirected case $E_i^{\mathrm{und}} = E(P_i)$ outright; in the directed case $E_i^{\mathrm{dir}}$ may still contain backward arcs of $P_i$, which are filtered out non-recursively in constant alternation depth by vertex-minimality (`ψ_min`) plus unique-cut edge-disjointness (`ψ_disj`).

## Files

- `PROOF.md`: complete self-contained proof for both directed and undirected simple (di)graphs, explicit formulas, exact prenex normal form derivation, edge-case checks, and remark on Courcelle tower height.
- `verify.py`: AST-clean zero-float zero-division verifier checking AST construction, prenex conversion & alternation depths, greedy conflict coloring bounds, exact formula semantics over all $2^V$ subsets on adversarial graphs, and exhaustive soundness/completeness on small graphs.
