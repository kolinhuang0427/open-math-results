# Disproof of the Cycle-vs-Path Conjecture $\rho_R(C_n) = \rho_R(P_n)$ (`arXiv:1201.5340v1`)

We disprove the unnumbered conjecture in Section 5 of Szykuła and Kisielewicz (`arXiv:1201.5340v1`, `1201.5340.src` lines 527–529):
> $\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$.

Specifically, at the very first unchecked value $n = 13$ (the authors verified $n \le 12$), we prove
$$\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13}).$$

---

## Preliminaries (Replication Graphs and the Threshold Criterion)

Given $H \in \{P_n, C_n\}$ with vertex set $\{1, \dots, n\}$ (with edges $\{i, i+1\}$ for $1 \le i \le n-1$, plus $\{n, 1\}$ when $H = C_n$) and positive integers $a = (a_1, \dots, a_n) \in \mathbb{Z}_{\ge 1}^n$, the replication graph $G = H[a]$ replaces each vertex $i \in V(H)$ by a clique $K^{(i)}$ of size $a_i$ and places all edges between $K^{(i)}$ and $K^{(j)}$ whenever $ij \in E(H)$. Thus $|V(G)| = \sum_{i=1}^n a_i$.

**Sufficiency (Hall's Theorem; Theorem 1 of `1201.5340`, lines 54–60).** If $\omega(G[S]) \ge |S|$ for every nonempty subset $S \subseteq V(H)$, then for any proper vertex coloring $c$ of $G$, each induced subgraph $G[S]$ uses at least $\chi(G[S]) \ge \omega(G[S]) \ge |S|$ distinct colors. In the bipartite graph between $V(H)$ and the color set where $i \in V(H)$ is joined to $c(K^{(i)})$, every subset $S$ has neighborhood of size at least $|S|$, so Hall's marriage theorem yields a distinct color representative from each clique $K^{(i)}$, forming a rainbow induced copy of $H$. Hence $G \to_R H$.

**Necessity for $P_n$ (and Threshold Characterization).** For any $S \subseteq V(P_n)$, the induced subgraph $G[S]$ is a disjoint union of clique-replicated paths, hence is a chordal/perfect (indeed comparability/interval) graph; in fact, since $P_n$ is bipartite (for all $n \ge 1$), its clique expansion is perfect by the replication lemma of Lovász (1972): replacing a vertex of a perfect graph by a clique preserves perfection. Therefore $\chi(G[S]) = \omega(G[S])$ for every $S \subseteq V(P_n)$.

For any $H \in \{P_n, C_n\}$ and $S \subseteq V(H)$, every clique of $G[S]$ lies inside either a single clique $K^{(i)}$ ($i \in S$) or the union $K^{(i)} \cup K^{(j)}$ of two adjacent vertices $i, j \in S$ (since $C_n$ is triangle-free for $n \ge 4$). Hence
$$\omega(G[S]) = \max\Bigl(\{a_i : i \in S\} \cup \{a_i + a_j : i, j \in S,\ ij \in E(H)\}\Bigr).$$

**Threshold Lemma.** For any $H \in \{P_n, C_n\}$ ($n \ge 4$ when $H = C_n$) and $a \in \mathbb{Z}_{\ge 1}^n$, the condition "$\omega(G[S]) \ge |S|$ for all nonempty $S \subseteq V(H)$" holds if and only if for every integer $T \in \{1, \dots, n - 1\}$, the conflict graph
$$H_T(a) = \bigl(\{i \in V(H) : a_i \le T\},\ \{ij \in E(H) : a_i \le T,\ a_j \le T,\ a_i + a_j > T\}\bigr)$$
satisfies $\alpha(H_T(a)) \le T$.

*Proof.* A nonempty subset $S \subseteq V(H)$ violates $\omega(G[S]) \ge |S|$ if and only if $T := \omega(G[S]) \le |S| - 1$ (so $1 \le T \le n - 1$). By the clique formula above, $\omega(G[S]) \le T$ holds if and only if $a_i \le T$ for all $i \in S$ and $a_i + a_j \le T$ for all edges $ij \in E(H)$ with $i, j \in S$ — i.e., $S$ is an independent set in $H_T(a)$. Such a set has size $|S| \ge T + 1$ if and only if $\alpha(H_T(a)) \ge T + 1$. $\square$

---

## Theorem 1: $\rho_R(C_{13}) \le 57$

Let $G = C_{13}[a]$ where
$$a = (7, 6, 4, 2, 6, 5, 3, 1, 4, 5, 7, 3, 4).$$
Then $|V(G)| = 7+6+4+2+6+5+3+1+4+5+7+3+4 = 57$. The $13$ cyclic adjacent sums $a_i + a_{i+1}$ (indices mod $13$) are
$$(13, 10, 6, 8, 11, 8, 4, 5, 9, 12, 10, 7, 11).$$

For every $T \in \{1, \dots, 12\}$, the conflict graph $H_T(a)$ is a disjoint union of paths (since $a_8 = 1$ and $a_8 + a_9 = 5 \le T$ for $T \ge 5$, while $a_1 = 7 > T$ for $T \le 6$, $H_T(a)$ never contains a spanning cycle). A path of $L$ vertices has independence number $\lceil L/2 \rceil$. Listing all connected components (with notation `index(a_index) -> ceil(L/2)`) gives:

| $T$ | $\alpha(H_T(a))$ | Connected components of $H_T(a)$ |
|---:|---:|:---|
| 1 | 1 | `[8(1)]->1` |
| 2 | 2 | `[4(2)]->1 ; [8(1)]->1` |
| 3 | 3 | `[4(2)]->1 ; [7(3),8(1)]->1 ; [12(3)]->1` |
| 4 | 4 | `[3(4),4(2)]->1 ; [7(3)]->1 ; [8(1),9(4)]->1 ; [12(3),13(4)]->1` |
| 5 | 5 | `[3(4),4(2)]->1 ; [6(5),7(3)]->1 ; [8(1)]->1 ; [9(4),10(5)]->1 ; [12(3),13(4)]->1` |
| 6 | 6 | `[2(6),3(4)]->1 ; [4(2),5(6),6(5),7(3)]->2 ; [8(1)]->1 ; [9(4),10(5)]->1 ; [12(3),13(4)]->1` |
| 7 | 7 | `[4(2),5(6),6(5),7(3)]->2 ; [8(1)]->1 ; [9(4),10(5),11(7),12(3)]->2 ; [13(4),1(7),2(6),3(4)]->2` |
| 8 | 8 | `[4(2)]->1 ; [5(6),6(5)]->1 ; [7(3)]->1 ; [8(1)]->1 ; [9(4),10(5),11(7),12(3)]->2 ; [13(4),1(7),2(6),3(4)]->2` |
| 9 | 9 | `[4(2)]->1 ; [5(6),6(5)]->1 ; [7(3)]->1 ; [8(1)]->1 ; [9(4)]->1 ; [10(5),11(7),12(3)]->2 ; [13(4),1(7),2(6),3(4)]->2` |
| 10 | 10 | `[3(4)]->1 ; [4(2)]->1 ; [5(6),6(5)]->1 ; [7(3)]->1 ; [8(1)]->1 ; [9(4)]->1 ; [10(5),11(7)]->1 ; [12(3)]->1 ; [13(4),1(7),2(6)]->2` |
| 11 | 11 | `[1(7),2(6)]->1 ; [3(4)]->1 ; [4(2)]->1 ; [5(6)]->1 ; [6(5)]->1 ; [7(3)]->1 ; [8(1)]->1 ; [9(4)]->1 ; [10(5),11(7)]->1 ; [12(3)]->1 ; [13(4)]->1` |
| 12 | 12 | `[1(7),2(6)]->1 ; [3(4)]->1 ; [4(2)]->1 ; [5(6)]->1 ; [6(5)]->1 ; [7(3)]->1 ; [8(1)]->1 ; [9(4)]->1 ; [10(5)]->1 ; [11(7)]->1 ; [12(3)]->1 ; [13(4)]->1` |

Every $T \in \{1, \dots, 12\}$ satisfies $\alpha(H_T(a)) = T \le T$. By the Threshold Lemma, $\omega(G[S]) \ge |S|$ for all nonempty $S \subseteq V(C_{13})$ (also directly verified for all $2^{13} - 1 = 8,191$ subsets in [verify.py](verify.py)). By Hall's theorem, $G \to_R C_{13}$, so $\rho_R(C_{13}) \le 57$. $\square$

---

## Theorem 2: $\rho_R(P_{13}) = 58$

The upper bound $\rho_R(P_{13}) \le 58$ is witnessed by $b = (1, 3, 5, 5, 5, 6, 3, 3, 6, 7, 2, 5, 7)$ ($\sum b_i = 58$; all $8,191$ nonempty subsets satisfy $\omega(P_{13}[b][S]) \ge |S|$, verified in [verify.py](verify.py)).

For the lower bound $\rho_R(P_{13}) \ge 58$ (also reported by Szykuła and Kisielewicz at `1201.5340.src` line 514), we give a completely self-contained exhaustive threshold-by-threshold proof in [prove_p13.c](prove_p13.c) (ISO C, zero external dependencies, runs in ~2 seconds under `cc -O3`).

Suppose for contradiction that $a = (a_1, \dots, a_{13}) \in \mathbb{Z}_{\ge 1}^{13}$ satisfies $\sum_{i=1}^{13} a_i \le 57$ and $\alpha(H_U(a)) \le U$ for all $U \in \{1, \dots, 12\}$. We assign the values of $a$ in increasing order $T = 1, 2, \dots$ (advancing past $12$ if any position remained unassigned, though rule 1 prunes all such branches well before $T = 13$) and, within each stage $T$, scan positions $\mathrm{pos} = 0, 1, \dots, 12$ in order, deciding for each currently unassigned position (`a[pos] == 0`) whether `a[pos] = T` or `a[pos] >= T + 1`. Let `assigned` be the number of already-assigned positions (`a[i] != 0`), `cur_sum` their sum, and `rem = 13 - assigned`. Every pruning rule in [prove_p13.c](prove_p13.c) is exact:

1. **Lower bound `cur_sum + rem * T >= 58`:** Every unassigned position will receive a value $\ge T$, so any completion has total sum $\ge \text{cur\_sum} + \text{rem} \cdot T \ge 58$.
2. **Mandatory count `k_need = max(0, cur_sum + rem * (T + 1) - 57)`:** If exactly $k$ unassigned positions receive value $T$ and the other $\text{rem} - k$ receive values $\ge T + 1$, then the total sum is at least $\text{cur\_sum} + k T + (\text{rem} - k)(T + 1) = \text{cur\_sum} + \text{rem}(T + 1) - k$. Having total sum $\le 57$ requires $k \ge k_{\mathrm{need}}$. Clearly also $k \le \text{avail}$, the number of unassigned positions at index $\ge \mathrm{pos}$, since unassigned positions $< \mathrm{pos}$ were already forced to be $\ge T + 1$.
3. **Monotonicity of $\alpha(H_U)$:** Let $A = \{i : a_i \neq 0\}$ be the set of already-assigned positions (all having values $\le T$). For any $U \ge T$, the conflict graph $H_U(a)$ on the final vector contains the currently assigned subgraph $H_U(A)$ as an induced subgraph (because no future assignment can remove a vertex of $A$ or add an edge between two vertices of $A$). Thus $\alpha(H_U(A)) \le U$ is necessary for every $U \in \{T, \dots, 12\}$.
4. **Frozen-odd capacity bound `k_need <= 2*T - assigned - fr_T`:** Let $C \subseteq S_0 := \{i \ge \mathrm{pos} : a_i = 0\}$ be the exact set of positions that receive value $T$ in a valid completion. Then $A \cup C$ is the exact set of positions with value $\le T$ in the completed vector, so $\alpha(H_T(A \cup C)) \le T$. Decompose $H_T(A)$ into its connected components (maximal conflicting paths) $Q_1, \dots, Q_r$, and call a component $Q_m = [i, j]$ *frozen odd* if $|Q_m|$ is odd and neither $i - 1$ nor $j + 1$ belongs to $S_0$. Because $C \subseteq S_0$, every frozen-odd component remains an isolated connected component of $H_T(A \cup C)$ (no vertex of $C$ is adjacent to it), contributing $|Q_m| = 2\alpha(Q_m) - 1$, while every other component $Q'$ of $H_T(A \cup C)$ satisfies $|Q'| \le 2\alpha(Q')$. Summing over all components of $H_T(A \cup C)$ gives
   $$|A| + |C| + \mathrm{fr}_T \le 2\,\alpha(H_T(A \cup C)) \le 2T,$$
   hence $k_{\mathrm{need}} \le |C| \le 2T - \text{assigned} - \mathrm{fr}_T$.
5. **Path-reversal symmetry:** For the very first position assigned value $1$ (if any), reversing $a$ preserves all path conditions and total sum, so we may assume this minimum $1$-index is $\le \lfloor (13 - 1)/2 \rfloor = 6$. Thus, when `T == 1`, `assigned == 0`, and `pos > 6`, no position may receive value $1$: if `k_need == 0`, we immediately jump to `T = 2` (exploring the entire `min(a) >= 2` branch) and return; if `k_need > 0`, we prune and return.

Running `prove_p13.c` with `n = 13, target = 58` exhausts the entire search tree (`46,626,241` nodes) and returns `found = 0`, proving $\rho_R(P_{13}) \ge 58$. Running it with `n = 13, target = 59` returns `found = 1` with sum-$58$ witness `(1, 6, 5, 2, 3, 6, 6, 3, 3, 6, 4, 4, 9)`.

*(Independent cross-check: a second, completely different left-to-right branch-and-bound solver using Lemma 1 of `1201.5340`, sub-interval $\rho_R(P_\ell)$ bounds, and half-threshold capacity bounds independently proved $\rho_R(P_1) \ge 1, \dots, \rho_R(P_{12}) \ge 49, \rho_R(P_{13}) \ge 58$ in `34,080,644` nodes with `found = 0`.)* $\square$

---

## Corollary (Disproof)

Combining Theorems 1 and 2 gives
$$\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13}),$$
disproving the conjecture $\rho_R(C_n) = \rho_R(P_n)$ for all $n \ge 6$. $\square$

---

## Verification

- [verify.py](verify.py) (pure stdlib, zero floats, zero complex, zero `ast.Div`/zero `ast.Pow`/zero `pow`, AST self-audited):
  1. Brute-force checks all $2^{13} - 1 = 8,191$ nonempty subsets of $C_{13}[a]$ ($a = (7,6,4,2,6,5,3,1,4,5,7,3,4)$, sum $57$), verifying $\omega(G[S]) \ge |S|$ on every single subset.
  2. Verifies all $12$ rows of the threshold table ($\alpha(H_T(a)) = T$ for $T = 1, \dots, 12$).
  3. Brute-force checks all $8,191$ nonempty subsets of $P_{13}[b]$ ($b = (1,3,5,5,5,6,3,3,6,7,2,5,7)$, sum $58$) and of the second $58$-vertex witness `(1,6,5,2,3,6,6,3,3,6,4,4,9)`.
  4. Verifies all $13$ cyclic rotations of $a$ fail the $P_{13}$ condition (explicit violating subset exhibited for each).
  5. Independently proves $\rho_R(P_n) \ge v_n$ in pure-stdlib Python for $n = 1, \dots, 10$ (using the exact same threshold-by-threshold algorithm as `prove_p13.c`).
- [prove_p13.c](prove_p13.c) (ISO C, zero external deps, compiles cleanly with `cc -O3 -Wall -Wextra -Werror`): proves $\rho_R(P_{13}) \ge 58$ in ~4 seconds (`found=0, nodes=46626241`).

**Additional note (not needed for the disproof):** Using the same threshold criterion, we also verified in [verify.py](verify.py) that $C_{15}[(2,7,6,3,3,7,7,3,2,6,5,4,8,7,5)]$ (sum $75 < 76 = \text{UB}(P_{15})$) and $C_{17}[(2,9,7,4,3,7,6,4,1,5,7,9,4,5,9,8,6)]$ (sum $96 < 97 = \text{UB}(P_{17})$) strictly beat the paper's odd-path upper bound formula (Conjecture 1 of `1201.5340` §5). We do **not** claim Conjecture 1 or Conjecture 2 of `1201.5340` §5 is refuted (since we have not verified $\rho_R(P_{15}) = 76$ or $\rho_R(P_{17}) = 97$ exhaustively).
