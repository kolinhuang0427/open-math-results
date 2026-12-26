# Disproof: No Universal $(1+\varepsilon)$-Approximate Pure Nash Equilibrium Exists in General Connection Games (for Any Cost Factor $\alpha \ge 1$, for $\varepsilon < 1/3$)

**Target:** `anshelevich-toc2008.v004a004-approx-ne-gap`
**Source:** Elliot Anshelevich, Anirban Dasgupta, Éva Tardos, and Tom Wexler, *"Near-Optimal Network Design with Selfish Agents"*, *Theory of Computing* **4**(4), 2008, pp. 77–109, §6, pp. 104–105 (`doi:10.4086/toc.2008.v004a004`).
**Outcome:** Disproved (exact tight stability threshold $\beta^*(C_{2N}) = \frac{4N-2}{3N-1} \to \frac{4}{3}$ over all feasible payment profiles of arbitrary cost).

---

## 1. Model and Main Theorem

Recall the general (multi-source) connection game defined in §2 (p. 81) of Anshelevich–Dasgupta–Tardos–Wexler (2008):
- Input: an undirected graph $G = (V, E)$ with edge costs $c(e) \ge 0$, and $N$ players $i \in \{0, \dots, N-1\}$, each with a set of terminal vertices to connect.
- Strategy of player $i$: a nonnegative payment function $p_i : E \to \mathbb{R}_{\ge 0}$.
- Bought subgraph: $G_p := (V, E_p)$ where $E_p := \{e \in E : \sum_{i=0}^{N-1} p_i(e) \ge c(e)\}$.
- Cost to player $i$: $P_i := \sum_{e \in E} p_i(e)$ if all of player $i$'s terminals lie in the same connected component of $G_p$; otherwise $+\infty$.
- For $\beta \ge 1$, a payment profile $p = (p_0, \dots, p_{N-1})$ is a *$\beta$-approximate pure Nash equilibrium* if every player $i$ has all terminals connected in $G_p$ and, for every alternative payment function $p'_i : E \to \mathbb{R}_{\ge 0}$ that keeps player $i$'s terminals connected in $G_{(p'_i, p_{-i})}$, we have
  $$P_i \le \beta \sum_{e \in E} p'_i(e).$$
- The total cost of a profile $p$ is $c(E_p) := \sum_{e \in E_p} c(e)$, and $\mathrm{OPT} := \min\{c(F) : F \subseteq E \text{ connects every player's terminals}\}$. (Note that allowing wasted payments on unbought edges gives $\sum_i P_i \ge c(E_p)$, so any lower bound on $\beta$ holding without assuming $\sum_i P_i = c(E_p)$ holds under both definitions of profile cost.)

**Theorem 1.** *For every integer $N \ge 2$, let $C_{2N}$ be the undirected cycle on vertex set $V = \{0, 1, \dots, 2N - 1\}$ with unit-cost edges $e_k := \{k, (k + 1) \bmod 2N\}$ ($c(e_k) = 1$ for $0 \le k \le 2N - 1$), and let there be $N$ players $i \in \{0, \dots, N - 1\}$ where player $i$ must connect the antipodal pair $\{i, i + N\}$. Then:*
1. $\mathrm{OPT} = 2N - 1$, *and every feasible bought edge set $E_p$ satisfies either $|E_p| = 2N - 1$ or $|E_p| = 2N$.*
2. *Every $\beta$-approximate pure Nash equilibrium $p$ on $C_{2N}$ (of any total cost, even including suboptimal solutions and arbitrary overpayments or payments on unbought edges) satisfies*
   $$\beta \ge \beta_N := \frac{4N - 2}{3N - 1}$$
   *(and satisfies $\beta \ge 2$ whenever $|E_p| = 2N$).*
3. *The threshold $\beta_N$ is exact: there exists an explicit payment profile $p^*$ on $C_{2N}$ buying exactly $2N - 1 = \mathrm{OPT}$ edges with zero overpayment such that $p^*$ is a $\beta_N$-approximate pure Nash equilibrium and every player achieves improvement ratio exactly $\beta_N$.*

**Corollary 2 (Refutation of §6 open possibilities).** *Since $\beta_N = \frac{4}{3} - \frac{2}{3(3N-1)} \to \frac{4}{3}$ as $N \to \infty$, for every $\varepsilon \in [0, 1/3)$ and every $\alpha \ge 1$ (including $\alpha = 1 + \varepsilon$, $\alpha = 2$, and $\alpha = \infty$), there exists an integer $N \ge 2$ such that the unit-cost instance $C_{2N}$ admits **no** $(1 + \varepsilon)$-approximate pure Nash equilibrium of cost at most $\alpha \cdot \mathrm{OPT}$.*

(Already at $N = 2$, the 4-vertex 4-edge unit-cost cycle $C_4$ with $2$ players admits no $\beta$-approximate pure Nash equilibrium of any cost for any $\beta < 6/5 = 1.2$.)

---

## 2. Classification of Feasible Subgraphs

**Lemma 1.** *Let $F \subseteq E(C_{2N})$ be any edge subset such that $i$ and $i + N$ lie in the same connected component of $(V, F)$ for every $i \in \{0, \dots, N - 1\}$. Then $|F| \ge 2N - 1$, so either $F = E(C_{2N}) \setminus \{e_m\}$ for some $m \in \{0, \dots, 2N - 1\}$ or $F = E(C_{2N})$. In particular, $\mathrm{OPT} = 2N - 1$.*

*Proof.* Consider any connected component $K$ of $(V, F)$ that contains at least one player's terminal pair $\{i, i + N\}$. In the cycle $C_{2N}$, the shortest-path distance between $i$ and $i + N$ is $N$. Since $K$ is a connected subgraph of $C_{2N}$ containing a path between $i$ and $i + N$ of length at least $N$, we have $|V(K)| \ge N + 1$.

Because distinct connected components are vertex-disjoint and $|V| = 2N < 2(N + 1)$, there can be at most one connected component containing a terminal pair. Moreover, every vertex $v \in V$ belongs to some player's terminal pair (namely $i = v \bmod N$), so $(V, F)$ consists of a single connected component spanning all $2N$ vertices. Therefore $|F| \ge |V| - 1 = 2N - 1$. Since $|E(C_{2N})| = 2N$, either $|F| = 2N - 1$ or $|F| = 2N$. Conversely, deleting any single edge leaves a connected spanning path of $2N - 1$ edges, so $\mathrm{OPT} = 2N - 1$. $\square$

---

## 3. Proof of the Lower Bound $\beta \ge \frac{4N - 2}{3N - 1}$

Let $p = (p_0, \dots, p_{N-1})$ be any $\beta$-approximate pure Nash equilibrium on $C_{2N}$ ($\beta \ge 1$), with nonnegative payments $p_i(e) \ge 0$ and total player payments $P_i := \sum_{e \in E} p_i(e)$. By Lemma 1, either $|E_p| = 2N$ or $|E_p| = 2N - 1$.

For each player $i \in \{0, \dots, N - 1\}$, the two edge-disjoint simple paths between $i$ and $i + N$ in $C_{2N}$ partition $E(C_{2N})$:
$$A_i := \{e_i, e_{i+1}, \dots, e_{i+N-1}\}, \qquad B_i := E(C_{2N}) \setminus A_i.$$
(Indices of edges are taken modulo $2N$.)

### Case 1: $|E_p| = 2N$ ($E_p = E(C_{2N})$)

For every player $i$, both $A_i$ and $B_i$ are contained in $E_p$. Consider two deviations for player $i$ (holding $p_{-i}$ fixed):
- Define $p'_i(e) := p_i(e)$ for $e \in A_i$ and $p'_i(e) := 0$ for $e \in B_i$. Every edge $e \in A_i$ satisfies $p'_i(e) + \sum_{j \ne i} p_j(e) = \sum_j p_j(e) \ge 1$, so $A_i \subseteq E_{(p'_i, p_{-i})}$ and player $i$ remains connected at cost $\sum_{e \in A_i} p_i(e)$.
- Symmetrically, define $p''_i(e) := p_i(e)$ for $e \in B_i$ and $p''_i(e) := 0$ for $e \in A_i$. Then $B_i \subseteq E_{(p''_i, p_{-i})}$ and player $i$ remains connected at cost $\sum_{e \in B_i} p_i(e)$.

Since $p$ is a $\beta$-approximate pure Nash equilibrium,
$$P_i \le \beta \sum_{e \in A_i} p_i(e) \qquad \text{and} \qquad P_i \le \beta \sum_{e \in B_i} p_i(e).$$
Adding these two inequalities and using $E = A_i \sqcup B_i$ gives $2 P_i \le \beta P_i$. Summing over all $i \in \{0, \dots, N - 1\}$ yields
$$2 \sum_{i=0}^{N-1} P_i \le \beta \sum_{i=0}^{N-1} P_i.$$
Since every edge in $E_p$ is bought, $\sum_{i=0}^{N-1} P_i = \sum_{e \in E} \sum_{i=0}^{N-1} p_i(e) \ge |E_p| = 2N > 0$. Dividing by $\sum_i P_i$ gives $\beta \ge 2 > \frac{4N - 2}{3N - 1}$ (since $6N - 2 > 4N - 2$ for all $N \ge 2$).

### Case 2: $|E_p| = 2N - 1$

By cyclic symmetry of $C_{2N}$ (relabelling vertices by $v \mapsto (v - m - 1) \bmod 2N$ and relabelling players accordingly), assume without loss of generality that the unique unbought edge is $e_{2N-1}$, so $E_p = \{e_0, e_1, \dots, e_{2N-2}\}$.

Note that for every player $i \in \{0, \dots, N - 1\}$:
- $A_i = \{e_i, \dots, e_{i+N-1}\} \subseteq E_p$ (since $0 \le i \le i + N - 1 \le 2N - 2$), and
- $e_{2N-1} \in B_i$, while $B_i \setminus \{e_{2N-1}\} \subseteq E_p$.

Consider two valid deviations for player $i$ (holding $p_{-i}$ fixed):
- **Deviation 1:** Set $p'_i(e) := p_i(e)$ for $e \in A_i$ and $p'_i(e) := 0$ for $e \in B_i$. Since $A_i \subseteq E_p$, every edge in $A_i$ remains bought under $(p'_i, p_{-i})$, so $i$ and $i + N$ remain connected at cost $\sum_{e \in A_i} p_i(e)$. Thus
  $$P_i \le \beta \sum_{e \in A_i} p_i(e). \tag{1}$$
- **Deviation 2:** Set $p''_i(e) := p_i(e)$ for $e \in B_i \setminus \{e_{2N-1}\}$, $p''_i(e_{2N-1}) := 1$, and $p''_i(e) := 0$ for $e \in A_i$. Every edge in $B_i \setminus \{e_{2N-1}\}$ lies in $E_p$ and hence stays bought; edge $e_{2N-1}$ has total payment $1 + \sum_{j \ne i} p_j(e_{2N-1}) \ge 1$ (since all payments are nonnegative) and hence is bought. Thus $B_i \subseteq E_{(p''_i, p_{-i})}$, so $i$ and $i + N$ remain connected at cost $1 + \sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e)$. Therefore
  $$P_i \le \beta \!\left(1 + \sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e)\right). \tag{2}$$

Since $E = A_i \sqcup (B_i \setminus \{e_{2N-1}\}) \sqcup \{e_{2N-1}\}$ and $p_i(e_{2N-1}) \ge 0$, we have
$$\sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e) \le P_i - \sum_{e \in A_i} p_i(e).$$
Multiplying by $\beta \ge 1$ and applying (1) gives
$$\beta \sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e) \le \beta P_i - \beta \sum_{e \in A_i} p_i(e) \le (\beta - 1) P_i.$$
Substituting this into (2) yields
$$P_i \le \beta + (\beta - 1) P_i, \qquad \text{i.e.,} \qquad (2 - \beta) P_i \le \beta. \tag{3}$$
(Note that (3) holds with no division by $P_i$, even if $P_i = 0$ or $p_i(e_{2N-1}) > 0$.)

Suppose for contradiction that $\beta < \frac{4N - 2}{3N - 1}$. Since $4N - 2 < 6N - 2 = 2(3N - 1)$, we have $\beta < 2$ and hence $2 - \beta > 0$. Summing (3) over all $N$ players yields
$$(2 - \beta) \sum_{i=0}^{N-1} P_i \le N \beta. \tag{4}$$
On the other hand, because all $2N - 1$ edges of $E_p$ are bought and all payments are nonnegative,
$$\sum_{i=0}^{N-1} P_i = \sum_{e \in E} \sum_{i=0}^{N-1} p_i(e) \ge \sum_{e \in E_p} \sum_{i=0}^{N-1} p_i(e) \ge |E_p| = 2N - 1.$$
Multiplying by $2 - \beta > 0$ and combining with (4) gives
$$(2N - 1)(2 - \beta) \le N \beta \iff 4N - 2 \le (3N - 1)\beta \iff \beta \ge \frac{4N - 2}{3N - 1},$$
a contradiction.

In both cases, $\beta \ge \frac{4N - 2}{3N - 1}$. This proves part (2) of Theorem 1. $\square$

### Proof of Corollary 2

Observe that
$$\frac{4N - 2}{3N - 1} = \frac{4}{3} - \frac{2}{3(3N - 1)}.$$
For any $\varepsilon \in [0, 1/3)$, let $\eta := \frac{1}{3} - \varepsilon > 0$ and choose any integer $N \ge 2$ with $3N - 1 > \frac{2}{3\eta}$. Then $1 + \varepsilon = \frac{4}{3} - \eta < \frac{4N - 2}{3N - 1}$. By Theorem 1(2), no $(1 + \varepsilon)$-approximate pure Nash equilibrium of **any** total cost exists on $C_{2N}$, so in particular none exists of cost at most $\alpha \cdot \mathrm{OPT}$ for any $\alpha \ge 1$. $\square$

---

## 4. Proof of Exact Tightness: $\beta^*(C_{2N}) = \frac{4N - 2}{3N - 1}$

Fix any integer $N \ge 2$. Define the payment profile $p^* = (p^*_0, \dots, p^*_{N-1})$ on $C_{2N}$ by setting $p^*_i(e_{2N-1}) := 0$ for all $i \in \{0, \dots, N - 1\}$, and for every $i \in \{0, \dots, N - 1\}$ and $k \in \{0, \dots, 2N - 2\}$:
$$p^*_i(e_k) := \frac{1}{2N} \begin{cases} N + 1 - i & \text{if } k = i, \\ i + 2 & \text{if } k = i + N - 1, \\ 2 & \text{if } i < k < i + N - 1, \\ 1 & \text{if } k < i \text{ or } k > i + N - 1. \end{cases}$$

**Nonnegativity.** Since $0 \le i \le N - 1$, we have $N + 1 - i \ge 2 > 0$ and $i + 2 \ge 2 > 0$, so $p^*_i(e_k) > 0$ for all $i$ and all $k \le 2N - 2$, and $p^*_i(e_{2N-1}) = 0$. Note also that for $N \ge 2$, the endpoint indices $i$ and $i + N - 1$ are distinct (since $N - 1 \ge 1$).

**Exact edge coverage ($E_{p^*} = \{e_0, \dots, e_{2N-2}\}$, zero overpayment).** We check $S(k) := \sum_{i=0}^{N-1} 2N\, p^*_i(e_k) = 2N$ for every $k \in \{0, \dots, 2N - 2\}$:
- *Case $0 \le k \le N - 2$:* For every $i \in \{0, \dots, N - 1\}$, we have $i + N - 1 \ge N - 1 > k$, so the cases $k = i + N - 1$ and $k > i + N - 1$ never occur. Thus:
  - for the $k$ indices $0 \le i < k$, we have $i < k < i + N - 1$, contributing $2$ each (sum $2k$);
  - for $i = k$, the contribution is $N + 1 - k$;
  - for the $N - 1 - k$ indices $k < i \le N - 1$, we have $k < i$, contributing $1$ each (sum $N - 1 - k$).
  Hence $S(k) = 2k + (N + 1 - k) + (N - 1 - k) = 2N$.
- *Case $k = N - 1$:*
  - for $i = 0$, $k = i + N - 1$, contributing $0 + 2 = 2$;
  - for $1 \le i \le N - 2$, $i < N - 1 < i + N - 1$, contributing $2$ each;
  - for $i = N - 1$, $k = i$, contributing $N + 1 - (N - 1) = 2$.
  Hence $S(N - 1) = 2N$.
- *Case $N \le k \le 2N - 2$:* Set $i' := N - 1 - i \in \{0, \dots, N - 1\}$ and $k' := 2N - 2 - k \in \{0, \dots, N - 2\}$. Then:
  - $k = i \iff k' = i' + N - 1$, and $N + 1 - i = i' + 2$;
  - $k = i + N - 1 \iff k' = i'$, and $i + 2 = N + 1 - i'$;
  - $i < k < i + N - 1 \iff i' < k' < i' + N - 1$;
  - $k < i \text{ or } k > i + N - 1 \iff k' > i' + N - 1 \text{ or } k' < i'$.
  Thus $p^*_i(e_k) = p^*_{i'}(e_{k'})$ identically, so $S(k) = S(k') = 2N$ by the first case.

Since $\sum_i p^*_i(e_{2N-1}) = 0 < 1$, we have $E_{p^*} = \{e_0, \dots, e_{2N-2}\}$ with exact total cost $2N - 1 = \mathrm{OPT}$ and zero overpayment.

**Player payments and exact best deviations.** Fix any $i \in \{0, \dots, N - 1\}$.
- Along $A_i = \{e_i, \dots, e_{i+N-1}\}$ (two distinct endpoints $e_i, e_{i+N-1}$ and $N - 2$ interior edges):
  $$\sum_{e \in A_i} p^*_i(e) = \frac{(N + 1 - i) + (i + 2) + 2(N - 2)}{2N} = \frac{3N - 1}{2N}.$$
- Along $B_i \setminus \{e_{2N-1}\} = \{e_0, \dots, e_{i-1}\} \cup \{e_{i+N}, \dots, e_{2N-2}\}$ ($i + (N - 1 - i) = N - 1$ edges):
  $$\sum_{e \in B_i \setminus \{e_{2N-1}\}} p^*_i(e) = \frac{N - 1}{2N}.$$
- Total payment: $P^*_i = \frac{3N - 1}{2N} + \frac{N - 1}{2N} = \frac{4N - 2}{2N} = \frac{2N - 1}{N}$.

Now let $p'_i : E \to \mathbb{R}_{\ge 0}$ be any deviation keeping $i$ and $i + N$ connected in $G_{(p'_i, p^*_{-i})}$. For each $e \in E_{(p'_i, p^*_{-i})}$, we must have $p'_i(e) \ge c(e) - \sum_{j \ne i} p^*_j(e)$, which equals $p^*_i(e)$ for $e \in E_{p^*}$ and equals $1$ for $e = e_{2N-1}$. Because $G_{(p'_i, p^*_{-i})}$ contains a simple path between $i$ and $i + N$, it must contain either $A_i$ or $B_i$:
- If $A_i \subseteq E_{(p'_i, p^*_{-i})}$, then $\sum_{e \in E} p'_i(e) \ge \sum_{e \in A_i} p^*_i(e) = \frac{3N - 1}{2N}$.
- If $B_i \subseteq E_{(p'_i, p^*_{-i})}$, then $\sum_{e \in E} p'_i(e) \ge 1 + \sum_{e \in B_i \setminus \{e_{2N-1}\}} p^*_i(e) = 1 + \frac{N - 1}{2N} = \frac{3N - 1}{2N}$.

In both cases, $\sum_e p'_i(e) \ge \frac{3N - 1}{2N}$ (with equality attained by both Deviation 1 and Deviation 2). Thus every player's maximum improvement ratio is exactly
$$\frac{P^*_i}{(3N - 1)/(2N)} = \frac{4N - 2}{3N - 1} = \beta_N,$$
so $p^*$ is an exact $\beta_N$-approximate pure Nash equilibrium of cost $\mathrm{OPT} = 2N - 1$. This proves Theorem 1(3) and completes the proof. $\blacksquare$

*Concrete example ($N = 2$, $C_4$):* $p^*_0 = (\frac{3}{4}, \frac{1}{2}, \frac{1}{4}, 0)$ and $p^*_1 = (\frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 0)$ on $(e_0, e_1, e_2, e_3)$, with $P^*_0 = P^*_1 = \frac{3}{2}$, best deviation cost $\frac{5}{4}$, total cost $3 = \mathrm{OPT}$, and exact ratio $\frac{6}{5}$.

---

## 5. Verification Summary

The pure-integer script `verify.py` (zero imports, strictly `+`, `-`, `*`) checks:
1. **Exhaustive subgraph feasibility** on $C_{2N}$ for $N = 2, 3, 4, 5, 6$ (all $5{,}456$ subsets of $E(C_{2N})$ checked: every feasible subset has size $\ge 2N - 1$, confirming $\mathrm{OPT} = 2N - 1$ and Lemma 1).
2. **Lower-bound algebraic identities** for $N = 2, \dots, 25$: $4N - 2 < 2(3N - 1)$, $(2N-1)(2 - \beta_N) = N\beta_N$, exact monotonicity $\beta_N < \beta_{N+1} < 4/3$, and $3(3N-1)(\frac{4}{3} - \beta_N) = 2$.
3. **Closed-form tight profile $p^*$** for $N = 2, \dots, 25$ (all $648$ edge-coverage checks and $324$ player checks): strict positivity on $e_0, \dots, e_{2N-2}$, zero on $e_{2N-1}$, exact edge sum $2N$ on every bought edge, exact symmetry $p^*_i(e_k) = p^*_{N-1-i}(e_{2N-2-k})$, exact $A_i$ and $B_i$ residual deviation costs $\frac{3N-1}{2N}$, exact total payment $\frac{2N-1}{N}$, and exact ratio $\frac{4N-2}{3N-1}$.

---

## 6. Scope and Non-Claims

- This disproof is **not externally peer-reviewed and not formalized in Lean 4**.
- It holds for **pure-strategy** $\beta$-approximate Nash equilibria in the general (multi-source) connection game of §2 (p. 81) with nonnegative edge payments $p_i(e) \ge 0$. It makes no claim for mixed Nash equilibria or for the single-source connection game (where exact pure Nash equilibria exist on optimal trees).
- It refutes $(\beta, \alpha)$ existence guarantees for all $\beta < 4/3$ and all $\alpha \ge 1$ (including both $(1+\varepsilon, 1+\varepsilon)$ and $(1+\varepsilon, 2)$ for all $0 \le \varepsilon < 1/3$). It does not close the remaining gap between $\beta = 4/3$ and $\beta = 3$ (at $\alpha = 1$), nor between $\beta = 4/3$ and $\beta = 3/2$ on optimal networks, nor the polynomial-time gap up to $4.65 + \varepsilon$ at $\alpha = 2$.
