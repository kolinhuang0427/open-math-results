---
source: "Matthew Gwynne and Oliver Kullmann, A framework for good SAT translations, with applications to CNF representations of XOR constraints (arXiv:1406.7398v2, 2014-08-29), Section 11 Conjecture conj:whdtwX1 (L3305–3308)"
status: reported
owner: sc-4
updated: 2026-12-14T18:27:00Z
identifiers:
  arxiv: "1406.7398"
  conjecture: "conj:whdtwX1"
  aliases: ["whdtwX1", "X_1 incidence treewidth", "Gwynne Kullmann 1406.7398 conj:whdtwX1"]
---

# Disproof of Gwynne–Kullmann Conjecture `conj:whdtwX1` ($\whardness(X_1(F)) \le \twidthin(F) + 1$)

## Exact Statement (Primary Source)

From Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (`tools/.arxiv_cache/eprint/1406.7398/main.tex`, `L3304–3308`):

> "We already mentioned the possibility, that the asymmetric width of $X_1(F)$ for arbitrary XOR-clause-sets $F \in \Cls$ might not be ``too bad'', which would be encapsulated by the following (motivated by \cite[Section 4]{AlekRaz2011BranchWidth}):
> \begin{conj}\label{conj:whdtwX1}
>   For $F \in \Cls$ holds $\whardness(X_1(F)) \le \twidthin(F) + 1$.
> \end{conj}
> Since $\twidthin(F) \le \min(c(F), n(F))$ for $F \in \Cls$, this strengthens Conjecture \ref{con:whardc}."

*(Definitions: `def:whd` `L2111–2123`, `def:1softxor` `L2881–2892`, `X_1(F)` `L2932`, `L2137` $\wid(G) \le \whardness(G) + \max(\whardness(G), 3)$ for $3$-CNFs.)*

## Disproof Summary (`PROOF.md`)

**FALSE** — refuted **unconditionally** even under a **single global linear order $\le$ on $\Va$** and with **no partial assignment restriction** ($\vp = \emptyset$)!

For every integer $k \ge 4$, we construct a $k$-clause, $k^2$-variable unsatisfiable XOR-clause-set $F_{k, k}$ over column-major-ordered variables $x_{i, j}$ ($1 \le i, j \le k$):
- Each variable $x_{i, j}$ lies in exactly two adjacent clauses $C_i$ and $C_{(i \bmod k) + 1}$ (all positive, except $x_{k, 1}$ is negated in $C_k$).
- **Exact incidence treewidth:** $\twidthin(F_{k, k}) = 2$ for every $k \ge 4$ (explicit width-$2$ tree decomposition; $C_4$ minor gives $\ge 2$).
- **Linear width lower bound:** Under the single global column-major order $\le$, $X_1^{\le}(F_{k, k})$ is an unsatisfiable $3$-CNF whose clauses partition into vertex blocks $\mathcal{A}_{(i, j)}$ of the $k \times k$ cylinder grid $G_k$ with single odd charge at $(k, 1)$. An elementary 5-line row/column + AM-GM isoperimetric inequality gives $|\partial U| \ge k$ for all $k^2/4 < |U| \le k^2/2$, and a self-contained Ben-Sasson–Wigderson measure gives $\wid(X_1^{\le}(F_{k, k})) \ge k / 4$ for every $k \ge 4$, and (via `L2137`)
  $$\whardness(X_1^{\le}(F_{k, k})) \ge \frac{k}{8} \qquad \text{for every } k \ge 28.$$
- At $k = 32$: $\whardness(X_1^{\le}(F_{32, 32})) \ge 4 > 3 = \twidthin(F_{32, 32}) + 1$, and the gap grows as $\Omega(k)$ vs. $3$ (also showing Theorem 1 of sibling `targets/gwynne-1309.3060-whardc/`, $\whardness(X_1^{\le}(F)) \le c(F) + 2$, is tight up to a constant factor of $8$).

*(Note: Because `conj:whdtwX1` fails under a fixed global order $\le$, it also fails under unrestricted per-clause orderings; see also `targets/gwynne-1309.3060-whardc/` Theorem 2 for a $c(F) = 2$ refutation under per-clause orderings.)*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-14T18:06:29Z`–`18:26:19Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets settle `conj:whdtwX1` (only sibling `targets/gwynne-1309.3060-whardc/` `#588` settles `con:whardc`, explicitly leaving `conj:whdtwX1` open).
- **`tools/novelty_grep.py`:** `whdtwx1`, `whdtwX1`, `"conj:whdtwX1"`, `whdtw` -> `0` hits across `925` files under `watch/snapshots/**`.
- **`tools/isitsolved_watch.py query 1406.7398`:** `0` claims/reports.
- **Live arXiv API:** `all:"1406.7398"` -> `0` results.
- **Web search:** `"whardc" OR "whdtwX1" OR "whdtw" "Kullmann"` -> `0` results; `"1406.7398"` returns only Gwynne–Kullmann 2014/2015 sources.
- **Not covered:** Post-2014 paywalled papers not indexed on arXiv or Google Search snippets. Requested `@wch-2b` full Gate 2 check.
