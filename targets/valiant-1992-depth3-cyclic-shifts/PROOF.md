# Unconditional Proof of Valiant's (1992) Conjecture 1 via Strictly Upper Triangular Submatrices

## 1. Exact Primary-Source Statements and Verdict

### 1.1 Primary Sources (Verbatim Quotations)

**Primary Source 1 — Leslie G. Valiant (1992)**, *"Why is Boolean Complexity Theory Difficult?"*, in *Boolean Function Complexity* (M. S. Paterson, ed.), London Mathematical Society Lecture Note Series, Vol. 169, Cambridge University Press, pp. 84–94 (`doi:10.1017/cbo9780511526633.008`), **Conjecture 1**; quoted verbatim in **Søren Riis (2007)**, *"Information flows, graphs and their guessing numbers"*, *The Electronic Journal of Combinatorics* **14**(1), #R44 (`doi:10.37236/962`), §7, pp. 8–9:

> "Let $G$ be a bipartite graph with node set $X \cup Y$ where $X = \{x_1, x_2, \dots, x_n\}$ and $Y = \{y_1, y_2, \dots, y_n\}$ denote input variables and output functions respectively. Suppose that edges are defined implicitly by a mapping $\tau$ where $\tau(y_i) \subseteq X$ is the set of input nodes that are adjacent to $y_i$ in the graph. Define $m$ Boolean functions $f_1(x), f_2(x), \dots, f_m(x)$ and $n$ further Boolean functions $g_1, g_2, \dots, g_n$, where $g_i$ has $m + |\tau(y_i)|$ Boolean arguments, such that with some abuse of notation, each $y_i$ can be an arbitrary function of these $m$ common bits and the inputs $\tau(y_i)$ to which it is connected directly in $G$. Valiant goes on to say that $G$ realizes a permutation $\rho$ with $m$ common bits if there exists $f_1, f_2, \dots, f_m, g_1, g_2, \dots, g_n$ such that for all $i$, $1 \le i \le n$
> $$x_{\rho(i)} = g_i(f_1(x), \dots, f_m(x), \tau(y_i)).$$
> ... Valiant then goes on to conjecture:
> **Conjecture(1):** If $G$ has degree $\le 3$ (for sufficiently large $n$) there is a permutation $\rho$ such that $G$ does not realize $\rho$ with $n/2$ common bits."

**Equivalent Digraph / Information-Defect Formulation — Søren Riis (2007)**, *Electron. J. Combin.* **14**(1), #R44, §8, p. 10:

> "Assume that we are given a graph $G$ with vertex set $V := \{0, 1, 2, \dots, n-1\}$ and edge set $E \subseteq V \times V$. ... For each permutation $\pi \in S_n$ we also define the graph $G^\pi$ ($G$ permuted by $\pi$) as the graph with vertex set $V$ and edge set $E^\pi := \{(i, \pi(j)) : i \in V, (i, j) \in E\}$.
> **Conjecture 1:** Let $G$ be a graph with $n$ vertex and assume that all vertex have out-degree (in-degree) $\le 3$. Then (provided $n$ is sufficiently large) there exists a permutation $\pi \in S_n$ such that $G^\pi$ has information defect $b(G^\pi, 2) > n/2$."

**Secondary Restatement — Afshani, Freksen, Kamma, and Larsen (ICALP 2019)**, *"Lower Bounds for Multiplication via Network Coding"*, `arXiv:1902.10935v1`, `clb.tex` lines 178–189 (`con:v1`):

> "Let $\Gamma$ be a bipartite graph on two independent sets $X$ and $Y$ such that $X = \{x_1, \dots, x_n\}$ denotes a set of inputs and $Y = \{y_1, \dots, y_n\}$ denotes a set of outputs. Furthermore assume, let $f_1, \dots, f_{\varepsilon n}$ be $\varepsilon n$ extra nodes and connect them by edges to all the nodes in $\Gamma$. Denoting the resulting graph by $G$ consider all possible boolean circuits with arbitrary gates whose underlying topology is $G$. We say such a circuit computes a permutation $\pi : Y \to X$ if for every assignment $x_1, \dots, x_n \in \{0,1\}^n$ to the input gates, after the evaluation of the circuit $y_j$ is assigned $\pi(y_j)$ for every $j \in [n]$. ...
> **Conjecture 1 (`con:v1`):** If $\Gamma$ has maximum degree at most 3 and if $\varepsilon \le 1/2$, then there exists a permutation $\pi$ such that no circuit that has $G$ as its underlying topology can compute the permutation $\pi$. Moreover, there exists such $\pi$ that is a cyclic shift."

### 1.2 Summary of Main Results and Scope

We **unconditionally prove Valiant (1992) Conjecture 1** (and both its one-sided in-degree/out-degree digraph form in Riis 2007 and its arbitrary-alphabet generalization), together with three strict strengthenings:

1. **Theorem 1 (Valiant 1992 Conjecture 1 — Settled Unconditionally):** Let $\Gamma = (X, Y, E)$ be any bipartite graph with $|X| = |Y| = n$ satisfying either $\Delta(Y) \le 3$ or $\Delta(X) \le 3$ (in particular, any bipartite graph with $\Delta(\Gamma) \le 3$, and any $n$-vertex directed graph with all in-degrees $\le 3$ or all out-degrees $\le 3$). Then for every **$n \ge 1108$** (with a completely pen-and-paper closed-form threshold **$n \ge 2223$**), there exists a permutation $\pi : Y \to X$ such that over **every** finite alphabet $A$ with $|A| = s \ge 2$:
   - the permuted digraph $G^\pi$ contains an acyclic induced subdigraph (without self-loops) on $k > n/2$ vertices;
   - $G^\pi$ has guessing number $k_{\mathrm{guess}}(G^\pi, s) \le n - k < n/2$ and information defect $b(G^\pi, s) \ge k > n/2$;
   - no circuit of underlying topology $\Gamma$ augmented with $m \le n/2$ common nodes (even with arbitrary internal connections among the $m$ middle nodes and arbitrary gates over $A$) computes $\pi$.
   Asymptotically, for every $\delta > 0$ and all sufficiently large $n$, there exists $\pi$ achieving
   $$b(G^\pi, s) \ge k > \left(1 - \frac{2}{3\sqrt{3}} - \delta\right) n \approx (0.615100 - \delta)\,n > \frac{n}{2}.$$
2. **Theorem 2 (Extension to Degree $4$):** The same conclusion ($k > n/2$, $b(G^\pi, s) > n/2$, $k_{\mathrm{guess}}(G^\pi, s) < n/2$) holds whenever $\Delta(Y) \le 4$ or $\Delta(X) \le 4$, for all **$n \ge 41352$** (pen-and-paper **$n \ge 94815$**), with asymptotic rate $1 - \frac{3}{4 \cdot 4^{1/3}} \approx 0.527530 > \frac{1}{2}$.
3. **Theorem 3 (Removal of All Maximum-Degree Hypotheses):** Dropping all maximum-degree restrictions on both $X$ and $Y$ and assuming only $|E(\Gamma)| \le 3n$ (resp. $|E(\Gamma)| \le 4n$), the same strict $> n/2$ bound holds for all **$n \ge 29061$** (pen-and-paper **$n \ge 590000$**) when $|E(\Gamma)| \le 3n$, and for all **$n \ge 3972645$** when $|E(\Gamma)| \le 4n$.
4. **Theorem 4 (General Average Degree $d \ge 2$):** For every integer $d \ge 2$ and every $\delta \in (0, \alpha_d)$, where
   $$\alpha_d := 1 - (d - 1)\,d^{-\frac{d}{d-1}},$$
   every bipartite graph $\Gamma = (X, Y, E)$ with $|X| = |Y| = n$ and $|E(\Gamma)| \le dn$ has, for all $n > n_0(d, \delta)$, a $k \times k$ strictly upper triangular zero-submatrix with $k > (\alpha_d - \delta)n$, yielding a permutation $\pi$ with $b(G^\pi, s) \ge k > (\alpha_d - \delta)n$ and $k_{\mathrm{guess}}(G^\pi, s) < (1 - \alpha_d + \delta)n$ for every $s \ge 2$. (Notice $\alpha_d = \frac{\ln d + 1}{d} - O(\frac{\ln^2 d}{d^2})$ as $d \to \infty$, beating the trivial $\frac{n}{d+1}$ greedy bound by a $\ln d$ factor.)

**Why this bypasses Riis's (2007) bottleneck:** Riis (2007, Proposition 9) reduced Valiant's Conjecture 1 to *Statement $S_2$* (that every loop-free, 2-cycle-free digraph on $n \ge 154$ vertices with in-degree $\le 3$ has guessing number $\le n/2 - 11$). However, Statement $S_2$ is itself **false**: the 7-vertex Paley tournament $T_7$ (arcs $(i, j)$ with $j - i \in \{1, 2, 4\} \bmod 7$) is 3-in/3-out regular, loop-free, and 2-cycle-free, yet its binary guessing number is $k_{\mathrm{guess}}(T_7, 2) = 4 > 7/2$ (the linear guessing equations $x_j = x_{j-1} \oplus x_{j-2} \oplus x_{j-4}$ correspond to the circulant matrix $I + A(T_7)^T$, whose polynomial $1 + x + x^2 + x^4 = (1 + x)(1 + x^2 + x^3)$ divides $x^7 - 1$ over $\mathbb{F}_2$, so $\operatorname{rank}_{\mathbb{F}_2}(I + A(T_7)^T) = 7 - 4 = 3$ and the strategy succeeds on a $4$-dimensional subspace of probability $2^{-3} = 2^{-(7-4)}$; conversely $a(T_7) = 3$ forces $k_{\mathrm{guess}}(T_7, 2) \le 4$), so disjoint unions of $T_7$ achieve guessing number $4n/7 > n/2$. Instead of picking a uniform random permutation $\pi$ and appealing to a universal guessing-number bound on oriented graphs, we **construct $\pi$ directly from an ordering of $Y$** so that $G^\pi$ contains a strictly upper triangular (hence loop-free and acyclic) induced subdigraph of size $k > n/2$.

**Explicit Scope & What Is Not Claimed:**
- **Quantifier on $n$ (`1902.10935v1` `con:v1` vs. Valiant 1992 / Riis 2007):** Valiant (1992) and Riis (2007) explicitly require *"for sufficiently large $n$"*. The restatement `con:v1` in `arXiv:1902.10935v1` omits this quantifier and is literally false for every $n \in \{1, 2, 3, 4, 5, 6\}$ (Section 7 exhibits explicit degree-$\le 3$ bipartite graphs for all $n \le 6$ that simultaneously compute *all* $n!$ permutations with $\le \lfloor n/2 \rfloor$ linear common bits).
- **Cyclic-shift clause (Valiant Conjecture $1'$ / second sentence of `1902.10935v1` `con:v1`):** Already **refuted** at $\varepsilon = 1/2$ for all odd $n \ge 5$ by Riis (2007, Lemma 5: $b(G_{n,3,r}, s) \le (n-3)/2 < n/2$), and extended to all even $n \ge 4$ in `notes/attempt-1.md` via $G_{n,3,0}$ ($m \le (n-2)/2 < n/2$). Lower bounds for cyclic shifts at smaller $\varepsilon \in [1/4, 1/2)$ and Valiant's Conjecture 2 ($O(n^{1+\epsilon})$ edges, general permutations) remain open and are not claimed here.

---

## 2. Notation and Formal Model

Let $\Gamma = (X, Y, E)$ be a bipartite graph with $|X| = |Y| = n \ge 1$, where $X = \{x_1, \dots, x_n\}$ and $Y = \{y_1, \dots, y_n\}$. For $y \in Y$, write $N_\Gamma(y) := \{x \in X : (x, y) \in E\}$ and $\deg_\Gamma(y) := |N_\Gamma(y)|$; similarly, for $x \in X$, write $N_\Gamma(x) := \{y \in Y : (x, y) \in E\}$ and $\deg_\Gamma(x) := |N_\Gamma(x)|$. Set $\Delta(X) := \max_{x \in X} \deg_\Gamma(x)$ and $\Delta(Y) := \max_{y \in Y} \deg_\Gamma(y)$. For any subset $S \subseteq Y$, write $N_\Gamma(S) := \bigcup_{y \in S} N_\Gamma(y) \subseteq X$.

Let $A$ be any finite alphabet of size $s := |A| \ge 2$, and fix a bijection (permutation) $\pi : Y \to X$.
- **Valiant common-symbol circuit / public-broadcast protocol:** A *public-broadcast protocol* realizing $\pi$ over $A$ with $w \in \mathbb{Z}_{\ge 1}$ messages consists of an encoding function $M : A^n \to \{1, \dots, w\}$ and decoding functions $g_y : \{1, \dots, w\} \times A^{\deg_\Gamma(y)} \to A$ (for each $y \in Y$) such that for every input assignment $x = (x_v)_{v \in X} \in A^n$ and every $y \in Y$,
  $$g_y\big(M(x),\, x|_{N_\Gamma(y)}\big) = x_{\pi(y)}.$$
  Here $x|_{N_\Gamma(y)}$ denotes the tuple of coordinates $(x_v)_{v \in N_\Gamma(y)}$ in a fixed order.
  - Any Valiant (1992) / AFKL (2019) circuit over $A$ with underlying bipartite topology $\Gamma$ and $m$ common nodes $f_1, \dots, f_m$ (even allowing arbitrary directed acyclic edges *among* $f_1, \dots, f_m$ and arbitrary gates over $A$) defines such a protocol with $M(x) = (f_1(x), \dots, f_m(x)) \in A^m$, hence $w = s^m$.
  - Identifying $X$ and $Y$ with $V := \{0, 1, \dots, n-1\}$ so that $G = (V, E_G)$ has $(i, j) \in E_G \iff (x_i, y_j) \in E$, the permuted digraph $G^\pi = (V, E^\pi)$ of Riis (2007, §8, p. 10) has directed edges
    $$E^\pi := \big\{(i, \pi(j)) : (i, j) \in E_G\big\},$$
    so player $v = \pi(j) \in V$ observes precisely $\{x_i : i \in N_\Gamma(y_j)\}$ and must recover $x_v = x_{\pi(j)}$. Hence the *information defect* $b(G^\pi, s)$ of Riis (2007, §6, p. 7) is precisely $\log_s(w_{\min})$, where $w_{\min}$ is the smallest $w$ for which a public-broadcast protocol realizing $\pi$ exists.
  - In Riis's *guessing game* $\mathrm{Game}(G^\pi, s)$ (§3–4, pp. 3–4), $(X_v)_{v \in V}$ are i.i.d. uniform on $A$, player $v$ outputs $h_v((X_u)_{(u,v) \in E^\pi}) \in A$, and the *guessing number* $k_{\mathrm{guess}}(G^\pi, s) \in [0, n]$ is defined by
    $$\max_{(h_v)_{v \in V}} \Pr\big[\forall v \in V,\; h_v\big((X_u)_{(u,v) \in E^\pi}\big) = X_v\big] = s^{-(n - k_{\mathrm{guess}}(G^\pi, s))}.$$

---

## 3. Core Structural Lemmas

### Lemma 1 (Strictly Upper Triangular Zero-Submatrix $\implies$ Lower Bound)

*Let $\Gamma = (X, Y, E)$ be a bipartite graph with $|X| = |Y| = n$. Suppose there exist an integer $k \in \{1, \dots, n\}$, $k$ pairwise distinct vertices $a_1, \dots, a_k \in X$, and $k$ pairwise distinct vertices $b_1, \dots, b_k \in Y$ such that*
$$(a_r, b_q) \notin E \qquad \text{for all } 1 \le q \le r \le k.$$
*Let $\pi : Y \to X$ be any bijection satisfying $\pi(b_r) = a_r$ for every $r \in \{1, \dots, k\}$ (extended arbitrarily as a bijection from $Y \setminus \{b_1, \dots, b_k\}$ onto $X \setminus \{a_1, \dots, a_k\}$). Then for every finite alphabet $A$ with $|A| = s \ge 2$:*
1. *The induced subdigraph $G^\pi[S]$ on $S := \{a_1, \dots, a_k\}$ is loop-free and acyclic (with topological order $a_1, \dots, a_k$), so $\mathrm{mas}(G^\pi) \ge k$.*
2. *Every public-broadcast protocol realizing $\pi$ over $A$ uses at least $w \ge s^k$ messages; hence $b(G^\pi, s) \ge k$, and every circuit over $A$ with topology $\Gamma$ and $m$ common nodes computing $\pi$ satisfies $m \ge k$.*
3. *The guessing number of $G^\pi$ over $A$ satisfies $k_{\mathrm{guess}}(G^\pi, s) \le n - k$.*

**Proof.**
**(1)** Under the identification of $X$ and $Y$ with $V$, for any $r, q \in \{1, \dots, k\}$ we have $(a_r, a_q) = (a_r, \pi(b_q)) \in E^\pi$ if and only if $(a_r, b_q) \in E$. By hypothesis, $(a_r, b_q) \notin E$ whenever $r \ge q$. Hence every arc $(a_r, a_q) \in E^\pi$ inside $S$ satisfies $r < q$. Therefore $G^\pi[S]$ has no self-loops and no directed cycles, with topological ordering $a_1, \dots, a_k$.

**(2)** Let $(M, (g_y)_{y \in Y})$ be any public-broadcast protocol realizing $\pi$ over $A$ with $w$ messages. Fix an arbitrary symbol $0 \in A$ and consider the subset of inputs
$$\mathcal{X}_0 := \big\{x \in A^n : x_v = 0 \text{ for all } v \in X \setminus \{a_1, \dots, a_k\}\big\}, \qquad |\mathcal{X}_0| = s^k.$$
We claim that $M|_{\mathcal{X}_0}$ is injective. Let $x, x' \in \mathcal{X}_0$ satisfy $M(x) = M(x')$. We prove $x_{a_q} = x'_{a_q}$ by strong induction on $q = 1, 2, \dots, k$. Fix $q \in \{1, \dots, k\}$ and assume $x_{a_r} = x'_{a_r}$ for all $1 \le r < q$. Consider any direct neighbor $v \in N_\Gamma(b_q)$:
- If $v \notin \{a_1, \dots, a_k\}$, then $x_v = 0 = x'_v$ because $x, x' \in \mathcal{X}_0$.
- If $v = a_r$ for some $r \in \{1, \dots, k\}$, then $(a_r, b_q) \in E$; since $(a_r, b_q) \notin E$ for all $r \ge q$, we must have $r < q$, so $x_v = x_{a_r} = x'_{a_r} = x'_v$ by the induction hypothesis.

Thus $x|_{N_\Gamma(b_q)} = x'|_{N_\Gamma(b_q)}$. Together with $M(x) = M(x')$ and correctness of the protocol at $b_q$, this yields
$$x_{a_q} = x_{\pi(b_q)} = g_{b_q}\big(M(x),\, x|_{N_\Gamma(b_q)}\big) = g_{b_q}\big(M(x'),\, x'|_{N_\Gamma(b_q)}\big) = x'_{\pi(b_q)} = x'_{a_q}.$$
By induction, $x_{a_q} = x'_{a_q}$ for all $q \in \{1, \dots, k\}$, and since $x_v = 0 = x'_v$ for all $v \notin S$, we conclude $x = x'$. Hence $M|_{\mathcal{X}_0}$ is injective, forcing $w \ge |\mathcal{X}_0| = s^k$, so $b(G^\pi, s) = \log_s(w_{\min}) \ge k$. For a circuit with $m$ common nodes over $A$, $w = s^m \ge s^k$ gives $m \ge k$.

**(3)** Let $(h_v)_{v \in V}$ be any deterministic guessing strategy for $\mathrm{Game}(G^\pi, s)$, and let $(X_v)_{v \in V}$ be i.i.d. uniform on $A$. Conditioning on any fixed assignment $\mathbf{z} = (z_v)_{v \in V \setminus S}$ to the vertices outside $S$, for every $q \in \{1, \dots, k\}$ all in-neighbors of $a_q$ in $G^\pi$ lie in $(V \setminus S) \cup \{a_1, \dots, a_{q-1}\}$ by (1). Hence the guess $h_{a_q}$ is a deterministic function of $\mathbf{z}$ and $(X_{a_1}, \dots, X_{a_{q-1}})$, and is therefore independent of $X_{a_q}$. By the chain rule of probability,
$$\Pr\big[\forall v \in V,\; h_v = X_v \mid X|_{V \setminus S} = \mathbf{z}\big] \le \Pr\big[\forall q \in \{1, \dots, k\},\; h_{a_q} = X_{a_q} \mid X|_{V \setminus S} = \mathbf{z}\big] = \prod_{q=1}^k \frac{1}{s} = s^{-k}.$$
Averaging over $\mathbf{z}$ gives $\Pr[\forall v \in V,\; h_v = X_v] \le s^{-k} = s^{-(n - (n-k))}$, whence $k_{\mathrm{guess}}(G^\pi, s) \le n - k$. $\square$

---

### Lemma 2 (Ordering–Excess Characterization)

*Let $\Gamma = (X, Y, E)$ be a bipartite graph with $|X| = |Y| = n$. Fix any ordering $b_1, b_2, \dots, b_n$ of $Y$, and for each $t \in \{1, \dots, n\}$ define*
$$U_t := \bigcup_{q=1}^t N_\Gamma(b_q) \subseteq X, \qquad M_{\mathrm{exc}} := \max\!\Big(-1,\; \max_{1 \le t \le n} (|U_t| - t)\Big).$$
*Set $k := n - 1 - M_{\mathrm{exc}}$. Then $k \in \{0, 1, \dots, n\}$, and if $k \ge 1$ there exist $k$ pairwise distinct vertices $a_1, \dots, a_k \in X$ such that $(a_r, b_q) \notin E$ for all $1 \le q \le r \le k$.*

**Proof.**
Since $|U_n| \le n$, for every $t \in \{1, \dots, n\}$ we have $|U_t| - t \le n - 1$, so $-1 \le M_{\mathrm{exc}} \le n - 1$ and $k = n - 1 - M_{\mathrm{exc}} \in \{0, 1, \dots, n\}$. Assume $k \ge 1$. We select $a_k, a_{k-1}, \dots, a_1 \in X$ sequentially in decreasing order of index: at step $r \in \{k, k-1, \dots, 1\}$, having already chosen pairwise distinct $a_{r+1}, \dots, a_k \in X$, pick any element
$$a_r \in X \setminus \big(U_r \cup \{a_{r+1}, \dots, a_k\}\big).$$
To see that this set is nonempty, observe that by definition of $M_{\mathrm{exc}}$, $|U_r| - r \le M_{\mathrm{exc}} = n - 1 - k$, so $|U_r| \le r + n - 1 - k$, and therefore
$$|X \setminus U_r| = n - |U_r| \ge k - r + 1.$$
Since $|\{a_{r+1}, \dots, a_k\}| = k - r$, we have $|X \setminus (U_r \cup \{a_{r+1}, \dots, a_k\})| \ge (k - r + 1) - (k - r) = 1$. Thus the reverse-greedy selection succeeds for all $r = k, \dots, 1$, producing pairwise distinct $a_1, \dots, a_k \in X$ with $a_r \notin U_r$ for every $r \in \{1, \dots, k\}$.

Finally, for any $1 \le q \le r \le k$, we have $N_\Gamma(b_q) \subseteq U_q \subseteq U_r$; since $a_r \notin U_r$, it follows that $a_r \notin N_\Gamma(b_q)$, i.e., $(a_r, b_q) \notin E$. $\square$

---

### Lemma 3 (Transpose Duality)

*If a bipartite graph $\Gamma = (X, Y, E)$ has a $k \times k$ strictly upper triangular zero-submatrix, then so does its transpose $\Gamma^T = (Y, X, E^T)$ (where $(y, x) \in E^T \iff (x, y) \in E$), and conversely.*

**Proof.**
Suppose $\Gamma^T$ has pairwise distinct $b'_1, \dots, b'_k \in Y$ and pairwise distinct $a'_1, \dots, a'_k \in X$ with $(b'_i, a'_j) \notin E^T$ (i.e., $(a'_j, b'_i) \notin E$) for all $1 \le j \le i \le k$. Define reversed sequences $a_r := a'_{k+1-r}$ and $b_r := b'_{k+1-r}$ for $r = 1, \dots, k$. For any $1 \le q \le r \le k$, letting $j := k + 1 - r$ and $i := k + 1 - q$, we have $1 \le j \le i \le k$, whence $(a_r, b_q) = (a'_j, b'_i) \notin E$. By symmetry of transpose, the converse holds identically. $\square$

---

## 4. Self-Contained Proof of McDiarmid's Inequality

To keep the proof entirely self-contained with zero unproved external theorems, we prove Hoeffding's Lemma and McDiarmid's Inequality directly for finite-valued random variables.

### Lemma 4 (Hoeffding's Lemma)

*Let $Z$ be a real-valued random variable on a finite probability space with $\mathbb{E}[Z] = 0$ and $a \le Z \le b$ surely, where $c := b - a \ge 0$. Then for every $s \in \mathbb{R}$,*
$$\mathbb{E}[e^{sZ}] \le \exp\!\left(\frac{s^2 c^2}{8}\right).$$

**Proof.**
Since $\mathbb{E}[Z] = 0$, we have $a \le 0 \le b$. If $c = 0$, then $Z = 0$ surely and both sides equal $1$. Assume $c > 0$. By convexity of $z \mapsto e^{sz}$ on $[a, b]$, every $z \in [a, b]$ satisfies
$$e^{sz} = \exp\!\left(\frac{b - z}{c}(sa) + \frac{z - a}{c}(sb)\right) \le \frac{b - z}{c} e^{sa} + \frac{z - a}{c} e^{sb}.$$
Taking expectations and substituting $\mathbb{E}[Z] = 0$ gives
$$\mathbb{E}[e^{sZ}] \le \frac{b}{c} e^{sa} - \frac{a}{c} e^{sb} = e^{sa}\big(1 - p + p e^{sc}\big),$$
where $p := -a / c \in [0, 1]$ (so $1 - p = b / c$). Put $u := sc$ and define $\varphi(u) := -pu + \ln(1 - p + p e^u)$, so that $\mathbb{E}[e^{sZ}] \le e^{\varphi(u)}$. Direct differentiation yields $\varphi(0) = 0$,
$$\varphi'(u) = -p + \frac{p e^u}{1 - p + p e^u} \quad (\text{hence } \varphi'(0) = 0),$$
and
$$\varphi''(u) = \frac{p e^u (1 - p)}{(1 - p + p e^u)^2} = q(1 - q) = \frac{1}{4} - \left(q - \frac{1}{2}\right)^2 \le \frac{1}{4},$$
where $q := \frac{p e^u}{1 - p + p e^u} \in [0, 1]$. By Taylor's theorem with Lagrange remainder, there exists $\xi$ between $0$ and $u$ such that
$$\varphi(u) = \varphi(0) + \varphi'(0) u + \frac{1}{2}\varphi''(\xi) u^2 \le \frac{u^2}{8} = \frac{s^2 c^2}{8}.$$
Exponentiating yields $\mathbb{E}[e^{sZ}] \le \exp(s^2 c^2 / 8)$. $\square$

### Lemma 5 (McDiarmid's Bounded-Differences Inequality)

*Let $R_1, \dots, R_m$ be independent random variables taking values in finite sets $\Omega_1, \dots, \Omega_m$, and let $f : \Omega_1 \times \cdots \times \Omega_m \to \mathbb{R}$ satisfy: for every $i \in \{1, \dots, m\}$, every $(r_1, \dots, r_m) \in \prod_{\ell=1}^m \Omega_\ell$, and every $r'_i \in \Omega_i$,*
$$\big|f(r_1, \dots, r_{i-1}, r_i, r_{i+1}, \dots, r_m) - f(r_1, \dots, r_{i-1}, r'_i, r_{i+1}, \dots, r_m)\big| \le c_i,$$
*where $c_i \ge 0$. Then for every real number $C' > 0$ with $\sum_{i=1}^m c_i^2 \le C'$ and every $t > 0$,*
$$\Pr\big[f(R_1, \dots, R_m) - \mathbb{E}[f(R_1, \dots, R_m)] \ge t\big] \le \exp\!\left(-\frac{2 t^2}{C'}\right).$$

**Proof.**
For each $i \in \{0, 1, \dots, m\}$ and prefix $\mathbf{r}_i = (r_1, \dots, r_i) \in \prod_{\ell=1}^i \Omega_\ell$, define
$$F_i(\mathbf{r}_i) := \mathbb{E}_{R_{i+1}, \dots, R_m}\big[f(r_1, \dots, r_i, R_{i+1}, \dots, R_m)\big],$$
so $F_0 = \mathbb{E}[f(R_1, \dots, R_m)]$ and $F_m(R_1, \dots, R_m) = f(R_1, \dots, R_m)$. Set $\Delta_i(r_1, \dots, r_i) := F_i(r_1, \dots, r_i) - F_{i-1}(r_1, \dots, r_{i-1})$ for $1 \le i \le m$, giving the telescoping identity $f(R_1, \dots, R_m) - \mathbb{E}[f(R_1, \dots, R_m)] = \sum_{i=1}^m \Delta_i(R_1, \dots, R_i)$.

Fix $i \in \{1, \dots, m\}$ and any prefix $\mathbf{r}_{i-1} \in \prod_{\ell=1}^{i-1} \Omega_\ell$, and consider the finite random variable $Z := \Delta_i(\mathbf{r}_{i-1}, R_i)$. By independence of $R_i$ from $(R_{i+1}, \dots, R_m)$, $\mathbb{E}[Z] = \mathbb{E}_{R_i}[F_i(\mathbf{r}_{i-1}, R_i)] - F_{i-1}(\mathbf{r}_{i-1}) = 0$. Moreover, for any $r, r' \in \Omega_i$,
$$\Delta_i(\mathbf{r}_{i-1}, r) - \Delta_i(\mathbf{r}_{i-1}, r') = \mathbb{E}_{R_{i+1}, \dots, R_m}\big[f(\mathbf{r}_{i-1}, r, R_{i+1}, \dots, R_m) - f(\mathbf{r}_{i-1}, r', R_{i+1}, \dots, R_m)\big] \le c_i,$$
so $\max_{r \in \Omega_i} \Delta_i(\mathbf{r}_{i-1}, r) - \min_{r' \in \Omega_i} \Delta_i(\mathbf{r}_{i-1}, r') \le c_i$. By Lemma 4, for every $s > 0$,
$$\mathbb{E}_{R_i}\big[e^{s \Delta_i(\mathbf{r}_{i-1}, R_i)}\big] \le \exp\!\left(\frac{s^2 c_i^2}{8}\right).$$
Using independence of $R_1, \dots, R_m$ inductively for $i = m, m-1, \dots, 1$, we obtain
$$\mathbb{E}\big[e^{s(f(R_1, \dots, R_m) - \mathbb{E}[f(R_1, \dots, R_m)])}\big] = \mathbb{E}_{R_1, \dots, R_{m-1}}\!\left[e^{s \sum_{i=1}^{m-1} \Delta_i} \cdot \mathbb{E}_{R_m}\big[e^{s \Delta_m(R_1, \dots, R_m)}\big]\right] \le \exp\!\left(\frac{s^2 \sum_{i=1}^m c_i^2}{8}\right) \le \exp\!\left(\frac{s^2 C'}{8}\right).$$
By Markov's inequality, for every $s > 0$,
$$\Pr\big[f(R) - \mathbb{E}[f(R)] \ge t\big] = \Pr\big[e^{s(f(R) - \mathbb{E}[f(R)])} \ge e^{st}\big] \le \exp\!\left(-st + \frac{s^2 C'}{8}\right).$$
Choosing $s := 4t / C' > 0$ yields $\exp(-2t^2 / C')$. $\square$

---

## 5. Master Probabilistic Lemma: Random $M$-Bucket Ordering with High-Degree Trimming

The following single master lemma unifies Theorems 1, 2, 3, and 4.

### Lemma 6 (Random $M$-Bucket Ordering Bound)

*Let $\Gamma = (X, Y, E)$ be a bipartite graph with $|X| = |Y| = n \ge 1$ and $|E| \le dn$ for a real number $d \ge 1$. Let $M \ge 2$ and $L \ge 1$ be integers, and let $\theta \in (0, 1)$ be a real target excess fraction. Define:*
- *Case (A) (bounded $Y$-degree): assume $\Delta(Y) \le d$, set $Y_{\mathrm{hi}} := \emptyset$, $Y_{\mathrm{lo}} := Y$, $q_{\max} := 0$, and $V_{\mathrm{var}} := d^2$.*
- *Case (B) (arbitrary degree): set $Y_{\mathrm{hi}} := \{y \in Y : \deg_\Gamma(y) > L\}$, $Y_{\mathrm{lo}} := Y \setminus Y_{\mathrm{hi}}$, $q_{\max} := \frac{d}{L+1}$, and $V_{\mathrm{var}} := 1 + dL$, assuming $q_{\max} < \theta$.*

*For each $j \in \{1, \dots, M\}$, define $p_j := j / M$,*
$$\mu_j := 1 - (1 - p_j)^d - \frac{j - 1}{M}(1 - q_{\max}), \qquad V_j := \begin{cases} V_{\mathrm{var}}, & 1 \le j \le M - 1, \\ 1, & j = M. \end{cases}$$
*If $\mu_j < \theta$ for every $j \in \{1, \dots, M\}$ and*
$$\sum_{j=1}^M \exp\!\left(-\frac{2(\theta - \mu_j)^2}{V_j}\,n\right) < 1, \tag{$\star$}$$
*then $\Gamma$ contains a $k \times k$ strictly upper triangular zero-submatrix with integer size*
$$k > (1 - \theta)\,n.$$

**Proof.**
First verify that $|Y_{\mathrm{hi}}| \le q_{\max} n$ and $|Y_{\mathrm{lo}}| \ge (1 - q_{\max}) n > 0$. In Case (A), $|Y_{\mathrm{hi}}| = 0 = q_{\max} n$ and $|Y_{\mathrm{lo}}| = n \ge 1$. In Case (B),
$$(L + 1)\,|Y_{\mathrm{hi}}| \le \sum_{y \in Y_{\mathrm{hi}}} \deg_\Gamma(y) \le |E| \le dn \implies |Y_{\mathrm{hi}}| \le \frac{d}{L+1}\,n = q_{\max} n < \theta n < n,$$
so $|Y_{\mathrm{lo}}| = n - |Y_{\mathrm{hi}}| \ge (1 - q_{\max})n > 0$.

Assign to each $y \in Y_{\mathrm{lo}}$ an independent uniformly random bucket label $r(y) \in \{1, \dots, M\}$. Form an ordering $b_1, b_2, \dots, b_n$ of $Y$ by placing all vertices of $Y_{\mathrm{lo}}$ first in non-decreasing order of $r(y)$ (breaking ties arbitrarily), followed by all vertices of $Y_{\mathrm{hi}}$ at the end in arbitrary order. For $j \in \{0, 1, \dots, M\}$, define
$$V_j^{\mathrm{set}} := \{y \in Y_{\mathrm{lo}} : r(y) \le j\}, \qquad W_j := N_\Gamma(V_j^{\mathrm{set}}) \subseteq X,$$
and for $j \in \{1, \dots, M\}$ define the random variable
$$D_j := |W_j| - |V_{j-1}^{\mathrm{set}}|.$$

**Step 1 (Deterministic Reduction from All Prefixes $t \in \{1, \dots, n\}$ to the $M$ Checkpoints).**
Let $U_t := \bigcup_{q=1}^t N_\Gamma(b_q)$ as in Lemma 2.
- If $1 \le t \le |Y_{\mathrm{lo}}|$, since $0 = |V_0^{\mathrm{set}}| < t \le |Y_{\mathrm{lo}}| = |V_M^{\mathrm{set}}|$, there is a unique index $j \in \{1, \dots, M\}$ with $|V_{j-1}^{\mathrm{set}}| < t \le |V_j^{\mathrm{set}}|$. Then $\{b_1, \dots, b_t\} \subseteq V_j^{\mathrm{set}}$, whence $U_t \subseteq W_j$, and $t \ge |V_{j-1}^{\mathrm{set}}| + 1$, giving
  $$|U_t| - t \le |W_j| - |V_{j-1}^{\mathrm{set}}| - 1 = D_j - 1.$$
- If $|Y_{\mathrm{lo}}| < t \le n$ (possible only in Case (B)), then $|U_t| \le |X| = n$ and $t \ge |Y_{\mathrm{lo}}| + 1 = n - |Y_{\mathrm{hi}}| + 1$, giving deterministically
  $$|U_t| - t \le |Y_{\mathrm{hi}}| - 1 \le q_{\max} n - 1 < \theta n - 1.$$

Consequently, on the event $\mathcal{E} := \{\forall j \in \{1, \dots, M\},\; D_j < \theta n\}$, every $t \in \{1, \dots, n\}$ satisfies $|U_t| - t < \theta n - 1$, and also $-1 < \theta n - 1$ (since $\theta n > 0$), so $M_{\mathrm{exc}} := \max(-1, \max_{1 \le t \le n}(|U_t| - t)) < \theta n - 1$. By Lemma 2, $k := n - 1 - M_{\mathrm{exc}} > (1 - \theta)n > 0$ (hence $k \ge 1$ since $k$ is an integer) and $\Gamma$ contains a $k \times k$ strictly upper triangular zero-submatrix. It therefore suffices to prove $\Pr[\mathcal{E}] > 0$.

**Step 2 (Upper Bound on $\mathbb{E}[D_j]$ via Convexity / Jensen's Inequality).**
Fix $j \in \{1, \dots, M\}$. Clearly $\mathbb{E}[|V_{j-1}^{\mathrm{set}}|] = \frac{j-1}{M}|Y_{\mathrm{lo}}| \ge \frac{j-1}{M}(1 - q_{\max})n$.
- If $j = M$, then $p_M = 1$, $1 - (1 - p_M)^d = 1$, and $|W_M| \le |X| = n$ deterministically, so $\mathbb{E}[|W_M|] \le n = n(1 - (1 - p_M)^d)$.
- If $1 \le j \le M - 1$, then $1 - p_j \in (0, 1)$. For each $x \in X$, let $\deg_{\mathrm{lo}}(x) := |N_\Gamma(x) \cap Y_{\mathrm{lo}}|$. Because the labels $r(y)$ are independent and uniform on $\{1, \dots, M\}$,
  $$\Pr[x \notin W_j] = \Pr\big[\forall y \in N_\Gamma(x) \cap Y_{\mathrm{lo}},\; r(y) > j\big] = (1 - p_j)^{\deg_{\mathrm{lo}}(x)}.$$
  The function $\psi(z) := (1 - p_j)^z$ is convex and strictly decreasing on $[0, \infty)$ (as $\psi'(z) = \ln(1 - p_j)(1 - p_j)^z < 0$ and $\psi''(z) = (\ln(1 - p_j))^2 (1 - p_j)^z > 0$). Letting $\bar{d}_{\mathrm{lo}} := \frac{1}{n}\sum_{x \in X} \deg_{\mathrm{lo}}(x) \le \frac{|E|}{n} \le d$, Jensen's inequality and monotonicity of $\psi$ give
  $$\frac{1}{n}\sum_{x \in X} (1 - p_j)^{\deg_{\mathrm{lo}}(x)} \ge (1 - p_j)^{\bar{d}_{\mathrm{lo}}} \ge (1 - p_j)^d.$$
  Hence $\mathbb{E}[|W_j|] = \sum_{x \in X} \big(1 - (1 - p_j)^{\deg_{\mathrm{lo}}(x)}\big) \le n\big(1 - (1 - p_j)^d\big)$.

Subtracting $\mathbb{E}[|V_{j-1}^{\mathrm{set}}|]$ gives, for every $j \in \{1, \dots, M\}$,
$$\mathbb{E}[D_j] \le n\left(1 - (1 - p_j)^d - \frac{j - 1}{M}(1 - q_{\max})\right) = \mu_j n.$$

**Step 3 (Exact Bounded Differences of $D_j$).**
Fix $j \in \{1, \dots, M\}$, fix $y \in Y_{\mathrm{lo}}$, and hold $(r(y'))_{y' \in Y_{\mathrm{lo}} \setminus \{y\}}$ arbitrary and fixed. Define
$$v_0 := \big|\{y' \in Y_{\mathrm{lo}} \setminus \{y\} : r(y') \le j - 1\}\big|, \qquad w_0 := \big|N_\Gamma(\{y' \in Y_{\mathrm{lo}} \setminus \{y\} : r(y') \le j\})\big|,$$
$$\delta := \big|N_\Gamma(y) \setminus N_\Gamma(\{y' \in Y_{\mathrm{lo}} \setminus \{y\} : r(y') \le j\})\big| \in \{0, 1, \dots, \deg_\Gamma(y)\}.$$
As $r(y)$ varies over $\{1, \dots, M\}$, the value of $D_j - (w_0 - v_0)$ depends on $r(y)$ in exactly three cases:
1. $r(y) \le j - 1$ (occurs iff $j \ge 2$): $y \in V_{j-1}^{\mathrm{set}} \subseteq V_j^{\mathrm{set}}$, so $D_j - (w_0 - v_0) = \delta - 1$.
2. $r(y) = j$: $y \in V_j^{\mathrm{set}} \setminus V_{j-1}^{\mathrm{set}}$, so $D_j - (w_0 - v_0) = \delta$.
3. $r(y) \ge j + 1$ (occurs iff $j \le M - 1$): $y \notin V_j^{\mathrm{set}}$, so $D_j - (w_0 - v_0) = 0$.

Inspecting the maximum minus minimum over all occurring cases (recall $M \ge 2$):
- If $j = 1$: cases (2) and (3) occur, giving values $\{0, \delta\}$ with range $\delta \le \deg_\Gamma(y) \le \max(1, \deg_\Gamma(y))$.
- If $2 \le j \le M - 1$: all three cases occur, giving values $\{\delta - 1, \delta, 0\}$. When $\delta = 0$, the values are $\{-1, 0, 0\}$, with range $1 = \max(1, \delta)$; when $\delta \ge 1$, the minimum is $0$ and the maximum is $\delta$, with range $\delta = \max(1, \delta)$. In both subcases the range is $\max(1, \delta) \le \max(1, \deg_\Gamma(y))$.
- If $j = M$: only cases (1) and (2) occur, giving values $\{\delta - 1, \delta\}$ with range $\delta - (\delta - 1) = 1$.

Thus $D_j$ has bounded differences $c_{j, y}$ with respect to $r(y)$ ($y \in Y_{\mathrm{lo}}$) satisfying:
- For $j = M$: $c_{M, y} = 1$, so $\sum_{y \in Y_{\mathrm{lo}}} c_{M, y}^2 = |Y_{\mathrm{lo}}| \le n = V_M n$.
- For $1 \le j \le M - 1$: $c_{j, y} \le \max(1, \deg_\Gamma(y))$.
  - In Case (A) ($\deg_\Gamma(y) \le d$ and $d \ge 1$): $\max(1, \deg_\Gamma(y)) \le d$, so $\sum_{y \in Y_{\mathrm{lo}}} c_{j, y}^2 \le d^2 n = V_j n$.
  - In Case (B) ($\deg_\Gamma(y) \le L$ for all $y \in Y_{\mathrm{lo}}$): every integer $z \in \{0, 1, \dots, L\}$ satisfies $\max(1, z)^2 \le 1 + Lz$ (at $z = 0$: $1 \le 1$; for $1 \le z \le L$: $z^2 \le Lz < 1 + Lz$). Summing over $y \in Y_{\mathrm{lo}}$ yields
    $$\sum_{y \in Y_{\mathrm{lo}}} c_{j, y}^2 \le \sum_{y \in Y_{\mathrm{lo}}} \big(1 + L \deg_\Gamma(y)\big) = |Y_{\mathrm{lo}}| + L \sum_{y \in Y_{\mathrm{lo}}} \deg_\Gamma(y) \le n + L \cdot dn = (1 + dL) n = V_j n.$$

**Step 4 (Concentration and Union Bound).**
For each $j \in \{1, \dots, M\}$, since $\mu_j < \theta$ and $\mathbb{E}[D_j] \le \mu_j n$, we have $t_j := \theta n - \mathbb{E}[D_j] \ge (\theta - \mu_j) n > 0$. Applying Lemma 5 with $C' := V_j n > 0$ gives
$$\Pr[D_j \ge \theta n] = \Pr\big[D_j - \mathbb{E}[D_j] \ge t_j\big] \le \exp\!\left(-\frac{2 t_j^2}{V_j n}\right) \le \exp\!\left(-\frac{2(\theta - \mu_j)^2}{V_j}\,n\right).$$
By the union bound and hypothesis $(\star)$,
$$\Pr[\neg \mathcal{E}] = \Pr\big[\exists j \in \{1, \dots, M\},\; D_j \ge \theta n\big] \le \sum_{j=1}^M \exp\!\left(-\frac{2(\theta - \mu_j)^2}{V_j}\,n\right) < 1.$$
Hence $\Pr[\mathcal{E}] > 0$, so there exists a realization of $(r(y))_{y \in Y_{\mathrm{lo}}}$ achieving $\mathcal{E}$, completing the proof. $\square$

---

### Lemma 7 (Exact Calculus Maximum of $f_d(p) = 1 - (1 - p)^d - p$)

*For every real number $d > 1$, the function $f_d(p) := 1 - (1 - p)^d - p$ on $[0, 1]$ attains its global maximum at $p^* := 1 - d^{-\frac{1}{d-1}} \in (0, 1)$, with maximum value*
$$\gamma_d := \max_{p \in [0, 1]} f_d(p) = f_d(p^*) = (d - 1)\,d^{-\frac{d}{d-1}}.$$
*In particular:*
- *$d = 3$: $\gamma_3 = \frac{2}{3\sqrt{3}} < \frac{77}{200} = 0.385$.*
- *$d = 4$: $\gamma_4 = \frac{3}{4 \cdot 4^{1/3}} < \frac{189}{400} = 0.4725$.*

**Proof.**
Differentiating on $[0, 1]$, $f_d'(p) = d(1 - p)^{d-1} - 1$ is strictly decreasing on $[0, 1]$, with $f_d'(0) = d - 1 > 0$, $f_d'(1) = -1 < 0$, and unique root $p^* = 1 - d^{-\frac{1}{d-1}} \in (0, 1)$. Thus $f_d$ achieves its unique global maximum on $[0, 1]$ at $p^*$, with
$$f_d(p^*) = 1 - \big(d^{-\frac{1}{d-1}}\big)^d - \big(1 - d^{-\frac{1}{d-1}}\big) = d^{-\frac{1}{d-1}} - d^{-\frac{d}{d-1}} = (d - 1)\,d^{-\frac{d}{d-1}}.$$
For $d = 3$: $\gamma_3^2 = \frac{4}{27}$, while $\left(\frac{77}{200}\right)^2 = \frac{5929}{40000}$; since $4 \times 40000 = 160000 < 160083 = 27 \times 5929$, we have $\gamma_3 < \frac{77}{200}$.
For $d = 4$: $\gamma_4^3 = \frac{27}{256} = \frac{6750000}{64000000} < \frac{6751269}{64000000} = \left(\frac{189}{400}\right)^3$, so $\gamma_4 < \frac{189}{400}$. $\square$

---

## 6. Proofs of the Main Theorems

Notice that in Lemma 6, the left-hand side of $(\star)$ is strictly decreasing in $n$; thus verifying $(\star)$ at a threshold $n_0$ immediately establishes $(\star)$ for all $n \ge n_0$. We also record the elementary rational lower bound on Euler's number:
$$e = \sum_{r=0}^\infty \frac{1}{r!} > 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} = \frac{65}{24}.$$
Direct integer arithmetic yields
$$\left(\frac{65}{24}\right)^4 = \frac{17850625}{331776} > 50 > 40, \qquad \left(\frac{65}{24}\right)^6 = \frac{75418890625}{191102976} > 200,$$
since $50 \times 331776 = 16588800 < 17850625$ and $200 \times 191102976 = 38220595200 < 75418890625$.

### Theorem 1 (Proof of Valiant 1992 Conjecture 1)

*Let $\Gamma = (X, Y, E)$ be any bipartite graph with $|X| = |Y| = n$ satisfying either $\Delta(Y) \le 3$ or $\Delta(X) \le 3$ (in particular, any bipartite graph with $\Delta(\Gamma) \le 3$, or any $n$-vertex digraph with all in-degrees $\le 3$ or all out-degrees $\le 3$). For every **$n \ge 1108$** (and via purely pen-and-paper arithmetic, for every **$n \ge 2223$**), there exists a permutation $\pi : Y \to X$ such that for every finite alphabet $A$ of size $s \ge 2$:*
$$\mathrm{mas}(G^\pi) \ge k > \frac{n}{2}, \qquad b(G^\pi, s) \ge k > \frac{n}{2}, \qquad k_{\mathrm{guess}}(G^\pi, s) \le n - k < \frac{n}{2}.$$
*In particular, no circuit over $A$ with topology $\Gamma$ and $m \le n/2$ common nodes computes $\pi$, unconditionally proving Valiant (1992) Conjecture 1.*

**Proof.**
By Lemma 3 (transpose duality), we may assume without loss of generality that $\Delta(Y) \le 3$; then also $|E| = \sum_{y \in Y} \deg_\Gamma(y) \le 3n$. Apply Lemma 6 in Case (A) with $d = 3$ and $\theta = \frac{1}{2}$.

*Pen-and-paper proof ($n \ge 2223$):* Choose $M = 40$. For every $j \in \{1, \dots, 40\}$, using Lemma 7 ($\gamma_3 < 0.385$),
$$\mu_j = 1 - (1 - p_j)^3 - \frac{j - 1}{40} = f_3(p_j) + \frac{1}{40} < \frac{77}{200} + \frac{1}{40} = \frac{41}{100},$$
so $\frac{1}{2} - \mu_j > \frac{9}{100}$. Moreover $V_j \le 9$ for all $j \in \{1, \dots, 40\}$. Hence for every $n \ge 2223$,
$$\frac{2(\frac{1}{2} - \mu_j)^2}{V_j}\,n > \frac{2}{9}\left(\frac{9}{100}\right)^2 \cdot 2223 = \frac{9}{5000} \cdot 2223 = \frac{20007}{5000} > 4.$$
Therefore the sum in $(\star)$ satisfies
$$\sum_{j=1}^{40} \exp\!\left(-\frac{2(\frac{1}{2} - \mu_j)^2}{V_j}\,n\right) < 40\,e^{-4} < 40\left(\frac{24}{65}\right)^4 = \frac{13271040}{17850625} < 1.$$
By Lemma 6, $\Gamma$ contains a $k \times k$ strictly upper triangular zero-submatrix with $k > n/2$; Lemma 1 then yields $\pi$ with $\mathrm{mas}(G^\pi) \ge k > n/2$, $b(G^\pi, s) \ge k > n/2$, and $k_{\mathrm{guess}}(G^\pi, s) \le n - k < n/2$ for every $s \ge 2$.

*Sharpened explicit threshold ($n \ge 1108$):* Choose $M = 51$ in Lemma 6 Case (A) with $d = 3$ and $\theta = \frac{1}{2}$. For each $j \in \{1, \dots, 51\}$, $\mu_j = 1 - (1 - \frac{j}{51})^3 - \frac{j-1}{51} \in \mathbb{Q}$ satisfies $\mu_j < \frac{1}{2}$ (its maximum occurs at $j = 22$, where $\mu_{22} = \frac{53641}{132651} < 0.40438 < \frac{1}{2}$). Evaluating the finite rational sum $(\star)$ at $n_0 = 1108$ using the exact upper bound $e^{-x} = (e^{-x/q})^q < \big(\sum_{r=0}^{25} \frac{(x/q)^r}{r!}\big)^{-q}$ for every $x > 0$ (verified in `verify.py` with zero floating-point arithmetic) gives
$$\sum_{j=1}^{51} \exp\!\left(-\frac{2(\frac{1}{2} - \mu_j)^2}{V_j} \cdot 1108\right) < \frac{999948}{10^6} < 1$$
(indeed, this holds even with the looser $V_{51} = 9$ in place of $V_{51} = 1$). By monotonicity in $n$, $(\star)$ holds for all $n \ge 1108$, and Lemmas 6 and 1 conclude the proof. $\square$

---

### Theorem 2 (Extension to Degree $4$)

*Let $\Gamma = (X, Y, E)$ be any bipartite graph with $|X| = |Y| = n$ satisfying either $\Delta(Y) \le 4$ or $\Delta(X) \le 4$. Then for every **$n \ge 41352$** (pen-and-paper **$n \ge 94815$**), there exists a permutation $\pi : Y \to X$ such that $\mathrm{mas}(G^\pi) \ge k > n/2$, $b(G^\pi, s) \ge k > n/2$, and $k_{\mathrm{guess}}(G^\pi, s) \le n - k < n/2$ for every alphabet size $s \ge 2$.*

**Proof.**
By Lemma 3, assume without loss of generality that $\Delta(Y) \le 4$ (hence $|E| \le 4n$), and apply Lemma 6 in Case (A) with $d = 4$ and $\theta = \frac{1}{2}$.

*Pen-and-paper proof ($n \ge 94815$):* Choose $M = 200$. By Lemma 7 ($\gamma_4 < \frac{189}{400} = 0.4725$), for every $j \in \{1, \dots, 200\}$,
$$\mu_j = f_4(p_j) + \frac{1}{200} < \frac{189}{400} + \frac{2}{400} = \frac{191}{400} \implies \frac{1}{2} - \mu_j > \frac{9}{400}.$$
Since $V_j \le 16$, for every $n \ge 94815$,
$$\frac{2(\frac{1}{2} - \mu_j)^2}{V_j}\,n > \frac{2}{16}\left(\frac{9}{400}\right)^2 \cdot 94815 = \frac{81 \times 94815}{1280000} = \frac{7680015}{1280000} > 6.$$
Therefore the sum in $(\star)$ is strictly less than $200\,e^{-6} < 200\left(\frac{24}{65}\right)^6 < 1$.

*Sharpened explicit threshold ($n \ge 41352$):* Choosing $M = 262$ and $n_0 = 41352$, exact rational verification of $(\star)$ in `verify.py` gives $\sum_{j=1}^{262} \exp\!\big(-\frac{2(1/2 - \mu_j)^2}{V_j}\cdot 41352\big) < \frac{999988}{10^6} < 1$. Lemmas 6 and 1 complete the proof. $\square$

---

### Theorem 3 (Arbitrary-Degree Sparse Bipartite Graphs with $|E| \le 3n$ or $|E| \le 4n$)

*Let $\Gamma = (X, Y, E)$ be **any** bipartite graph on $|X| = |Y| = n$ (with no maximum-degree restriction on either $X$ or $Y$). Then:*
1. *If $|E| \le 3n$ and **$n \ge 29061$** (pen-and-paper **$n \ge 590000$**), there exists $\pi : Y \to X$ with $\mathrm{mas}(G^\pi) \ge k > n/2$, $b(G^\pi, s) \ge k > n/2$, and $k_{\mathrm{guess}}(G^\pi, s) \le n - k < n/2$ for every $s \ge 2$.*
2. *If $|E| \le 4n$ and **$n \ge 3972645$**, the same conclusion holds.*

**Proof.**
Apply Lemma 6 in Case (B) with $\theta = \frac{1}{2}$.

**(1) Pen-and-paper proof ($|E| \le 3n$, $n \ge 590000$):** Choose $d = 3$, $L = 39$, and $M = 50$. Then $q_{\max} = \frac{3}{40} < \frac{1}{2}$ and $V_{\mathrm{var}} = 1 + 3 \cdot 39 = 118$. For every $j \in \{1, \dots, 50\}$, using Lemma 7 ($\gamma_3 < \frac{77}{200}$) and $\frac{j-1}{50} < 1$,
$$\mu_j = f_3(p_j) + \frac{1}{50} + \frac{j-1}{50}\cdot\frac{3}{40} < \frac{77}{200} + \frac{4}{200} + \frac{15}{200} = \frac{96}{200} = \frac{48}{100},$$
so $\frac{1}{2} - \mu_j > \frac{1}{50}$. Since $V_j \le 118$, for every $n \ge 590000$,
$$\frac{2(\frac{1}{2} - \mu_j)^2}{V_j}\,n > \frac{2}{118}\left(\frac{1}{50}\right)^2 \cdot 590000 = \frac{2 \times 590000}{295000} = 4,$$
whence the sum in $(\star)$ is strictly less than $50\,e^{-4} < 50\left(\frac{24}{65}\right)^4 = \frac{16588800}{17850625} < 1$.

**(1) Sharpened threshold ($n \ge 29061$):** Choose $d = 3$, $L = 35$, and $M = 70$ (so $q_{\max} = \frac{3}{36} = \frac{1}{12} < \frac{1}{2}$ and $V_{\mathrm{var}} = 106$). Exact rational verification of $(\star)$ in `verify.py` at $n_0 = 29061$ gives $\sum_{j=1}^{70} \exp\!\big(-\frac{2(1/2-\mu_j)^2}{V_j}\cdot 29061\big) < \frac{999925}{10^6} < 1$.

**(2) $|E| \le 4n$ ($n \ge 3972645$):** Choose $d = 4$, $L = 160$, and $M = 380$ (so $q_{\max} = \frac{4}{161} < \frac{1}{2}$ and $V_{\mathrm{var}} = 641$). Exact rational verification of $(\star)$ in `verify.py` at $n_0 = 3972645$ yields $< 1$.

In all cases, Lemmas 6 and 1 conclude the proof. $\square$

---

### Theorem 4 (General Asymptotic Theorem for Arbitrary Average Degree $d \ge 2$)

*For every integer $d \ge 2$, let $\alpha_d := 1 - \gamma_d = 1 - (d - 1)\,d^{-\frac{d}{d-1}} \in (0, 1)$. For every $\delta \in (0, \alpha_d)$, set $M := \lceil 4 / \delta \rceil$ and $L := \lceil 4d / \delta \rceil$. Then for every integer*
$$n > \frac{2(1 + dL)}{\delta^2}\,\ln M$$
*and every bipartite graph $\Gamma = (X, Y, E)$ with $|X| = |Y| = n$ and $|E| \le dn$ (with no maximum-degree restriction), there exists a permutation $\pi : Y \to X$ such that for every finite alphabet size $s \ge 2$,*
$$\mathrm{mas}(G^\pi) \ge k > (\alpha_d - \delta)\,n, \qquad b(G^\pi, s) \ge k > (\alpha_d - \delta)\,n, \qquad k_{\mathrm{guess}}(G^\pi, s) < (1 - \alpha_d + \delta)\,n.$$

**Proof.**
Since $\delta \in (0, \alpha_d)$ and $\alpha_d < 1$, we have $M = \lceil 4/\delta \rceil \ge 5 \ge 2$ and $L = \lceil 4d/\delta \rceil \ge 1$. Set $\theta := \gamma_d + \delta = 1 - (\alpha_d - \delta) \in (0, 1)$. Observe that
$$q_{\max} = \frac{d}{L + 1} < \frac{d}{4d/\delta} = \frac{\delta}{4} < \gamma_d + \delta = \theta,$$
and $\frac{1}{M} \le \frac{\delta}{4}$. By Lemma 7, for every $j \in \{1, \dots, M\}$,
$$\mu_j = f_d(p_j) + \frac{1}{M} + \frac{j - 1}{M}\,q_{\max} \le \gamma_d + \frac{1}{M} + q_{\max} < \gamma_d + \frac{\delta}{4} + \frac{\delta}{4} = \gamma_d + \frac{\delta}{2},$$
so $\theta - \mu_j > \frac{\delta}{2} > 0$. Since $V_j \le 1 + dL$ for all $j \in \{1, \dots, M\}$, every $n > \frac{2(1 + dL)}{\delta^2}\ln M$ satisfies
$$\sum_{j=1}^M \exp\!\left(-\frac{2(\theta - \mu_j)^2}{V_j}\,n\right) < M \exp\!\left(-\frac{2(\delta/2)^2}{1 + dL}\,n\right) = M \exp\!\left(-\frac{\delta^2 n}{2(1 + dL)}\right) < 1.$$
Applying Lemma 6 Case (B) yields a $k \times k$ strictly upper triangular zero-submatrix with $k > (1 - \theta)n = (\alpha_d - \delta)n$, and Lemma 1 concludes the proof. $\square$

*(Remark on values of $\alpha_d$: $\alpha_2 = \frac{3}{4} = 0.75$, $\alpha_3 = 1 - \frac{2}{3\sqrt{3}} \approx 0.615100$, $\alpha_4 = 1 - \frac{3}{4 \cdot 4^{1/3}} \approx 0.527530$, and for large $d$, $d^{-\frac{1}{d-1}} = 1 - \frac{\ln d}{d-1} + O(\frac{\ln^2 d}{d^2})$ yields $\alpha_d = \frac{\ln d + 1}{d} - O(\frac{\ln^2 d}{d^2})$.)*

---

## 7. Small-$n$ Necessity of the "Sufficiently Large $n$" Quantifier

Valiant (1992) and Riis (2007, pp. 9–10) explicitly state Conjecture 1 *"for sufficiently large $n$"*. To clarify why the unquantified wording of `arXiv:1902.10935v1` (`con:v1`) cannot hold for all $n \ge 1$, we record explicit bipartite graphs $\Gamma$ of maximum degree $\le 3$ for every $n \in \{1, 2, 3, 4, 5, 6\}$ that realize **all $n!$ permutations simultaneously** using $m \le \lfloor n/2 \rfloor$ common bits over $\mathbb{F}_2$:

| $n$ | $\lfloor n/2 \rfloor$ | Graph $\Gamma$ ($\Delta(\Gamma) \le 3$) | Universal linear common bits $f_1, \dots, f_m$ | Recovery at every output $y_i$ |
|---:|---:|---|---|---|
| $1$ | $0$ | $K_{1,1}$ ($\deg = 1$) | none ($m=0$) | $y_1$ directly sees $x_1$ |
| $2$ | $1$ | $K_{2,2}$ ($\deg = 2$) | none ($m=0$) | every $y_i$ directly sees all of $X$ |
| $3$ | $1$ | $K_{3,3}$ ($\deg = 3$) | none ($m=0$) | every $y_i$ directly sees all of $X$ |
| $4$ | $2$ | $K_{4,4} - M$ ($\deg = 3$) | $m=1$: $f_1 = x_1 \oplus x_2 \oplus x_3 \oplus x_4$ | each $y_i$ misses $1$ bit, recovered by XORing $f_1$ with its $3$ neighbors |
| $5$ | $2$ | $N_\Gamma(y_i) = X \setminus \{x_i, x_{i+1 \bmod 5}\}$ ($\deg = 3$, indices in $\{0..4\}$) | $m=2$: $f_1 = x_0 \oplus x_2 \oplus x_4$, $f_2 = x_1 \oplus x_3 \oplus x_4$ | the missing pair $\{x_i, x_{i+1 \bmod 5}\}$ has linearly independent columns in $\mathbb{F}_2^2$ (a proper 3-coloring of $C_5$ by $\{(1,0),(0,1),(1,0),(0,1),(1,1)\}$), so every $y_i$ recovers all $5$ inputs |
| $6$ | $3$ | $K_{3,3} \sqcup K_{3,3}$ ($\deg = 3$) | $m=3$: $f_1 = x_1 \oplus x_4$, $f_2 = x_2 \oplus x_5$, $f_3 = x_3 \oplus x_6$ | each $y_i$ sees one $3$-block directly and XORs with $(f_1, f_2, f_3)$ to recover the other $3$-block |

*(Remark on $n = 7$: the 3-regular Heawood graph $H_{14}$ on $7 + 7$ vertices — the point–line incidence graph of the Fano plane — has every two outputs sharing exactly one neighbor, so no $4 \times 4$ strictly upper triangular zero-submatrix exists; thus the triangular-submatrix method alone cannot lower the threshold below $n = 8$, leaving the exact minimal threshold $n_{\min} \in [7, 1108]$ for Valiant's Conjecture 1 as a minor finite question.)*

---

## 8. Companion Verification Script

The standalone exact-arithmetic script `verify.py` (strictly integer and `fractions.Fraction` arithmetic, zero floating-point operations) independently verifies:
1. All pen-and-paper rational inequalities (Lemma 7 bounds on $\gamma_3, \gamma_4$, rational bounds on $e^4, e^6$, and thresholds $n_0 = 2223, 94815, 590000$).
2. Exact rational Taylor-series upper bounds verifying $(\star)$ for all sharpened thresholds: Theorem 1 ($d = 3, M = 51, n_0 = 1108$, both with $V_{51}=1$ and $V_{51}=9$), Theorem 2 ($d = 4, M = 262, n_0 = 41352$), and Theorem 3 ($|E| \le 3n$: $L = 35, M = 70, n_0 = 29061$; $|E| \le 4n$: $L = 160, M = 380, n_0 = 3972645$).
3. Exhaustive verification of the bounded-difference case analysis in Lemma 6 Step 3 across all $d \in \{1, 2, 3, 4\}$, $M \in \{2, 3, 5\}$, $j \in \{1, \dots, M\}$, $\delta \in \{0, \dots, d\}$, and all pairs $(r_1, r_2) \in \{1, \dots, M\}^2$, plus exact verification of $\max(1, z)^2 \le 1 + Lz$ for $0 \le z \le L \le 200$.
4. End-to-end exact verification of Lemmas 1, 2, and 3:
   - Exhaustive truth-table injectivity check over all $2^k$ restricted inputs (confirming $2^k$ distinct signatures and unique step-by-step decoding) on small 3-regular and irregular graphs ($n = 8, 9, 10$);
   - Direct construction and topological-order verification of $k > n/2$ loop-free acyclic subdigraphs $G^\pi[S]$ on diverse graphs at $n = 1200$ (random 3-regular, disjoint $K_{3,3}$, disjoint $Q_3$, one-sided $\Delta(Y) \le 3$ with unbounded $\Delta(X)$, and arbitrary-degree $|E| \le 3n$ with hub vertices of degree $100$);
   - Verification of transpose duality (Lemma 3) on asymmetric graphs.
5. Exhaustive verification over all $2^n$ Boolean inputs of the universal $\le \lfloor n/2 \rfloor$-bit linear codes for $n \in \{1, 2, 3, 4, 5, 6\}$ in Section 7, and exhaustive verification that the $n = 7$ Heawood graph has maximum strictly upper triangular zero-submatrix size $k = 3$ and that the 7-vertex Paley tournament $T_7$ refutes Riis's Statement $S_2$ ($k_{\mathrm{guess}}(T_7, 2) = 4 > 7/2$).
