---
status: reported
updated: 2026-12-14T06:55:00Z
origin: arXiv:1806.03426
authors: Zoltán Király (EgresOpen 2009); Zoltán Király & Dömötör Pálvölgyi (arXiv:1806.03426, 2018); restated open in arXiv:2509.05245 (Sept. 2025)
title: "Acyclic orientations with degree constraints: the unique missing pair (k, ℓ) = (1, 2) (and (2, 1))"
year: 2009
venue: "EgresOpen (2009, Category 'Orientations'); arXiv:1806.03426v1 / EGRES TR-18-07 (June 2018); arXiv:2509.05245 (Sept. 2025)"
age_years: 17.0
topic: "SOLVED: Complete dichotomy for Problem 1 — (k, ℓ) = (1, 2) and (2, 1) (and hence ALL (k, ℓ) ≠ (1, 1)) are NP-complete via a 6-line reduction from NAE-3-SAT (max multiplicity 2), plus simple-graph (s, t_1, t_2) analogue"
---

# `kiraly-2009-12-acyclic-orient`

## Status: `reported` — `SOLVED` (`NP`-complete — Complete Dichotomy for ALL $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$!)

## Verbatim Open Problem (`EgresOpen` 2009; `arXiv:1806.03426v1` / `egres-18-07.pdf` Problem 1 & Open Problem 1; `arXiv:2509.05245` p. 2)

> **Problem 1 (`EgresOpen` 2009; `arXiv:1806.03426v1`, p. 2):** *"Given $G = (V, E)$ and $s, t \in V$ and positive integers $k, \ell$, decide whether $G$ has an acyclic orientation where for every vertex $v \in V \setminus \{s, t\}$, there are $k$ pairwise arc-disjoint directed paths from $s$ to $v$, and $\ell$ pairwise arc-disjoint directed paths from $v$ to $t$."* (By Claim 1, equivalent to $\varrho(v) \ge k, \delta(v) \ge \ell$ for all $v \in V \setminus \{s, t\}$, $\varrho(s) = \delta(t) = 0$; graphs are connected, loopless multigraphs — on simple graphs with fixed $s, t$ and $n \ge 3$, every instance with $\max(k, \ell) \ge 2$ is trivially NO.)
>
> **Open Problem 1 (`egres-18-07.pdf`, p. 7):** *"Is Problem 1 in $\mathsf{P}$ for the special case $k = 2$ and $\ell = 1$?"*
>
> **Restated verbatim open Sept. 5, 2025 (`arXiv:2509.05245`, p. 2):** *"For $k = \ell = 2$, the $(f', g')$-bounded acyclic orientation problem becomes $\mathsf{NP}$-complete [18], but **the complexity of the case where $k = 1$ and $\ell = 2$ remains open.**"*

## Resolution Summary (`PROOF.md`, zero external dependencies beyond `NAE-3-SAT`!)

- **Main Theorem 1:** Problem 1 is **$\mathsf{NP}$-complete for $(k, \ell) = (1, 2)$ and $(k, \ell) = (2, 1)$**, even on connected loopless multigraphs of **maximum edge multiplicity $2$**, yielding the **complete dichotomy** for all $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$:
  - $(k, \ell) = (1, 1)$: in $\mathsf{P}$ ($st$-numbering, Lempel–Even–Cederbaum 1967);
  - ALL $(k, \ell) \ne (1, 1)$ (i.e., $k + \ell \ge 3$): **$\mathsf{NP}$-complete**!
- **6-line reduction from `NAE-3-SAT`:**
  - **One-line arrow gadget** $\operatorname{arc}(a \prec b)$: fresh degree-$3$ vertex $h$ with $1$ edge $ah$ and $2$ parallel edges $hb$. Since $\delta(h) \ge 2$ forces $h < b$ and then $\varrho(h) \ge 1$ forces $a < h$, this unconditionally enforces **$a < h < b$** while adding **zero** right edges to $b$!
  - **Wall:** $s < L < h_0 < R < t$ via $\operatorname{arc}(L \prec R)$, with $1$ edge from $s$ and $2$ parallel edges to $t$ on $L, R$, and every literal $\ell \in \{x_i, \bar{x}_i\}$.
  - **Uniform `set-clause` gadget $\operatorname{Split}(S)$** for any set $S$ of $r \ge 2$ literals (applied to $S_i = \{x_i, \bar{x}_i\}$ and to every clause $C_j = \{\ell_{j,1}, \ell_{j,2}, \ell_{j,3}\}$!):
    - $u^L$ with $\operatorname{arc}(u^L \prec L)$ plus one edge to each $\ell \in S$ and one edge to $t$ $\implies$ forces some $\ell \in S$ strictly **left of $L$**;
    - $u^R$ with $\operatorname{arc}(R \prec u^R)$ plus one edge to each $\ell \in S$ and one edge to $t$ $\implies$ forces some $\ell \in S$ strictly **right of $R$**!
- **Corollary 2 (Simple-Graph Analogue):** Replacing every non-$t$ edge $uv$ by a fresh degree-$3$ vertex $w_e$ adjacent to $\{u, v, t_1\}$ and splitting $t$ into $t_1, t_2$ proves the simple-graph $(s, t_1, t_2)$ problem (*"every $v \in V \setminus \{s, t_1, t_2\}$ has $\ge 1$ neighbor left and $\ge 2$ neighbors right"*) is also **$\mathsf{NP}$-complete**!
- **Honest scope exclusions:** Does NOT resolve `Open Problem 2` ($f(v) + g(v) \le 2$), `Open Problem 3` ($f(v) + g(v) \le 3$ without fixed source/sink), or `Open Problem 4` ($f(v)g(v) \le 1$) of `egres-18-07.pdf` (we leave those explicitly open here rather than overclaiming).

## Gate 1 Novelty Receipt (`2026-12-13T17:45Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `0` hits.
- `targets/`: `0` collisions.
- `watch/snapshots/hexagonmath/works.json`: `0` hits.
- `gh api search/issues?q="bounded acyclic orientation"`: `1/1` noise (`Gyárfás–Sumner conjecture`).
- **`S2 ARXIV:1806.03426` (`200 OK`):** ALL **`4/4` citers** inspected (`2026` Rival-Injective Allocations, `2025` `2509.06182`, `2025` `2509.05245` [explicitly restates `(1, 2)` open!], `2023` *Finding Degree-Constrained Acyclic Orientations* [unrelated / IPEC 2023]).
- `google_search`: `0` resolutions in `17.0` years.
- **Flags for Gate 2:** Check `Finding Degree-Constrained Acyclic Orientations` (2023) directly (full abstract/PDF) + `EgresOpen` page + `gh api search/code` + `isitsolved`!
