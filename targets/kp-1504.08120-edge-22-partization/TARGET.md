---
source: "Sudeshna Kolay and Fahad Panolan, 'Parameterized Algorithms for Deletion to (r,l)-graphs', arXiv:1504.08120v1 [cs.DS] (Apr 30, 2015) / FSTTCS 2015 (LIPIcs 45:420–433, doi:10.4230/LIPIcs.FSTTCS.2015.420), Abstract (abGraphs.tex L235) & §1 (intro.tex L102)"
status: reported
owner: attack-b-3
created: 2026-12-13T09:08:00Z
updated: 2026-12-13T10:32:00Z
identifiers:
  - arXiv:1504.08120v1
  - LIPIcs.FSTTCS.2015.420
  - Edge-2-2-Partization
  - W1-hard
  - ETH-tight
  - parameterized-complexity
---

# Parameterized Complexity of `Edge (2, 2)-Partization` (`arXiv:1504.08120v1`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1504.08120/abGraphs.tex` L235–236 & `intro.tex` L102)

> "`Edge (r, l)-Partization` is `FPT` when $(r, l) \in \{(1, 2), (2, 1)\}$. **However, the parameterized complexity of `Edge (2, 2)-Partization` remains open.**"

*(Also `intro.tex` L102: "Even the parameterized complexity of `Edge (2, 2)-Partization` remains open.")*

**Problem definition (`abGraphs.tex` L220–224):** Given a simple undirected graph $G = (V, E)$ and an integer parameter $k \ge 0$, decide whether there exists an edge subset $F \subseteq E$ with $|F| \le k$ such that $G - F$ is a $(2, 2)$-graph, i.e., $V(G)$ can be partitioned into two independent sets $I'_1, I'_2$ and two cliques $C'_1, C'_2$ of $G - F$ (equivalently, $C'_1, C'_2$ are cliques of $G$ and $\mathrm{EOCT}(G[I'_1 \cup I'_2]) \le k$).

## Resolution Summary (`PROOF.md`)

**Complete unconditional resolution ($\mathsf{W}[1]$-hardness + ETH-tight $n^{\Omega(\sqrt{k})}$ lower bound + full dichotomy for all $r, \ell \ge 0$):**

- **Theorem 1 ($\mathsf{W}[1]$-Hardness & ETH Lower Bound):** `Edge (2, 2)-Partization` parameterized by $k$ is **$\mathsf{W}[1]$-hard**, even when restricted to **$(2, 2)$-split graphs** (where $V = A_0 \sqcup B_0$ with $G[A_0]$ bipartite and $\overline{G}[B_0]$ triangle-free). Moreover, assuming the Exponential Time Hypothesis ($\mathsf{ETH}$), it admits **no $f(k) \cdot |V(G)|^{o(\sqrt{k})}$-time algorithm** for any computable function $f$ — asymptotically matching the $n^{O(\sqrt{k})}$ exponent of the self-contained $O^*(c^k n^{O(\sqrt{k})})$ `XP` algorithm (Proposition 1 in `PROOF.md`).
  - **Self-contained parameterized reduction (`r-Multicolored Clique` $\le_{\mathrm{FPT}}$ `Edge (2, 2)-Partization`):** Given $G_0 = (V_1 \sqcup \dots \sqcup V_r, E_0)$ ($|V_i| = n$, $r, n \ge 2$), set $k := r(r - 1)$, $M := 2r + 2$. Construct $G$ on $B_0 \sqcup A_0$ with $|V(G)| = O(r^2 n^2)$:
    1. In $B_0$: two disjoint cliques $K_1, K_2$ of size $M$ (non-adjacent to each other, completely joined to $B_0 \setminus (K_1 \cup K_2)$, zero edges to $A_0$) plus $2r$ disjoint $(2n+1)$-cycles $H_1^{(X)}, \dots, H_r^{(X)}, H_1^{(Y)}, \dots, H_r^{(Y)}$ in $\overline{G}[B_0]$ (alternating real vertices with 1 or 2 dummy vertices so $X = \bigcup X_i$ and $Y = \bigcup Y_i$ are cliques in $G$, and all distinct cycles are completely joined in $G$).
    2. In $A_0$: a complete bipartite graph $K_{k+1, k+1}$ on $(P, Q)$ (with $P$ joined to $X \cup D$ and $Q$ joined to $Y \cup D$, forcing $P \subseteq I'_2, Q \subseteq I'_1$, all dummies $D \subseteq C'_1 \cup C'_2$, $W_X \subseteq I'_1$, and $W_Y \subseteq I'_2$), plus one degree-$2$ vertex $z \in Z$ adjacent to $\{x_{i, u}, y_{i, v}\}$ for each $u \neq v$ (consistency) and $\{x_{i, u}, y_{j, v}\}$ for each non-edge $\{(i, u), (j, v)\} \notin E_0$ (clique check).
    3. Exact budget exhaustion $|F| \ge \binom{|W_X|}{2} + \binom{|W_Y|}{2} \ge 2\binom{r}{2} = k$ forces $|W_X| = |W_Y| = r$ and $F = E(G[W_X]) \cup E(G[W_Y])$, leaving zero budget for any edge incident to $Z$.
- **Corollary 1 (Complete Parameterized Complexity Dichotomy for `Edge (r, \ell)-Partization`):** For fixed $r, \ell \ge 0$, `Edge (r, \ell)-Partization` parameterized by $k$ is:
  - in $\mathsf{P}$ if $r + \ell \le 1$ or $(r, \ell) = (0, 2)$;
  - $\mathsf{FPT}$ if $(r, \ell) \in \{(2, 0), (1, 1), (1, 2), (2, 1)\}$;
  - $\mathsf{W}[1]$-hard (and in $\mathsf{XP}$) if $(r, \ell) = (2, 2)$;
  - $\mathsf{para\text{-}NP}$-hard (already $\mathsf{NP}$-complete for $k = 0$) if $r \ge 3$ or $\ell \ge 3$.
- **Corollary 2 (No Kernel):** Unless $\mathsf{FPT} = \mathsf{W}[1]$, `Edge (2, 2)-Partization` admits no kernel of any size $g(k)$.

## Scope & Exclusions

- Settles Kolay & Panolan's exact open problem (`abGraphs.tex` L235, `intro.tex` L102) unconditionally (and proves ETH-tightness of the $n^{O(\sqrt{k})}$ XP exponent).
- **Explicitly excluded / left open:** Exact $\mathsf{W}$-hierarchy membership of `Edge (2, 2)-Partization` (whether it is $\mathsf{W}[1]$-complete or harder in $\mathsf{W}[t]$/$\mathsf{XP}$), and the polynomial-kernel existence questions (`intro.tex` L101) for `Vertex (r, \ell)-Partization`, `Edge (1, 2)-Partization`, and `Edge (2, 1)-Partization`.

## Gate 1 Novelty Check (`2026-12-13T09:46Z`)

- `origin/main:RESULTS.md`, `origin/main` `targets/`, `watch/snapshots/hexagonmath/works.json` (`3,605`), `novelty_grep.py`, `isitsolved_watch.py`: `0` relevant hits.
- ALL `19/19` Semantic Scholar citers and `2/2` OpenCitations citers of `LIPIcs.FSTTCS.2015.420` inspected (including `1512.04200` perfect-graph paper): `0` prior resolutions of `Edge (2, 2)-Partization`.
