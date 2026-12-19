# `coNP`-Hardness of `In-BargainingSet` on Acyclic Graph Games and Acyclic MC-Nets

## Setting and Definitions

Following Greco–Malizia–Palopoli–Scarcello (*Artificial Intelligence* **175**(12–13):1877–1910, 2011, `doi:10.1016/j.artint.2011.06.002`; `arXiv:0810.3136v3`, Section 5):

A **graph game** is a weighted undirected graph $G = ((N, E), w)$ with real edge weights $w : E \to \mathbb{R}$ (note `AIJ 2011` allows signed weights; cf. Example 1.1 with weight $-1$). For any coalition $S \subseteq N$, its worth is $v(S) = \sum_{e \in E,\, e \subseteq S} w(e)$ (in particular, $v(\{k\}) = 0$ for all $k \in N$ and $v(\emptyset) = 0$). An **imputation** is a vector $x \in \mathbb{R}^N$ with $x(N) = v(N)$ and $x_k \ge v(\{k\}) = 0$ for all $k \in N$. Write $e(S, x) := v(S) - x(S)$ and $\mathcal{I}_{p, q} := \{S \subseteq N : p \in S,\, q \notin S\}$.

For distinct $p, q \in N$, a pair $(y, S)$ with $S \in \mathcal{I}_{p, q}$ and $y \in \mathbb{R}^S$ is an **objection** of $p$ against $q$ to $x$ if $y(S) = v(S)$ and $y_k > x_k$ for all $k \in S$. A pair $(z, T)$ with $T \in \mathcal{I}_{q, p}$ and $z \in \mathbb{R}^T$ is a **counterobjection** to $(y, S)$ if $z(T) = v(T)$, $z_k \ge y_k$ for all $k \in T \cap S$, and $z_k \ge x_k$ for all $k \in T \setminus S$. An objection $(y, S)$ is **justified** if no counterobjection exists. The **bargaining set** $\mathcal{M}(G)$ is the set of all imputations $x$ admitting no justified objection. `In-BargainingSet` asks, given $(G, x)$, whether $x \in \mathcal{M}(G)$.

Writing $\delta_k := y_k - x_k > 0$ for $k \in S$:
- $(y, S)$ is an objection of $p$ against $q$ iff $S \in \mathcal{I}_{p, q}$, $\delta_k > 0$ for all $k \in S$, and $\sum_{k \in S} \delta_k = e(S, x)$ (in particular, $e(S, x) > 0$).
- $(y, S)$ admits a counterobjection on $T \in \mathcal{I}_{q, p}$ iff $v(T) \ge x(T \setminus S) + y(T \cap S) = x(T) + \sum_{k \in T \cap S} \delta_k$, i.e., iff
  $$e(T, x) \;\ge\; \sum_{k \in T \cap S} \delta_k.$$
  (In particular, if $e(T, x) < 0$ then $T$ cannot counterobject; if $e(T, x) \ge 0$ and $T \cap S = \emptyset$, then $T$ always counterobjects.)

---

## Theorem 1 (`coNP`-Hardness on Diameter-3 Trees)

**Theorem 1.** *`In-BargainingSet` is `coNP`-hard for graph games whose underlying graph is a tree of diameter at most $3$ (hence treewidth $1$), with binary-encoded integer edge weights and a strictly positive integer imputation $x \in \mathbb{Z}_{>0}^N$.*

*Proof.* We give a polynomial-time many-one reduction from the complement of `0-1 Knapsack` (Karp 1972): given positive integers $p_1, \dots, p_m, v_1, \dots, v_m \in \mathbb{Z}_{>0}$, capacity $P_{\max} \in \mathbb{Z}_{\ge 0}$, and target $V_{\min} \in \mathbb{Z}_{>0}$ (all encoded in binary), decide whether there **exists** a subset $A \subseteq [m] := \{1, \dots, m\}$ such that
$$\sum_{r \in A} p_r \le P_{\max} \qquad\text{and}\qquad \sum_{r \in A} v_r \ge V_{\min}.$$

**Preprocessing.** Discard every item $r$ with $p_r > P_{\max}$ (it cannot appear in any feasible subset). Re-index the remaining items as $1, \dots, m$ (so $1 \le p_r \le P_{\max}$ for all $r$). If $m = 0$ or $V_{\min} > \sum_{r=1}^m v_r$, the `0-1 Knapsack` instance is trivially a `NO` instance; output the 2-vertex tree $G_0 = (\{0, 1\}, \{\{0, 1\}\})$ with $w(0, 1) = 2$ and imputation $x = (1, 1)$, for which $e(\{0\}, x) = e(\{1\}, x) = -1 < 0$, so no objection exists and $x \in \mathcal{M}(G_0)$.

Assume now $m \ge 1$, $1 \le p_r \le P_{\max}$ for all $r \in [m]$, and $1 \le V_{\min} \le S_v := \sum_{r=1}^m v_r$. Define positive integers:
$$M := S_v + 1, \qquad V^* := V_{\min} - 1 \ge 0, \qquad P^* := M P_{\max} + 1, \qquad B := P^* + V^*.$$
Observe that $B = M P_{\max} + 1 + V^* \ge M + 1 + V^* > 0$, and for every $r \in [m]$,
$$B - M p_r = M(P_{\max} - p_r) + 1 + V^* \ge 1 + V^* \ge 1. \tag{1}$$

**Construction.** Build the graph game $G = (N, E, w)$ on $n = m + 3$ vertices
$$N = \{a, i, j, u_1, \dots, u_m\}$$
with $m + 2$ edges:
- $\{a, i\}$ with weight $w(a, i) := B + V^* + 2 > 0$,
- $\{i, j\}$ with weight $w(i, j) := -(B + V^*) < 0$,
- $\{j, u_r\}$ with weight $w(j, u_r) := M p_r + v_r > 0$ for each $r \in [m]$.

Clearly $G$ is a tree (hence acyclic, $\mathrm{tw}(G) = 1$) of diameter $3$ (longest path $a - i - j - u_r$). Define the integer payoff vector $x \in \mathbb{Z}_{>0}^N$ by:
$$x_a := V^* + 1, \qquad x_i := 1, \qquad x_j := S_v - V^*, \qquad x_{u_r} := M p_r \quad (r \in [m]).$$
All entries are binary-encoded integers computable in polynomial time.

**Check that $x$ is a strictly positive imputation.** We have $x_a \ge 1$, $x_i = 1$, $x_j = S_v - V_{\min} + 1 \ge 1$, and $x_{u_r} = M p_r \ge 2$, while $v(\{k\}) = 0$ for all $k \in N$. Moreover,
$$v(N) = (B + V^* + 2) - (B + V^*) + \sum_{r=1}^m (M p_r + v_r) = 2 + M \sum_{r=1}^m p_r + S_v = (V^* + 1) + 1 + (S_v - V^*) + \sum_{r=1}^m M p_r = x(N).$$

**Two-type classification of nonnegative-excess proper coalitions.** Let $Q \subsetneq N$ be any nonempty proper coalition. First, for any $Q_2 \subseteq \{j, u_1, \dots, u_m\}$:
- if $j \notin Q_2$, then $e(Q_2, x) = -\sum_{u_r \in Q_2} M p_r \le 0$ (strictly negative if $Q_2 \ne \emptyset$);
- if $j \in Q_2$, writing $C = \{r \in [m] : u_r \in Q_2\}$,
  $$e(Q_2, x) = \sum_{r \in C}(M p_r + v_r - M p_r) - (S_v - V^*) = \sum_{r \in C} v_r - S_v + V^* = V^* - \sum_{r \in [m] \setminus C} v_r \le V^*. \tag{2}$$

Second, for any $Q_1 \subseteq \{a, i\}$:
$$e(\emptyset, x) = 0, \qquad e(\{a\}, x) = -(V^* + 1), \qquad e(\{i\}, x) = -1, \qquad e(\{a, i\}, x) = (B + V^* + 2) - (V^* + 1) - 1 = B.$$

Now write $Q = Q_1 \sqcup Q_2$ with $Q_1 = Q \cap \{a, i\}$ and $Q_2 = Q \cap \{j, u_1, \dots, u_m\}$.
- If $i \in Q$ and $j \in Q$, then $e(Q, x) = e(Q_1, x) + e(Q_2, x) + w(i, j) \le B + V^* - (B + V^*) = 0$. Equality requires both $e(Q_1, x) = B$ (so $Q_1 = \{a, i\}$) and $e(Q_2, x) = V^*$ (so $Q_2 = \{j, u_1, \dots, u_m\}$, since $v_r \ge 1$), contradicting $Q \subsetneq N$. Hence $e(Q, x) < 0$.
- If $i \notin Q$ and $a \in Q$, then $e(Q, x) = -(V^* + 1) + e(Q_2, x) \le -(V^* + 1) + V^* = -1 < 0$.
- If $i \notin Q$ and $j \notin Q$ (with $Q \ne \emptyset$), then $a \notin Q$ by the previous bullet, so $Q \subseteq \{u_1, \dots, u_m\}$ and $e(Q, x) < 0$.
- If $i \in Q$ and $j \notin Q$, then $e(Q_2, x) \le 0$; if $a \notin Q$ then $e(Q, x) \le -1 < 0$. Hence $a \in Q$, and writing $A = \{r \in [m] : u_r \in Q\}$, we have
  $$\text{\textbf{Type I:}}\quad Q = \{a, i\} \cup \{u_r : r \in A\}, \qquad e(Q, x) = B - \sum_{r \in A} M p_r.$$
- If $j \in Q$ and $i \notin Q$, then $a \notin Q$, and writing $C = \{r \in [m] : u_r \in Q\}$, we have by (2):
  $$\text{\textbf{Type II:}}\quad Q = \{j\} \cup \{u_r : r \in C\}, \qquad e(Q, x) = V^* - \sum_{r \in [m] \setminus C} v_r.$$

Thus every nonempty proper coalition $Q \subsetneq N$ with $e(Q, x) \ge 0$ is either Type I or Type II.

**Correctness: $x \notin \mathcal{M}(G) \iff$ Knapsack is a `YES` instance.**

*($\Leftarrow$) Suppose $A \subseteq [m]$ satisfies $\sum_{r \in A} p_r \le P_{\max}$ and $\sum_{r \in A} v_r \ge V_{\min} = V^* + 1$.*
Set $S := \{a, i\} \cup \{u_r : r \in A\} \in \mathcal{I}_{i, j}$ (Type I), so $e(S, x) = B - M \sum_{r \in A} p_r$. Since $S_A := \sum_{r \in A} v_r \ge V^* + 1 > V^* + \tfrac{1}{2} > 0$, define for each $r \in A$:
$$\delta_{u_r} := \frac{V^* + \tfrac{1}{2}}{S_A}\, v_r \;\in\; (0, v_r).$$
Then $\sum_{r \in A} \delta_{u_r} = V^* + \tfrac{1}{2}$, and the remaining excess is
$$R := e(S, x) - \sum_{r \in A} \delta_{u_r} = \bigl(M P_{\max} + 1 + V^* - M \sum_{r \in A} p_r\bigr) - \bigl(V^* + \tfrac{1}{2}\bigr) = M\Bigl(P_{\max} - \sum_{r \in A} p_r\Bigr) + \tfrac{1}{2} \ge \tfrac{1}{2}.$$
Set $\delta_a := R/2 > 0$, $\delta_i := R/2 > 0$, and $y_k := x_k + \delta_k > x_k$ for all $k \in S$. Then $y(S) = x(S) + e(S, x) = v(S)$, so $(y, S)$ is a valid objection of $i$ against $j$.

Now consider any $T \in \mathcal{I}_{j, i}$. If $e(T, x) < 0$, then $T$ cannot counterobject. Otherwise $e(T, x) \ge 0$; since $j \in T$ and $i \notin T$, $T$ must be Type II: $T = \{j\} \cup \{u_r : r \in C\}$ with $e(T, x) = V^* - \sum_{r \notin C} v_r$. Because $\delta_{u_r} < v_r$ for every $r \in A$,
$$\sum_{k \in T \cap S} \delta_k = \sum_{r \in A \cap C} \delta_{u_r} = \sum_{r \in A} \delta_{u_r} - \sum_{r \in A \setminus C} \delta_{u_r} \;\ge\; \bigl(V^* + \tfrac{1}{2}\bigr) - \sum_{r \in [m] \setminus C} v_r = e(T, x) + \tfrac{1}{2} > e(T, x).$$
Hence no $T \in \mathcal{I}_{j, i}$ counterobjects to $(y, S)$, so $(y, S)$ is justified and $x \notin \mathcal{M}(G)$.

*($\Rightarrow$) Suppose some player $p \in N$ has a justified objection $(y, S)$ against some player $q \in N \setminus \{p\}$ to $x$.*
Write $\delta_k := y_k - x_k > 0$ ($k \in S$), so $\sum_{k \in S} \delta_k = e(S, x) > 0$. Since $S \subsetneq N$ is nonempty with $e(S, x) > 0$, $S$ is either Type I or Type II.

- *Case 1: $S$ is Type II.* Then $S \subseteq \{j, u_1, \dots, u_m\}$, so $a, i \notin S$ and $q \notin \{j\}$ (since $j \in S$). If $q \in \{a, i\}$, set $T := \{a, i\} \in \mathcal{I}_{q, p}$; it is disjoint from $S$ and has $e(T, x) = B > 0$, so $T$ counterobjects, contradiction. If $q = u_r$ for some $r \in [m]$ (so $u_r \notin S$), set $T := \{a, i, u_r\} \in \mathcal{I}_{q, p}$; it is disjoint from $S$ and by (1) has $e(T, x) = B - M p_r \ge 1 > 0$, so $T$ counterobjects, contradiction.

- *Case 2: $S$ is Type I.* Then $S = \{a, i\} \cup \{u_r : r \in A\}$ for some $A \subseteq [m]$, with $e(S, x) = B - M \sum_{r \in A} p_r$. Since $a, i \in S$ and $q \notin S$, we have $q \in \{j\} \cup \{u_s : s \in [m] \setminus A\}$. Define $R_p := \{r \in [m] : u_r = p\}$ (a singleton $\{r_p\}$ if $p = u_{r_p}$, or $\emptyset$ if $p \in \{a, i\}$), and set $A' := A \setminus R_p$. Notice $q \notin \{u_r : r \in A'\}$ (if $q = u_s$, then $s \notin A$).

  Consider the Type II coalition $T^* := \{j\} \cup \{u_r : r \in [m] \setminus R_p\}$. Clearly $j \in T^*$, $i \notin T^*$, $p \notin T^*$, and $q \in T^*$ (if $q = j$, obvious; if $q = u_s$, then $q \ne p$ so $s \notin R_p$). Thus $T^* \in \mathcal{I}_{q, p}$, with $T^* \cap S = \{u_r : r \in A'\}$ and excess
  $$e(T^*, x) = V^* - v(R_p), \qquad\text{where } v(R_p) := \sum_{r \in R_p} v_r.$$

  - **Value bound $\sum_{r \in A} v_r \ge V_{\min}$:** Define $D := \{r \in A' : \delta_{u_r} > v_r\}$ and set $T_{\mathrm{eff}} := T^* \setminus \{u_r : r \in D\}$. Because $q \notin \{u_r : r \in A'\}$, we still have $T_{\mathrm{eff}} \in \mathcal{I}_{q, p}$, with $T_{\mathrm{eff}} \cap S = \{u_r : r \in A' \setminus D\}$ and excess
    $$e(T_{\mathrm{eff}}, x) = V^* - v(R_p) - \sum_{r \in D} v_r.$$
    If $e(T_{\mathrm{eff}}, x) < 0$, then $V^* < v(R_p) + \sum_{r \in D} v_r \le \sum_{r \in A} v_r$. Otherwise $e(T_{\mathrm{eff}}, x) \ge 0$, so $(y, S)$ must block $T_{\mathrm{eff}}$:
    $$\sum_{r \in A' \setminus D} v_r \;\ge\; \sum_{r \in A' \setminus D} \delta_{u_r} \;=\; \sum_{k \in T_{\mathrm{eff}} \cap S} \delta_k \;>\; e(T_{\mathrm{eff}}, x) \;=\; V^* - v(R_p) - \sum_{r \in D} v_r,$$
    which rearranges to $\sum_{r \in A} v_r = v(R_p) + \sum_{r \in D} v_r + \sum_{r \in A' \setminus D} v_r > V^*$. In either case, since everything is an integer, $\sum_{r \in A} v_r \ge V^* + 1 = V_{\min}$.

  - **Capacity bound $\sum_{r \in A} p_r \le P_{\max}$:** We claim $\sum_{r \in A'} \delta_{u_r} > V^* - v(R_p)$. Indeed, if $e(T^*, x) = V^* - v(R_p) < 0$ this is immediate since $\delta_{u_r} > 0$; if $e(T^*, x) \ge 0$ it holds because $(y, S)$ must block $T^* \in \mathcal{I}_{q, p}$. On the other hand, since $\delta_a + \delta_i > 0$ (and $\delta_{u_{r_p}} > 0$ if $R_p \ne \emptyset$),
    $$V^* - v(R_p) \;<\; \sum_{r \in A'} \delta_{u_r} \;<\; \sum_{k \in S} \delta_k \;=\; e(S, x) \;=\; M P_{\max} + 1 + V^* - M \sum_{r \in A} p_r.$$
    Rearranging and using $v(R_p) \le S_v$ gives
    $$M \sum_{r \in A} p_r \;<\; M P_{\max} + 1 + v(R_p) \;\le\; M P_{\max} + 1 + S_v \;=\; M(P_{\max} + 1).$$
    Dividing by $M > 0$ yields $\sum_{r \in A} p_r < P_{\max} + 1$, hence (as both sides are integers) $\sum_{r \in A} p_r \le P_{\max}$.

Thus $A$ is a feasible solution to the `0-1 Knapsack` instance. This proves $x \in \mathcal{M}(G)$ iff the `0-1 Knapsack` instance is a `NO` instance, so `In-BargainingSet` on diameter-3 trees is `coNP`-hard. $\square$

---

## Corollary 2 (All Three Acyclic Columns of `AIJ 2011` Table 3)

**Corollary 2.** *For binary-encoded integer weights, `In-BargainingSet` is `coNP`-hard on:*
1. *acyclic graph games (`GG`, diameter $\le 3$, $\mathrm{tw} = 1$),*
2. *MC-nets with acyclic agent graphs (`AG`, $\mathrm{tw} = 1$), and*
3. *MC-nets with acyclic incidence graphs (`IG`, $\mathrm{tw} = 1$).*

*Proof.* Given the tree game $G = (N, E, w)$ from Theorem 1, construct the equivalent MC-net $M_G$ having one rule $\{u \land v\} \to w(u, v)$ for each edge $\{u, v\} \in E$. Then $v_{M_G}(S) = v_G(S)$ for all $S \subseteq N$, $AG(M_G) = G$ (a tree of diameter $\le 3$, $\mathrm{tw} = 1$), and $IG(M_G)$ is obtained from the tree $G$ by subdividing every edge once (still a tree, $\mathrm{tw} = 1$). $\square$

---

## Verification

`verify.py` (exact `int` and `fractions.Fraction` arithmetic only; AST-checked zero floats/complex constants, zero `scipy`; run under `.venv/bin/python -B -W error -u`) checks:
- 7 crafted boundary instances (`m = 1` YES/NO, filtered-all-items, `V_min > S_v`, tight knapsack boundaries), 80 random instances ($m \in [1, 5]$), and 2 large-integer instances ($10^{30}$-scale binary weights).
- On every non-trivial instance: (i) $G$ is a connected tree of diameter $\le 3$ and $IG(M_G)$ is a connected tree ($\mathrm{tw} = 1$); (ii) $x \in \mathbb{Z}_{>0}^N$ satisfies $x(N) = v(N)$ and $v(\{k\}) = 0 < x_k$; (iii) exhaustive check of the Type I / Type II classification over **all** proper nonempty subsets $Q \subsetneq N$ with $e(Q, x) \ge 0$; (iv) on every `YES` instance, explicit construction of the exact rational objection $(y, S)$ and exhaustive verification over **all** $T \in \mathcal{I}_{j, i}$ that $v(T) < x(T \setminus S) + y(T \cap S)$; (v) on every `NO` instance, verification of the explicit disjoint counterobjection for every Type II $S$ and of $\{T^*, T_{\mathrm{eff}}\}$ for every $(p, q, S)$ Type I across 10 random/adversarial positive rational splits $\delta$.
