# Disproof of the `POG_2(p, 2)` Tightness Conjecture for All $p \ge 4$

> **Disclaimer:** All proofs, counterexamples, and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.

- **Target Paper:** Hiro Ito, Mike Paterson, and Kenya Sugihara, *"The Multi-Commodity Source Location Problems and the Price of Greed"*, *Journal of Graph Algorithms and Applications* (JGAA) **13**(1):55–73, 2009 (`doi:10.7155/jgaa.00176`, `jgaa:paper176`, `Zbl 1279.90096`, `ISSN 1526-1719`), §3.2 Theorem 3(III)–(IV) (p. 67 / PDF p. 13) and §4 *Conclusions and Future Work* (p. 70 / PDF p. 16).
- **Result:** The conjectured tight bounds $\mathrm{POG}_2(p, 2) = 2 - 1/p$ (odd $p \ge 3$) and $\mathrm{POG}_2(p, 2) = 2 - 1/(p - 1)$ (even $p \ge 4$) are **false for every integer $p \ge 4$**.
- **Scope:** The single case $p = 3$ is outside the counterexample family below and is **not** claimed here. Theorem 2 (leaf-only case), Theorem 3(I) ($q \ge 3$), and Theorem 3(II) ($p = q = 2$, $\mathrm{POG}_2(2, 2) = 4/3$) are unaffected.

## 1. Conjecture and Exact Model

From §4, p. 70:

> "In addition, for general $p$, we can only give lower bounds $POG_2(p, 2) \ge 2 - 1/p$ for odd $p \ge 3$ and $POG_2(p, 2) \ge 2 - 1/(p - 1)$ for even $p \ge 4$, while the upper bound for $p \ge 3$ and $q = 2$ is $2$. We conjecture these lower bounds are tight."

In the setting of §1 (pp. 56–57) and §3 (pp. 60, 66–67) with $k = 2$, $q = 2$, and integer $p \ge 1$:

- An instance is a connected vertex-unweighted tree $T = (V, E)$ with $|V| \ge 2p$, unit edge capacities $c(e) = 1$, and nonnegative edge weights $w : E \to \mathbb{R}_+$ (all vertex weights $0$).
- Players $1, \dots, p$ each select $q = 2$ distinct vertices (pairwise disjoint across players). Players may locate sources on **any** vertex of $V$ (§3.2), including vertices already covered by earlier players as long as they were not selected as sources by earlier players (§1, p. 56).
- For any pair $S = \{s, t\}$ ($s \ne t$) in a unit-capacity tree $T$, a vertex $v \in V$ has edge-connectivity $\ge 2$ to $S$ iff $v$ lies on the unique $s$–$t$ path $P_T(s, t)$:
  - If $v \in \{s, t\}$, the edge-connectivity is $\infty \ge 2$.
  - If $v \in P_T(s, t) \setminus \{s, t\}$, the two subpaths of $P_T(s, t)$ from $v$ to $s$ and from $v$ to $t$ are edge-disjoint, so every cut separating $v$ from $S$ has capacity $\ge 2$.
  - If $v \notin P_T(s, t)$, removing the unique edge incident to $v$ on the path from $v$ to $P_T(s, t)$ disconnects $v$ from $S$ with cut capacity $1 < 2$.
- An edge $e = uv \in E$ is covered iff both $u$ and $v$ are covered, i.e., iff $e \in P_T(s, t)$. Each player's profit is counted independently (edges covered by multiple players contribute to each such player's profit; Abstract p. 55, §1 pp. 56–57). Thus
  $$w_2(\{s, t\}) = \sum_{e \in P_T(s, t)} w(e) = d_T(s, t).$$
- Let $\mathrm{OPT}(T, p) = \max \sum_{i=1}^p d_T(S_i)$ over all collections of $p$ pairwise disjoint $2$-element subsets $S_1, \dots, S_p \subseteq V$. A **legal greedy sequence** $(S'_1, \dots, S'_p)$ chooses pairwise disjoint pairs such that for every $i \in \{1, \dots, p\}$, $S'_i$ maximizes $d_T(S)$ over all $2$-element subsets $S \subseteq V \setminus \bigcup_{r=1}^{i-1} S'_r$. Letting $\mathrm{GRD}_{\min}(T, p)$ be the minimum of $\sum_{i=1}^p d_T(S'_i)$ over all legal greedy sequences, §1 (p. 57) defines
  $$\mathrm{POG}_2(T, p, 2) = \frac{\mathrm{OPT}(T, p)}{\mathrm{GRD}_{\min}(T, p)}, \qquad \mathrm{POG}_2(p, 2) = \max_T \mathrm{POG}_2(T, p, 2).$$

## 2. Theorem 1: $\{0, 1, 2\}$-Weight Counterexample Family $T_k$ ($p \ge 4$)

For every integer $k \ge 1$, define the tree $T_k = (V_k, E_k)$ on $4k + 6$ vertices:
$$V_k = \{m, x, y, w\} \cup X \cup A, \qquad X = \{x_1, \dots, x_{2k}\}, \quad A = \{a_1, \dots, a_{2k+2}\},$$
with $4k + 5$ unit-capacity edges and edge weights:
- $w(mx) = w(my) = w(mw) = 1$,
- $w(x x_i) = 2$ for each $1 \le i \le 2k$,
- $w(w a_j) = 0$ for each $1 \le j \le 2k + 2$.

Clearly $T_k$ is a connected acyclic graph (tree) with $w(e) \in \{0, 1, 2\} \subset \mathbb{R}_+$ and $|V_k| = 4k + 6 = 2(2k + 3) \ge 2p$ for both $p = 2k + 2$ (even, $p \ge 4$) and $p = 2k + 3$ (odd, $p \ge 5$).

### Proof

**All pairwise distances in $T_k$** (for distinct indices $i \ne i'$ in $\{1, \dots, 2k\}$ and $j \ne j'$ in $\{1, \dots, 2k + 2\}$):

| Pair type | Distance $d_{T_k}$ | Pair type | Distance $d_{T_k}$ |
|---|---:|---|---:|
| $\{x_i, x_{i'}\}$ | $4$ | $\{x, y\}$ | $2$ |
| $\{x_i, y\}$ | $4$ | $\{x, w\}$ | $2$ |
| $\{x_i, w\}$ | $4$ | $\{x, a_j\}$ | $2$ |
| $\{x_i, a_j\}$ | $4$ | $\{y, w\}$ | $2$ |
| $\{x_i, m\}$ | $3$ | $\{y, a_j\}$ | $2$ |
| $\{x_i, x\}$ | $2$ | $\{m, x\}, \{m, y\}, \{m, w\}, \{m, a_j\}$ | $1$ |
| $\{w, a_j\}$ | $0$ | $\{a_j, a_{j'}\}$ | $0$ |

In particular, the maximum pairwise distance on $V_k$ is $4$; on $\{m, x, y, w\} \cup A$ it is $2$; on $\{m, w\} \cup A$ it is $1$; and on $A$ every distance is $0$.

**Upper bound on $\mathrm{GRD}_{\min}(T_k, p)$:** For $p \in \{2k + 2, 2k + 3\}$, consider the sequence:
1. For $i = 1, \dots, k$: $S'_i = \{x_{2i-1}, x_{2i}\}$, achieving the global maximum $4$ at each step ($4k$ total). Remaining: $\{m, x, y, w\} \cup A$.
2. For $i = k + 1$: $S'_{k+1} = \{x, y\}$, achieving the maximum remaining distance $2$. Remaining: $\{m, w\} \cup A$.
3. For $i = k + 2$: $S'_{k+2} = \{m, w\}$, achieving the maximum remaining distance $1$. Remaining: $A$ ($2k + 2$ vertices).
4. For $i = k + 3, \dots, p$: there are $p - k - 2 \in \{k, k + 1\}$ remaining players and $|A| = 2k + 2 \ge 2(p - k - 2)$ vertices, all at pairwise distance $0$. Set $S'_{k+2+r} = \{a_{2r-1}, a_{2r}\}$ for $1 \le r \le p - k - 2$ (profit $0$ each).

All $p$ pairs are pairwise disjoint and achieve the maximum available distance at every step, so
$$\mathrm{GRD}_{\min}(T_k, p) \le 4k + 2 + 1 = 4k + 3.$$

**Lower bound on $\mathrm{OPT}(T_k, p)$:** Consider the pairwise disjoint pairs:
- $S_i = \{x_i, a_i\}$ for $1 \le i \le 2k$ (profit $4$ each; $8k$ total),
- $S_{2k+1} = \{x, a_{2k+1}\}$ (profit $2$),
- $S_{2k+2} = \{y, a_{2k+2}\}$ (profit $2$),
- and if $p = 2k + 3$, also $S_{2k+3} = \{m, w\}$ (profit $1$).

The vertices used are $x_1, \dots, x_{2k}, x, y, a_1, \dots, a_{2k+2}$ (plus $m, w$ for odd $p$), all distinct. Hence:
- **Even $p = 2k + 2 \ge 4$:** $\mathrm{OPT}(T_k, p) \ge 8k + 4 = 4p - 4$ and $\mathrm{GRD}_{\min}(T_k, p) \le 4k + 3 = 2p - 1$, giving
  $$\mathrm{POG}_2(p, 2) \ge \mathrm{POG}_2(T_k, p, 2) \ge \frac{4p - 4}{2p - 1} = 2 - \frac{2}{2p - 1}.$$
  Because $(4p - 4)(p - 1) - (2p - 3)(2p - 1) = (4p^2 - 8p + 4) - (4p^2 - 8p + 3) = 1 > 0$, we have $\frac{4p - 4}{2p - 1} > \frac{2p - 3}{p - 1} = 2 - \frac{1}{p - 1}$ for every even $p \ge 4$.
- **Odd $p = 2k + 3 \ge 5$:** $\mathrm{OPT}(T_k, p) \ge 8k + 5 = 4p - 7$ and $\mathrm{GRD}_{\min}(T_k, p) \le 4k + 3 = 2p - 3$, giving
  $$\mathrm{POG}_2(p, 2) \ge \mathrm{POG}_2(T_k, p, 2) \ge \frac{4p - 7}{2p - 3} = 2 - \frac{1}{2p - 3}.$$
  Because $(4p - 7)p - (2p - 1)(2p - 3) = (4p^2 - 7p) - (4p^2 - 8p + 3) = p - 3 > 0$, we have $\frac{4p - 7}{2p - 3} > \frac{2p - 1}{p} = 2 - \frac{1}{p}$ for every odd $p \ge 5$.

*Remark on smallest instances:* For $k = 1$ ($10$-vertex tree $T_1$), Theorem 1 proves $\mathrm{OPT}(T_1, 4) \ge 12$, $\mathrm{GRD}_{\min}(T_1, 4) \le 7$ ($\mathrm{POG}_2 \ge 12/7 > 5/3$, since $36 > 35$) and $\mathrm{OPT}(T_1, 5) \ge 13$, $\mathrm{GRD}_{\min}(T_1, 5) \le 7$ ($\mathrm{POG}_2 \ge 13/7 > 9/5$, since $65 > 63$). Exact bitmask DP in `verify.py` further confirms equality: $\mathrm{OPT}(T_1, 4) = 12$, $\mathrm{GRD}_{\min}(T_1, 4) = 7$, $\mathrm{OPT}(T_1, 5) = 13$, $\mathrm{GRD}_{\min}(T_1, 5) = 7$. $\blacksquare$

## 3. Theorem 2: Strictly Positive Integer Weights & Tie-Insensitive Greedy

To rule out any reliance on zero-weight edges or adversarial tie-breaking, let $k \ge 1$ and $M = 24k^2 + 20k + 10 \ge 54$, and define $T_k(M)$ on the same vertex and edge sets as $T_k$ with strictly positive integer edge weights ($c(e) = 1$):
- $w(mx) = M$, $w(my) = M + 2$, $w(mw) = M - 2$,
- $w(x x_i) = 2M + 3$ for $1 \le i \le 2k$,
- $w(w a_j) = 1$ for $1 \le j \le 2k + 2$.

### Proof

**Complete pairwise-distance table in $T_k(M)$** (17 pair types, sorted strictly descending since $M \ge 54$):

| Pair type | Distance $d_{T_k(M)}$ | Lower-bound check for $M \ge 54$ |
|---|---:|---|
| $\{x_i, x_{i'}\}$ ($i \ne i'$) | $4M + 6$ | unique stage-1 max |
| $\{x_i, y\}$ | $4M + 5$ | $< 4M + 6$ |
| $\{x_i, a_j\}$ | $4M + 2$ | $< 4M + 5$ |
| $\{x_i, w\}$ | $4M + 1$ | $< 4M + 2$ |
| $\{x_i, m\}$ | $3M + 3$ | $< 4M + 1$ (since $M > 2$) |
| $\{x_i, x\}$ | $2M + 3$ | $< 3M + 3$ (since $M > 0$) |
| $\{x, y\}$ | $2M + 2$ | unique stage-2 max |
| $\{y, a_j\}$ | $2M + 1$ | $< 2M + 2$ |
| $\{y, w\}$ | $2M$ | $< 2M + 1$ |
| $\{x, a_j\}$ | $2M - 1$ | $< 2M$ |
| $\{x, w\}$ | $2M - 2$ | $< 2M - 1$ |
| $\{m, y\}$ | $M + 2$ | $< 2M - 2$ (since $M > 4$) |
| $\{m, x\}$ | $M$ | $< M + 2$ |
| $\{m, a_j\}$ | $M - 1$ | unique stage-3 max value ($2k+2$ symmetric ties) |
| $\{m, w\}$ | $M - 2$ | $< M - 1$ |
| $\{a_j, a_{j'}\}$ ($j \ne j'$) | $2$ | $< M - 2$ (since $M > 4$) |
| $\{w, a_j\}$ | $1$ | $< 2$ |

Therefore, **every** legal greedy sequence on $T_k(M)$ is forced stage by stage:
1. **Steps $1, \dots, k$:** Whenever at least $2$ vertices remain in $X$, the maximum available distance is $4M + 6$, achieved exclusively by pairs inside $X$. Thus all $2k$ vertices of $X$ are paired off during steps $1, \dots, k$, yielding profit $k(4M + 6)$ and leaving $\{m, x, y, w\} \cup A$.
2. **Step $k + 1$:** On $\{m, x, y, w\} \cup A$, the unique maximizer is $\{x, y\}$ with distance $2M + 2$. Remaining: $\{m, w\} \cup A$.
3. **Step $k + 2$:** On $\{m, w\} \cup A$, the maximum distance is $M - 1$, achieved exclusively by pairs $\{m, a_j\}$ ($a_j \in A$). Every choice yields profit $M - 1$ and leaves $\{w\} \cup A'$ with $|A'| = 2k + 1$.
4. **Steps $k + 3, \dots, p$:** On $\{w\} \cup A'$, every pair inside $A'$ has distance $2$ while every pair $\{w, a_j\}$ has distance $1$.
   - If $p = 2k + 2$ (even), there are $k$ remaining steps and $|A'| = 2k + 1 \ge 2k$, so every remaining step pairs two vertices of $A'$ for profit $2$ each ($2k$ total).
   - If $p = 2k + 3$ (odd), there are $k + 1$ remaining steps; the first $k$ pair $2k$ vertices of $A'$ (profit $2k$ total), leaving $w$ and one vertex of $A'$, which the final step pairs for profit $1$.

Hence **every** legal greedy sequence achieves exact total profit:
$$G_k^{\mathrm{even}}(M) = (4k + 3)M + 8k + 1, \qquad G_k^{\mathrm{odd}}(M) = (4k + 3)M + 8k + 2.$$

Using the same pairwise disjoint optimal matching as in Theorem 1 ($\{x_i, a_i\}$ at $4M + 2$, $\{x, a_{2k+1}\}$ at $2M - 1$, $\{y, a_{2k+2}\}$ at $2M + 1$, and for odd $p$ also $\{m, w\}$ at $M - 2$):
$$\mathrm{OPT}(T_k(M), 2k + 2) \ge O_k^{\mathrm{even}}(M) := 2k(4M + 2) + (2M - 1) + (2M + 1) = (8k + 4)M + 4k,$$
$$\mathrm{OPT}(T_k(M), 2k + 3) \ge O_k^{\mathrm{odd}}(M) := O_k^{\mathrm{even}}(M) + (M - 2) = (8k + 5)M + 4k - 2.$$

Clearing denominators against $\frac{2p - 3}{p - 1} = \frac{4k + 1}{2k + 1}$ (even $p = 2k + 2$) and $\frac{2p - 1}{p} = \frac{4k + 5}{2k + 3}$ (odd $p = 2k + 3$):
- **Even ($p = 2k + 2 \ge 4$):**
  $$(2k + 1) O_k^{\mathrm{even}}(M) - (4k + 1) G_k^{\mathrm{even}}(M) = (16k^2 + 16k + 4 - 16k^2 - 16k - 3)M + (8k^2 + 4k - 32k^2 - 12k - 1)$$
  $$= M - (24k^2 + 8k + 1) = 12k + 9 > 0.$$
- **Odd ($p = 2k + 3 \ge 5$):**
  $$(2k + 3) O_k^{\mathrm{odd}}(M) - (4k + 5) G_k^{\mathrm{odd}}(M) = (16k^2 + 34k + 15 - 16k^2 - 32k - 15)M + (8k^2 + 8k - 6 - 32k^2 - 48k - 10)$$
  $$= 2kM - (24k^2 + 40k + 16) = 48k^3 + 16k^2 - 20k - 16.$$
  At $k = 1$, $48 + 16 - 20 - 16 = 28 > 0$; for $k \ge 2$, both $48k^3 - 20k = 4k(12k^2 - 5) > 0$ and $16k^2 - 16 > 0$, so the margin is strictly positive for all $k \ge 1$.

Thus for every integer $p \ge 4$, $\mathrm{POG}_2(T_k(M), p, 2)$ strictly exceeds the conjectured lower bound with strictly positive integer edge weights and **under every legal greedy tie-breaking order**. $\blacksquare$

## 4. Computational Verification (`verify.py`)

Command: `.venv/bin/python -B -W error targets/ito-paterson-sugihara-jgaa2009-pog2/verify.py` (exit `0`, runtime `0.051s`, `450` lines, `14,797` B, SHA-256 `152e8f36db6977a676e13ffb13b896a1d31eea9ecd140408b433fabd129c0572`, pure arbitrary-precision integers). It verifies:

1. Direct unit-capacity single-edge-cut $k = 2$ coverage profit equals $d_T(s, t)$ for every vertex pair in $T_1$, $T_1(54)$, and $T_2$.
2. Exact bitmask DP for $\mathrm{OPT}$ and all-ties $(\mathrm{GRD}_{\min}, \mathrm{GRD}_{\max})$ on $T_1$ ($p = 4, 5$) and $T_1(54)$ ($p = 4, 5$), plus exact $\mathrm{OPT}$ and explicit greedy verification on $T_2$ ($p = 6, 7$).
3. Full tree connectivity, acyclicity, distance tables, greedy stage separation, optimal witness disjointness, and cross-multiplied inequalities for $T_k$ and $T_k(M)$ across all $k = 1, \dots, 20$ ($p = 4, \dots, 43$), and closed-form polynomial margins for $k = 1, \dots, 50$ ($p = 4, \dots, 103$).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=['Add', 'BitXor'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
IPS09_POG2_VERIFY_OK cut_eq_dist=T1,T1pos,T2 T1_p4=12/7>5/3 T1_p5=13/7>9/5 T1pos_M=54_p4=652/387==387_p5=704/388==388 T2_p6=20/11_p7=21/11 full_k=1..20(p=4..43) poly_k=1..50(p=4..103) ALL_CHECKS_PASSED
```
