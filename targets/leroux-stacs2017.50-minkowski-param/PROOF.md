# Proof: Parameterized Intractability of Boundedness Minkowski Games

We prove that deciding the winner of a boundedness Minkowski game parameterized by the ambient dimension $d$ (Le Roux, Pauly, and Raskin, *STACS 2017*, `doi:10.4230/LIPIcs.STACS.2017.50`, §6) is **not fixed-parameter tractable** unless $\mathrm{FPT} = \mathrm{W}[1]$ (for both H-representation and V-representation) and unless $\mathrm{FPT} = \mathrm{W}[2]$ (for V-representation). Specifically, already for **one-sided** games ($\mathcal{B} = \{\{0\}\}$) with closed bounded rational polytopes and unary-bounded integer entries:

- **Theorem 1:** One-sided **BMG-B** is $\mathrm{W}[1]$-hard under $\le_{\mathrm{fpt}}$ for both H-representation and V-representation simultaneously (with $d = k + 1$, at most $4$ vertices and exactly $2d$ non-strict integer inequalities per move). Hence **BMG-A** is $\mathrm{co\text{-}W}[1]$-hard under $\le_{\mathrm{fpt}}$ (and $\mathrm{W}[1]$-hard under $\le_{\mathrm{fpt}}^{\mathrm{T}}$).
- **Theorem 2:** One-sided V-representation **BMG-B** is $\mathrm{W}[2]$-hard under $\le_{\mathrm{fpt}}$ (with $d = 2k + 1$). Hence V-representation **BMG-A** is $\mathrm{co\text{-}W}[2]$-hard under $\le_{\mathrm{fpt}}$ (and $\mathrm{W}[2]$-hard under $\le_{\mathrm{fpt}}^{\mathrm{T}}$).

Since a parameterized problem lies in $\mathrm{FPT}$ iff its complement lies in $\mathrm{FPT}$, Theorem 1 rules out $\mathrm{FPT}$ for both representations unless $\mathrm{FPT} = \mathrm{W}[1]$, and Theorem 2 rules out $\mathrm{FPT}$ for V-representation unless $\mathrm{FPT} = \mathrm{W}[2]$.

---

## 1. Preliminaries and Separating-Hyperplane Characterization

Let $\langle \mathcal{A}, \{\{0\}\} \rangle$ be a one-sided boundedness Minkowski game in $\mathbb{R}^d$ ($d \ge 1$), where $\mathcal{A} = \{A_1, \dots, A_m\}$ ($m \ge 1$) is a finite nonempty set of nonempty closed bounded polytopes, each given by a finite vertex set $V_t \subset \mathbb{Q}^d$ such that $A_t = \mathrm{CH}(V_t)$. (Here $\langle w, x \rangle = \sum_{\ell} w_\ell x_\ell$ is the standard inner product on $\mathbb{R}^d$.)

**Lemma 1 (Hyperplane characterization for one-sided polytopic games).**
*Player B has a winning strategy in $\langle \mathcal{A}, \{\{0\}\} \rangle$ if and only if there exists $w \in \mathbb{R}^d$ such that for every $t \in \{1, \dots, m\}$, there exists $v \in V_t$ with $\langle w, v \rangle > 0$.*

*Proof.* By Theorem 5 of Le Roux–Pauly–Raskin (`STACS.2017.50`, p. 50:5), boundedness Minkowski games are determined, and for $\mathcal{B} = \{\{0\}\}$ with closed moves $A_t$, Player A wins iff $0 \in \mathrm{CH}(\{a_1, \dots, a_m\})$ for all $(a_1, \dots, a_m) \in \prod_{t=1}^m A_t$. Equivalently, Player B wins iff there exist $a_t \in A_t$ ($t = 1, \dots, m$) such that $0 \notin \mathrm{CH}(\{a_1, \dots, a_m\})$.

($\Rightarrow$) Suppose $a_t \in A_t$ ($t = 1, \dots, m$) satisfy $0 \notin K := \mathrm{CH}(\{a_1, \dots, a_m\})$. Since $K$ is nonempty, compact, and convex in $\mathbb{R}^d$, it contains a point $w \in K$ of minimum Euclidean norm $\|w\| > 0$. For every $x \in K$ and $\lambda \in (0, 1]$, convexity gives $w + \lambda(x - w) \in K$, so
$$\|w\|^2 \le \|w + \lambda(x - w)\|^2 = \|w\|^2 + 2\lambda \langle w, x - w \rangle + \lambda^2 \|x - w\|^2.$$
Dividing by $\lambda > 0$ and letting $\lambda \to 0^+$ yields $\langle w, x \rangle \ge \|w\|^2 > 0$ for all $x \in K$. In particular, $\langle w, a_t \rangle > 0$ for each $t$. Writing $a_t = \sum_{v \in V_t} \mu_v v$ with $\mu_v \ge 0$ and $\sum_{v \in V_t} \mu_v = 1$, linearity gives
$$\max_{v \in V_t} \langle w, v \rangle \ge \sum_{v \in V_t} \mu_v \langle w, v \rangle = \langle w, a_t \rangle > 0,$$
so there exists $v \in V_t$ with $\langle w, v \rangle > 0$.

($\Leftarrow$) Suppose $w \in \mathbb{R}^d$ and for each $t \in \{1, \dots, m\}$ there exists $v_t \in V_t \subseteq A_t$ with $\langle w, v_t \rangle > 0$. Let $\delta := \min_{1 \le t \le m} \langle w, v_t \rangle > 0$. For every $x = \sum_{t=1}^m \lambda_t v_t \in \mathrm{CH}(\{v_1, \dots, v_m\})$ ($\lambda_t \ge 0$, $\sum_{t=1}^m \lambda_t = 1$),
$$\langle w, x \rangle = \sum_{t=1}^m \lambda_t \langle w, v_t \rangle \ge \delta > 0,$$
so $x \neq 0$, whence $0 \notin \mathrm{CH}(\{v_1, \dots, v_m\})$. (Explicitly, responding to each move $A_t$ with $v_t$ yields $\langle w, a_r \rangle \ge \langle w, a_0 \rangle + r\delta \to +\infty$, forcing an unbounded play regardless of Player A's choices.) $\square$

Note that $w = 0$ can never satisfy $\langle w, v \rangle > 0$, so any satisfying $w$ is automatically nonzero. Note also that $\langle w, v \rangle > 0$ is invariant under scaling $w$ by any positive scalar $\alpha > 0$.

---

## 2. Theorem 1: $\mathrm{W}[1]$-Hardness for Both H- and V-Representations

The parameterized **$k$-Clique** problem asks, given a finite simple undirected graph $G = (V, E)$ and an integer $k \ge 0$ (the parameter), whether $G$ contains a clique of size $k$. It is $\mathrm{W}[1]$-complete under $\le_{\mathrm{fpt}}$ (Downey and Fellows, *Parameterized Complexity*, 1999, cited as `[6]` in `STACS.2017.50`).

**Theorem 1.** *There is a polynomial-time parameterized many-one reduction from $k$-Clique to one-sided **BMG-B** with closed bounded rational polytopes in $\mathbb{R}^d$ ($d = k + 1$ in the main case $k \ge 2, N \ge k$, and $d = 1$ in edge cases) such that in the main case every move has at most $4$ integer vertices in $[-N, N]^d$ (V-representation) and exactly $2d$ non-strict integer linear inequalities with all coefficients and right-hand sides in $[-(2N-1), 2N-1]$ (H-representation), where $N = |V|$ (and in edge cases every move is a singleton in $\{-1, 1\} \subset \mathbb{R}^1$ with $2$ inequalities). Consequently, one-sided **BMG-B** is $\mathrm{W}[1]$-hard under $\le_{\mathrm{fpt}}$ (and **BMG-A** is $\mathrm{co\text{-}W}[1]$-hard under $\le_{\mathrm{fpt}}$ and $\mathrm{W}[1]$-hard under $\le_{\mathrm{fpt}}^{\mathrm{T}}$) for both H- and V-representations.*

### Construction

Given $(G = (V, E), k)$ with $N = |V|$:
- **Edge cases.** If $k = 0$, or ($k = 1$ and $N \ge 1$), output the trivial Player-B-win game $\mathcal{A} = \{\{e_0\}\}$ in $\mathbb{R}^1$ ($w = 1$ satisfies $\langle w, e_0 \rangle = 1 > 0$). If ($k = 1$ and $N = 0$) or ($k \ge 2$ and $N < k$), output the trivial Player-A-win game $\mathcal{A} = \{\{e_0\}, \{-e_0\}\}$ in $\mathbb{R}^1$ (no $w \in \mathbb{R}$ satisfies both $w > 0$ and $-w > 0$).
- **Main case ($k \ge 2$, $N \ge k \ge 2$).** Relabel $V = \{1, \dots, N\}$. Set $d := k + 1 \ge 3$, and index coordinates of $\mathbb{R}^d$ by $0, 1, \dots, k$, with standard basis vectors $e_0, e_1, \dots, e_k$. Define the finite family $\mathcal{A}$ of moves as follows:
  1. **Normalization move:** $A_0 := \{e_0\}$.
  2. **Range moves:** For each $j \in \{1, \dots, k\}$,
     $$A_{j,\mathrm{low}} := \{e_j\}, \qquad A_{j,\mathrm{high}} := \{N e_0 - e_j\}.$$
  3. **Non-edge / collision moves:** For each pair $1 \le i < j \le k$ and each ordered pair $(u, v) \in \{1, \dots, N\}^2$ such that $u = v$ or $\{u, v\} \notin E$, define the four integer vectors
     $$a_1 := (u - 1)e_0 - e_i, \quad a_2 := -u e_0 + e_i, \quad a_3 := (v - 1)e_0 - e_j, \quad a_4 := -v e_0 + e_j,$$
     and set
     $$A_{i,j,u,v} := \mathrm{CH}(\{a_1, a_2, a_3, a_4\}).$$

### Exact H-Representation and Boundedness

For any singleton $\{p\} \subset \mathbb{Z}^d$, its H-representation is the $2d$ non-strict inequalities $x_\ell \le p_\ell$ and $-x_\ell \le -p_\ell$ ($\ell = 0, \dots, k$). For $A_0, A_{j,\mathrm{low}}, A_{j,\mathrm{high}}$, all entries lie in $[-N, N] \subseteq [-(2N-1), 2N-1]$ (since $N \ge 2$).

For each $A_{i,j,u,v}$, define the polyhedron $H_{i,j,u,v} \subseteq \mathbb{R}^d$ by the following $2(d-3) + 2 + 4 = 2d$ non-strict integer linear inequalities:
- $x_\ell \le 0$ and $-x_\ell \le 0$ for every $\ell \in \{1, \dots, k\} \setminus \{i, j\}$;
- $2x_0 + (2u - 1)x_i + (2v - 1)x_j \le -1$ and $-2x_0 - (2u - 1)x_i - (2v - 1)x_j \le 1$;
- $x_i + x_j \le 1$, $\ x_i - x_j \le 1$, $\ -x_i + x_j \le 1$, $\ -x_i - x_j \le 1$.

**Claim 1.** *$A_{i,j,u,v} = H_{i,j,u,v}$, and $H_{i,j,u,v}$ is closed and bounded (contained in $[-N, N] \times [-1, 1]^k$).*

*Proof of Claim 1.*
- ($A_{i,j,u,v} \subseteq H_{i,j,u,v}$) Since $H_{i,j,u,v}$ is convex, it suffices to check $a_1, a_2, a_3, a_4$. Each has $x_\ell = 0$ for $\ell \notin \{0, i, j\}$ and $|x_i| + |x_j| = 1$ (hence $\pm x_i \pm x_j \le 1$). Moreover, $2x_0 + (2u-1)x_i + (2v-1)x_j$ evaluates to:
  - $a_1$: $2(u-1) - (2u-1) = -1$;
  - $a_2$: $-2u + (2u-1) = -1$;
  - $a_3$: $2(v-1) - (2v-1) = -1$;
  - $a_4$: $-2v + (2v-1) = -1$.
- ($H_{i,j,u,v} \subseteq A_{i,j,u,v}$) Let $x \in H_{i,j,u,v}$. The four inequalities $\pm x_i \pm x_j \le 1$ imply $r := |x_i| + |x_j| \in [0, 1]$ (if $x_i, x_j$ have the same sign then $r = |x_i + x_j| \le 1$; if opposite signs then $r = |x_i - x_j| \le 1$). Set $s := (1 - r)/2 \ge 0$ and define
  $$t_1 := \max(-x_i, 0) + s, \quad t_2 := \max(x_i, 0) + s, \quad t_3 := \max(-x_j, 0), \quad t_4 := \max(x_j, 0).$$
  Then $t_1, t_2, t_3, t_4 \ge 0$ and $t_1 + t_2 + t_3 + t_4 = |x_i| + 2s + |x_j| = r + (1 - r) = 1$. Let $y := \sum_{q=1}^4 t_q a_q \in A_{i,j,u,v}$. For $\ell \in \{1, \dots, k\} \setminus \{i, j\}$, $y_\ell = 0 = x_\ell$. Furthermore, $y_i = t_2 - t_1 = x_i$ and $y_j = t_4 - t_3 = x_j$. Finally, since $y \in A_{i,j,u,v} \subseteq H_{i,j,u,v}$, both $x$ and $y$ satisfy $2z_0 + (2u-1)z_i + (2v-1)z_j = -1$ with $x_i = y_i$ and $x_j = y_j$, so $y_0 = x_0$. Thus $x = y \in A_{i,j,u,v}$.
- (Boundedness and closure) $H_{i,j,u,v}$ is an intersection of closed halfspaces, hence closed. For every $x \in H_{i,j,u,v}$, we have $x_\ell = 0$ ($\ell \notin \{0, i, j\}$), $|x_i|, |x_j| \le |x_i| + |x_j| \le 1$, and
  $$2|x_0| = |-1 - (2u-1)x_i - (2v-1)x_j| \le 1 + (2N-1)(|x_i| + |x_j|) \le 2N,$$
  so $|x_0| \le N$.

All coefficients and right-hand sides in $H_{i,j,u,v}$ lie in $[-(2N-1), 2N-1]$ (since $N \ge 2$ implies $2N - 1 \ge 3 > 2$, and $1 \le 2u-1, 2v-1 \le 2N-1$).

### Distinctness, Size, and Parameter

All moves in $\mathcal{A}$ are pairwise distinct: since $N \ge 2$, the singletons $\{e_0\}$, $\{e_j\}$, $\{N e_0 - e_j\}$ are pairwise distinct; every $A_{i,j,u,v}$ has $4$ distinct vertices (hence differs from every singleton) and uniquely determines $\{i, j\}$ (the two indices $\ell \ge 1$ attaining $\pm 1$), $u = 1 + (a_1)_0$, and $v = 1 + (a_3)_0$ (where $a_1$ is the unique vertex with $x_i = -1$, $a_3$ the unique vertex with $x_j = -1$).

The number of moves is at most $1 + 2k + \binom{k}{2} N^2 = O(k^2 N^2)$. Each move has at most $4$ vertices in $[-N, N]^d$ and exactly $2d$ linear inequalities in $[-(2N-1), 2N-1]$. Constructing $\mathcal{A}$ (in V-rep and/or H-rep) takes time $O(k^3 N^2)$ — polynomial in $|G| + k$ — and the output parameter is $d = k + 1$, a computable function of $k$ alone.

### Correctness

We show $G$ has a $k$-clique iff Player B wins $\langle \mathcal{A}, \{\{0\}\} \rangle$. By Lemma 1, the latter holds iff there exists $w = (w_0, w_1, \dots, w_k) \in \mathbb{R}^{k+1}$ such that every move $A \in \mathcal{A}$ has a generator $a$ with $\langle w, a \rangle > 0$.

- ($\Rightarrow$) Let $\{u_1, \dots, u_k\} \subseteq \{1, \dots, N\}$ be a $k$-clique of $G$ (so $u_i \neq u_j$ and $\{u_i, u_j\} \in E$ for all $1 \le i < j \le k$). Define the integer vector $w \in \mathbb{Z}^{k+1}$ by $w_0 := 2$ and $w_j := 2u_j - 1$ for $j = 1, \dots, k$.
  - For $A_0$: $\langle w, e_0 \rangle = 2 > 0$.
  - For $A_{j,\mathrm{low}}$: $\langle w, e_j \rangle = 2u_j - 1 \ge 1 > 0$.
  - For $A_{j,\mathrm{high}}$: $\langle w, N e_0 - e_j \rangle = 2N - (2u_j - 1) \ge 1 > 0$.
  - For $A_{i,j,u,v}$ (with $1 \le i < j \le k$ and either $u = v$ or $\{u, v\} \notin E$): since $u_i \neq u_j$ and $\{u_i, u_j\} \in E$, we must have $u \neq u_i$ or $v \neq u_j$.
    - If $u \le u_i - 1$: $\langle w, a_2 \rangle = -u w_0 + w_i = (2u_i - 1) - 2u \ge 1 > 0$.
    - If $u \ge u_i + 1$: $\langle w, a_1 \rangle = (u-1)w_0 - w_i = 2(u-1) - (2u_i - 1) \ge 1 > 0$.
    - If $v \le u_j - 1$: $\langle w, a_4 \rangle = -v w_0 + w_j = (2u_j - 1) - 2v \ge 1 > 0$.
    - If $v \ge u_j + 1$: $\langle w, a_3 \rangle = (v-1)w_0 - w_j = 2(v-1) - (2u_j - 1) \ge 1 > 0$.
  Hence every move is satisfied, so Player B wins.

- ($\Leftarrow$) Suppose $w = (w_0, w_1, \dots, w_k) \in \mathbb{R}^{k+1}$ satisfies every move in $\mathcal{A}$.
  - From $A_0$: $w_0 = \langle w, e_0 \rangle > 0$. Rescaling $w$ by $1/w_0 > 0$, assume without loss of generality that $w_0 = 1$.
  - From $A_{j,\mathrm{low}}$ and $A_{j,\mathrm{high}}$: $0 < w_j < N$ for every $j \in \{1, \dots, k\}$.
  - For each $j \in \{1, \dots, k\}$, let $u_j := \lceil w_j \rceil$. Since $0 < w_j < N$, we have $u_j \in \{1, \dots, N\}$ and $u_j - 1 < w_j \le u_j$.
  - For any $1 \le i < j \le k$, suppose for contradiction that $u_i = u_j$ or $\{u_i, u_j\} \notin E$. Then the move $A_{i,j,u_i,u_j}$ belongs to $\mathcal{A}$, yet:
    - $\langle w, a_1 \rangle = (u_i - 1) - w_i < 0$;
    - $\langle w, a_2 \rangle = w_i - u_i \le 0$;
    - $\langle w, a_3 \rangle = (u_j - 1) - w_j < 0$;
    - $\langle w, a_4 \rangle = w_j - u_j \le 0$.
    Thus no generator of $A_{i,j,u_i,u_j}$ has positive inner product with $w$, contradicting the choice of $w$.
  - Therefore $u_1, \dots, u_k$ are pairwise distinct and pairwise adjacent in $G$, forming a $k$-clique. $\square$

---

## 3. Theorem 2: $\mathrm{W}[2]$-Hardness for V-Representation

The parameterized **$k$-Hitting Set** problem asks, given a finite universe $U$, a finite family $\mathcal{S}$ of subsets of $U$, and an integer $k \ge 0$ (the parameter), whether there exists $H \subseteq U$ with $|H| \le k$ such that $H \cap S \neq \emptyset$ for all $S \in \mathcal{S}$. It is $\mathrm{W}[2]$-complete under $\le_{\mathrm{fpt}}$ (Downey and Fellows, 1999, `[6]`).

**Theorem 2.** *There is a polynomial-time parameterized many-one reduction from $k$-Hitting Set to one-sided V-representation **BMG-B** with closed bounded rational polytopes in $\mathbb{R}^d$ ($d = 2k + 1$ in the main case, $d = 1$ in edge cases), where in the main case every move is the convex hull of at most $kN$ integer vectors in $[-(2N^2+3), 2N^2+3]^d$ ($N = |U|$), and in edge cases every move is a singleton in $\{-1, 1\} \subset \mathbb{R}^1$. Consequently, one-sided V-representation **BMG-B** is $\mathrm{W}[2]$-hard under $\le_{\mathrm{fpt}}$ (and V-representation **BMG-A** is $\mathrm{co\text{-}W}[2]$-hard under $\le_{\mathrm{fpt}}$ and $\mathrm{W}[2]$-hard under $\le_{\mathrm{fpt}}^{\mathrm{T}}$).*

### Construction

Given $(U, \mathcal{S}, k)$ with $N = |U|$:
- **Edge cases.** If $\emptyset \in \mathcal{S}$, output the trivial Player-A-win game $\mathcal{A} = \{\{e_0\}, \{-e_0\}\}$ in $\mathbb{R}^1$. Else if $\mathcal{S} = \emptyset$, output the trivial Player-B-win game $\mathcal{A} = \{\{e_0\}\}$ in $\mathbb{R}^1$ ($H = \emptyset$ hits all sets). Else if $k = 0$, output $\mathcal{A} = \{\{e_0\}, \{-e_0\}\}$ in $\mathbb{R}^1$.
- **Main case ($k \ge 1$, $\mathcal{S} \neq \emptyset$, $\emptyset \notin \mathcal{S}$, hence $N \ge 1$).** Relabel $U = \{1, \dots, N\}$ and remove duplicate sets from $\mathcal{S}$. Set $d := 2k + 1 \ge 3$, with coordinates indexed as $(0, w_1, z_1, \dots, w_k, z_k)$ and corresponding standard basis vectors $e_0, e_{w_1}, e_{z_1}, \dots, e_{w_k}, e_{z_k}$. Define the finite family $\mathcal{A}$ of moves (each given by its finite set of integer generators; its convex hull is closed and bounded):
  1. **Normalization move:** $A_0 := \{e_0\}$.
  2. **Range and gap moves:** For each $i \in \{1, \dots, k\}$:
     $$A_{i,\mathrm{low}} := \{4 e_{w_i} - 3 e_0\}, \qquad A_{i,\mathrm{high}} := \{(4N + 1) e_0 - 4 e_{w_i}\},$$
     and for each $u \in \{1, \dots, N - 1\}$ (empty if $N = 1$):
     $$A_{i,\mathrm{gap},u} := \mathrm{CH}\big(\{(4u + 1) e_0 - 4 e_{w_i},\; 4 e_{w_i} - (4u + 3) e_0\}\big).$$
  3. **Parabola-tangent moves:** For each $i \in \{1, \dots, k\}$ and each $u \in \{1, \dots, N\}$:
     $$A_{i,\mathrm{par},u} := \{u^2 e_0 - 2u e_{w_i} + e_{z_i}\}.$$
  4. **Set moves:** For each (nonempty) $S \in \mathcal{S}$:
     $$A_S := \mathrm{CH}\big(\{a_{i,u} : i \in \{1, \dots, k\},\; u \in S\}\big), \qquad a_{i,u} := (1 - 2u^2) e_0 + 4u e_{w_i} - 2 e_{z_i}.$$

### Distinctness, Bounds, Size, and Parameter

All moves in $\mathcal{A}$ are pairwise distinct:
- Singletons: $A_0$ has $(x_{w_i}, x_{z_i}) = (0, 0)$ for all $i$; $A_{i,\mathrm{low}}$ has $x_{w_i} = 4, x_{z_i} = 0$; $A_{i,\mathrm{high}}$ has $x_{w_i} = -4, x_{z_i} = 0$; $A_{i,\mathrm{par},u}$ has $x_{z_i} = 1, x_{w_i} = -2u$.
- Gap segments $A_{i,\mathrm{gap},u}$ have two distinct vertices with $x_{w_i} \in \{4, -4\}$, $x_{z_i} = 0$, and $x_0 \in \{4u+1, -(4u+3)\}$, uniquely determining $(i, u)$.
- Set moves $A_S$ are uniquely distinguished from all other moves by having $x_{z_i} = -2$ at every vertex (for some $i$; all other moves have $x_{z_i} \in \{0, 1\}$), and the set $S$ is uniquely recovered from the distinct values of $x_{w_i}/4$ over vertices of $A_S$ (and $\mathcal{S}$ was deduplicated). Note also that all $a_{i,u}$ are distinct and are extreme points of $A_S$ (since for fixed $i$, $a_{i,u}$ lies strictly on the parabola $(4u, 1-2u^2)$, and distinct $i$ have $x_{z_i} = -2$ while $x_{z_{i'}} = 0$ for $i' \neq i$); in fact we only need the generating set $\{a_{i,u}\}$ as the V-representation.

All integer coordinates lie in $[-(2N^2 + 3),\, 2N^2 + 3]$ for all $N \ge 1$:
- $0, 1, \pm 2, -3, \pm 4 \in [-(2N^2 + 3), 2N^2 + 3]$ (at $N = 1$, $2N^2 + 3 = 5$);
- $4N + 1 \le 2N^2 + 3$ (since $2N^2 - 4N + 2 = 2(N-1)^2 \ge 0$);
- for $1 \le u \le N-1$, $0 < 4u + 1 < 4u + 3 \le 4N - 1 < 2N^2 + 3$;
- for $1 \le u \le N$, $u^2 \le N^2 < 2N^2 + 3$ and $-(2N^2 + 3) < 1 - 2u^2 < 0$ and $0 < 2u, 4u \le 4N < 2N^2 + 3$.

The number of moves is $1 + k(2N + 1) + |\mathcal{S}|$ (for $N \ge 1$; note $k(2 + (N-1) + N) = k(2N+1)$), each with at most $kN$ vertices, so construction takes time $O(k^2 N (N + |\mathcal{S}|))$ — polynomial in $N + |\mathcal{S}| + k$ — and the output parameter is $d = 2k + 1$, a computable function of $k$ alone.

### Correctness

By Lemma 1, Player B wins $\langle \mathcal{A}, \{\{0\}\} \rangle$ iff there exists $w = (w_0, w_1, z_1, \dots, w_k, z_k) \in \mathbb{R}^{2k+1}$ such that every move $A \in \mathcal{A}$ has a generator $a$ with $\langle w, a \rangle > 0$.

- ($\Rightarrow$) Suppose $H \subseteq \{1, \dots, N\}$ is a hitting set for $\mathcal{S}$ with $|H| \le k$. Since $\mathcal{S} \neq \emptyset$ and $\emptyset \notin \mathcal{S}$, we have $1 \le |H| \le k$. Choose a tuple $(u_1, \dots, u_k) \in H^k$ such that $\{u_1, \dots, u_k\} = H$ (repeating an arbitrary element of $H$ if $|H| < k$). Define the integer vector $w \in \mathbb{Z}^{2k+1}$ by
  $$w_0 := 4, \qquad w_i := 4u_i, \qquad z_i := 4u_i^2 + 1 \qquad (i = 1, \dots, k).$$
  We check every move:
  1. $A_0$: $\langle w, e_0 \rangle = 4 > 0$.
  2. $A_{i,\mathrm{low}}$: $4w_i - 3w_0 = 16u_i - 12 \ge 4 > 0$.
  3. $A_{i,\mathrm{high}}$: $(4N+1)w_0 - 4w_i = 16(N - u_i) + 4 \ge 4 > 0$.
  4. $A_{i,\mathrm{gap},u}$ ($1 \le u \le N-1$): if $u_i \le u$, then $(4u+1)w_0 - 4w_i = 16(u - u_i) + 4 \ge 4 > 0$; if $u_i \ge u + 1$, then $4w_i - (4u+3)w_0 = 16(u_i - u - 1) + 4 \ge 4 > 0$.
  5. $A_{i,\mathrm{par},u'}$ ($1 \le u' \le N$): $u'^2 w_0 - 2u' w_i + z_i = 4u'^2 - 8u' u_i + 4u_i^2 + 1 = 4(u_i - u')^2 + 1 \ge 1 > 0$.
  6. $A_S$ ($S \in \mathcal{S}$): since $H \cap S \neq \emptyset$ and $H = \{u_1, \dots, u_k\}$, pick $i \in \{1, \dots, k\}$ with $u_i \in S$. Then $a_{i,u_i}$ is a generator of $A_S$ and
     $$\langle w, a_{i,u_i} \rangle = 4(1 - 2u_i^2) + 4u_i(4u_i) - 2(4u_i^2 + 1) = 4 - 2 = 2 > 0.$$
  Thus Player B wins.

- ($\Leftarrow$) Suppose $w = (w_0, w_1, z_1, \dots, w_k, z_k) \in \mathbb{R}^{2k+1}$ satisfies every move in $\mathcal{A}$.
  - From $A_0$: $w_0 > 0$. Rescaling by $1/w_0 > 0$, assume without loss of generality that $w_0 = 1$.
  - For each $i \in \{1, \dots, k\}$, the moves $A_{i,\mathrm{low}}$ and $A_{i,\mathrm{high}}$ force $w_i \in (\frac{3}{4}, N + \frac{1}{4})$, and the moves $A_{i,\mathrm{gap},u}$ ($1 \le u \le N-1$) force $w_i \notin [u + \frac{1}{4}, u + \frac{3}{4}]$. Since
    $$\Big(\tfrac{3}{4},\, N + \tfrac{1}{4}\Big) \setminus \bigcup_{u=1}^{N-1} \Big[u + \tfrac{1}{4},\, u + \tfrac{3}{4}\Big] = \bigsqcup_{u=1}^{N} \Big(u - \tfrac{1}{4},\, u + \tfrac{1}{4}\Big),$$
    there exists a unique integer $u_i \in \{1, \dots, N\}$ such that $|w_i - u_i| < \frac{1}{4}$.
  - For each $u' \in \{1, \dots, N\}$, let $L_{u'}(w_i) := 2u' w_i - u'^2$. The move $A_{i,\mathrm{par},u'}$ forces $z_i > L_{u'}(w_i)$.
  - **Key separation inequality.** For any $i \in \{1, \dots, k\}$ and any $u \in \{1, \dots, N\}$ with $u \neq u_i$, let $\Delta := u_i - u \in \mathbb{Z} \setminus \{0\}$, so $\Delta^2 \ge |\Delta| \ge 1$. Then
    $$L_{u_i}(w_i) - L_u(w_i) = (2u_i w_i - u_i^2) - (2u w_i - u^2) = \Delta^2 + 2\Delta(w_i - u_i) > \Delta^2 - 2|\Delta|\cdot\tfrac{1}{4} = \Delta^2 - \tfrac{|\Delta|}{2} \ge \tfrac{\Delta^2}{2} \ge \tfrac{1}{2}.$$
    Combining this with $z_i > L_{u_i}(w_i)$ yields
    $$\langle w, a_{i,u} \rangle = (1 - 2u^2) + 4u w_i - 2z_i = 2L_u(w_i) - 2z_i + 1 < 2L_u(w_i) - 2L_{u_i}(w_i) + 1 < -1 + 1 = 0.$$
  - Therefore, for every $S \in \mathcal{S}$, the move $A_S$ can be satisfied only by some generator $a_{i,u}$ with $u = u_i$ (and $u \in S$). Hence there exists $i \in \{1, \dots, k\}$ with $u_i \in S$.
  - Consequently $H := \{u_1, \dots, u_k\} \subseteq \{1, \dots, N\}$ has size $|H| \le k$ and satisfies $H \cap S \neq \emptyset$ for every $S \in \mathcal{S}$. $\square$
