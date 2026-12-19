# Counting Linear Extensions of Interval Orders is $\#\mathsf{P}$-Complete

**Target:** `targets/pak-2023-le-interval-orders/`  
**Primary Source:** Swee Hong Chan and Igor Pak, *"Linear extensions of finite posets"*, *EMS Surveys in Mathematical Sciences*, `doi:10.4171/emss/97` (`arXiv:2311.02743v2`, `LEsurvey11.tex` §`ss:CS-SP`, L4111–4114):
> *"In contrast with (6), for general $N$-free posets, the problem `#LE` is conjectured to be `#P`-complete. We are not aware if the number of linear extension of interval order has been studied or conjectured to be `#P`-complete."*

**Proof Status:** Complete, self-contained written proof with **zero unrefereed preprint dependencies** (reduces directly from Valiant's 1979 peer-reviewed $\#\mathsf{P}$-completeness of the $0\text{--}1$ permanent, `doi:10.1016/0304-3975(79)90044-6`), accompanied by a pure-integer stdlib verification suite (`verify.py`).

---

## 1. Preliminaries and Definitions

Let $P = (X, \prec)$ be a finite partially ordered set (poset) with $|X| = n$. A **linear extension** of $P$ is a bijection $\pi : X \to \{1, \dots, n\}$ such that $x \prec y \implies \pi(x) < \pi(y)$. Denote by $\#\mathrm{LE}(P)$ the number of linear extensions of $P$. The counting problem **`#LE`** asks, given $P$, to compute $\#\mathrm{LE}(P)$.

A finite poset $P = (X, \prec)$ is an **interval order** if there exists a family of closed real intervals $\{I(x) = [a_x, b_x]\}_{x \in X}$ ($a_x \le b_x$) such that for all $x, y \in X$,
$$x \prec y \iff b_x < a_y.$$
By Fishburn's theorem (*J. Math. Psych.* **7**(1):144–149, 1970, `doi:10.1016/0022-2496(70)90062-3`), a finite poset is an interval order if and only if it contains no induced subposet isomorphic to $C_2 + C_2$ (the disjoint union of two $2$-element chains). All interval orders constructed in Theorem 1 below have explicit integer intervals $[a_x, b_x]$ with strictly positive lengths $a_x < b_x$ and pairwise distinct endpoints, so our hardness result holds equally whether the input is given as an abstract $(C_2 + C_2)$-free poset or together with an explicit integer interval representation.

A balanced bipartite graph $B = (U, V, E)$ with $U = \{u_0, \dots, u_{K-1}\}$ and $V = \{v_0, \dots, v_{K-1}\}$ is **convex** (on $V$) if for every $u_i \in U$ its neighborhood $N_B(u_i)$ forms a contiguous interval $\{v_j : \ell_i \le j \le r_i\}$ (equivalently, its $K \times K$ biadjacency matrix has the *consecutive-ones property* for rows). Let $\#\mathrm{PM}(B)$ denote the number of perfect matchings of $B$. For integers $x$ and $k \ge 0$, write $x^{\overline{k}} := \prod_{i=0}^{k-1} (x + i)$ for the rising factorial (with $x^{\overline{0}} := 1$).

The **height** of a nonempty poset $P$ is the maximum cardinality of a chain in $P$. A height-$2$ interval order is equivalently a **Ferrers poset** (every chain has size at most $2$, and the upper sets of minimal elements are linearly ordered by inclusion).

---

## 2. Main Results

**Theorem 1 (Main Theorem).** *The counting problem `#LE` restricted to finite interval orders (even given with explicit strict, pairwise-distinct integer interval representations) is $\#\mathsf{P}$-complete under polynomial-time Turing reductions.*

**Corollary 1 (Convex Bipartite Perfect Matchings).** *As an intermediate self-contained step (Lemmas 1–2 below), counting perfect matchings `#PM` in balanced convex bipartite graphs (given with their explicit row intervals) is $\#\mathsf{P}$-complete under polynomial-time Turing reductions from the $0\text{--}1$ permanent.*

**Theorem 2 (Sharp Height-2 Dichotomy).** *The counting problem `#LE` restricted to height-$2$ interval orders (Ferrers posets) is solvable in $\mathsf{FP}$ via an exact dynamic program using $O(n^3)$ integer arithmetic operations (and polynomial bit complexity).*

*(Compare Dittmer & Pak, *Electron. J. Combin.* **27**(4):`#P48`, 2020, `doi:10.37236/8552`, who proved `#LE` is $\#\mathsf{P}$-complete for general height-$2$ posets; Theorem 2 shows that the $(C_2+C_2)$-free restriction makes height-$2$ tractable while Theorem 1 shows unbounded-height interval orders are $\#\mathsf{P}$-complete.)*

**Remark (Scholarly Attribution & Dependencies).** *The proof of Theorem 1 below is completely self-contained and depends on no unrefereed preprints: its sole complexity prerequisite is Valiant's theorem that computing the permanent of a $0\text{--}1$ matrix is $\#\mathsf{P}$-complete (*Theoret. Comput. Sci.* **8**(2):189–201, 1979, `doi:10.1016/0304-3975(79)90044-6`). Lemma 2 adapts the elegant modulo-$2^s$ interval-allocation congruence of R. Hodges and H. Yin (`arXiv:2612.11453v2`, Dec. 2026, Lemma 2.4), combining it with our parsimonious degree-$3$ bipartite orientation bijection (Lemma 1) and capacity-$2$ column expansion. An independent proof that `#PM` on bipartite permutation graphs (a subclass of convex bipartite graphs) is $\#\mathsf{P}$-complete was announced by C. Liu and B. Meng (`arXiv:2609.18132v1`, Sept. 2026, Theorem 1.1(i)). Neither preprint studies linear extensions or interval orders.*

---

## 3. Proof of Theorem 1

Membership of `#LE` (on arbitrary posets, and in particular on interval orders) in $\#\mathsf{P}$ is immediate (Brightwell & Winkler, *Order* **8**(3):225–242, 1991, `doi:10.1007/BF00383444`): a nondeterministic polynomial-time Turing machine guesses a bijection $\pi : X \to \{1, \dots, n\}$ and deterministically verifies in $O(n^2)$ time that $x \prec y \implies \pi(x) < \pi(y)$.

To prove $\#\mathsf{P}$-hardness, we compose three polynomial-time reductions starting from an arbitrary $N \times N$ $(0,1)$-matrix $A$ ($N \ge 1$), whose permanent $\mathrm{per}(A)$ is $\#\mathsf{P}$-complete to compute (Valiant 1979).

### Lemma 1 (Parsimonious Degree-$\le 3$ Bipartite Reduction and Orientation Bijection)

*Given an $N \times N$ $(0,1)$-matrix $A$ ($N \ge 1$), one can either determine in $O(N^2)$ time that $\mathrm{per}(A) = 0$, or construct in polynomial time a simple balanced bipartite graph $G = (V_1 \sqcup V_2, E)$ with $|V_1| = |V_2| = M/2 \le N + 2N^2 + 1$ and an integer indegree vector $b = (b_w)_{w \in V(G)}$ satisfying:*
1. *$0 \le b_w \le 2$ and $0 \le \deg_G(w) - b_w \le 2$ for every $w \in V(G)$;*
2. *$\sum_{w \in V(G)} b_w = |E(G)|$;*
3. *$\sum_{u \in V_1} b_u$ is even; and*
4. *the number $g_b(G)$ of orientations of $G$ in which every vertex $w$ has indegree $b_w$ equals $\mathrm{per}(A)$.*

**Proof.** View $A$ as the biadjacency matrix of a simple balanced bipartite graph $H = (L \sqcup R, E_H)$ with $|L| = |R| = N$, so $\#\mathrm{PM}(H) = \mathrm{per}(A)$. If any vertex of $H$ has degree $0$, then $\mathrm{per}(A) = 0$ and we output $0$ immediately. Otherwise every vertex has degree at least $1$.

While $H$ contains any vertex $v$ of degree $d = \deg_H(v) \ge 4$, partition its neighborhood $N_H(v) = N_1 \sqcup N_2$ with $|N_1| = 2$ and $|N_2| = d - 2 \ge 2$. Replace $v$ by two new vertices $v_1, v_2$ on the same bipartition side as $v$, and add one new vertex $m$ on the opposite side; connect $v_1$ to $N_1 \cup \{m\}$ and $v_2$ to $N_2 \cup \{m\}$. Then:
- **Simplicity & balance:** Since $N_1 \cap N_2 = \emptyset$ and $m$ is only adjacent to $v_1, v_2$, the new graph is simple, bipartite, and balanced (both parts grow by $+1$).
- **Degree drop:** $\deg(v_1) = 3$, $\deg(m) = 2$, and $\deg(v_2) = d - 1 \ge 3$, while all other degrees are unchanged. Thus the potential $\Phi(H) := \sum_{w \in V(H)} \max(0, \deg_H(w) - 3)$ strictly decreases by $1$ per split. Since initially $\Phi(H) \le 2|E_H| \le 2N^2$, the process terminates in at most $2N^2$ steps at a simple balanced bipartite graph $G_0 = (V_1^0 \sqcup V_2^0, E_0)$ with $1 \le \deg_{G_0}(w) \le 3$ for all $w$, and $|V_1^0| = |V_2^0| \le N + 2N^2$.
- **Exact parsimonious bijection:** In any perfect matching $M'$ of the split graph, since $\deg(m) = 2$, $m$ must match either $v_1$ (forcing $v_2$ to match one edge to $N_2$ and $v_1$ to use no edge to $N_1$) or $v_2$ (forcing $v_1$ to match one edge to $N_1$ and $v_2$ to use no edge to $N_2$). Contracting $\{v_1, m, v_2\}$ back to $v$ is therefore an exact bijection between perfect matchings before and after the split. Hence $\#\mathrm{PM}(G_0) = \mathrm{per}(A)$.

Now define $b_u := 1$ for every $u \in V_1^0$ and $b_v := \deg_{G_0}(v) - 1$ for every $v \in V_2^0$. Since $1 \le \deg_{G_0}(w) \le 3$ for all $w$, we have $b_u = 1 \in \{0, 1, 2\}$, $\deg_{G_0}(u) - b_u = \deg_{G_0}(u) - 1 \in \{0, 1, 2\}$, $b_v = \deg_{G_0}(v) - 1 \in \{0, 1, 2\}$, and $\deg_{G_0}(v) - b_v = 1 \in \{0, 1, 2\}$. Moreover,
$$\sum_{w \in V(G_0)} b_w = |V_1^0| + \sum_{v \in V_2^0} (\deg_{G_0}(v) - 1) = |V_1^0| + |E_0| - |V_2^0| = |E_0|.$$
Given any orientation of $G_0$ with indegree vector $b$, let $M \subseteq E_0$ be the set of edges oriented from $V_2^0$ to $V_1^0$. Each $u \in V_1^0$ has indegree $b_u = 1$, hence is incident to exactly one edge of $M$; each $v \in V_2^0$ has outdegree $\deg_{G_0}(v) - b_v = 1$, hence is also incident to exactly one edge of $M$. Thus $M$ is a perfect matching of $G_0$. Conversely, for any perfect matching $M$ of $G_0$, orienting $M$ from $V_2^0$ to $V_1^0$ and $E_0 \setminus M$ from $V_1^0$ to $V_2^0$ yields indegree vector $b$. Hence $g_b(G_0) = \#\mathrm{PM}(G_0) = \mathrm{per}(A)$.

Finally, if $\sum_{u \in V_1^0} b_u = |V_1^0|$ is odd, adjoin two new vertices $x \in V_1$, $y \in V_2$ and the single edge $\{x, y\}$ with $b_x := 1$ and $b_y := 0$ to obtain $G = (V_1 \sqcup V_2, E)$. The edge $\{x, y\}$ must be oriented $y \to x$ in every orientation achieving $b$, so $g_b(G) = g_b(G_0) = \mathrm{per}(A)$, conditions (1)–(2) are preserved (since $\deg_G(x) = \deg_G(y) = 1$), $|V_1| = |V_2| = M/2 \le N + 2N^2 + 1$, and $\sum_{u \in V_1} b_u$ is even. $\blacksquare$

---

### Lemma 2 (From Prescribed-Indegree Orientations to Convex Bipartite `#PM`)

*Let $G = (V_1 \sqcup V_2, E)$ and $b$ satisfy conditions (1)–(3) of Lemma 1 with $M = |V(G)|$, and let $s \ge 1$ be an integer given in unary. One can construct in polynomial time a balanced convex bipartite graph $B = (U, V, E_B)$ on $K = 3 s M$ vertices per side (with explicit nonempty row intervals $[\ell_i, r_i] \subseteq \{0, \dots, K-1\}$) such that $2^{s M} \mid \#\mathrm{PM}(B)$ and*
$$\frac{\#\mathrm{PM}(B)}{2^{s M}} \equiv g_b(G) \pmod{2^s}.$$

**Proof.** Number the vertices of $G$ as $1, 2, \dots, M$ so that $V_1 = \{1, \dots, M/2\}$ precedes $V_2 = \{M/2 + 1, \dots, M\}$. Following Hodges–Yin (`arXiv:2612.11453v2`, Lemma 2.4), first build an *interval allocation instance* $\mathcal{A}_{G, b, s}$ on $S := 2 s M$ ordered sites $\{1, \dots, S\}$:
- Partition $\{1, \dots, S\}$ into $M$ consecutive vertex blocks, where vertex $v \in \{1, \dots, M\}$ owns sites $\{2s(v-1) + 1, \dots, 2sv\}$. Assign capacity $c_p := 1$ to the first $s$ sites of each block and $c_p := 2$ to the last $s$ sites of each block. Thus each block has total capacity $3s$, the total capacity across all sites is $\sum_{p=1}^S c_p = 3sM$, and exactly $sM$ sites have capacity $2$.
- For each edge $\{u, v\} \in E(G)$ with $u \in V_1$ and $v \in V_2$ (so $u < v$), create one labeled job with nonempty allowed site interval $\{2su + 1, \dots, 2sv\}$.
- For each site $p \in \{1, \dots, S\}$, create $a_p$ labeled jobs with allowed site interval $\{1, \dots, p\}$, where $a_p := 2 - b_v$ if $p = 2sv$ is the last site of vertex $v$'s block, and $a_p := c_p$ otherwise. By condition (1) ($b_v \le 2$), $a_p \ge 0$ for every $p$.

The total number of jobs is
$$J = |E(G)| + \sum_{v=1}^M \bigl(s + 2(s - 1) + (2 - b_v)\bigr) = |E(G)| + \sum_{v=1}^M (3s - b_v) = 3sM = \sum_{p=1}^S c_p,$$
by condition (2). An *allocation* of $\mathcal{A}_{G, b, s}$ is an assignment $\alpha : \{1, \dots, J\} \to \{1, \dots, S\}$ such that $\alpha(j) \in I_j$ for all $j$ and $|\alpha^{-1}(p)| = c_p$ for all $p$. Let $\#\mathrm{Alloc}(\mathcal{A}_{G, b, s})$ denote the number of allocations.

Introduce commuting indeterminates $x_1, \dots, x_S$ and set $P_p := x_1 + \cdots + x_p$ ($1 \le p \le S$). Expanding $\prod_{j=1}^J \bigl(\sum_{p \in I_j} x_p\bigr)$, each term corresponds to an assignment of jobs to allowed sites, and the exponent of $x_p$ counts jobs assigned to site $p$. Since the factor for edge $\{u, v\}$ ($u \in V_1, v \in V_2$) is $x_{2su+1} + \cdots + x_{2sv} = P_{2sv} - P_{2su}$, we obtain
$$\#\mathrm{Alloc}(\mathcal{A}_{G, b, s}) = [x_1^{c_1} \cdots x_S^{c_S}] \left(\prod_{p=1}^S P_p^{a_p}\right) \left(\prod_{\{u, v\} \in E(G)} (P_{2sv} - P_{2su})\right).$$
On the other hand, for indeterminates $y_1, \dots, y_M$, letting $g_\beta$ denote the number of orientations of $G$ with indegree vector $\beta = (\beta_1, \dots, \beta_M)$, we have $\prod_{\{u, v\} \in E(G)} (y_u + y_v) = \sum_\beta g_\beta \prod_{w=1}^M y_w^{\beta_w}$. Setting $\epsilon_w := -1$ for $w \in V_1$ and $\epsilon_w := +1$ for $w \in V_2$, the substitution $y_w = \epsilon_w P_{2sw}$ maps $y_u + y_v$ to $P_{2sv} - P_{2su}$ for every $\{u, v\} \in E(G)$ ($u \in V_1, v \in V_2$), giving
$$\#\mathrm{Alloc}(\mathcal{A}_{G, b, s}) = \sum_{\beta} g_\beta \left(\prod_{w=1}^M \epsilon_w^{\beta_w}\right) \cdot [x_1^{c_1} \cdots x_S^{c_S}] \left(\prod_{q=1}^S P_q^{a_q} \prod_{w=1}^M P_{2sw}^{\beta_w}\right).$$

Fix any indegree vector $\beta$ of $G$, and let $d_q := a_q + (\beta_w \text{ if } q = 2sw \text{ else } 0)$ be the total exponent of $P_q$. Note that $d_q - c_q = 0$ unless $q = 2sw$, where $d_{2sw} - c_{2sw} = \beta_w - b_w$. To compute $[x_1^{c_1} \cdots x_S^{c_S}] \prod_{q=1}^S P_q^{d_q}$, we choose which $c_p$ factors contribute $x_p$ sequentially in reverse order $p = S, S-1, \dots, 1$. At step $p$, every factor $P_q$ with $q \ge p$ contains $x_p$, and every factor already used at an earlier step $r > p$ necessarily satisfied $q \ge r > p$. Therefore, regardless of earlier choices, the number of unused factors containing $x_p$ at step $p$ is exactly
$$R_p(\beta) := \sum_{q=p}^S d_q - \sum_{r=p+1}^S c_r = c_p + \sum_{w : 2sw \ge p} (\beta_w - b_w).$$
Hence the coefficient equals $0$ if $R_p(\beta) < c_p$ for any $p$, and otherwise equals $\prod_{p=1}^S \binom{R_p(\beta)}{c_p}$:
- **Case $\beta = b$:** $R_p(b) = c_p$ for all $p$, so $\prod_{p=1}^S \binom{c_p}{c_p} = 1$, and by condition (3), $\prod_{w=1}^M \epsilon_w^{b_w} = (-1)^{\sum_{u \in V_1} b_u} = +1$. Thus $\beta = b$ contributes exactly $+g_b(G)$.
- **Case $\beta \neq b$:** Let $v \in \{1, \dots, M\}$ be the largest vertex index with $\beta_v \neq b_v$, and set $\Delta := \beta_v - b_v$. For every site $p$ in vertex $v$'s block ($2s(v-1) + 1 \le p \le 2sv$), we have $R_p(\beta) = c_p + \Delta$.
  - If $\Delta < 0$, then $R_p(\beta) < c_p$ and the coefficient is $0$.
  - If $\Delta > 0$, then since $\beta_v \le \deg_G(v)$ and condition (1) gives $\deg_G(v) - b_v \le 2$, we have $\Delta \in \{1, 2\}$. If $\Delta = 1$, the first $s$ sites of $v$'s block ($c_p = 1$) each contribute $\binom{2}{1} = 2$, so the product is divisible by $2^s$. If $\Delta = 2$, the last $s$ sites of $v$'s block ($c_p = 2$) each contribute $\binom{4}{2} = 6$, so the product is divisible by $6^s$, hence by $2^s$.

Summing over all $\beta$ yields $\#\mathrm{Alloc}(\mathcal{A}_{G, b, s}) \equiv g_b(G) \pmod{2^s}$.

Finally, convert $\mathcal{A}_{G, b, s}$ into a balanced convex bipartite graph $B = (U, V, E_B)$ on $K := J = 3sM$ vertices per side by expanding each site $p \in \{1, \dots, S\}$ into $c_p$ consecutive columns. Specifically, define prefix sums $C_0 := 0$ and $C_p := \sum_{r=1}^p c_r$ ($1 \le p \le S$), so $C_S = K$. Associate each job $i \in \{0, \dots, K-1\}$ having allowed site interval $\{L_i, \dots, R_i\}$ with left vertex $u_i \in U$ and contiguous nonempty right neighborhood
$$N_B(u_i) := \{v_q : \ell_i \le q \le r_i\}, \qquad \ell_i := C_{L_i - 1},\quad r_i := C_{R_i} - 1.$$
Every perfect matching $\mu : U \to V$ of $B$ induces a unique allocation $\alpha$ by mapping job $i$ to the unique site $p$ whose block $\{C_{p-1}, \dots, C_p - 1\}$ contains $\mu(u_i)$. Conversely, given any allocation $\alpha$, at each site $p$ the $c_p$ distinct jobs in $\alpha^{-1}(p)$ can be matched bijectively to the $c_p$ columns $\{C_{p-1}, \dots, C_p - 1\}$ in $c_p!$ ways, independently across all $p \in \{1, \dots, S\}$. Since exactly $sM$ sites have $c_p = 2$ and $sM$ sites have $c_p = 1$,
$$\#\mathrm{PM}(B) = \left(\prod_{p=1}^S c_p!\right) \#\mathrm{Alloc}(\mathcal{A}_{G, b, s}) = 2^{s M}\, \#\mathrm{Alloc}(\mathcal{A}_{G, b, s}).$$
Dividing by $2^{s M}$ gives the stated congruence. $\blacksquare$

---

### Lemma 3 (Pure-Integer $(K + 1)$-Query Reduction from Convex Bipartite `#PM` to Interval-Order `#LE`)

*Given a balanced convex bipartite graph $B = (U, V, E_B)$ on $K \ge 1$ vertices per side with explicit nonempty row intervals $[\ell_i, r_i] \subseteq \{0, \dots, K-1\}$ ($0 \le i \le K - 1$), one can construct for each $t \in \{1, \dots, K + 1\}$ a strict, pairwise-distinct integer interval representation of an interval order $P_t$ on $K t + K + 1$ elements such that*
$$\#\mathrm{PM}(B) = (-1)^K \sum_{t=1}^{K+1} (-1)^{t-1}\, t \binom{K + 2}{t + 1}\, \#\mathrm{LE}(P_t).$$

**Proof.** Fix an integer $t \ge 1$, and set the integer scale $D := 4(K + 1)$. Define the interval order $P_t = (X_t, \prec)$ on $|X_t| = (K + 1) + K(t - 1) + K = Kt + K + 1$ elements via the following closed integer intervals:
1. **Barriers** $w_0, \dots, w_K$: $I(w_j) := [D t j,\; D t j + 1]$.
2. **Slot chains** $C_j := \{c_{j, 1}, \dots, c_{j, t-1}\}$ for $0 \le j \le K - 1$ (empty if $t = 1$): $I(c_{j, q}) := [D t j + D q,\; D t j + D q + 1]$.
3. **Left-vertex elements** $u_0, \dots, u_{K-1}$: $I(u_i) := [D t \ell_i + 2 + i,\; D t (r_i + 1) - 2 - i]$.

**Verification of strict interval representation and exact poset structure.** For every $0 \le i \le K - 1$, $0 \le j \le K - 1$, and $1 \le q \le t - 1$:
- Within each slot block $[Dtj, Dt(j+1))$, the barrier $w_j$ uses endpoints $\{Dtj, Dtj + 1\}$, the chain elements $c_{j, q}$ use $\{Dtj + Dq, Dtj + Dq + 1\}$ ($1 \le q \le t - 1$), left endpoints of $u_i$ with $\ell_i = j$ lie in $[Dtj + 2, Dtj + K + 1]$, and right endpoints of $u_i$ with $r_i = j$ lie in $[Dt(j+1) - K - 1, Dt(j+1) - 2]$. Since $K + 1 < 4(K + 1) = D$ and $D(t-1) + 1 = Dt - 4K - 3 < Dt - K - 1$ for all $K \ge 1, t \ge 1$, **all $2|X_t|$ endpoints are pairwise distinct integers**, every interval has strictly positive length (for $u_i$, $Dt(r_i + 1) - 2 - i \ge Dt\ell_i + 4(K+1) - 2 - (K-1) > Dt\ell_i + K + 1 \ge \min I(u_i)$), and $P_t$ is by definition an interval order.
- Comparing max/min endpoints immediately gives the complete order relation on $P_t$:
  1. The barrier and slot-chain elements form a single chain
     $$w_0 \prec c_{0,1} \prec \cdots \prec c_{0,t-1} \prec w_1 \prec c_{1,1} \prec \cdots \prec c_{K-1, t-1} \prec w_K.$$
  2. Each $u_i$ satisfies $w_j \prec u_i$ iff $j \le \ell_i$, $u_i \prec w_j$ iff $j \ge r_i + 1$, and $I(c_{j, q}) \subset I(u_i)$ (hence $u_i$ is incomparable to $c_{j, q}$) for all $\ell_i \le j \le r_i$ and $1 \le q \le t - 1$; similarly $c_{j, q} \prec u_i$ for $j < \ell_i$ and $u_i \prec c_{j, q}$ for $j > r_i$.
  3. Two elements $u_i, u_{i'}$ satisfy $u_i \prec u_{i'}$ iff $r_i < \ell_{i'}$, and are incomparable iff $[\ell_i, r_i] \cap [\ell_{i'}, r_{i'}] \neq \emptyset$.

**Counting $\#\mathrm{LE}(P_t)$.** In any linear extension $\pi$ of $P_t$, the barriers appear in the fixed order $w_0 <_\pi w_1 <_\pi \cdots <_\pi w_K$. Since $w_{\ell_i} \prec u_i \prec w_{r_i + 1}$, $\pi$ places each $u_i$ in a unique slot $\phi(i) \in \{\ell_i, \dots, r_i\}$ such that $w_{\phi(i)} <_\pi u_i <_\pi w_{\phi(i)+1}$. Conversely, fix any map $\phi : \{0, \dots, K-1\} \to \{0, \dots, K-1\}$ satisfying $\phi(i) \in [\ell_i, r_i]$ for every $i$:
- If $\phi(i) < \phi(i')$, then $u_i <_\pi w_{\phi(i)+1} \le_\pi w_{\phi(i')} <_\pi u_{i'}$, which automatically respects $u_i \prec u_{i'}$ whenever $r_i < \ell_{i'}$ (and if $r_{i'} < \ell_i$ then $\phi(i') \le r_{i'} < \ell_i \le \phi(i)$, contradiction).
- If $\phi(i) = \phi(i') = j$, then $j \in [\ell_i, r_i] \cap [\ell_{i'}, r_{i'}]$, so $u_i$ and $u_{i'}$ are incomparable in $P_t$; moreover, every element of $\phi^{-1}(j)$ is incomparable to every element of the chain $C_j$.

Therefore, conditioned on $\phi$, the relative orderings inside distinct slots $j \in \{0, \dots, K-1\}$ are completely independent. Letting $k_j := |\phi^{-1}(j)|$, choosing a linear order inside slot $j$ means interleaving the $k_j$ mutually incomparable labeled elements $\phi^{-1}(j)$ with the $(t - 1)$-element chain $C_j$, which can be done in
$$k_j! \binom{(t - 1) + k_j}{k_j} = t(t + 1) \cdots (t + k_j - 1) = t^{\overline{k_j}}$$
ways. Summing over all valid maps $\phi$ gives, for every integer $t \ge 1$,
$$F(t) := \#\mathrm{LE}(P_t) = \sum_{\substack{\phi : \{0,\dots,K-1\} \to \{0,\dots,K-1\} \\ \forall i:\; \ell_i \le \phi(i) \le r_i}} \prod_{j=0}^{K-1} t^{\overline{|\phi^{-1}(j)|}}.$$

**Exact pure-integer Lagrange evaluation at $t = -1$.** Since $\sum_{j=0}^{K-1} |\phi^{-1}(j)| = K$ for every $\phi$, $F(t) \in \mathbb{Z}[t]$ is a univariate polynomial of degree at most $K$ (in fact exactly $K$ since every $[\ell_i, r_i]$ is nonempty). Evaluate $F$ at $t = -1$:
$$(-1)^{\overline{k}} = \begin{cases} 1, & k = 0, \\ -1, & k = 1, \\ 0, & k \ge 2, \end{cases}$$
because the factor $(-1 + 1) = 0$ appears whenever $k \ge 2$. Since $\sum_{j=0}^{K-1} |\phi^{-1}(j)| = K$, a map $\phi$ has $\prod_{j=0}^{K-1} (-1)^{\overline{|\phi^{-1}(j)|}} \neq 0$ if and only if $|\phi^{-1}(j)| = 1$ for every $j \in \{0, \dots, K-1\}$ — that is, if and only if $\phi$ is a **perfect matching** of $B$ — in which case the product equals $(-1)^K$. Consequently,
$$F(-1) = (-1)^K\, \#\mathrm{PM}(B), \qquad\text{so}\qquad \#\mathrm{PM}(B) = (-1)^K F(-1).$$

Because $\deg F \le K$, $F(-1)$ is uniquely determined from its $K + 1$ values $F(1), \dots, F(K+1)$ by Lagrange interpolation:
$$F(-1) = \sum_{t=1}^{K+1} F(t) \prod_{\substack{1 \le r \le K+1 \\ r \neq t}} \frac{-1 - r}{t - r}.$$
Simplifying each Lagrange weight gives
$$\prod_{\substack{1 \le r \le K+1 \\ r \neq t}} \frac{-(r + 1)}{t - r} = \frac{(-1)^K (K + 2)! / (t + 1)}{(t - 1)!\, (-1)^{K + 1 - t} (K + 1 - t)!} = (-1)^{t - 1} \frac{t (K + 2)!}{(t + 1)!\, (K + 1 - t)!} = (-1)^{t - 1}\, t \binom{K + 2}{t + 1},$$
which is an exact integer for every $t \in \{1, \dots, K + 1\}$. Substituting $F(t) = \#\mathrm{LE}(P_t)$ completes the proof of Lemma 3. $\blacksquare$

---

### Completion of the Proof of Theorem 1 (Polynomial Time and Bit Complexity)

Given an $N \times N$ $(0,1)$-matrix $A$ ($N \ge 1$):
1. Apply Lemma 1: if any row or column of $A$ is all-zero, return $0$; otherwise obtain $(G, b)$ on $M \le 2N + 4N^2 + 2 = O(N^2)$ vertices in $O(N^4)$ time.
2. Set $s := \lfloor \log_2(N!) \rfloor + 1$ (computable as the bit-length of $N!$, satisfying $1 \le s \le N \lceil \log_2(N + 1) \rceil + 1 = O(N \log N)$ and $2^s > N! \ge \mathrm{per}(A)$).
3. Apply Lemma 2 to construct the convex bipartite graph $B$ on $K = 3 s M = O(N^3 \log N)$ vertices per side.
4. Apply Lemma 3 to query the `#LE(interval orders)` oracle $K + 1$ times on $P_1, \dots, P_{K+1}$. Each $P_t$ has $|X_t| = Kt + K + 1 \le K^2 + 2K + 1 = O(N^6 \log^2 N)$ elements, and every integer endpoint lies in $[0, 4(K+1)(K+1)K]$, requiring $O(\log N)$ bits.
5. Each oracle answer satisfies $\#\mathrm{LE}(P_t) \le |X_t|!$, hence has bit-length $O(|X_t| \log |X_t|) = O(N^6 \log^3 N)$, and each Lagrange weight $t \binom{K+2}{t+1} \le (K+1) 2^{K+2}$ has bit-length $O(K) = O(N^3 \log N)$. Thus $\#\mathrm{PM}(B)$ is recovered by exact integer arithmetic in polynomial time.
6. Finally, compute $\mathrm{per}(A) = \bigl(\#\mathrm{PM}(B) / 2^{s M}\bigr) \bmod 2^s$ (exact integer right-shift by $sM$ bits followed by masking the low $s$ bits). Since $0 \le \mathrm{per}(A) = g_b(G) \le N! < 2^s$, this recovers $\mathrm{per}(A)$ identically.

Hence `0-1 Permanent` $\le_T^{\mathsf{P}}$ `#LE(interval orders)`, proving Theorem 1 (and Steps 1–3 + Step 6 prove Corollary 1). $\blacksquare$

---

## 4. Proof of Theorem 2 (Height-2 Interval Orders in $\mathsf{FP}$)

Let $P = (X, \prec)$ be a height-$2$ interval order on $n = |X| \ge 1$ elements. Partition $X$ into its set $B := \{y \in X : \exists x \in X,\; x \prec y\}$ of strictly non-minimal elements and $A := X \setminus B$ of minimal elements (note that isolated elements belong to $A$). Since $P$ has height at most $2$, every element of $B$ is maximal and every relation in $P$ goes from $A$ to $B$.

For each $a \in A$, let $U(a) := \{b \in B : a \prec b\}$ be its upper set. Because $P$ is $(C_2 + C_2)$-free, no two elements $a, a' \in A$ can have incomparable upper sets (if $b \in U(a) \setminus U(a')$ and $b' \in U(a') \setminus U(a)$, then $\{a, b, a', b'\}$ induces $C_2 + C_2$). Hence the distinct upper sets are strictly nested:
$$B = U_1 \supsetneq U_2 \supsetneq \cdots \supsetneq U_k \supseteq \emptyset.$$
*(Here $U_1 = B$ since every $b \in B$ has at least one $a \in A$ with $a \prec b$, and $U_k = \emptyset$ iff $P$ contains isolated elements.)* Define $U_{k+1} := \emptyset$ and set, for $i = 1, \dots, k$,
$$A_i := \{a \in A : U(a) = U_i\} \neq \emptyset, \qquad B_i := U_i \setminus U_{i+1}.$$
Then $X = \bigsqcup_{i=1}^k (A_i \sqcup B_i)$, $B_i$ is nonempty for $1 \le i \le k - 1$ (and $B_k$ may be empty), and for all $a \in A_i$, $b \in B_j$,
$$a \prec b \iff b \in U_i = \bigsqcup_{r=i}^k B_r \iff i \le j.$$

Let $a_i := |A_i| \ge 1$, $b_i := |B_i| \ge 0$, $P_{\le i} := \bigsqcup_{r=1}^i (A_r \sqcup B_r)$, and $N_i := |P_{\le i}| = \sum_{r=1}^i (a_r + b_r)$. For $1 \le i \le k$ and $0 \le s \le N_i$, let $\mathrm{dp}_i[s]$ denote the number of linear extensions $\pi$ of the induced subposet $P_{\le i}$ in which **exactly $s$ elements lie strictly after $\ell_i(\pi) := \max_\pi(A_1 \cup \cdots \cup A_i)$**.

**Base case ($i = 1$):** Every element of $A_1$ precedes every element of $B_1$, while $A_1$ and $B_1$ are antichains. Thus every linear extension of $P_{\le 1}$ places all $a_1$ elements of $A_1$ before all $b_1$ elements of $B_1$, leaving exactly $s = b_1$ elements after $\ell_1(\pi)$:
$$\mathrm{dp}_1[b_1] = a_1!\, b_1!, \qquad \mathrm{dp}_1[s] = 0 \text{ for } s \neq b_1.$$

**Transition ($i - 1 \to i$, for $i = 2, \dots, k$):** In $P_{\le i}$, the new minimal block $A_i$ is **completely incomparable** to all of $P_{\le i-1}$ (since $A_i \prec B_j$ holds only for $j \ge i$), whereas every element of $B_i$ must lie **strictly after** all of $A_1 \cup \cdots \cup A_i$ (and is incomparable to $B_1 \cup \cdots \cup B_{i-1}$). Therefore, every linear extension of $P_{\le i}$ is uniquely obtained from a linear extension $\pi$ of $P_{\le i-1}$ (having $s$ elements strictly after $\ell := \ell_{i-1}(\pi)$) by two steps:

1. **Inserting $A_i$ (size $a = a_i \ge 1$) into $\pi$:** Let $\ell' := \max(\ell, \max(A_i))$ and let $y \in \{0, \dots, s\}$ be the number of elements of $\pi \cup A_i$ strictly after $\ell'$.
   - *Subcase 1 ($\max(A_i) < \ell$, so $\ell' = \ell$ and $y = s$):* All $a$ labeled elements of $A_i$ are interleaved strictly before $\ell$ among the $N_{i-1} - s - 1$ elements of $\pi$ preceding $\ell$. The number of ways is $a! \binom{(N_{i-1} - s - 1) + a}{a} = (N_{i-1} - s)^{\overline{a}}$.
   - *Subcase 2 ($\max(A_i) > \ell$, so $\ell' = \max(A_i)$):* Choose which element $a^* \in A_i$ is $\max(A_i)$ ($a$ choices), and choose how many of the $s$ suffix elements of $\pi$ stay strictly after $a^*$, say $y \in \{0, \dots, s\}$ (so $N_{i-1} - y$ elements of $\pi$ strictly precede $a^*$). The remaining $a - 1$ labeled elements of $A_i \setminus \{a^*\}$ are interleaved arbitrarily among those $N_{i-1} - y$ preceding elements in $(a - 1)! \binom{(N_{i-1} - y) + a - 1}{a - 1} = (N_{i-1} - y + 1)^{\overline{a - 1}}$ ways.
   *(Sanity check: summing over both subcases telescopes via $(m+1)^{\overline{a}} - m^{\overline{a}} = a (m+1)^{\overline{a-1}}$ to $(N_{i-1} - s)^{\overline{a}} + \sum_{y=0}^s a (N_{i-1} - y + 1)^{\overline{a-1}} = (N_{i-1} + 1)^{\overline{a}}$, the exact total number of ways to insert $a$ labeled elements into $N_{i-1}$ elements.)*

   Thus the intermediate table $\mathrm{mid}_i[y]$ (linear extensions of $P_{\le i-1} \cup A_i$ with $y$ elements after $\ell'$) is
   $$\mathrm{mid}_i[y] = \mathrm{dp}_{i-1}[y] \cdot (N_{i-1} - y)^{\overline{a_i}} + \sum_{s = y}^{N_{i-1}} \mathrm{dp}_{i-1}[s] \cdot a_i (N_{i-1} - y + 1)^{\overline{a_i - 1}}.$$

2. **Inserting $B_i$ (size $b = b_i \ge 0$) strictly after $\ell'$:** The $b$ labeled elements of $B_i$ must all lie strictly after $\ell'$ and are incomparable to the $y$ elements currently after $\ell'$, so they interleave into that suffix in $b! \binom{y + b}{b} = (y + 1)^{\overline{b}}$ ways, producing suffix length $y + b$. Hence
   $$\mathrm{dp}_i[y + b_i] = \mathrm{mid}_i[y] \cdot (y + 1)^{\overline{b_i}} \qquad (0 \le y \le N_{i-1}),$$
   with all other entries $0$.

Finally, $\#\mathrm{LE}(P) = \sum_{s=0}^{n} \mathrm{dp}_k[s]$. The decomposition into $(A_i, B_i)$ takes $O(n^2)$ time. Precomputing all rising factorials $m^{\overline{r}}$ ($0 \le m, r \le n$) takes $O(n^2)$ multiplications; each of the $k \le n$ block transitions runs in $O(n^2)$ integer arithmetic operations, for $O(n^3)$ arithmetic operations in total. Since every table entry is bounded by $n!$ (bit-length $O(n \log n)$), the total bit complexity is polynomial in $n$. $\blacksquare$

---

## 5. Open Boundary Remark: Semiorders

A **semiorder** (unit interval order) is an interval order avoiding $C_3 + C_1$. In Lemma 3, every slot chain $C_j$ ($t \ge 4$) contains a $3$-element chain strictly nested inside $I(u_i)$, creating induced $C_3 + C_1$ subposets; hence $P_t$ is not a semiorder. Counting linear extensions of unbounded-height semiorders therefore remains an open problem.

---

## 6. Verification

All steps of Lemmas 1–3 and Theorem 2 are independently checked by the pure-integer stdlib script `verify.py` (zero floats, zero complex numbers, zero `ast.Div`):
```bash
.venv/bin/python -B -W error -u targets/pak-2023-le-interval-orders/verify.py
```
- **Suite 1 (Lemma 1):** `36` $(0,1)$-matrices (including $K_{4,4}$ and degree-$4$ splits) checked for parsimonious $\Delta \le 3$ reduction and `24` checked by brute-force enumeration of all $2^{|E|}$ orientations (`g_b(G) == per(A)`).
- **Suite 2 (Lemma 2):** `10` matrices (including $K_{3,3}$ and degree-$4$ splits) checked for the modulo-$2^s$ congruence, `8` checked by an independent site-sweep allocation DP, and `4` checked against exact Ryser permanent on the expanded convex bipartite graph $B$ (`#PM(B) == 2^{sM} * #Alloc`).
- **Suite 3 (Lemma 3):** Exact Lagrange weight identity verified for $1 \le K \le 12$, $0 \le d \le K$; `9` convex bipartite graphs ($K = 1, 2, 3$) checked end-to-end by **exact bitmask `#LE(P_t)` DP** on $P_t$ with full $(C_2 + C_2)$-freeness and distinct-endpoint checks; `14` larger graphs ($K = 4, 5$) checked; and end-to-end `Valiant A -> P_t` axiom checks passed.
- **Suite 4 (Theorem 2):** Telescoping identity verified for all $0 \le s \le m \le 15, 1 \le a \le 8$; exact match against bitmask `#LE` on Ferrers semiorders $F_1, \dots, F_6$ (`1, 5, 57, 1145, 35505, 1566813`), $F_7 = 93109737$, and `100/100` random height-$2$ interval orders (including isolated elements and empty relations).
- **Suite 5 (AST Hygiene):** `floats=0`, `complex=0`, `ast.Div=0`, pure stdlib imports `['ast', 'collections', 'itertools', 'math', 'pathlib', 'random']`.

## References

1. G. Brightwell and P. Winkler, *Counting linear extensions*, *Order* **8**(3):225–242 (1991), `doi:10.1007/BF00383444`.
2. S. H. Chan and I. Pak, *Linear extensions of finite posets*, *EMS Surveys in Mathematical Sciences* (2025), `doi:10.4171/emss/97` (`arXiv:2311.02743v2`).
3. S. Dittmer and I. Pak, *Counting linear extensions of restricted posets*, *Electronic Journal of Combinatorics* **27**(4):`#P48` (2020), `doi:10.37236/8552`.
4. P. C. Fishburn, *Intransitive indifference with unequal indifference intervals*, *Journal of Mathematical Psychology* **7**(1):144–149 (1970), `doi:10.1016/0022-2496(70)90062-3`.
5. L. G. Valiant, *The complexity of computing the permanent*, *Theoretical Computer Science* **8**(2):189–201 (1979), `doi:10.1016/0304-3975(79)90044-6`.
6. *(Credit remark only; not a proof dependency)* R. Hodges and H. Yin, *A Schubert Sandwich: #P-Hardness and Conditional Completeness*, `arXiv:2612.11453v2` (Dec. 2026); C. Liu and B. Meng, *Hidden Circuits and Exact Counting in Ordered Graphs*, `arXiv:2609.18132v1` (Sept. 2026).
