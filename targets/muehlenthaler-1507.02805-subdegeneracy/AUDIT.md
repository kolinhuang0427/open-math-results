# Blind Audit Report: `muehlenthaler-1507.02805-subdegeneracy`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-12T23:59Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Mühlenthaler & Wanka (`PATAT 2014`, pp. 330–346 / `arXiv:1507.02805v1`, Jul 10, 2015, extracted from `tools/.arxiv_cache/eprint/1507.02805/`):**
  - Independently read `paper.tex`, `01_introduction.tex`, `02_background.tex`, `03_connectedness.tex`, and `05_conclusion.tex`.
  - Confirmed `02_background.tex` L67–71 defines graphs as finite, loopless, simple undirected graphs and `u\uline{}v` as adjacency `{u, v} \in E`.
  - Confirmed `03_connectedness.tex` L303–308 explicitly states Equation `(2)` (`\eqref{eq:orderingcondition}`): `\forall u\uline{}v\uline{}w, u, v \in \overline{F}, w \in F : u < v \Rightarrow w < v` ("That is, if $v$ is a successor of $u$ and they are adjacent, then all neighbors of $v$ in $F$ must precede $v$"), matching `PROOF.md` Eq. (1) verbatim (not induced $P_3$).
  - Confirmed `02_background.tex` L287–295 defines $\operatorname{pred}(v, \sigma) = |\{u \in N_G(v) : u <_\sigma v\}|$, and `03_connectedness.tex` L317–324 defines $\operatorname{subdeg}(F, G) := \min_{\sigma \in S'} \max_{v \in V(G)\setminus F} \operatorname{pred}(v, \sigma)$.
  - Confirmed all three open-problem quotes (`03_connectedness.tex` L337–338, `01_introduction.tex` L85–87, `05_conclusion.tex` L10–11) and the authors' two-step `VertexElimination` + independent-prefix-shift heuristic (`03_connectedness.tex` L492–510) match `TARGET.md` and `PROOF.md` verbatim.
- **Scope (`CHARTER.md` L15):** Settles the full exact open problem — exact complexity ($O(|V| + |E|)$ time), exact min-max characterization $\operatorname{subdeg}(F, G) = \mu(F, G)$, and optimality of the authors' two-step heuristic — unconditionally for every finite simple graph $G$ and every $F \subseteq V(G)$.

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Definitions & Main Theorem (L3–30):** Exact. Both the equivalent non-induced formulation and the $H_k$ maximal-$(k+1)$-core characterization in L29 verified independently (closure under union gives uniqueness of $H_k$, and $\operatorname{subdeg}(F, G) \le k \iff H_k$ is independent).
- **Part 1 — Lower Bound $\operatorname{subdeg}(F, G) \ge \mu(F, G)$ (L35–50):** Airtight.
  - Handles $E(G[\overline{F}]) = \emptyset$ (including $\overline{F} = \emptyset$) cleanly.
  - For $E(G[R]) \neq \emptyset$, taking $v^* = \max_\sigma R_{\mathrm{ne}}$ (where $R_{\mathrm{ne}} = \{v \in R : d_{G[R]}(v) \ge 1\} \neq \emptyset$) cleanly bypasses any isolated vertices of $G[R]$: every $x \in N_G(v^*) \cap R$ lies in $R_{\mathrm{ne}} \setminus \{v^*\}$ (simplicity) so $x <_\sigma v^*$, and since $v^*$ has at least one neighbor $u \in R$ with $u <_\sigma v^*$, constraint (1) forces every $x \in N_G(v^*) \cap F$ to satisfy $x <_\sigma v^*$. Disjointness of $F$ and $R$ gives $\operatorname{pred}(v^*, \sigma) \ge d_{G[F \cup R]}(v^*) \ge \min_{v \in R} d_{G[F \cup R]}(v)$.
- **Part 2 — Upper Bound & Optimality of $\sigma^*$ (L53–72):** Airtight.
  - Feasibility $\sigma^* = (v_1, \dots, v_p, F, v_{p+1}, \dots, v_\ell) \in S'$: any $v \in R_p$ with $u \in \overline{F}$, $uv \in E$, $u <_{\sigma^*} v$ would force $u \in R_p$, contradicting independence of $R_p$; thus $v \in \{v_{p+1}, \dots, v_\ell\}$, which follows all of $F$.
  - For $1 \le i \le p$: $\operatorname{pred}(v_i, \sigma^*) = 0$ since $R_p$ is independent.
  - For $p < i \le \ell$: predecessors of $v_i$ in $\sigma^*$ are exactly $F \cup R_{i-1} = V(G_i) \setminus \{v_i\}$, so greedy choice gives $\operatorname{pred}(v_i, \sigma^*) = d_{G_i}(v_i) = \min_{v \in R_i} d_{G[F \cup R_i]}(v) \le \mu(F, G)$ because $R_{p+1} \subseteq R_i$ has $E(G[R_i]) \neq \emptyset$ by maximality of $p$.
  - Equality holds regardless of tie-breaking in `VertexElimination`.
- **Part 3 — Linear-Time Algorithm (L75–89):** Airtight.
  - Bucket queue invariants (`deg[u] = d_{G[F \cup R_i]}(u)`, `indeg[u] = d_{G[R_i]}(u)`, `rem_edges = |E(G[R_i])|`, `min_deg <= min_{u in R_i} deg[u]`) hold at every step $i = \ell, \dots, 1$.
  - Monotonicity of `rem_edges` guarantees `rem_edges == 0` before step $i \iff i \le p$, so recording the first step $i$ with `rem_edges == 0` gives exact $p$ (and `p = 0` when $\ell = 0$).
  - Every `deg[u]` decreases by at most $1$ per popped vertex (simplicity), so `min_deg` decreases at most once per step (at most $\ell \le n \le m + n$ times), bounding total `min_deg` increments by $O(n + m)$ and total time/space by $O(n + m)$.
- **Section "Relation to Special Cases and $\lambda(F, G)$" (L92–96):** Checked $F = \emptyset$ ($\operatorname{subdeg}(\emptyset, G) = \operatorname{deg}(G)$) and explicit separating witness ($F = \{w_1..w_4\}, \overline{F} = \{a, x, y\}$: $\lambda = 4 > 2 = \operatorname{subdeg} = \mu$).

## 3. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:**
  1. Exhaustive verification over **all `1,099` labeled `(G, F)` pairs** for $n \in \{0, 1, 2, 3, 4\}$: full $n!$ permutation brute force over $S'$ == exact $\mu(F, G)$ == Part 3 linear bucket-queue algorithm (both `min` and `max` tie-breaking) == independent $H_k$ core characterization, with every witness $\sigma^* \in S'$ attaining `ans`: **0 failures**.
  2. Random brute-force verification on $n = 5$ (`500` trials) and $n = 6$ (`200` trials) against full $n!$ permutation brute force: **0 failures**.
  3. Stress tests on `200` graphs ($n \in [10, 30]$, finding `26` strict $\operatorname{subdeg} < \lambda$ instances with $E(G[\overline{F}]) \neq \emptyset$) plus exact operation-count audit on `10` graphs at $n = 500$ (`inc_cnt <= n + m`, `scan_cnt <= 2m`): **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/muehlenthaler-1507.02805-subdegeneracy/verify.py` -> exit `0`, pure stdlib zero-float, `ALL CHECKS PASS`.

## 4. Non-Blocking Editorial Note

- **`PROOF.md` L88:** States "each edge is scanned at most twice during initialization and at most once during deletion (when its first endpoint in $\overline{F}$ is popped)." In an adjacency-list implementation, an edge $\{u, v\} \subseteq \overline{F}$ has its adjacency entries visited twice during deletion (once when the first endpoint is popped to decrement `deg`/`indeg`, and once when the second endpoint is popped and skipped via `in_R`), still at most $2m = O(m)$ total operations. Completely non-breaking.

## 5. Conclusion

Clean, elementary, self-contained, and completely airtight linear-time resolution of Mühlenthaler–Wanka (`PATAT 2014` / `arXiv:1507.02805v1`). Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
