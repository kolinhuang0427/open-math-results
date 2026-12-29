# Proof: Deciding Strictly Core Stable (`SCR`) Partitions on Paths Is `NP`-Complete

## Main Theorem

**Theorem.** *Given a hedonic graph game $\mathcal{G} = (N, (\succeq_u)_{u \in N}, L)$ whose underlying graph $(N, L)$ is a path $P_N$ (with each $\succeq_u$ a complete and transitive preference relation over the set $\mathcal{F}_L(u)$ of connected subpaths containing $u$, represented either by a comparison oracle or explicitly as a table of integer ranks in $\{0, 1, 2, 3, 4\}$ of total size $O(N^3)$), deciding whether $\mathcal{G}$ admits a strictly core stable (`SCR`) feasible partition is **`NP`-complete**.*

**Corollary.** *Unless $\mathrm{P} = \mathrm{NP}$, there is no algorithm that, given a hedonic graph game on a tree $(N, L)$ (under either explicit representation or oracle access), computes a strictly core stable feasible partition (or reports that none exists) in time polynomial in the number $|\mathcal{F}_L|$ of connected coalitions.*

This resolves both the open `?` entry in Table 1 (`SCR | Paths | Arbitrary`) and the first open problem of Section 6 (line 1433) in Igarashi and Elkind (`arXiv:1602.05342v2`, *AAMAS 2016*, `doi:10.65109/gpkk7678`). Note that `SCR` partitions need not exist even on paths (`arXiv:1602.05342v2`, Section 4.2, lines 822–826), so any algorithm that computes one whenever it exists (and otherwise reports non-existence) in $\mathrm{poly}(|\mathcal{F}_L|)$ time decides `SCR`-existence on paths in $\mathrm{poly}(N^2) = \mathrm{poly}(N)$ time.

*(Remark on representation: For a path $P_N$, $|\mathcal{F}_L| = \binom{N+1}{2} = O(N^2)$, so an explicit table of integer ranks $\mathrm{rk}_u : \mathcal{F}_L(u) \to \{0,1,2,3,4\}$ for all $u \in N$ has total size $O(N^3)$ and simulates any preference oracle query in $O(1)$ time. Thus `NP`-hardness holds in the strongest possible input model — explicit tables of polynomial size — and `NP`-membership holds in both the explicit model and the polynomial-time oracle model.)*

---

## Proof of Membership in `NP`

A feasible partition $\pi$ of the path $P_N$ is a partition of $N$ into disjoint connected subpaths (encoded in $O(N \log N)$ bits). Given $\pi$, we verify in polynomial time:
1. $\pi$ partitions $N$ into pairwise disjoint nonempty connected subpaths ($O(N)$ time).
2. For every connected subpath $X \in \mathcal{F}_L$ (there are exactly $\binom{N+1}{2}$ such subpaths): query (or look up) whether $X \succeq_u \pi(u)$ for all $u \in X$ and $X \succ_w \pi(w)$ for at least one $w \in X$. This requires at most $O(N^3)$ preference comparisons.

Accept if and only if no $X \in \mathcal{F}_L$ weakly blocks $\pi$. Hence the problem is in `NP`. $\square$

---

## Proof of `NP`-Hardness (Reduction from `3-SAT`)

We give a polynomial-time many-one reduction from `3-SAT` (Cook 1971; Karp 1972). Let $\phi$ be a `3-CNF` formula over variables $x_1, \dots, x_n$ ($n \ge 1$) with clauses $C_1, \dots, C_m$ ($m \ge 1$). In polynomial time, discard any tautological clause containing both $x_i$ and $\neg x_i$ (and remove duplicate literals within a clause); if no clauses remain, output a trivial yes-instance (e.g., a $1$-vertex path $P_1$, where $\{\{1\}\}$ is `SCR`). Assume henceforth that $n \ge 1$, $m \ge 1$, and no clause contains both $x_i$ and $\neg x_i$ for any $i$. (In fact, the reduction works identically for arbitrary nonempty clauses with at most one occurrence of each variable.)

### Construction of the Path Game $\mathcal{G}_\phi$

Let $N_V := 4n + 4m$, and let $P$ be the path on $N_V$ vertices ordered from left to right as
$$L_1 - L_2 - \cdots - L_{2m} - V_1 - V_2 - \cdots - V_n - R_1 - R_2 - \cdots - R_{2m},$$
where:
- $D_L := \{L_1, \dots, L_{2m}\}$ and $D_R := \{R_1, \dots, R_{2m}\}$ are sets of *dummy* vertices, with $D := D_L \cup D_R$;
- each *variable gadget* is a consecutive $4$-vertex subpath $V_i := (v_{i,1}, v_{i,2}, v_{i,3}, v_{i,4})$ ($i = 1, \dots, n$). Set $V := \bigcup_{i=1}^n V_i$.

For each $i \in \{1, \dots, n\}$, define the three internal subpaths of $V_i$:
$$T_i := \{v_{i,1}, v_{i,2}\}, \qquad T'_i := \{v_{i,3}, v_{i,4}\}, \qquad F_i := \{v_{i,1}, v_{i,2}, v_{i,3}, v_{i,4}\}.$$

For each clause $C_j$ ($j = 1, \dots, m$), define **two** distinct *clause subpaths* of $P$ (both containing all of $V$):
$$X_{j,a} := \{L_{2j-1}, \dots, L_{2m}\} \cup V \cup \{R_1, \dots, R_{2j-1}\},$$
$$X_{j,b} := \{L_{2j}, \dots, L_{2m}\} \cup V \cup \{R_1, \dots, R_{2j}\}.$$
Let $\mathcal{X} := \{X_{j,a}, X_{j,b} : 1 \le j \le m\}$. Observe that:
1. All $2m$ subpaths in $\mathcal{X}$ are pairwise distinct connected subpaths of $P$ (their left endpoints $L_1, L_2, \dots, L_{2m}$ are pairwise distinct).
2. Every $X \in \mathcal{X}$ satisfies $|X| \ge 4n + 2m + 1 \ge 7 > 4 = |F_i| > 2 = |T_i| = |T'_i| > 1$.
3. For each $j \in \{1, \dots, m\}$, $X_{j,b} \setminus X_{j,a} = \{R_{2j}\}$ and $X_{j,a} \setminus X_{j,b} = \{L_{2j-1}\}$, while $X_{j,a} \cap X_{j,b} = \{L_{2j}, \dots, L_{2m}\} \cup V \cup \{R_1, \dots, R_{2j-1}\}$.

For each $i \in \{1, \dots, n\}$, partition $\mathcal{X}$ into three pairwise disjoint sets (disjoint because no clause contains both $x_i$ and $\neg x_i$):
$$\mathcal{X}_i^+ := \{X_{j,a}, X_{j,b} : x_i \in C_j\}, \qquad \mathcal{X}_i^- := \{X_{j,a}, X_{j,b} : \neg x_i \in C_j\}, \qquad \mathcal{X}_i^0 := \mathcal{X} \setminus (\mathcal{X}_i^+ \cup \mathcal{X}_i^-).$$

### Preference Relations (Explicit Rank Functions)

For each player $u \in N$, we define a preference relation $\succeq_u$ over $\mathcal{F}_L(u)$ via an integer rank function $\mathrm{rk}_u : \mathcal{F}_L(u) \to \{0, 1, 2, 3, 4\}$ by setting $A \succeq_u B \iff \mathrm{rk}_u(A) \ge \mathrm{rk}_u(B)$. This automatically guarantees that every $\succeq_u$ is complete and transitive (and $A \succ_u B \iff \mathrm{rk}_u(A) > \mathrm{rk}_u(B)$, $A \sim_u B \iff \mathrm{rk}_u(A) = \mathrm{rk}_u(B)$).

- **Dummy vertices** $d \in D$:
  $$\mathrm{rk}_d(S) := \begin{cases} 2 & \text{if } S \in \mathcal{X}, \\ 1 & \text{if } S = \{d\}, \\ 0 & \text{otherwise.} \end{cases}$$

- **Variable vertices** $v_{i,1}, v_{i,2}, v_{i,3}, v_{i,4} \in V_i$ ($i = 1, \dots, n$):
  $$\mathrm{rk}_{v_{i,1}}(S) := \begin{cases} 4 & \text{if } S \in \{T_i\} \cup \mathcal{X}_i^- \cup \mathcal{X}_i^0, \\ 3 & \text{if } S \in \mathcal{X}_i^+, \\ 2 & \text{if } S = F_i, \\ 1 & \text{if } S = \{v_{i,1}\}, \\ 0 & \text{otherwise;} \end{cases} \qquad
  \mathrm{rk}_{v_{i,2}}(S) := \begin{cases} 3 & \text{if } S \in \{F_i\} \cup \mathcal{X}, \\ 2 & \text{if } S = T_i, \\ 1 & \text{if } S = \{v_{i,2}\}, \\ 0 & \text{otherwise;} \end{cases}$$
  $$\mathrm{rk}_{v_{i,3}}(S) := \begin{cases} 4 & \text{if } S \in \{F_i\} \cup \mathcal{X}_i^+ \cup \mathcal{X}_i^0, \\ 3 & \text{if } S \in \mathcal{X}_i^-, \\ 2 & \text{if } S = T'_i, \\ 1 & \text{if } S = \{v_{i,3}\}, \\ 0 & \text{otherwise;} \end{cases} \qquad
  \mathrm{rk}_{v_{i,4}}(S) := \begin{cases} 3 & \text{if } S \in \{T'_i\} \cup \mathcal{X}, \\ 2 & \text{if } S = F_i, \\ 1 & \text{if } S = \{v_{i,4}\}, \\ 0 & \text{otherwise.} \end{cases}$$

Every case above is pairwise disjoint (by Observation 2 and the disjointness of $\mathcal{X}_i^+, \mathcal{X}_i^-, \mathcal{X}_i^0$), so every $\mathrm{rk}_u$ is well-defined. The total number of vertices is $N_V = 4n + 4m$, the total number of connected subpaths is $\binom{N_V + 1}{2} = O((n+m)^2)$, and the entire table of ranks has size $O((n+m)^3)$, computable in polynomial time.

---

### Correctness

We prove that $\phi$ is satisfiable if and only if $\mathcal{G}_\phi$ admits a strictly core stable feasible partition.

#### Key Structural Lemma

*For every $i \in \{1, \dots, n\}$, let $\mathbf{T}_i := \{T_i, T'_i\}$ and $\mathbf{F}_i := \{F_i\}$. In any `SCR` feasible partition $\pi$ of $\mathcal{G}_\phi$:*
1. *No coalition $X \in \mathcal{X}$ belongs to $\pi$.*
2. *Every dummy vertex $d \in D$ forms a singleton $\{d\} \in \pi$.*
3. *For every $i \in \{1, \dots, n\}$, the restriction of $\pi$ to $V_i$ is either $\mathbf{T}_i$ or $\mathbf{F}_i$ (i.e., either $\{T_i, T'_i\} \subseteq \pi$ or $F_i \in \pi$).*

**Proof of Lemma.**
1. Suppose for contradiction that $X_{j,a} \in \pi$ for some $j \in \{1, \dots, m\}$. Consider $X_{j,b} \in \mathcal{F}_L$.
   - For every $u \in X_{j,a} \cap X_{j,b}$: if $u \in D$, then $\mathrm{rk}_u(X_{j,b}) = 2 = \mathrm{rk}_u(X_{j,a})$; if $u \in V_i$, then $X_{j,a}$ and $X_{j,b}$ belong to the exact same set among $\mathcal{X}_i^+, \mathcal{X}_i^-, \mathcal{X}_i^0$ (both correspond to clause $C_j$), so $\mathrm{rk}_u(X_{j,b}) = \mathrm{rk}_u(X_{j,a})$.
   - The unique vertex in $X_{j,b} \setminus X_{j,a}$ is $R_{2j}$. Since every coalition in $\mathcal{X}$ contains $V$ and $X_{j,a} \in \pi$ already contains $V$, we have $\pi(R_{2j}) \notin \mathcal{X}$. By definition of $\mathrm{rk}_{R_{2j}}$, $\mathrm{rk}_{R_{2j}}(\pi(R_{2j})) \le 1 < 2 = \mathrm{rk}_{R_{2j}}(X_{j,b})$.
   Thus $X_{j,b}$ weakly blocks $\pi$, a contradiction.

   Symmetrically, if $X_{j,b} \in \pi$, then $X_{j,a}$ weakly blocks $\pi$: every $u \in X_{j,a} \cap X_{j,b}$ has $\mathrm{rk}_u(X_{j,a}) = \mathrm{rk}_u(X_{j,b})$, while the unique vertex $L_{2j-1} \in X_{j,a} \setminus X_{j,b}$ has $\pi(L_{2j-1}) \notin \mathcal{X}$ and thus $\mathrm{rk}_{L_{2j-1}}(\pi(L_{2j-1})) \le 1 < 2 = \mathrm{rk}_{L_{2j-1}}(X_{j,a})$.

2. By (1), no $d \in D$ belongs to a coalition in $\mathcal{X}$. If $\pi(d) \neq \{d\}$, then $\mathrm{rk}_d(\pi(d)) = 0 < 1 = \mathrm{rk}_d(\{d\})$, so the singleton $\{d\} \in \mathcal{F}_L$ weakly (indeed strongly) blocks $\pi$, a contradiction. Hence $\{d\} \in \pi$ for all $d \in D$.

3. Fix $i \in \{1, \dots, n\}$. For any $v \in V_i$, by (1) we have $\pi(v) \notin \mathcal{X}$. If $\pi(v) \notin \{T_i, T'_i, F_i, \{v\}\}$, then $\mathrm{rk}_v(\pi(v)) = 0 < 1 = \mathrm{rk}_v(\{v\})$, so $\{v\}$ strongly blocks $\pi$, a contradiction. Therefore every vertex $v \in V_i$ lies in one of $T_i$, $T'_i$, $F_i$, or $\{v\}$. Hence $\pi$ induces a partition $\pi_i$ of $V_i$ using only coalitions from $\{T_i, T'_i, F_i\}$ and singletons. There are five possibilities:
   - $\pi_i = \{F_i\}$ ($\mathbf{F}_i$): allowed.
   - $\pi_i = \{T_i, T'_i\}$ ($\mathbf{T}_i$): allowed.
   - $\pi_i = \{T_i, \{v_{i,3}\}, \{v_{i,4}\}\}$: then $\mathrm{rk}_{v_{i,3}}(T'_i) = 2 > 1 = \mathrm{rk}_{v_{i,3}}(\{v_{i,3}\})$ and $\mathrm{rk}_{v_{i,4}}(T'_i) = 3 > 1 = \mathrm{rk}_{v_{i,4}}(\{v_{i,4}\})$, so $T'_i$ strongly blocks $\pi$, a contradiction.
   - $\pi_i = \{\{v_{i,1}\}, \{v_{i,2}\}, T'_i\}$: then $\mathrm{rk}_{v_{i,1}}(T_i) = 4 > 1$ and $\mathrm{rk}_{v_{i,2}}(T_i) = 2 > 1$, so $T_i$ strongly blocks $\pi$, a contradiction.
   - $\pi_i = \{\{v_{i,1}\}, \{v_{i,2}\}, \{v_{i,3}\}, \{v_{i,4}\}\}$: then every $v \in V_i$ has $\mathrm{rk}_v(F_i) \ge 2 > 1 = \mathrm{rk}_v(\{v\})$, so $F_i$ strongly blocks $\pi$, a contradiction.
   Thus $\pi_i \in \{\mathbf{T}_i, \mathbf{F}_i\}$. $\square$

---

#### ($\Rightarrow$) Satisfiable $\phi \implies$ `SCR` Partition Exists

Let $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{true}, \mathrm{false}\}$ be a satisfying assignment for $\phi$. Define the feasible partition
$$\pi_\alpha := \bigl\{\{d\} : d \in D\bigr\} \;\cup\; \bigcup_{i : \alpha(x_i) = \mathrm{true}} \{T_i, T'_i\} \;\cup\; \bigcup_{i : \alpha(x_i) = \mathrm{false}} \{F_i\}.$$
Clearly $\pi_\alpha$ partitions $N$ into connected subpaths of $P$. Note that for every $u \in N$, $\mathrm{rk}_u(\pi_\alpha(u)) \ge 1$ (for $d \in D$, $\mathrm{rk}_d(\{d\}) = 1$; for $v \in V_i$, $\mathrm{rk}_v(\pi_\alpha(v)) \ge 2$).

Suppose for contradiction that some connected subpath $Y \in \mathcal{F}_L$ weakly blocks $\pi_\alpha$.

- **Case 1: $Y \notin \mathcal{X}$.**
  - If $Y$ contains some $d \in D$: if $Y = \{d\} \in \pi_\alpha$, no member strictly improves; otherwise $\mathrm{rk}_d(Y) = 0 < 1 = \mathrm{rk}_d(\pi_\alpha(d))$, so $Y$ cannot weakly block $\pi_\alpha$.
  - Otherwise $Y \subseteq V$. If $Y$ intersects two distinct variable gadgets $V_i$ and $V_{i'}$, pick $v \in Y \cap V_i$; since $Y \notin \{T_i, T'_i, F_i, \{v\}\} \cup \mathcal{X}$, we have $\mathrm{rk}_v(Y) = 0 < 2 \le \mathrm{rk}_v(\pi_\alpha(v))$, contradiction.
  - Otherwise $Y \subseteq V_i$ for a single $i \in \{1, \dots, n\}$. Check all $\binom{5}{2} = 10$ connected subpaths $Y \subseteq V_i$:
    - Any $Y \notin \{T_i, T'_i, F_i\}$ satisfies $\mathrm{rk}_v(Y) \le 1 < 2 \le \mathrm{rk}_v(\pi_\alpha(v))$ for every $v \in Y$, so cannot weakly block.
    - If $\alpha(x_i) = \mathrm{true}$ ($\pi_\alpha|_{V_i} = \{T_i, T'_i\}$): $T_i, T'_i \in \pi_\alpha$ cannot strictly improve any member; and $F_i$ satisfies $\mathrm{rk}_{v_{i,1}}(F_i) = 2 < 4 = \mathrm{rk}_{v_{i,1}}(T_i)$, so $F_i$ cannot weakly block.
    - If $\alpha(x_i) = \mathrm{false}$ ($\pi_\alpha|_{V_i} = \{F_i\}$): $F_i \in \pi_\alpha$ cannot strictly improve any member; $T_i$ satisfies $\mathrm{rk}_{v_{i,2}}(T_i) = 2 < 3 = \mathrm{rk}_{v_{i,2}}(F_i)$; and $T'_i$ satisfies $\mathrm{rk}_{v_{i,3}}(T'_i) = 2 < 4 = \mathrm{rk}_{v_{i,3}}(F_i)$; so none of them can weakly block.

- **Case 2: $Y \in \mathcal{X}$.**
  Write $Y \in \{X_{j,a}, X_{j,b}\}$ for some $j \in \{1, \dots, m\}$. Since $\alpha$ satisfies $C_j$, there is some literal $\ell \in C_j$ made true by $\alpha$:
  - If $\ell = x_i$ (so $Y \in \mathcal{X}_i^+$ and $\alpha(x_i) = \mathrm{true}$): then $v_{i,1} \in V \subseteq Y$, and $\mathrm{rk}_{v_{i,1}}(Y) = 3 < 4 = \mathrm{rk}_{v_{i,1}}(T_i) = \mathrm{rk}_{v_{i,1}}(\pi_\alpha(v_{i,1}))$, so $Y$ cannot weakly block $\pi_\alpha$.
  - If $\ell = \neg x_i$ (so $Y \in \mathcal{X}_i^-$ and $\alpha(x_i) = \mathrm{false}$): then $v_{i,3} \in V \subseteq Y$, and $\mathrm{rk}_{v_{i,3}}(Y) = 3 < 4 = \mathrm{rk}_{v_{i,3}}(F_i) = \mathrm{rk}_{v_{i,3}}(\pi_\alpha(v_{i,3}))$, so $Y$ cannot weakly block $\pi_\alpha$.

Hence no $Y \in \mathcal{F}_L$ weakly blocks $\pi_\alpha$, so $\pi_\alpha$ is strictly core stable.

---

#### ($\Leftarrow$) `SCR` Partition Exists $\implies$ Satisfiable $\phi$

Let $\pi$ be a strictly core stable feasible partition of $\mathcal{G}_\phi$. By the Key Structural Lemma, $\{d\} \in \pi$ for every $d \in D$, and $\pi|_{V_i} \in \{\mathbf{T}_i, \mathbf{F}_i\}$ for every $i \in \{1, \dots, n\}$. Define a truth assignment $\alpha$ by setting $\alpha(x_i) := \mathrm{true}$ if $\pi|_{V_i} = \mathbf{T}_i$ and $\alpha(x_i) := \mathrm{false}$ if $\pi|_{V_i} = \mathbf{F}_i$.

Suppose for contradiction that $\alpha$ falsifies some clause $C_j$ ($1 \le j \le m$). Consider the clause subpath $X_{j,a} \in \mathcal{X}$:
- Every dummy vertex $d \in X_{j,a} \cap D$ (and note $L_{2m}, R_1 \in X_{j,a} \cap D$, so $X_{j,a} \cap D \neq \emptyset$) satisfies $\pi(d) = \{d\}$, hence $\mathrm{rk}_d(X_{j,a}) = 2 > 1 = \mathrm{rk}_d(\pi(d))$ (strict improvement).
- For every $i \in \{1, \dots, n\}$, check all four vertices of $V_i \subseteq X_{j,a}$:
  - If $X_{j,a} \in \mathcal{X}_i^0$:
    - When $\pi|_{V_i} = \mathbf{T}_i$: $\mathrm{rk}_{v_{i,1}}(X_{j,a}) = 4 = \mathrm{rk}_{v_{i,1}}(T_i)$, $\mathrm{rk}_{v_{i,2}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,2}}(T_i)$, $\mathrm{rk}_{v_{i,3}}(X_{j,a}) = 4 > 2 = \mathrm{rk}_{v_{i,3}}(T'_i)$, $\mathrm{rk}_{v_{i,4}}(X_{j,a}) = 3 = \mathrm{rk}_{v_{i,4}}(T'_i)$.
    - When $\pi|_{V_i} = \mathbf{F}_i$: $\mathrm{rk}_{v_{i,1}}(X_{j,a}) = 4 > 2 = \mathrm{rk}_{v_{i,1}}(F_i)$, $\mathrm{rk}_{v_{i,2}}(X_{j,a}) = 3 = \mathrm{rk}_{v_{i,2}}(F_i)$, $\mathrm{rk}_{v_{i,3}}(X_{j,a}) = 4 = \mathrm{rk}_{v_{i,3}}(F_i)$, $\mathrm{rk}_{v_{i,4}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,4}}(F_i)$.
  - If $X_{j,a} \in \mathcal{X}_i^+$: since $\alpha$ falsifies $C_j$, $\alpha(x_i) = \mathrm{false}$, so $\pi|_{V_i} = \mathbf{F}_i$. Then $\mathrm{rk}_{v_{i,1}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,1}}(F_i)$, $\mathrm{rk}_{v_{i,2}}(X_{j,a}) = 3 = \mathrm{rk}_{v_{i,2}}(F_i)$, $\mathrm{rk}_{v_{i,3}}(X_{j,a}) = 4 = \mathrm{rk}_{v_{i,3}}(F_i)$, $\mathrm{rk}_{v_{i,4}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,4}}(F_i)$.
  - If $X_{j,a} \in \mathcal{X}_i^-$: since $\alpha$ falsifies $C_j$, $\alpha(x_i) = \mathrm{true}$, so $\pi|_{V_i} = \mathbf{T}_i$. Then $\mathrm{rk}_{v_{i,1}}(X_{j,a}) = 4 = \mathrm{rk}_{v_{i,1}}(T_i)$, $\mathrm{rk}_{v_{i,2}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,2}}(T_i)$, $\mathrm{rk}_{v_{i,3}}(X_{j,a}) = 3 > 2 = \mathrm{rk}_{v_{i,3}}(T'_i)$, $\mathrm{rk}_{v_{i,4}}(X_{j,a}) = 3 = \mathrm{rk}_{v_{i,4}}(T'_i)$.

Therefore $\mathrm{rk}_u(X_{j,a}) \ge \mathrm{rk}_u(\pi(u))$ for all $u \in X_{j,a}$, and $\mathrm{rk}_{L_{2m}}(X_{j,a}) = 2 > 1 = \mathrm{rk}_{L_{2m}}(\pi(L_{2m}))$. Thus $X_{j,a}$ weakly blocks $\pi$, contradicting that $\pi$ is strictly core stable.

Hence $\alpha$ satisfies all clauses of $\phi$, completing the proof. $\square$

---

## References

- A. Igarashi and E. Elkind, *Hedonic Games with Graph-restricted Communication*, `arXiv:1602.05342v2` (2016); *Proceedings of the 2016 International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2016)*, pp. 242–250, `doi:10.65109/gpkk7678`.
- S. A. Cook, *The complexity of theorem-proving procedures*, *STOC 1971*, pp. 151–158, `doi:10.1145/800157.805047`.
- R. M. Karp, *Reducibility among combinatorial problems*, in *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103, `doi:10.1007/978-1-4684-2001-2_9`.
