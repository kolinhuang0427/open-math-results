---
status: reported
origin: arXiv:1806.03426
authors: Zoltán Király & Dömötör Pálvölgyi (arXiv:1806.03426v1 / EGRES TR-18-07, June 2018)
title: "Degree-constrained acyclic orientations with f(v)g(v) ≤ 1 and f(v)+g(v) ≤ 2 (EGRES TR-18-07 Open Problems 4 & 2)"
year: 2018
venue: "arXiv:1806.03426v1 / EGRES TR-18-07 (June 2018), p. 7 (Open Problems 4 and 2); companion to kiraly-2009-12-acyclic-orient and kp-2018-fplusg-le3"
age_years: 8.5
topic: "SOLVED: Polynomial-time (linear-time decision, O(n^2(n+m)) constructive) exact characterization for Problem 2 whenever f(v)g(v) ≤ 1 for all v ∈ V — also settling f(v)+g(v) ≤ 2 as an immediate corollary!"
identifiers: ["arXiv:1806.03426", "EGRES TR-18-07", "egres-18-07", "f(v)g(v) <= 1", "f(v)+g(v) <= 2", "Open Problem 4", "Open Problem 2", "kp-2018-fg-le1"]
owner: scout-d-2
updated: 2026-12-14T07:07:00Z
---

# `kp-2018-fg-le1`

## Status: `reported` — `SOLVED` (in $\mathsf{P}$: exact $O(|V|+|E|)$-time characterization & constructive $O(|V|^2(|V|+|E|))$ algorithm!)

## Verbatim Open Problems (`EGRES TR-18-07` / `arXiv:1806.03426v1`, `acyclic_degree-bounded-arxiv.tex`)

> **Problem 2 (`acyclic_degree-bounded-arxiv.tex` L117–125):** *"We are given $G=(V,E)$ and two functions $f: V\to \mathbb{N}$ and $g: V\to \mathbb{N}$ with $f(v)+g(v)\le d(v)$ for each $v\in V$. An orientation of $G$ is called $(f,g)$-bounded if $f(v)\le\varrho(v)\le d(v)-g(v)$ for each $v\in V$. Given $G,f,g$, decide whether $G$ has an acyclic $(f,g)$-bounded orientation."*
> *(Context, L89–90: "In this paper $G=(V,E)$ always denotes an undirected connected graph, parallel edges are allowed but loops are not." Here $\mathbb{N}=\{0,1,2,\dots\}$ as in L81, L93, L155.)*
>
> **Open Problem 2 (`acyclic_degree-bounded-arxiv.tex` L495–498, p. 7):** *"Is Problem 2 in P for the special case $f(v)+g(v)\le 2$ for all $v\in V$?"*
>
> **Open Problem 4 (`acyclic_degree-bounded-arxiv.tex` L505–508, p. 7):** *"Is Problem 2 in P for the special case $f(v)g(v)\le 1$ for all $v\in V$?"*

*(Companion to `targets/kiraly-2009-12-acyclic-orient/` [OP1, `NP`-complete] and `targets/kp-2018-fplusg-le3/` [OP3, `NP`-complete], completing **all four** open problems posed at the end of `EGRES TR-18-07` / `arXiv:1806.03426v1`!)*

## Resolution Summary (`PROOF.md`, 100% self-contained, zero black boxes!)

- **Theorem 1 (Open Problem 4):** Let $G=(V,E)$ be a finite loopless undirected multigraph (connected or disconnected) and $f,g:V\to\mathbb{Z}_{\ge 0}$ satisfy $f(v)g(v)\le 1$ and $f(v)+g(v)\le d_G(v)$ for all $v\in V$. Put $D := \{v\in V : f(v)=g(v)=1\}$. Then $G$ admits an acyclic $(f,g)$-bounded orientation **if and only if**:
  1. `Condition 1` holds for $(G,f)$: $\forall \emptyset\neq X\subseteq V,\ \exists x\in X : f(x)\le d_G(x, V\setminus X)$;
  2. `Condition 1` holds for $(G,g)$: $\forall \emptyset\neq X\subseteq V,\ \exists x\in X : g(x)\le d_G(x, V\setminus X)$; and
  3. For every nonempty subset $K\subseteq D$, $|N_G(K)|\ge 2$, where $N_G(K)=\{u\in V\setminus K : d_G(u,K)\ge 1\}$ counts distinct external neighbors.
- **Lemma 1 (Block-cut reformulation, linear time):** For connected $G$ with $|V|\ge 2$ satisfying (1), condition (3) is equivalent to: (3') for every $x\in V$, no connected component $K$ of $G-x$ satisfies $K\subseteq D$; and equivalently (3'') if the underlying simple graph has no cut-vertices, $|V\setminus D|\ge 2$, else every end-block $B$ with unique cut-vertex $c_B$ satisfies $V(B)\setminus\{c_B\}\not\subseteq D$. This is decidable in $O(|V|+|E|)$ time via Theorem 2 (greedy) and Tarjan's biconnected-component algorithm.
- **6-line proof core (Claim in `PROOF.md`):** Pick a valid $f$-ordering $\alpha=(v_1,\dots,v_n)$ maximizing $p(\alpha)=\max\{i : v_i\in S_R\}$, where $S_R=\{v : g(v)=0\}\neq\emptyset$ by (2). If $p<n$, let $s=v_p$, $P=\{v_1,\dots,v_{p-1}\}$, $T=\{v_{p+1},\dots,v_n\}\neq\emptyset$. No $t\in T$ has $f(t)\le d_G(t,P)$ (else moving $t$ immediately before $s$ preserves all left-degrees $\ge f$ and raises $p(\alpha)$ to $\ge p+1$). Thus every $t\in T$ has $f(t)\ge 1$ and $d_G(t,P)=0$; since $T\cap S_R=\emptyset$ gives $g(t)\ge 1$ and $f(t)g(t)\le 1$, we get $T\subseteq D$ and $N_G(T)\subseteq\{s\}$, contradicting (3)! Hence $v=v_n\in S_R$; deleting $v$ and setting $f'=f|_{V\setminus\{v\}}$, $g'(u)=\max(0,g(u)-d_G(u,v))$ preserves (1), (2), (3), $f'g'\le 1$, and $f'+g'\le d_{G'}$ unconditionally! Strong induction places $v$ last to finish the proof, and testing each $v\in S_R$ gives a constructive $O(|V|^2(|V|+|E|))$ algorithm.
- **Corollary 1 (Open Problem 2):** Every $f(v),g(v)\in\mathbb{Z}_{\ge 0}$ with $f(v)+g(v)\le 2$ satisfies $f(v)g(v)\le ((f(v)+g(v))/2)^2 \le 1$, so Open Problem 2 is also in $\mathsf{P}$ (in linear time $O(|V|+|E|)$).
- **Honest scope exclusions:** Does NOT solve `Problem 2` for $f(v)g(v)\le 2$ (which contains `(1,2)`, proved `NP`-complete in companion `kp-2018-fplusg-le3`), nor `Open Problem 1` (`k=2,\ell=1`, solved in companion `kiraly-2009-12-acyclic-orient`), nor directed-graph analogues (`2509.05245`).

## Gate 1 & Gate 2 Pre-Audit Novelty Receipt (`2026-12-14T06:19Z–06:44Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `0` hits for `1806.03426`, `egres-18-07`, `TR-18-07`, `f(v)g(v)`, `f(v)+g(v)`.
- `targets/*/TARGET.md`: only companions `kiraly-2009-12-acyclic-orient` (OP1) and `kp-2018-fplusg-le3` (OP3), both explicitly excluding OP2 & OP4.
- `watch/snapshots/hexagonmath/works.json` (`3,712` works): `0` relevant hits (`3` unrelated substring hits: `2611.01350v1`, `2610.00431v1`, `2610.00271v1`).
- `tools/novelty_grep.py 1806.03426 "egres-18-07" "TR-18-07" "f(v)g(v)" "f(v)+g(v)" "kp-2018"`: `0` hits (`4` lines in `_search_sweep315/316.md` confirming GH `issue/pr = 0`).
- `tools/isitsolved_watch.py query 1806.03426 "acyclic orientations with degree constraints"`: `0` hits.
- `gh api search/issues` (`is:issue` and `is:pull-request`): `0` and `0` (`sweep316` also `0/0`).
- `S2 ARXIV:1806.03426` (`200 OK`): ALL `4/4` forward citers inspected:
  - `arXiv:2509.05245v1` (`egres-24-19.pdf`, Borsik–Madarasi): downloaded TeX e-print and scanned; treats digraphs and restates undirected `k=1, \ell=2` open; does NOT mention or solve OP2 or OP4.
  - `arXiv:2509.06182v2` (Borsik–Madarasi, updated Oct. 9, 2026): downloaded TeX e-print and scanned; cites `1806.03426` only at L448 (NP-hardness) and L1135 (one-sided upper bounds); does NOT mention or solve OP2 or OP4.
  - `arXiv:2608.30203` (Wang, Aug. 2026): downloaded TeX e-print and scanned L605, L955 (one-sided core criterion for rival-injective allocations).
  - `LIPIcs.IPEC.2023.19` (Garvardt–Renken–Schestag–Weller): full PDF downloaded and scanned via `pdftotext`; cites `[11]` (`1806.03426`) only for NP-hardness of general DCAO (lines 81–82, 121) and studies treewidth/hazy-vertex/phylogenetic FPT; does NOT mention or solve OP2 or OP4.
- `tools/arxiv_fetch.py query`: `2` results (`2504.20935v2` parity constraints, `1806.03426v1`) and `3` results (`2607.15260v2`, `2509.06182v2`, `2509.05245v1`) — `0` resolutions of OP2 or OP4.
- `google_search` (multiple queries for `f(v)g(v)`, `f(v)+g(v)`, `egres-18-07`, `IPEC.2023.19`): `0` resolutions.
- Also cross-referenced `gate-3` `#1491` (`2026-12-14T06:43Z`): `S2` `IPEC23.19=8/8` orthogonal, `OC` `IPEC23.19/1806.03426/2509.05245=0`, live `gh api` `0/0` across `1806.03426`/`egres-18-07`.
- Coverage gaps: `Crossref` returned `0` works for arXiv DOI; `OpenCitations` returned `Moved Permanently` (301 redirect); non-English papers, direct X posts, and unpublished preprints are outside bounded coverage.
