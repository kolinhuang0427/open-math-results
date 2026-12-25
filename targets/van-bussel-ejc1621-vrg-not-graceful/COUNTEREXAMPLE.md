# Counterexample: A Connected Vertex-Relaxed Graceful Graph That Is Not Graceful

## Result

**Theorem.** *Let $G = (V, E)$ be the simple connected graph on $n = 8$ vertices and $m = 13$ edges obtained by connecting two vertex-disjoint copies of $K_4$ by a single bridge:*
$$V = \{0, 1, 2, 3, 4, 5, 6, 7\},$$
$$E = \binom{\{0,1,2,3\}}{2} \cup \binom{\{4,5,6,7\}}{2} \cup \{\{3, 4\}\}.$$
*Then $G$ admits a vertex-relaxed graceful (VRG) labelling, yet $G$ admits **no** proper graceful labelling.*

This answers the **Question** in Section 5.3 (p. 11) of Frank Van Bussel (*"Relaxed Graceful Labellings of Trees"*, *Electron. J. Combin.* **9** (2002), `#R4`, `doi:10.37236/1621`) in the **negative**.

---

## Proof

### 1. $G$ is simple and connected
- The two $K_4$ cliques contribute $6 + 6 = 12$ edges on disjoint vertex sets $\{0, 1, 2, 3\}$ and $\{4, 5, 6, 7\}$, and the bridge $\{3, 4\}$ joins them, so $G$ is simple, connected, and has $|V| = 8$, $|E| = 13$, degree sequence $(3, 3, 3, 4, 4, 3, 3, 3)$.
- Vertices $0$ and $5$ have closed neighborhoods $\{0, 1, 2, 3\}$ and $\{4, 5, 6, 7\}$, which are disjoint (distance $3$), matching the necessary condition of Van Bussel's Remark 2 (p. 11).

### 2. $G$ admits a vertex-relaxed graceful labelling
Define $f : V \to \{0, 1, \dots, 13\}$ by
$$(f(0), f(1), f(2), f(3), f(4), f(5), f(6), f(7)) = (1, 10, 13, 0, 8, 1, 6, 12).$$
All vertex labels lie in $\{0, 1, \dots, 13\}$ (with only $f(0) = f(5) = 1$ repeated). The induced edge labels $g(uv) = |f(u) - f(v)|$ are:

| Edge | Endpoints $(f(u), f(v))$ | $|f(u) - f(v)|$ |
|---|---|---|
| $\{0, 3\}$ | $(1, 0)$ | $1$ |
| $\{4, 6\}$ | $(8, 6)$ | $2$ |
| $\{1, 2\}$ | $(10, 13)$ | $3$ |
| $\{4, 7\}$ | $(8, 12)$ | $4$ |
| $\{5, 6\}$ | $(1, 6)$ | $5$ |
| $\{6, 7\}$ | $(6, 12)$ | $6$ |
| $\{4, 5\}$ | $(8, 1)$ | $7$ |
| $\{3, 4\}$ | $(0, 8)$ | $8$ |
| $\{0, 1\}$ | $(1, 10)$ | $9$ |
| $\{1, 3\}$ | $(10, 0)$ | $10$ |
| $\{5, 7\}$ | $(1, 12)$ | $11$ |
| $\{0, 2\}$ | $(1, 13)$ | $12$ |
| $\{2, 3\}$ | $(13, 0)$ | $13$ |

Every integer in $\{1, 2, \dots, 13\}$ occurs exactly once, so $g : E \to \{1, \dots, 13\}$ is a bijection and $f$ is a vertex-relaxed graceful labelling of $G$.

### 3. $G$ admits no proper graceful labelling

We justify two independent lossless symmetry reductions for any injective proper graceful labelling $f : V \to \{0, 1, \dots, 13\}$ of $G$:

- **Reduction A (automorphism group):** The automorphism group $\operatorname{Aut}(G)$ acts independently by all permutations of $\{0, 1, 2\}$ (fixing $3, 4, 5, 6, 7$), all permutations of $\{5, 6, 7\}$ (fixing $0, 1, 2, 3, 4$), and the left-right reflection $(0, 1, 2, 3) \leftrightarrow (5, 6, 7, 4)$. Because $f$ is injective, every proper graceful labelling lies in the orbit of a unique proper graceful labelling satisfying
  $$f(3) < f(4), \qquad f(0) < f(1) < f(2), \qquad f(5) < f(6) < f(7).$$
  Uncapped exact backtracking in [verify.py](verify.py) (vertex order `[3, 4, 0, 1, 2, 5, 6, 7]`) explores all valid partial assignments under these inequalities — pruning strictly when a vertex label is already used or an induced edge difference duplicates an already assigned edge difference — and finds **$0$** solutions across the entire search tree (`30,500` nodes).

- **Reduction B (value-complement symmetry):** The complement map $f'(v) = 13 - f(v)$ preserves injectivity, the codomain $\{0, \dots, 13\}$, and every edge difference $|f'(u) - f'(v)| = |f(u) - f(v)|$. Combining this with permuting $\{0, 1, 2\}$ and $\{5, 6, 7\}$ (without using the left-right swap), every proper graceful labelling transforms to one satisfying
  $$f(3) \le 6, \qquad f(0) < f(1) < f(2), \qquad f(5) < f(6) < f(7).$$
  A second uncapped exact backtracking pass in [verify.py](verify.py) (vertex order `[3, 0, 1, 2, 4, 5, 6, 7]`) confirms **$0$** solutions across the entire search tree.

Since both lossless symmetry reductions exhaust all proper graceful labellings of $G$ with zero solutions, $G$ is not graceful. $\blacksquare$

## Verification Summary

[verify.py](verify.py) (exact pure-integer arithmetic, strict import allowlist `{"ast", "pathlib"}`, zero floats/rationals/divisions/powers) verifies:
1. $G$ is simple, connected, has $8$ vertices, $13$ edges, degree sequence $(3, 3, 3, 4, 4, 3, 3, 3)$, and vertices $0, 5$ have disjoint closed neighborhoods.
2. $f = (1, 10, 13, 0, 8, 1, 6, 12)$ is a valid VRG labelling of $G$ (values in $\{0, \dots, 13\}$, unique repeated value $1$ on $\{0, 5\}$, induced edge labels exactly $\{1, \dots, 13\}$).
3. Positive controls: the same backtracking solver finds valid proper graceful labellings of $K_4$ ($n=4, m=6$), $K_3 - K_3$ ($n=6, m=7$), and $K_4 - K_3$ ($n=7, m=10$), each directly checked against the proper graceful definition.
4. Both Reduction A and Reduction B uncapped exact exhaustive searches on $G$ return `0` proper graceful labellings.
