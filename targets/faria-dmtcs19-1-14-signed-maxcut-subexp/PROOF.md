# No Subexponential FPT Algorithm for `SIGNED MAX CUT ATLB` on Split Graphs (Under ETH)

**Target:** `faria-dmtcs19-1-14-signed-maxcut-subexp`
**Primary Source:** Luerbio Faria, Sulamita Klein, Ignasi Sau, Rubens Sucupira, *"Improved Kernels for Signed Max Cut Parameterized Above Lower Bound on $(r,\ell)$-graphs"*, *DMTCS* vol. 19:1, #14, 2017 (`arXiv:1512.05223v4`), §5 Conclusions, p. 18 (`doi:10.23638/dmtcs-19-1-14`).
**Label:** written proof (conditional on ETH), internally un-audited (pending Gate 2 + independent checker + blind Pro audit).

---

## Statement Settled

Faria et al. (2017, §5, p. 18) ask:

> "Concerning FPT-algorithms, it may be possible that `SIGNED MAX CUT ATLB` can be solved in subexponential time on $(r,\ell)$-graphs or, at least, on split graphs. We leave this question as an open problem."

**Theorem.** Assuming the Exponential Time Hypothesis (ETH), there is **no** algorithm solving `SIGNED MAX CUT ATLB` in time $2^{o(k)} \cdot |V(H)|^{O(1)}$ — nor even in time $2^{o(|V(H)|)} \cdot |V(H)|^{O(1)}$ — even when restricted to simple, connected, $2^*$-split signed graphs (and hence not on split graphs, not on $d^*$-split graphs for any $d \ge 2$, and not on $(r,\ell)$-graphs for any integers $r \ge 1, \ell \ge 1$).

*(Recall from Faria et al. §1, §2, and §4: all graphs are simple and undirected; a signed graph assigns each edge $+$ or $-$; it is balanced iff there is a bipartition of $V(H)$ such that an edge has sign $-$ iff its endpoints lie in different parts; $\mathrm{pt}(H) = \frac{|E(H)|}{2} + \frac{|V(H)|-1}{4}$; `SIGNED MAX CUT ATLB` asks whether $\beta(H) \ge \mathrm{pt}(H) + k/4$, where $\beta(H)$ is the maximum number of edges in a balanced subgraph; a $d^*$-split graph partitions $V(H)$ into a clique $K$ and an independent set $I$ such that every $v \in K$ has at least one neighbor in $I$ and every $u \in I$ has degree at most $d$.)*

---

## Proof

We give a polynomial-time reduction from `3-SAT` (with $N$ variables and $M$ clauses) to `SIGNED MAX CUT ATLB` on a simple connected $2^*$-split signed graph $(H, \sigma_F, k)$ with
$$|V(H)| = O(N + M), \qquad k = O(M).$$

### Step 1: Linear-size reduction from `3-SAT` to `NAE-3-SAT`

Given a `3-SAT` formula $\phi$ on variables $x_1, \dots, x_N$ with $M$ clauses (first deduplicate clauses so $M \le 8\binom{N}{3} + 4\binom{N}{2} + 2N = O(N^3)$):
1. Delete any tautological clause (containing both $x_i$ and $\bar{x}_i$), deduplicate repeated literals within each clause, and repeatedly unit-propagate any $1$-literal clause. If an empty clause arises, return a fixed NO instance of `SIGNED MAX CUT ATLB` ($H = K_3$ with all $-$ edges and positive integer $k = 2$: $\mathrm{pt}(K_3) = 2$, $\beta(K_3) = 2 < 2.5$). If no clauses remain, return a fixed YES instance ($H = K_3$ with two $-$ edges and one $+$ edge, which is balanced, and positive integer $k = 1$: $\mathrm{pt}(K_3) = 2$, $\beta(K_3) = 3 \ge 2.25$). Both graphs are connected, simple, and $2^*$-split ($K = \{u,v\}$, $I = \{w\}$, $\deg_I(w) = 2$, $\deg_K(u) = \deg_K(v) = 1$).
2. Every remaining clause has $2$ or $3$ literals over distinct variables; let there be $M' \in [1, M]$ remaining clauses and $N' \in [2, N]$ variables still appearing.
3. Introduce one fresh global variable $z$ and, for each $3$-clause $C_j = (\ell_{j1} \lor \ell_{j2} \lor \ell_{j3})$, one fresh variable $w_j$. Construct an `NAE-3-SAT` formula $\psi$:
   - Replace each $2$-clause $(\ell_1 \lor \ell_2)$ by the single constraint $\mathrm{NAE}(\ell_1, \ell_2, z)$.
   - Replace each $3$-clause $C_j = (\ell_1 \lor \ell_2 \lor \ell_3)$ by the two constraints $\mathrm{NAE}(\ell_1, \ell_2, w_j)$ and $\mathrm{NAE}(\bar{w}_j, \ell_3, z)$.

Let $v_1, \dots, v_n$ be the variables occurring in $\psi$ and $D_1, \dots, D_m$ be its constraints. Every constraint contains $3$ distinct variables (since $\ell_1, \ell_2, \ell_3$ have distinct variables from $\{x_1, \dots, x_N\}$, each $w_j$ is fresh for $C_j$, and $z$ is fresh and distinct from all other variables), every $v_i$ appears in at least one constraint, $n \ge 3$, $m \ge 1$, and
$$n \le N' + M' + 1 \le N + M + 1, \qquad m \le 2M' \le 2M.$$

**Correctness of Step 1.**
- ($\Rightarrow$) If $\sigma$ satisfies $\phi$, extend it by $\sigma(z) = 0$. For a $2$-clause $(\ell_1 \lor \ell_2)$, at least one literal is $1$ while $z = 0$, satisfying $\mathrm{NAE}(\ell_1, \ell_2, z)$. For a $3$-clause $C_j = (\ell_1 \lor \ell_2 \lor \ell_3)$: if $\ell_3 = 0$, then at least one of $\ell_1, \ell_2$ is $1$, so setting $\sigma(w_j) = 0$ makes $(\ell_1, \ell_2, w_j)$ contain both $0$ and $1$, and makes $(\bar{w}_j, \ell_3, z) = (1, 0, 0)$ contain both $0$ and $1$; if $\ell_3 = 1$, set $\sigma(w_j) = 0$ when $\ell_1 = \ell_2 = 1$ and $\sigma(w_j) = 1$ otherwise, which makes $(\ell_1, \ell_2, w_j)$ contain both $0$ and $1$, and makes $(\bar{w}_j, \ell_3, z) = (\bar{w}_j, 1, 0)$ contain both $0$ and $1$.
- ($\Leftarrow$) Suppose $\tau$ satisfies $\psi$. Since every $\mathrm{NAE}$ constraint is invariant under complementing all variables, replacing $\tau$ by $\bar{\tau}$ if needed gives $\tau(z) = 0$ while still satisfying $\psi$. For each $2$-clause, $\mathrm{NAE}(\ell_1, \ell_2, 0)$ forces at least one of $\ell_1, \ell_2$ to be $1$. For each $3$-clause, if $\ell_1 = \ell_2 = \ell_3 = 0$, then $\mathrm{NAE}(0, 0, w_j)$ forces $w_j = 1$, whence $\bar{w}_j = 0$, violating $\mathrm{NAE}(\bar{w}_j, \ell_3, z) = \mathrm{NAE}(0, 0, 0)$. Hence $\tau$ satisfies $\phi$.

---

### Step 2: Reduction from `NAE-3-SAT` to `SIGNED MAX CUT ATLB` on a simple connected $2^*$-split graph

Write each constraint $D_j$ ($j \in [m]$) as $\mathrm{NAE}(\ell_{j1}, \ell_{j2}, \ell_{j3})$, where $\ell_{jr}$ has underlying variable $u_{jr} \in \{v_1, \dots, v_n\}$ (with $u_{j1}, u_{j2}, u_{j3}$ pairwise distinct) and polarity $s_{jr} \in \{+1, -1\}$ ($s_{jr} = +1$ for $u_{jr}$, $s_{jr} = -1$ for $\bar{u}_{jr}$).

Define a simple undirected signed graph $H = (K \cup I, F)$ with sign function $\sigma_F : F \to \{+1, -1\}$:
- **Clique $K$:** Take two disjoint copies of the variable set, $K = \{v_1^{(1)}, \dots, v_n^{(1)}\} \cup \{v_1^{(2)}, \dots, v_n^{(2)}\}$, so $|K| = 2n$. Join every unordered pair of distinct vertices in $K$ by an edge of sign **`-1`**.
- **Independent set $I$:** Create $6m$ vertices
  $$I = \{e_{j,ab}^{(c)} : j \in [m],\; 1 \le a < b \le 3,\; c \in \{1, 2\}\}.$$
  There are no edges within $I$.
- **Cross edges:** For each vertex $e_{j,ab}^{(c)} \in I$, add exactly two edges into $K$:
  1. $\{e_{j,ab}^{(c)}, u_{ja}^{(c)}\}$ with sign **`-s_{ja}`**, and
  2. $\{e_{j,ab}^{(c)}, u_{jb}^{(c)}\}$ with sign **`+s_{jb}`**.
- **Parameter:** Set
  $$k = 1 + 10m.$$

**Structural properties.**
- *Simple and undirected:* $K$ is a simple clique, $I$ is an independent set, and each $e_{j,ab}^{(c)} \in I$ attaches to two distinct vertices $u_{ja}^{(c)} \ne u_{jb}^{(c)}$ in $K$. Distinct vertices of $I$ never create parallel edges.
- *Connected:* $K$ induces $K_{2n}$ ($2n \ge 6$) and every vertex in $I$ has two neighbors in $K$.
- *$2^*$-split:* Every vertex of $I$ has degree exactly $2$. Since every variable $v_i$ appears in at least one constraint $D_j$, each copy $v_i^{(c)} \in K$ has at least $2 \ge 1$ neighbors in $I$. Hence $H$ is a $2^*$-split graph, and therefore also a $d^*$-split graph (for every $d \ge 2$), a split graph, and an $(r,\ell)$-graph (for every $r \ge 1, \ell \ge 1$).
- *Positive integer parameter & linear sizes:* $k = 1 + 10m \in \mathbb{Z}_{>0}$,
  $$|V(H)| = 2n + 6m \le 2N + 14M + 2, \qquad |E(H)| = \binom{2n}{2} + 12m = 2n^2 - n + 12m, \qquad k \le 1 + 20M.$$
- *Threshold computation:*
  $$4\,\mathrm{pt}(H) = 2|E(H)| + |V(H)| - 1 = (4n^2 - 2n + 24m) + (2n + 6m) - 1 = 4n^2 + 30m - 1,$$
  so
  $$\mathrm{pt}(H) + \frac{k}{4} = \frac{(4n^2 + 30m - 1) + (1 + 10m)}{4} = n^2 + 10m.$$
- *Polynomial construction time:* $O((N+M)^2)$.

---

### Step 3: Exact correctness of Step 2

A subgraph $(V(H), F')$ is balanced iff there exists a bipartition map $\chi : V(H) \to \{0, 1\}$ satisfying every edge $e = \{x, y\} \in F'$, meaning
$$\chi(x) \oplus \chi(y) = \mathbf{1}[\sigma_F(e) = -1].$$
Hence $\beta(H) = \max_{\chi : V(H) \to \{0,1\}} \mathrm{sat}(\chi)$, where $\mathrm{sat}(\chi)$ counts the edges of $F$ satisfied by $\chi$.

Fix any restriction $\chi|_K : K \to \{0, 1\}$. Let $a = |\{x \in K : \chi(x) = 0\}|$, and for each $j \in [m]$, $r \in \{1,2,3\}$, $c \in \{1,2\}$, let
$$t_{jr}^{(c)} = \chi(u_{jr}^{(c)}) \oplus \mathbf{1}[s_{jr} = -1] \in \{0, 1\}$$
be the truth value induced on literal $\ell_{jr}$ in copy $c$.

1. **Clique edges:** All edges inside $K$ have sign $-1$, so the number of satisfied clique edges is
   $$a(2n - a) = n^2 - (a - n)^2.$$
2. **Cross edges:** Since $I$ is an independent set, the choices $\chi(v) \in \{0, 1\}$ for $v = e_{j,ab}^{(c)} \in I$ optimize independently:
   - Edge $\{v, u_{ja}^{(c)}\}$ has sign $-s_{ja}$, so it is satisfied iff $\chi(v) \oplus \chi(u_{ja}^{(c)}) = \mathbf{1}[s_{ja} = +1]$, i.e., $\chi(v) = \chi(u_{ja}^{(c)}) \oplus \mathbf{1}[s_{ja} = +1] = 1 \oplus t_{ja}^{(c)}$.
   - Edge $\{v, u_{jb}^{(c)}\}$ has sign $+s_{jb}$, so it is satisfied iff $\chi(v) \oplus \chi(u_{jb}^{(c)}) = \mathbf{1}[s_{jb} = -1]$, i.e., $\chi(v) = t_{jb}^{(c)}$.
   Thus, maximizing over $\chi(v) \in \{0, 1\}$ satisfies **$2$** edges iff $1 \oplus t_{ja}^{(c)} = t_{jb}^{(c)}$ (i.e., $t_{ja}^{(c)} \ne t_{jb}^{(c)}$), and **$1$** edge otherwise (when $t_{ja}^{(c)} = t_{jb}^{(c)}$).
3. **Clause contribution:** Summing over the three pairs $(a, b) \in \{(1,2), (2,3), (1,3)\}$ for fixed $(j, c)$ yields:
   - $2 + 2 + 1 = 5$ if $t_{j1}^{(c)}, t_{j2}^{(c)}, t_{j3}^{(c)}$ are not all equal (constraint $D_j$ is satisfied in copy $c$),
   - $1 + 1 + 1 = 3$ if $t_{j1}^{(c)} = t_{j2}^{(c)} = t_{j3}^{(c)}$ (constraint $D_j$ is violated in copy $c$).

Let $\mathrm{sat}_c(\chi) \in \{0, \dots, m\}$ denote the number of constraints satisfied in copy $c \in \{1, 2\}$. Then
$$\max_{\chi|_I} \mathrm{sat}(\chi) = n^2 - (a - n)^2 + 6m + 2\bigl(\mathrm{sat}_1(\chi) + \mathrm{sat}_2(\chi)\bigr).$$

- **($\Rightarrow$)** If $\psi$ has a satisfying assignment $\tau : \{v_1, \dots, v_n\} \to \{0,1\}$, define $\chi(v_i^{(1)}) = \tau(v_i)$ and $\chi(v_i^{(2)}) = 1 - \tau(v_i)$ for all $i \in [n]$. Then each pair $\{v_i^{(1)}, v_i^{(2)}\}$ contributes exactly one $0$, so $a = n$. Both $\tau$ and $\bar{\tau}$ satisfy all $m$ `NAE` constraints, so $\mathrm{sat}_1(\chi) = \mathrm{sat}_2(\chi) = m$. Hence $\beta(H) \ge n^2 + 6m + 4m = n^2 + 10m = \mathrm{pt}(H) + k/4$.
- **($\Leftarrow$)** If $\beta(H) \ge n^2 + 10m$, let $\chi : V(H) \to \{0, 1\}$ attain $\beta(H)$. Then
  $$n^2 - (a - n)^2 + 6m + 2(\mathrm{sat}_1(\chi) + \mathrm{sat}_2(\chi)) \ge n^2 + 10m \implies 2(\mathrm{sat}_1(\chi) + \mathrm{sat}_2(\chi)) \ge 4m + (a - n)^2 \ge 4m.$$
  Since $\mathrm{sat}_1(\chi), \mathrm{sat}_2(\chi) \le m$, this forces $\mathrm{sat}_1(\chi) = \mathrm{sat}_2(\chi) = m$. In particular, $\tau(v_i) = \chi(v_i^{(1)})$ satisfies all $m$ constraints of $\psi$.

---

### Step 4: Ruling out subexponential FPT algorithms under ETH

Suppose for contradiction that `SIGNED MAX CUT ATLB` on simple connected $2^*$-split signed graphs admits a $2^{o(k)} \cdot |V(H)|^{O(1)}$-time algorithm; that is, for every $\varepsilon > 0$ there exist constants $C_\varepsilon, d_\varepsilon \ge 1$ and an algorithm running in time at most $C_\varepsilon \cdot 2^{\varepsilon k} \cdot |V(H)|^{d_\varepsilon}$.

Under the Exponential Time Hypothesis (Impagliazzo–Paturi, *JCSS* 62(2):367–375, 2001), there exists a constant $s_3 > 0$ such that no algorithm decides `3-SAT` on $N$ variables in time $O(2^{s_3 N})$. By the Sparsification Lemma (Impagliazzo–Paturi–Zane, *JCSS* 62(2):512–530, 2001), for any $\delta > 0$ there exists a constant $c = c(\delta) > 0$ such that any `3-SAT` formula $\phi$ on $N$ variables (and $M = O(N^3)$ deduplicated clauses) can be reduced in time $O(2^{\delta N} \cdot N^{O(1)})$ to a disjunction of at most $2^{\delta N}$ `3-SAT` formulas $\phi_1, \dots, \phi_t$, each on at most $N$ variables and at most $c N$ clauses.

Set $\delta = s_3 / 3$, $c = c(\delta)$, and $\varepsilon = \delta / (20 c) > 0$. Applying Steps 1–2 to each $\phi_r$ either decides $\phi_r$ in polynomial time or produces a simple connected $2^*$-split signed graph $(H_r, \sigma_r, k_r)$ with
$$k_r \le 1 + 20 c N, \qquad |V(H_r)| \le (2 + 14 c) N + 2.$$
Running the assumed algorithm on each $\phi_r$ decides $\phi$ in total time
$$O\!\left(2^{\delta N} \cdot \left(N^{O(1)} + C_\varepsilon \cdot 2^{\varepsilon(1 + 20cN)} \cdot ((2+14c)N + 2)^{d_\varepsilon}\right)\right) = O\!\left(2^{2\delta N} \cdot N^{O(1)}\right) = O\!\left(2^{(2/3) s_3 N} \cdot N^{O(1)}\right) = o(2^{s_3 N}),$$
contradicting ETH.

Setting $\varepsilon = \delta / (2 + 14c)$ in the exact same argument rules out any $2^{o(|V(H)|)} \cdot |V(H)|^{O(1)}$-time algorithm under ETH. $\blacksquare$

---

## Scope & Caveats
- This is a conditional lower bound under the standard Exponential Time Hypothesis (ETH), which is the standard framework for settling whether an NP-hard parameterized problem admits a $2^{o(k)} \cdot n^{O(1)}$ FPT algorithm (cf. Cygan et al., *Parameterized Algorithms*, ch. 14).
- Does **not** address unsigned `MAX CUT ATLB` (where all edges have sign $-$), which Faria et al. did not include in their §5 open question.
- Does **not** rule out $2^{o(\sqrt{|E(H)|})} \cdot |V(H)|^{O(1)}$ time (since $|E(H)| = \Theta(N^2)$ while $k, |V(H)| = \Theta(N)$), though it rules out $2^{o(k)} \cdot |V(H)|^{O(1)}$ and $2^{o(|V(H)|)} \cdot |V(H)|^{O(1)}$.
