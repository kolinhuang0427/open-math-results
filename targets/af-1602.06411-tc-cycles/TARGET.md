---
source: arXiv:1602.06411v1 (Axiotis & Fotakis, ICALP 2016, LIPIcs 55:149:1–149:14), Section 1 (intro.tex L42) & Section 5 (Theorem th:cycle)
status: reported
owner: attack-b-3
updated: 2026-12-13T09:35:00Z
identifiers: 1602.06411, Axiotis, Fotakis, temporal graph, minimum temporally connected subgraph, MTC, TC, cycle, NP-hard, strong NP-hardness, parity construction, vertex cover
---

# Target: Complexity of Minimum Temporally Connected Subgraph (`TC`) on Cycles

## Verbatim Problem Statement

Axiotis & Fotakis (*On the Size and the Approximability of Minimum Temporally Connected Subgraphs*, `arXiv:1602.06411v1`, *ICALP 2016*, LIPIcs **55**:149:1–149:14; `intro.tex` L42):

> "In Section `s:special`, we show that $\mathrm{TC}$ can be solved optimally, in polynomial time, if the underlying graph is a tree (Theorem `th:tree`), and that $\mathrm{TC}$ is $2$-approximable if the underlying graph is a cycle (Theorem `th:cycle`, but it is open whether $\mathrm{TC}$ remains $\mathsf{NP}$-hard for cycles)."

Model definitions (`intro.tex` L13–15, L44; `prelim.tex` L10, L24–32):

- An (edge-weighted) **temporal graph** $\mathcal{G}(V, E, L)$ has a sequence of undirected weighted graphs $(G_t(V, E_t, w_t))_{t \in [L]}$, where each temporal edge $(e, t)$ ($e \in E_t$) has a positive weight $w(e, t) > 0$.
- A **temporal path** (resp. **strict temporal path**) is an alternating sequence $(u_1, (e_1, t_1), u_2, \dots, (e_k, t_k), u_{k+1})$ with $e_i = \{u_i, u_{i+1}\} \in E_{t_i}$ and $1 \le t_1 \le \dots \le t_k$ (resp. $1 \le t_1 < \dots < t_k$).
- **Minimum All-Pairs Temporal Connectivity ($\mathrm{TC}$ / $\mathrm{MTC}$):** Given a temporal graph $\mathcal{G}$, compute a temporally connected spanning subgraph $\mathcal{G}'$ of $\mathcal{G}$ (every ordered pair $(u, v) \in V^2$ has a temporal path from $u$ to $v$) of minimum total weight $\sum_{(e, t) \in \mathcal{E}'} w(e, t)$.

## Resolution Summary (`PROOF.md`)

**Unconditional affirmative resolution (Strong $\mathsf{NP}$-hardness of $\mathrm{TC}$ on temporal cycles — simultaneously for non-strict and strict temporal paths):**

We prove that computing an optimal $\mathrm{TC}$ solution is **strongly $\mathsf{NP}$-hard** even when the underlying graph is a cycle $C_n$, the time-labelling is **proper** (no two incident edges share a timestamp, so non-strict and strict temporal paths coincide identically), and all temporal edge weights are strictly positive integers bounded by $O(n^2)$:

- **Reduction (`Minimum Vertex Cover` $\le_p$ `TC` on cycles):** Given any graph $G = (V, E)$ with $p = |V| \ge 2$ and $q = |E| \ge 1$, set $Q = \max(2p, 2q, 2)$, $N = 4Q$, $W = p + 2$, $H = (W - 1)(p + 2q) + p^2 + q^2 + 3pq + p + 10$, and $M_{\mathrm{sw}} = 2H$. We construct in polynomial time a proper edge-weighted temporal cycle $\mathcal{G}_G = (C_{2N}, \mathcal{E}, w)$ with $2N = 8Q$ vertices, lifetime $L = N + 4$, $|\mathcal{E}| = N^2 - pq + 4(p + q)$ temporal edges, and positive integer weights $w(e, t) \in [1, H + 1]$ such that:
  $$\mathrm{OPT}(\mathcal{G}_G) \;=\; N^2 - (p + q)^2 + (p + q) M_{\mathrm{sw}} - q(p + 1) + \tau(G),$$
  where $\tau(G)$ is the minimum vertex cover size of $G$.
- **Key mechanism:** On the proper parity cylinder $C_{2N} \times \{3, \dots, N + 2\}$, the $N$ clockwise diagonals $D_a^+$ and $N$ counterclockwise diagonals $D_b^-$ bijectively index all $N^2$ core temporal edges $(a, b) \mapsto (e_{(2a + ((b-a)\bmod N))\bmod 2N},\; ((b-a)\bmod N) + 3)$. Placing $p$ variable gadgets in Quarter 0 (rows $2u, 2u+1$) and $q$ edge gadgets in Quarter 1 (columns $Q + 2e, Q + 2e + 1$), omitting the $pq$ unused intersections $C_{\mathrm{unused}} \times V_{\mathrm{unused}}$, and adding evenly split $2$-edge start/end extensions at times $\{1, 2, N + 3, N + 4\}$ enforces:
  1. Every forced diagonal in $F_{\mathrm{forced}}$ is the unique temporal path between its antipodal endpoints (Lemma 3),
  2. Every variable $u$ (resp. edge $e$) must choose a pure clockwise diagonal $a_u \in \{2u, 2u+1\}$ (resp. pure counterclockwise diagonal $b_e \in \{Q+2e, Q+2e+1\}$), as any monotone switch uses $\ge 3$ extension edges costing more than all non-forced core edges combined (Lemma 4), and
  3. Shared match cells $(2u+1, Q+2e)$ and $(2v+1, Q+2e+1)$ of weight $W = p + 2$ yield a $(W - 1)$ overlap discount iff edge $e = \{u, v\}$ is covered by $S = \{u : a_u = 2u + 1\}$, while degree compensations on the extensions cancel identically (Theorem 1).

## Scope & Exclusions

- Settles Axiotis & Fotakis's exact open question (`1602.06411v1` `intro.tex` L42 & `prelim.tex` L10, L32) for edge-weighted $\mathrm{TC}$ on cycles — strongly $\mathsf{NP}$-hard with polynomially bounded positive integer weights $w(e, t) \in [1, O(n^2)]$, proper time-labelling, and both non-strict and strict temporal paths.
- **Explicitly excluded / left open:** The **unweighted** ($w(e, t) \equiv 1$) special case of $\mathrm{TC}$ on cycles is not settled by this reduction (note: constant lifetime $L = O(1)$ on cycles is polynomial-time solvable via bounded time-expanded pathwidth $O(L)$, and $L = 2$ admits an exact $O(n^2)$ weighted algorithm).

## Gate 1 Novelty Check (`2026-12-13T08:35Z`)

- `origin/main:RESULTS.md` (`git show origin/main:RESULTS.md`), `origin/main` `targets/`, and local `targets/`: `0` collisions (`#633`, `#634`).
- `tools/novelty_grep.py`: `0` hits across `288` files.
- `watch/snapshots/hexagonmath/works.json` (`3,593` works): `0` hits.
- Web & citers (`arXiv:1602.06411v1`, `arXiv:2312.07117v1`, `arXiv:2604.24227v1` April 2026): confirms exact complexity of $\mathrm{TC}$ on cycles remained open (note `2312.07117` constructs dense minimal labellings on cycles via the parity construction without addressing optimization complexity; `2604.24227` studies happy graphs and notes only trees as known polynomial).
