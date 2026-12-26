# Proof: Strong Garden of Eden Existence (`SGEE`) for General Boolean SDSs Is $\Sigma_2^p$-Complete

We prove that the **Strong Garden of Eden Existence (`SGEE`)** problem posed by Barrett, Hunt, Marathe, Ravi, Rosenkrantz, Stearns, and Tosic (*Discrete Math. Theor. Comput. Sci.* proc. AA (DM-CCG), 2001, §4 p. 103 & §6 p. 107) is **$\Sigma_2^p$-complete** for general Boolean Sequential Dynamical Systems (SDSs) whose local transition functions are given as Boolean formulas (or circuits), as explicitly permitted by §2 (p. 98), §3 (p. 100), and §4 (p. 102) of the paper. Moreover, hardness holds even when the underlying simple graph $G$ is planar, series-parallel, 2-degenerate, of treewidth at most $2$, and with vertex cover size $2$ (and with vertex set size $n = a + b + 2$).

*(Note: This does not resolve `SGEE` restricted to **symmetric** Boolean local transition functions given as tables of size $\delta_v + 2$; see Section 3 and Scope and Non-Claims.)*

---

## 1. Formal Statement and $\Sigma_2^p$-Membership

An instance of general Boolean `SGEE` consists of a finite simple undirected graph $G = (V, E)$ ($n = |V|$) and, for each $v \in V$, a Boolean formula (or circuit) $f_v$ depending only on the state variable $s_v$ and the neighbor state variables $\{s_u : u \in N_G(v)\}$. For any permutation $\pi = (v_1, \dots, v_n)$ of $V$ and initial configuration $C' \in \{0, 1\}^V$, the global transition $F_{(G, F, \pi)}(C')$ starts from state vector $s := C'$ and, for $r = 1, \dots, n$, updates $s_{v_r} := f_{v_r}(s)$ in place; the resulting state vector $s$ is $F_{(G, F, \pi)}(C')$.

A configuration $C \in \{0, 1\}^V$ is a *Strong Garden of Eden (SGE)* configuration if
$$\forall \pi \in S_V \; \forall C' \in \{0, 1\}^V : F_{(G, F, \pi)}(C') \neq C.$$
`SGEE` asks whether such a configuration $C \in \{0, 1\}^V$ exists.

**Theorem 1.** *General Boolean `SGEE` (with local transition functions given as Boolean formulas or circuits) is $\Sigma_2^p$-complete, even when restricted to planar, series-parallel, 2-degenerate simple graphs of treewidth $2$ and vertex cover size $2$.*

**Proof of $\Sigma_2^p$-membership.** A candidate witness $C \in \{0, 1\}^V$ has length $n$, and a universal witness $(\pi, C') \in S_V \times \{0, 1\}^V$ has length $O(n \log n)$ (for example encoding $\pi$ as a list of vertex indices). Given $(G, F)$, $C$, $\pi$, and $C'$, checking that $\pi$ is a bijection on $V$ and computing $F_{(G, F, \pi)}(C')$ evaluates each formula/circuit $f_v$ exactly once, taking polynomial time in the input size (also valid under the polynomial-time local-evaluation assumption of §3, p. 100). Testing $F_{(G, F, \pi)}(C') \neq C$ therefore lies in $\mathrm{P}$, placing `SGEE` in $\Sigma_2^p$.

---

## 2. Logspace Reduction from $\Sigma_2\text{-QBF}$

Let
$$\Phi \;\equiv\; \exists x_1 \dots \exists x_a \; \forall y_1 \dots \forall y_b \; \varphi(x_1, \dots, x_a, y_1, \dots, y_b)$$
be an arbitrary instance of $\Sigma_2\text{-QBF}$ (which is $\Sigma_2^p$-complete, e.g. for $\varphi$ a 3-DNF formula, Stockmeyer 1976 / Meyer–Stockmeyer 1972). Write $X = \{x_1, \dots, x_a\}$ and $Y = \{y_1, \dots, y_b\}$. If $b = 0$, introduce one unused variable $y_1$ so that $b \ge 1$ without changing the truth value of $\Phi$. (We permit $a = 0$, which corresponds to $\mathrm{coNP}$-complete tautology testing.) Set $\psi(X, Y) := \neg \varphi(X, Y)$ (so if $\varphi$ is a 3-DNF, $\psi$ is a 3-CNF of size $O(|\varphi|)$ obtained by De Morgan's laws). Thus:
$$\Phi \text{ is TRUE} \iff \exists \alpha \in \{0, 1\}^a \; \forall \beta \in \{0, 1\}^b : \psi(\alpha, \beta) = 0.$$

### Construction of $(G, F)$

Define the simple undirected graph $G = (V, E)$ with $n = a + b + 2$ vertices:
- $V := X \cup Y \cup \{c, d\}$ (with $c, d$ two fresh vertices distinct from $X \cup Y$).
- $E := \{\{c, d\}\} \cup \{\{d, x_i\} : 1 \le i \le a\} \cup \{\{c, y_j\}, \{d, y_j\} : 1 \le j \le b\}$.

Note $|E| = a + 2b + 1$. Graph properties:
- **Vertex cover size $2$:** Removing $\{c, d\}$ leaves the independent set $X \cup Y$; since $b \ge 1$, $\{c, d, y_1\}$ is a triangle, so the minimum vertex cover size is exactly $2$.
- **Treewidth $2$ and series-parallel:** The bags $\{c, d, x_i\}$ ($1 \le i \le a$) and $\{c, d, y_j\}$ ($1 \le j \le b$) form a star tree decomposition of width $2$; since $\{c, d, y_1\}$ is a $K_3$, the treewidth is exactly $2$ (equivalently, $G$ is $K_4$-minor-free, hence series-parallel).
- **Planar:** Place $c$ and $d$ on a horizontal line with edge $\{c, d\}$ below, stack $y_1, \dots, y_b$ as non-crossing arcs above $\{c, d\}$ connecting $c$ and $d$, and attach $x_1, \dots, x_a$ as pendant leaves to $d$.
- **2-degenerate:** Every $x_i$ has degree $1$, every $y_j$ has degree $2$, and after peeling $X$ and $Y$ only the single edge $\{c, d\}$ remains.

Define the local Boolean formulas $F = \{f_v : v \in V\}$ (checking explicitly that every variable appearing in $f_v$ lies in $N_G[v] = N_G(v) \cup \{v\}$):
1. For each $x_i \in X$ ($N_G[x_i] = \{x_i, d\}$):
   $$f_{x_i}(s) := s_{x_i}.$$
2. For node $c$ ($N_G[c] = \{c, d\} \cup Y$):
   $$f_c(s) := \neg s_c.$$
3. For node $d$ ($N_G[d] = \{c, d\} \cup X \cup Y$):
   $$f_d(s) := \neg s_d \wedge \left(\psi(s_X, s_Y) \;\vee\; \left(s_c \wedge \bigvee_{j=1}^b s_{y_j}\right)\right).$$
4. For each $y_j \in Y$ ($N_G[y_j] = \{y_j, c, d\}$):
   $$f_{y_j}(s) := s_{y_j} \wedge (s_c \leftrightarrow s_d).$$

*(Here $s_c \leftrightarrow s_d$ abbreviates $(s_c \wedge s_d) \vee (\neg s_c \wedge \neg s_d)$, so every $f_v$ is a Boolean formula of size at most $|\psi| + O(a + b)$.)* Clearly $(G, F)$ is constructible in deterministic logarithmic space (and linear time) from $\Phi$.

### Proof of Correctness

First observe that because $f_{x_i}(s) = s_{x_i}$ ignores all neighbors, in every transition $F_{(G, F, \pi)}(C') = C$ we necessarily have $C'(x_i) = C(x_i)$ for all $i \in \{1, \dots, a\}$, and the state $s_{x_i}$ remains equal to $C(x_i)$ throughout the entire update sequence $\pi$. We denote an update order by listing $c, d$, the block $Y$ (in arbitrary internal order, since no two vertices of $Y$ are adjacent and no two vertices of $Y$ depend on each other), and the block $X$ (placed last, since $X$ never changes state).

We classify all $2^{a+b+2}$ configurations $C \in \{0, 1\}^V$ by $(C(d), C(c), C(Y))$, writing $\alpha := C(X) \in \{0, 1\}^a$.

- **Case 1: $C(d) = 0$.** We construct a predecessor $(C', \pi)$ of $C$ unconditionally.
  - *Subcase 1a ($C(c) = 0$):* Set $C'(X) = \alpha$, $C'(Y) = C(Y)$, $C'(c) = 1$, $C'(d) = 1$, and use order $\pi = (d, c, Y, X)$.
    - $d$ sees $s_d = 1 \implies f_d = 0 = C(d)$ (sets $s_d := 0$).
    - $c$ sees $s_c = 1 \implies f_c = 0 = C(c)$ (sets $s_c := 0$).
    - Each $y_j$ sees $(s_c, s_d) = (0, 0) \implies (0 \leftrightarrow 0) = 1 \implies f_{y_j} = C'(y_j) = C(y_j)$.
    - Each $x_i$ outputs $C'(x_i) = \alpha_i = C(x_i)$.
  - *Subcase 1b ($C(c) = 1$):* Set $C'(X) = \alpha$, $C'(Y) = C(Y)$, $C'(c) = 0$, $C'(d) = 1$, and use order $\pi = (c, Y, d, X)$.
    - $c$ sees $s_c = 0 \implies f_c = 1 = C(c)$ (sets $s_c := 1$).
    - Each $y_j$ sees $(s_c, s_d) = (1, 1) \implies (1 \leftrightarrow 1) = 1 \implies f_{y_j} = C'(y_j) = C(y_j)$.
    - $d$ sees $s_d = 1 \implies f_d = 0 = C(d)$.
    - Each $x_i$ outputs $\alpha_i = C(x_i)$.

- **Case 2: $C(d) = 1$ and $C(c) = 0$.** We construct a predecessor unconditionally.
  - *Subcase 2a ($C(Y) = 0^b$):* Set $C'(X) = \alpha$, $C'(y_1) = 1$, $C'(y_j) = 0$ for all $j \ge 2$ (valid since $b \ge 1$), $C'(c) = 1$, $C'(d) = 0$, and use order $\pi = (d, c, Y, X)$.
    - $d$ sees $s_d = 0$, $s_c = 1$, and $s_{y_1} = 1 \implies f_d = 1 = C(d)$ (sets $s_d := 1$).
    - $c$ sees $s_c = 1 \implies f_c = 0 = C(c)$ (sets $s_c := 0$).
    - Each $y_j$ sees $(s_c, s_d) = (0, 1) \implies (0 \leftrightarrow 1) = 0 \implies f_{y_j} = 0 = C(y_j)$.
    - Each $x_i$ outputs $\alpha_i = C(x_i)$.
  - *Subcase 2b ($C(y_{j^*}) = 1$ for some $j^* \in \{1, \dots, b\}$):* Set $C'(X) = \alpha$, $C'(Y) = C(Y)$, $C'(c) = 1$, $C'(d) = 0$, and use order $\pi = (d, Y, c, X)$.
    - $d$ sees $s_d = 0$, $s_c = 1$, and $s_{y_{j^*}} = 1 \implies f_d = 1 = C(d)$ (sets $s_d := 1$).
    - Each $y_j$ sees $(s_c, s_d) = (1, 1) \implies (1 \leftrightarrow 1) = 1 \implies f_{y_j} = C'(y_j) = C(y_j)$.
    - $c$ sees $s_c = 1 \implies f_c = 0 = C(c)$.
    - Each $x_i$ outputs $\alpha_i = C(x_i)$.

- **Case 3: $C(d) = 1$, $C(c) = 1$, and $C(y_{j^*}) = 1$ for some $j^* \in \{1, \dots, b\}$.** Set $C'(X) = \alpha$, $C'(Y) = C(Y)$, $C'(c) = 0$, $C'(d) = 0$, and use order $\pi = (Y, c, d, X)$.
  - Each $y_j$ sees $(s_c, s_d) = (0, 0) \implies (0 \leftrightarrow 0) = 1 \implies f_{y_j} = C'(y_j) = C(y_j)$.
  - $c$ sees $s_c = 0 \implies f_c = 1 = C(c)$ (sets $s_c := 1$).
  - $d$ sees $s_d = 0$, $s_c = 1$, and $s_{y_{j^*}} = 1 \implies f_d = 1 = C(d)$.
  - Each $x_i$ outputs $\alpha_i = C(x_i)$.

- **Case 4: $C(d) = 1$, $C(c) = 1$, and $C(Y) = 0^b$.** We claim that $C$ is an SGE configuration of $(G, F)$ if and only if $\forall \beta \in \{0, 1\}^b : \psi(\alpha, \beta) = 0$.
  - *($\Leftarrow$ by contrapositive):* Suppose there exists $\beta \in \{0, 1\}^b$ such that $\psi(\alpha, \beta) = 1$. Set $C'(X) = \alpha$, $C'(Y) = \beta$, $C'(c) = 0$, $C'(d) = 0$, and use order $\pi = (d, Y, c, X)$.
    - $d$ sees $s_d = 0$, $s_X = \alpha$, and $s_Y = \beta$, so $\psi(s_X, s_Y) = 1$ and $f_d = 1 = C(d)$ (sets $s_d := 1$).
    - Each $y_j$ sees $(s_c, s_d) = (0, 1) \implies (0 \leftrightarrow 1) = 0 \implies f_{y_j} = 0 = C(y_j)$.
    - $c$ sees $s_c = 0 \implies f_c = 1 = C(c)$.
    - Each $x_i$ outputs $\alpha_i = C(x_i)$.
    Thus $F_{(G, F, \pi)}(C') = C$, so $C$ is not an SGE.
  - *($\Rightarrow$ by contrapositive):* Suppose $\forall \beta \in \{0, 1\}^b : \psi(\alpha, \beta) = 0$, and assume for contradiction that some $\pi \in S_V$ and $C' \in \{0, 1\}^V$ satisfy $F_{(G, F, \pi)}(C') = C$.
    - Since $f_c(s) = \neg s_c$ and $C(c) = 1$, we must have $C'(c) = 0$.
    - Since $f_d(s)$ has $\neg s_d$ as a top-level conjunct and $C(d) = 1$, we must have $C'(d) = 0$.
    - Since $s_X = \alpha$ throughout the transition, at the step when $d$ updates, $\psi(s_X, s_Y) = \psi(\alpha, s_Y) = 0$ regardless of the current vector $s_Y \in \{0, 1\}^b$.
    - Therefore, for $d$ to output $C(d) = 1$, at the moment $d$ updates we must have $s_c = 1$ and $s_{y_{j^*}} = 1$ for some $j^* \in \{1, \dots, b\}$.
    - Because $C'(c) = 0$ and $C(c) = 1$, observing $s_c = 1$ requires that $c$ has already updated before $d$: $\pi^{-1}(c) < \pi^{-1}(d)$.
    - Because $C(y_{j^*}) = 0$, observing $s_{y_{j^*}} = 1$ requires that $y_{j^*}$ has not yet updated and initially held $1$: $C'(y_{j^*}) = 1$ and $\pi^{-1}(d) < \pi^{-1}(y_{j^*})$.
    - Combining these yields $\pi^{-1}(c) < \pi^{-1}(d) < \pi^{-1}(y_{j^*})$. Thus, when $y_{j^*}$ updates, both $c$ and $d$ already hold their final values $s_c = C(c) = 1$ and $s_d = C(d) = 1$, while $s_{y_{j^*}} = C'(y_{j^*}) = 1$. Hence $y_{j^*}$ evaluates to $f_{y_{j^*}} = 1 \wedge (1 \leftrightarrow 1) = 1 \neq 0 = C(y_{j^*})$, a contradiction.

Combining Cases 1–4, the SGE configurations of $(G, F)$ are **precisely** $\{(\alpha, c=1, d=1, Y=0^b) : \alpha \in \{0, 1\}^a \text{ and } \forall \beta \in \{0, 1\}^b,\; \psi(\alpha, \beta) = 0\}$. Hence $(G, F)$ has an SGE configuration if and only if $\Phi$ is true. $\square$

---

## 3. Scope and Non-Claims

- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
- Theorem 1 characterizes `SGEE` for **general Boolean SDSs** whose local transition functions are specified as Boolean formulas (or Boolean circuits), matching the relaxed SDS model of §2 (p. 98), §3 (p. 100), and §4 (p. 102) of Barrett et al. (2001).
- It does **not** settle the complexity of `SGEE` for **symmetric** Boolean SDSs (table size $\delta_v + 2$, the baseline model of §2 p. 97), nor for fixed restricted classes of symmetric local functions, nor the infinite-domain GE characterization problem mentioned on pp. 102 and 107.
