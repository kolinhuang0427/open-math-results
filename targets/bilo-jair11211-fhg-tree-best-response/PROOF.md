# Disproof: Best-Response Dynamics Need Not Converge on Unweighted Tree Fractional Hedonic Games

**Target:** `bilo-jair11211-fhg-tree-best-response`
**Source:** Vittorio Bilò, Angelo Fanelli, Michele Flammini, Gianpiero Monaco, and Luca Moscardelli, *Nash Stable Outcomes in Fractional Hedonic Games: Existence, Efficiency and Computation*, *Journal of Artificial Intelligence Research* **62** (2018), 315–371 (`doi:10.1613/jair.1.11211`, `jair:11211/26422`), §1.1.3 (Table 4, p. 319 / PDF p. 5), §2.2–§2.3 (pp. 323–324 / PDF pp. 9–10), and §5 (Theorem 13, pp. 342–343 / PDF pp. 28–29).
**Answer:** **NO.** There exists an unweighted tree on **$14$ vertices** (depth $2$, diameter $4$, no isolated vertices) whose fractional hedonic game admits an **infinite best-response dynamics** (a $24$-step cycle using $3$ non-empty coalitions out of $n = 14$ candidate coalitions, returning to its exact starting coalition structure $\sigma$).

---

## 1. Exact Definitions and Question

Following Bilò et al. (2018, §2.2–§2.3, pp. 323–324):

- Given an unweighted undirected graph $G = (N, E)$ with $n = |N|$ vertices and no isolated vertices, each agent $u \in N$ chooses one of $n$ candidate coalitions, inducing a partition $\mathcal{C} = (C_1, \dots, C_n)$ of $N$ (empty coalitions permitted). Write $C(u)$ for the coalition containing $u$.
- The payoff of agent $u$ in $\mathcal{C}$ is
  $$p_u(\mathcal{C}) := \frac{|N_G(u) \cap C(u)|}{|C(u)|},$$
  where $N_G(u) := \{v \in N : \{u, v\} \in E\}$. (Joining an empty coalition yields payoff $0$.)
- Writing $(\mathcal{C}_{-u}, C_j)$ for the partition obtained when $u$ moves from $C(u)$ to $C_j$:
  - $C_j$ is an **improving deviation** for $u$ in $\mathcal{C}$ if $p_u(\mathcal{C}_{-u}, C_j) > p_u(\mathcal{C})$;
  - $C_j$ is a **best-response** for $u$ in $\mathcal{C}$ if $p_u(\mathcal{C}_{-u}, C_j) = \max_{i \in [n]} p_u(\mathcal{C}_{-u}, C_i)$.
- A **best-response dynamics** is a sequence of improving deviations in which each deviation is also a best-response. (Just as in Theorem 13, pp. 342–343, an infinite best-response dynamics may start from an arbitrary coalition structure $\sigma$ and repeatedly activate a fixed subset of agents.)

**Table 4 question (p. 319):** For unweighted trees, is best-response dynamics guaranteed to converge (i.e., are there no infinite best-response dynamics)?

---

## 2. The $14$-Vertex Tree Counterexample

**Theorem 1.** *There exists a fractional hedonic game played on an unweighted tree $T = (N, E)$ with $|N| = 14$ vertices (depth $2$, diameter $4$, no isolated vertices) admitting a best-response dynamics of infinite length (specifically, a $24$-step cycle visiting $24$ distinct coalition structures over $3$ non-empty coalitions).*

### Construction of the tree $T = (N, E)$

Let $N$ consist of $14$ vertices:
- One root hub: $r$.
- Three pairs of leaves attached to $r$ (one pair per active coalition $C_0, C_1, C_2$):
  $$L_0 := \{\ell_{0,0}, \ell_{0,1}\}, \qquad L_1 := \{\ell_{1,0}, \ell_{1,1}\}, \qquad L_2 := \{\ell_{2,0}, \ell_{2,1}\}.$$
- One rotating $7$-vertex subtree rooted at $r$ via three children $x_1, x_2, x_3$:
  - $x_1$ has $2$ leaves $s_{1a}, s_{1b}$;
  - $x_2$ has $1$ leaf $s_2$;
  - $x_3$ has $1$ leaf $s_3$.
  Write $M := \{r, x_1, x_2, x_3, s_{1a}, s_{1b}, s_2, s_3\}$ ($|M| = 8$).

The edge set $E$ consists of the $13$ undirected edges:
- $\{r, \ell_{p,j}\}$ for $p \in \{0, 1, 2\}$ and $j \in \{0, 1\}$ ($6$ edges);
- $\{r, x_1\}, \{r, x_2\}, \{r, x_3\}$ ($3$ edges);
- $\{x_1, s_{1a}\}, \{x_1, s_{1b}\}, \{x_2, s_2\}, \{x_3, s_3\}$ ($4$ edges).

Clearly $T$ is connected with $|N| = 14$ and $|E| = 13 = |N| - 1$, hence $T$ is a tree (with no isolated vertices, root-to-leaf depth $2$, and diameter $4$, e.g., $s_{1a} - x_1 - r - x_2 - s_2$). All edge weights are $1$.

### Initial coalition structure $\sigma$

Out of the $n = 14$ candidate coalitions $(C_0, C_1, \dots, C_{13})$, let $C_3 = \cdots = C_{13} = \emptyset$, and set
$$C_0 := L_0 \cup M \quad (|C_0| = 10), \qquad C_1 := L_1 \quad (|C_1| = 2), \qquad C_2 := L_2 \quad (|C_2| = 2).$$

### The $24$-step best-response cycle

Activate the $8$ agents of $M$ cyclically in the order
$$\langle r,\; x_1,\; x_2,\; x_3,\; s_{1a},\; s_{1b},\; s_2,\; s_3 \rangle$$
repeated $3$ times (phases $p = 0, 1, 2$). During phase $p$, let $t := (p + 1) \bmod 3$ be the target coalition and $q := (p + 2) \bmod 3$ be the idle coalition. At the start of phase $p$, we have
$$C_p = L_p \cup M \quad (|C_p| = 10), \qquad C_t = L_t \quad (|C_t| = 2), \qquad C_q = L_q \quad (|C_q| = 2),$$
and $C_3 = \cdots = C_{13} = \emptyset$.

Every single move $u : C_p \to C_t$ in phase $p$ is checked exactly against **all** $14$ candidate coalitions (note that moving to any empty coalition $C_3, \dots, C_{13}$ always yields payoff $0$):

| Step | Agent $u$ | Sizes $(|C_p|, |C_t|, |C_q|)$ before | $p_u(\text{cur } C_p)$ | $p_u(\to C_t)$ | $p_u(\to C_q)$ | $p_u(\to \emptyset)$ | Best-response set $\mathrm{BR}_u$ | Strict gain? |
| ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | $r$ | $(10, 2, 2)$ | $\frac{5}{10} = \frac{1}{2}$ | $\frac{2}{2+1} = \frac{2}{3}$ | $\frac{2}{2+1} = \frac{2}{3}$ | $0$ | $\{C_t, C_q\}$ | $\frac{2}{3} > \frac{1}{2}$ |
| 2 | $x_1$ | $(9, 3, 2)$ | $\frac{2}{9} = \frac{8}{36}$ | $\frac{1}{3+1} = \frac{1}{4} = \frac{9}{36}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{4} > \frac{2}{9}$ |
| 3 | $x_2$ | $(8, 4, 2)$ | $\frac{1}{8}$ | $\frac{1}{4+1} = \frac{1}{5}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{5} > \frac{1}{8}$ |
| 4 | $x_3$ | $(7, 5, 2)$ | $\frac{1}{7}$ | $\frac{1}{5+1} = \frac{1}{6}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{6} > \frac{1}{7}$ |
| 5 | $s_{1a}$ | $(6, 6, 2)$ | $0$ | $\frac{1}{6+1} = \frac{1}{7}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{7} > 0$ |
| 6 | $s_{1b}$ | $(5, 7, 2)$ | $0$ | $\frac{1}{7+1} = \frac{1}{8}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{8} > 0$ |
| 7 | $s_2$ | $(4, 8, 2)$ | $0$ | $\frac{1}{8+1} = \frac{1}{9}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{9} > 0$ |
| 8 | $s_3$ | $(3, 9, 2)$ | $0$ | $\frac{1}{9+1} = \frac{1}{10}$ | $0$ | $0$ | $\{C_t\}$ (unique) | $\frac{1}{10} > 0$ |

Verify the neighbor counts at each step of phase $p$:
1. $r$ has neighbors $L_p \cup \{x_1, x_2, x_3\}$ in $C_p$ ($5$), $L_t$ in $C_t$ ($2$), and $L_q$ in $C_q$ ($2$). Thus $p_r(C_p) = 5/10 = 1/2$, while $p_r(\to C_t) = p_r(\to C_q) = 2/3 = \max_j p_r(\mathcal{C}_{-r}, C_j) > 1/2$.
2. $x_1$ has neighbors $\{s_{1a}, s_{1b}\}$ in $C_p$ ($2$), $\{r\}$ in $C_t$ ($1$), and none in $C_q$. Thus $p_{x_1}(C_p) = 2/9 < 1/4 = p_{x_1}(\to C_t)$.
3. $x_2$ has neighbor $\{s_2\}$ in $C_p$ ($1$), $\{r\}$ in $C_t$ ($1$), and none in $C_q$. Thus $p_{x_2}(C_p) = 1/8 < 1/5 = p_{x_2}(\to C_t)$.
4. $x_3$ has neighbor $\{s_3\}$ in $C_p$ ($1$), $\{r\}$ in $C_t$ ($1$), and none in $C_q$. Thus $p_{x_3}(C_p) = 1/7 < 1/6 = p_{x_3}(\to C_t)$.
5. Each $s \in \{s_{1a}, s_{1b}, s_2, s_3\}$ has its unique neighbor ($x_1, x_1, x_2$, or $x_3$) already in $C_t$, so it earns $0$ in $C_p$, $0$ in $C_q$, $0$ in every empty coalition, and $\frac{1}{|C_t|+1} > 0$ in $C_t$.

At the end of phase $p$, all $8$ agents of $M$ lie in $C_t$, so
$$C_p = L_p \quad (|C_p| = 2), \qquad C_t = L_t \cup M \quad (|C_t| = 10), \qquad C_q = L_q \quad (|C_q| = 2),$$
and $C_3 = \cdots = C_{13} = \emptyset$. This is identical to the start of phase $p + 1$ (mod $3$). Hence repeating for $p = 0, 1, 2$ performs $24$ strictly improving best-response deviations and returns to the exact starting coalition structure $\sigma$ (with all $24$ intermediate states pairwise distinct, since the pair $(p, \text{step})$ is uniquely determined by $C(r)$ and the subset of $M$ already in $C_t$). Repeating this $24$-step cycle indefinitely produces an infinite best-response dynamics. $\square$

---

## 3. Remarks and Scope

1. **Exact match to the paper's definition:** Under §2.3 (p. 324), a best-response dynamics is a sequence of improving deviations where each move attains $\max_{j \in [n]} p_u(\mathcal{C}_{-u}, C_j)$, and (as in Theorem 13, pp. 342–343) may start from an arbitrary partition $\sigma$ and repeatedly process a fixed subset of agents.
2. **Tie-breaking transparency:** In $21$ of the $24$ steps (all moves by $x_1, x_2, x_3, s_{1a}, s_{1b}, s_2, s_3$), the target coalition $C_t$ is the **strictly unique** best response ($|\mathrm{BR}_u| = 1$). In the $3$ hub steps ($r$ at steps $1, 9, 17$), the two size-$2$ coalitions $C_t$ and $C_q$ tie at $\frac{2}{3}$ (both strictly beating $C_p$'s $\frac{1}{2}$ and every empty coalition's $0$). This proof does **not** claim a strictly unique best response ($|\mathrm{BR}_u| = 1$) at those $3$ hub steps, nor does it claim non-convergence under a fixed-smallest-index tie-breaking rule, nor non-convergence starting from the all-singleton partition.
3. **Why $3$ coalitions break the $2$-coalition symmetry:** For a single hub with $2$ coalitions, having $x_{\text{last}}$ strictly prefer $C_1$ over $C_0$ going forward and $C_0$ over $C_1$ going back forces contradictory leaf-count inequalities $d < p < d$. Cycling $M$ across $3$ symmetric coalitions $(C_0 \to C_1 \to C_2 \to C_0)$ avoids this completely — and shrinking $x_1$'s subtree weight to $2$ leaves while keeping $x_2, x_3$ at $1$ leaf each makes $p_{x_1}(C_p) = 2/9 < 1/4 = p_{x_1}(\to C_t)$ and $p_{x_3}(C_p) = 1/7 < 1/6 = p_{x_3}(\to C_t)$ simultaneously.

---

## 4. Computational Verification Scope

`verify.py` (exact pure-integer Python stdlib script, AST-audited: imports only `ast` and `sys`, zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops — all fraction comparisons performed by exact integer cross-multiplication) verifies:
- `T` is connected, acyclic ($|N| = 14, |E| = 13$), has no isolated vertices, has depth $2$ and diameter $4$, and is unweighted.
- All $24$ steps from $\sigma$ across **all** $14$ candidate coalitions ($C_0, \dots, C_{13}$, including all $11$ empty coalitions), confirming strict improvement ($p_u(\text{new}) > p_u(\text{cur})$), optimality ($p_u(\text{new}) = \max_{j \in [14]} p_u(\mathcal{C}_{-u}, C_j)$), uniqueness count (`21/24` with $|\mathrm{BR}_u| = 1`, `3/24` hub steps with $\mathrm{BR}_r = \{C_t, C_q\}$), `24` pairwise-distinct coalition structures, and exact return to $\sigma$ at step $24$.
- Regression checks of Bilò et al.'s original `Figure 5` ($43$-vertex bipartite $24$-step cycle) and `P_4` tree Nash stability baseline.

Nothing here is externally peer-reviewed or formalized in Lean 4.
