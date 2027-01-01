# Quasi-Linear Diameter Computation for $2$-Interval Split Graphs

- **Target:** `targets/ducoffe-dmtcs6422-2int-split-diam/`
- **Primary Source:** Guillaume Ducoffe, Michel Habib, and Laurent Viennot, *"Fast Diameter Computation within Split Graphs"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **23:3** #11 (2021), Section 5 (p. 14), `arXiv:1910.03438v5`, `doi:10.46298/dmtcs.6422`.
- **Verifier:** [`verify.py`](verify.py) (100% pure-stdlib, strict zero-float and zero-`/` exact integer verification).

---

## 1. Exact Problem Statement and Scope

Let $G = (V, E)$ be an $n$-vertex $2$-interval graph given by a closed $2$-interval representation: each vertex $v \in V$ is assigned a union $f(v) = J_1(v) \cup J_2(v)$ of at most two closed intervals on $\mathbb{R}$, with $uv \in E$ ($u \neq v$) if and only if $f(u) \cap f(v) \neq \emptyset$. (If $J_1(v) \cap J_2(v) \neq \emptyset$, we merge them into a single closed interval in $O(1)$ time, so every $v \in V$ consists of either $1$ closed interval or $2$ strictly disjoint closed intervals with $r_1(v) < l_2(v)$.)

A graph $G$ is a *split graph* if $V = K \sqcup S$ where $K$ is a clique and $S$ is an independent set. Every connected non-complete split graph has diameter $2$ or $3$, with $\operatorname{diam}(G) = 3$ if and only if there exist $s, t \in S$ with $N_G(s) \cap N_G(t) = \emptyset$.

In Section 5 of Ducoffe–Habib–Viennot (2021, `DHV-dmtcs.tex`, p. 14), the authors write verbatim:

> *"Although the definitions of $k$-clique-interval and $k$-interval split graphs have some similarities, we observe that computing the diameter of $2$-interval split graphs in quasi linear time already looks like a challenging task. Indeed, for a $2$-interval split graph $G=(K \cup S,E)$ and $v \in S$, the vertices $u \in S$ at distance two from $v$ are exactly those such that one of their $2$ intervals intersects one of the $2|N_G(v)|$ intervals that represent the neighbours of $v$. We cannot use our range query framework in order to avoid overcounting these vertices as this would require up to $2^{\mathcal{O}(|N_G(v)|)}$ range queries."*

*(Scope note: Just as Theorem 1 of Ducoffe–Habib–Viennot (2021) computes the diameter of $k$-clique-interval split graphs in $\mathcal{O}(m + k^2 2^{\mathcal{O}(k)} n^{1+\epsilon})$ time given a $k$-clique-interval ordering, Theorem 1 below solves the $2$-interval split graph diameter problem **given a $2$-interval representation**—in fact in $\mathcal{O}(n \log^{127} n)$ time without even an $\mathcal{O}(m)$ term. This does **not** settle: (i) general $k$-interval graphs for $k > 1$ such as planar graphs at $k = 3$ (`DHV-dmtcs.tex`, §5, p. 14) — note that for general non-split $2$-interval graphs, Ducoffe (2022, Theorem 3, `doi:10.33436/v32i4y202203`) already ruled out truly subquadratic diameter algorithms under SETH; (ii) recognition of $k$-clique-interval split graphs for $k \ge 2$ (p. 13); or (iii) diameter computation on $2$-interval split graphs without a representation, noting that recognizing $2$-interval graphs is NP-complete by West–Shmoys 1984.)*

---

## 2. Main Theorem

**Theorem 1.** *Given an $n$-vertex $2$-interval split graph $G = (V, E)$ via a closed $2$-interval representation $\{f(v)\}_{v \in V}$ (in the standard real-RAM model with $\mathcal{O}(1)$ endpoint comparisons), the exact diameter $\operatorname{diam}(G) \in \{0, 1, 2, 3, \infty\}$ can be computed deterministically in $\mathcal{O}(n \log^{127} n)$ time (in particular, quasi-linear time $\mathcal{O}(n^{1+\epsilon})$ for every $\epsilon > 0$).*

*Proof outline.* First recover all vertex degrees in $\mathcal{O}(n \log^3 n)$ time via inclusion–exclusion and orthogonal range counting, then extract a split partition $V = K \sqcup S$ in $\mathcal{O}(n \log n)$ time via Hammer–Simeone (1981) and handle trivial cases (Section 3). Second, since $K$ is a pairwise-intersecting family of $2$-intervals, compute a constant-size piercing set $P = \{p_1 < \dots < p_\tau\}$ of $K$ ($\tau \le 32$) deterministically in $\mathcal{O}(n \log n)$ time using Alon's piercing bound (1998) and a self-contained Brönnimann–Goodrich (1995) quantile-net doubling loop (Section 4). Third, classify $S$ into $\mathcal{O}(\tau^4) = \mathcal{O}(1)$ types relative to $P$, strip off forced cores by $\mathcal{O}(n \log n)$ unary interval-union filtering, and prove that for every pair of types and every remaining bridge condition between $s, t \in S$ through $K$, the condition $N_G(s) \cap N_G(t) = \emptyset$ reduces to a constant-size conjunction (after $\mathcal{O}(1)$ orientation branching) of $D \le 128$ scalar 1D inequalities between precomputed $\mathcal{O}(\log^2 n)$ features of $s$ and $t$ (Section 5). Finally, solve each emptiness test in $\mathcal{O}(n \log^{D-1} n)$ time using static $D$-dimensional orthogonal range trees (Bentley 1980; de Berg et al. 2008) (Section 6).

---

## 3. Recovering Degrees and Split Partition $V = K \sqcup S$

After merging overlapping or touching intervals inside each $f(v)$ in $\mathcal{O}(n)$ time, every $v \in V$ is either a single closed interval $(J_1(v))$ or two strictly disjoint closed intervals $(J_1(v), J_2(v))$ with $r_1(v) < l_2(v)$. We denote closed intervals by $I = [l(I), r(I)]$, noting $I \cap I' \neq \emptyset \iff l(I) \le r(I') \land l(I') \le r(I)$.

**Lemma 1 (Exact Degrees in $\mathcal{O}(n \log^3 n)$ Time).** *For all $v \in V$, $\deg_G(v) = |N_G[v]| - 1$ can be computed deterministically in $\mathcal{O}(n \log^3 n)$ time.*

*Proof.* First, for any single closed interval $I = [l, r]$, the count $c(I) := |\{u \in V : f(u) \cap I \neq \emptyset\}|$ satisfies
$$c(I) \;=\; |\{u \in V : J_1(u) \cap I \neq \emptyset\}| \;+\; |\{u \in V : |f(u)|=2 \land J_2(u) \cap I \neq \emptyset\}| \;-\; |\{u \in V : |f(u)|=2 \land J_1(u) \cap I \neq \emptyset \land J_2(u) \cap I \neq \emptyset\}|.$$
Each single-interval term equals $|\{J : l(J) \le r\}| - |\{J : r(J) < l\}|$, computable in $\mathcal{O}(\log n)$ time after sorting the $\le 2n$ endpoints. For the third term, since $J_1(u), J_2(u)$ satisfy $l_1(u) \le r_1(u) < l_2(u) \le r_2(u)$, both intersect $[l, r]$ if and only if $r_1(u) \ge l$ and $l_2(u) \le r$ (as $l_1(u) \le r_1(u) < l_2(u) \le r$ and $r_2(u) \ge l_2(u) > r_1(u) \ge l$ follow automatically). This is a static 2D orthogonal range-counting query answered in $\mathcal{O}(\log n)$ time after $\mathcal{O}(n \log n)$ preprocessing (Bentley 1980; de Berg et al. 2008, Ch. 5).

Second, if $v$ has a single interval $I_1(v)$, then $|N_G[v]| = c(I_1(v))$. If $v = (I_1, I_2)$ with $r(I_1) < l(I_2)$, inclusion–exclusion gives $|N_G[v]| = c(I_1) + c(I_2) - |E_0 \cup E_1 \cup E_2|$, where:
- $E_0 := \{u \in V : J_1(u) \text{ hits both } I_1 \text{ and } I_2\} = \{u : l_1(u) \le r(I_1) \land r_1(u) \ge l(I_2)\}$;
- $E_1 := \{u \in V : |f(u)|=2 \land J_2(u) \text{ hits both } I_1 \text{ and } I_2\} = \{u : |f(u)|=2 \land l_2(u) \le r(I_1) \land r_2(u) \ge l(I_2)\}$;
- $E_2 := \{u \in V : |f(u)|=2 \land J_1(u) \text{ hits } I_1 \land J_2(u) \text{ hits } I_2\}$.

(Because $r_1(u) < l_2(u)$ and $r(I_1) < l(I_2)$, $J_2(u)$ cannot hit $I_1$ while $J_1(u)$ hits $I_2$, and $E_0 \cap E_1 = \emptyset$ because $u \in E_0 \cap E_1$ would force $l_2(u) \le r(I_1) < l(I_2) \le r_1(u) < l_2(u)$.) Thus
$$|E_0 \cup E_1 \cup E_2| \;=\; |E_0| + |E_1| + |E_2| - |E_0 \cap E_2| - |E_1 \cap E_2|.$$
Each of $|E_0|, |E_1|, |E_2|, |E_0 \cap E_2|, |E_1 \cap E_2|$ is a static orthogonal range-counting query of dimension at most $4$ (specifically $E_2$: $l_1 \le r(I_1) \land r_1 \ge l(I_1) \land l_2 \le r(I_2) \land r_2 \ge l(I_2)$), built in $\mathcal{O}(n \log^3 n)$ time and queried in $\mathcal{O}(\log^3 n)$ time per vertex (de Berg et al. 2008, Ch. 5, with fractional cascading). Total time: $\mathcal{O}(n \log^3 n)$. $\blacksquare$

**Split partition and trivial cases.** By Hammer–Simeone (1981), sort $V$ as $v_1, \dots, v_n$ with $\deg_G(v_1) \ge \dots \ge \deg_G(v_n)$ in $\mathcal{O}(n \log n)$ time, and let $\omega := \max\{i \in [n] : \deg_G(v_i) \ge i - 1\}$. Since $G$ is a split graph, $K := \{v_1, \dots, v_\omega\}$ is a clique and $S := \{v_{\omega+1}, \dots, v_n\}$ is an independent set (verified by $\sum_{i=1}^\omega \deg_G(v_i) = \omega(\omega-1) + \sum_{i=\omega+1}^n \deg_G(v_i)$). Now handle boundary cases in $\mathcal{O}(n)$ time:
- If $n \le 1$, return $0$. If $S = \emptyset$, return $1$. If $K = \emptyset$ or $\min_{s \in S} \deg_G(s) = 0$, return $\infty$.
- If $|S| = 1$, return $2$ (since $S$ is non-adjacent to some vertex in $K$, else $|S|=1$ merges into $K$).
- If $\max_{u \in K} \deg_G(u) = n - 1$ or $\min_{s \in S} \deg_G(s) = |K|$, return $2$.

Henceforth $G$ is connected, $|K| \ge 1$, $|S| \ge 2$, every $s \in S$ satisfies $1 \le \deg_G(s) < |K|$, and $\operatorname{diam}(G) \in \{2, 3\}$.

---

## 4. Deterministic $\mathcal{O}(n \log n)$ Constant-Size Piercing of $K$

Because $K$ is a clique, the family $\mathcal{K} := \{f(v) : v \in K\}$ of closed $2$-intervals is pairwise intersecting, i.e., has matching number $\nu(\mathcal{K}) = 1$. By Alon (1998, *Piercing $d$-intervals*, *Discrete & Comput. Geom.* **19**, 333–334, `doi:10.1007/PL00009349`), every finite family of $d$-intervals with matching number $\nu$ admits a piercing set (transversal) of size $\tau \le 2 d^2 \nu$. Setting $d = 2, \nu = 1$ gives a completely elementary, topology-free guarantee $\tau(\mathcal{K}) \le C := 8$. (Any smaller constant such as $C = 3$ from topological bounds of Tardos 1995 / Kaiser 1997 yields the same asymptotic bound with a smaller constant $|P|$.)

**Lemma 2 (Constructive $\mathcal{O}(n \log n)$ Piercing).** *Given a finite family $\mathcal{K}$ of closed $2$-intervals with $\tau(\mathcal{K}) \le C$ ($C = \mathcal{O}(1)$), a set $P \subseteq \mathbb{R}$ of size $|P| \le 4C$ intersecting every $f \in \mathcal{K}$ can be computed deterministically in $\mathcal{O}(C^2 n \log n)$ time (where $n = |\mathcal{K}|$).*

*Proof.* First observe that $\mathcal{K}$ admits an optimal piercing set $P^*$ of size $\le C$ contained in the set $X = \{x_1 < x_2 < \dots < x_m\}$ ($m \le 4n$) of distinct interval endpoints of $\mathcal{K}$: replacing each $p^* \in P^*$ by $q^* := \min\{r(J) : J \text{ an interval of } \mathcal{K},\; p^* \in J\}$ yields a point of $X$ lying in every interval of $\mathcal{K}$ that contained $p^*$.

Sort $X$ in $\mathcal{O}(n \log n)$ time and map every interval $J = [l, r]$ of $\mathcal{K}$ to its endpoint-index range $[\iota(l), \iota(r)] \subseteq [m]$. Initialize integer weights $w_1 = \dots = w_m = 1$ and repeat the following Brönnimann–Goodrich (1995) multiplicative-weights round:
1. Let $W := \sum_{i=1}^m w_i$. Scan $i = 1, \dots, m$ maintaining a running sum $\mathrm{acc} \leftarrow 0$: whenever $4C \cdot w_i \ge W$ or $4C \cdot (\mathrm{acc} + w_i) \ge W$, append $x_i$ to $P$ and reset $\mathrm{acc} \leftarrow 0$; otherwise set $\mathrm{acc} \leftarrow \mathrm{acc} + w_i$.
   - *Size bound:* Each appended point terminates a block of indices whose weights sum to $\ge W / (4C)$. Since these blocks are pairwise disjoint, $|P| \le 4C$.
   - *Light-gap property:* For any single closed interval $J$ of $\mathcal{K}$ disjoint from $P$, no index $j \in J$ triggered a reset, so $4C \cdot \sum_{j \in J} w_j < W$. Hence for any $2$-interval $f = J_1 \cup J_2 \in \mathcal{K}$ disjoint from $P$, its total endpoint weight satisfies $w(f) := \sum_{j \in f \cap [m]} w_j < W / (2C)$.
2. Scan $\mathcal{K}$ in $\mathcal{O}(C n)$ time checking whether every $f \in \mathcal{K}$ contains a point of $P$. If so, halt and return $P$.
3. Otherwise pick an unpierced $f \in \mathcal{K}$ and double $w_j \leftarrow 2 w_j$ for every endpoint index $j \in f \cap [m]$.

*Termination bound:* After $t$ doubling rounds, let $W_t$ be the total weight. In each round, since $w(f) < W / (2C)$, $W$ increases by less than $W / (2C)$, so $W_t \le W_0 \bigl(1 + \frac{1}{2C}\bigr)^t \le 4n \cdot e^{t/(2C)}$. On the other hand, in each round, the unpierced $f$ contains at least one point $q \in P^*$, so $w_q$ doubles; hence $\prod_{q \in P^*} w_q \ge 2^t$. (If $|P^*| < C$, pad conceptually with dummy points of weight $1$, or write $|P^*| \le C$ directly since $W_t \ge \sum_{q \in P^*} w_q$.) By AM–GM,
$$2^{t/C} \;\le\; \left(\prod_{q \in P^*} w_q\right)^{1/|P^*|} \;\le\; \frac{1}{|P^*|}\sum_{q \in P^*} w_q \;\le\; W_t \;\le\; 4n \cdot e^{t/(2C)}.$$
Taking natural logarithms gives $\bigl(\ln 2 - \frac{1}{2}\bigr)\frac{t}{C} \le \ln(4n)$. Since $\ln 2 - \frac{1}{2} > 0.193 > 0$, we have $t = \mathcal{O}(C \log n)$. Each round runs in $\mathcal{O}(C n)$ time (checking $|P| \le 4C$ points against each of $n$ $2$-intervals), giving total deterministic time $\mathcal{O}(C^2 n \log n) = \mathcal{O}(n \log n)$ for $C = 8$ ($\tau := |P| \le 32$). $\blacksquare$

---

## 5. Exact Reduction of $N_G(s) \cap N_G(t) = \emptyset$ to Constant-Dimension Dominance

Write the piercing set from Lemma 2 as $P = \{p_1 < p_2 < \dots < p_\tau\}$ ($\tau \le 32$), which partitions $\mathbb{R} \setminus P$ into $\tau + 1$ open gaps
$$G_0 := (-\infty, p_1), \qquad G_1 := (p_1, p_2), \qquad \dots, \qquad G_{\tau - 1} := (p_{\tau-1}, p_\tau), \qquad G_\tau := (p_\tau, +\infty).$$

### 5.1 Type Classification and Forced-Core Overhang Decomposition

For each closed interval $I = [l, r]$ of a vertex $u \in S$, define $\operatorname{hit}(I) := \{a \in [\tau] : l \le p_a \le r\}$. Because $I$ is an interval, $\operatorname{hit}(I)$ is either:
- empty, in which case $I$ lies strictly inside a unique open gap $G_g$ ($g \in \{0, \dots, \tau\}$), recorded as type $(0, g)$ and contributing one overhang interval $(g, [l, r])$; or
- a contiguous range $\{a_L, a_L + 1, \dots, a_R\}$ ($1 \le a_L \le a_R \le \tau$), recorded as type $(1, a_L, a_R, \mathbf{1}[l < p_{a_L}], \mathbf{1}[r > p_{a_R}])$ with *core* $c(I) := [p_{a_L}, p_{a_R}]$, contributing a left overhang $(a_L - 1, [l, p_{a_L}])$ if $l < p_{a_L}$ and a right overhang $(a_R, [p_{a_R}, r])$ if $r > p_{a_R}$.

The *type* $\mathrm{type}(u)$ of $u \in S$ is the tuple of types of its $1$ or $2$ intervals (at most $(\tau + 1) + 4\binom{\tau + 1}{2} = \mathcal{O}(\tau^2)$ choices per interval, hence $\mathcal{O}(\tau^4)$ types total). Including the two overhang-presence indicator bits $\mathbf{1}[l < p_{a_L}], \mathbf{1}[r > p_{a_R}]$ ensures that each vertex $u \in S$ produces $n_u \in \{0, 1, 2, 3, 4\}$ overhang intervals $(g_i, I_i(u))$ whose gap list $(g_1, \dots, g_{n_u})$ is determined solely by $\mathrm{type}(u)$. (If $n_s = 0$ and $s \in S'_{T_s}, t \in S'_{T_t}$ survive filtering below, then $N_G(s) = K_s$ is disjoint from $N_G(t)$, so the empty conjunction of overhang conditions holds vacuously and returns $\operatorname{diam}(G) = 3$; note $s \neq t$ because $\deg_G(s) \ge 1$ forces $K_s \neq \emptyset$ and hence $s$ fails filtering against $U_s$.)

Fix an unordered pair of types $(T_s, T_t)$ ($\mathcal{O}(\tau^8) = \mathcal{O}(1)$ pairs). Let $\mathcal{C}_s$ (resp. $\mathcal{C}_t$) be the set of cores of $T_s$ (resp. $T_t$), and define the forced clique subsets
$$K_s := \{v \in K : f(v) \text{ hits some core in } \mathcal{C}_s\}, \qquad K_t := \{v \in K : f(v) \text{ hits some core in } \mathcal{C}_t\},$$
and $K' := K \setminus (K_s \cup K_t)$. Observe that for any $s$ of type $T_s$ and $t$ of type $T_t$:
1. Every $s$ of type $T_s$ contains every core in $\mathcal{C}_s$, hence is adjacent to all of $K_s$; likewise every $t$ of type $T_t$ is adjacent to all of $K_t$.
2. Therefore, if $K_s \cap K_t \neq \emptyset$, no pair $(s, t) \in S_{T_s} \times S_{T_t}$ can have $N_G(s) \cap N_G(t) = \emptyset$; skip $(T_s, T_t)$.
3. Let $U_s := \bigcup_{v \in K_s} f(v)$ and $U_t := \bigcup_{v \in K_t} f(v)$, each a union of $\le 2|K|$ closed intervals merged into sorted disjoint intervals in $\mathcal{O}(n \log n)$ time. A necessary condition for $N_G(s) \cap N_G(t) = \emptyset$ is $f(s) \cap U_t = \emptyset$ and $f(t) \cap U_s = \emptyset$, checked in $\mathcal{O}(\log n)$ time per vertex by binary search. Filter $S_{T_s}$ and $S_{T_t}$ to the surviving subsets $S'_{T_s}, S'_{T_t}$.
4. For every $v \in K'$, no interval $J$ of $f(v)$ intersects any core $[p_{a_L}, p_{a_R}] \in \mathcal{C}_s$ (in particular, $p_{a_L}, p_{a_R} \notin J$). Therefore, for any interval $I = [l, r]$ of $s$, $J \cap I \neq \emptyset$ holds if and only if $J$ intersects one of $I$'s closed overhang intervals $[l, p_{a_L}]$ or $[p_{a_R}, r]$ (and every $J$ intersecting $[l, p_{a_L}]$ satisfies $J \cap G_{a_L - 1} \neq \emptyset$ without touching $p_{a_L}$!). The same holds for $t$ and $\mathcal{C}_t$.
5. If $K' = \emptyset$ and both $S'_{T_s}, S'_{T_t}$ are nonempty, then $\operatorname{diam}(G) = 3$ immediately: pick any $s \in S'_{T_s}$ and $t \in S'_{T_t}$. (We necessarily have $s \neq t$, because if $s = t$ then $T_s = T_t$ and $N_G(s) \neq \emptyset$ forces $s$ to hit some $v \in K_s$, contradicting that $s$ survived filtering against $U_t = U_s$.)

Henceforth $K' \neq \emptyset$ and $N_G(s) \cap N_G(t) = \emptyset$ for $(s, t) \in S'_{T_s} \times S'_{T_t}$ holds **if and only if** no $v \in K'$ intersects both an overhang of $s$ and an overhang of $t$. (Note also that $s = t$ automatically fails this condition when $T_s = T_t$ and $S'_{T_s} = S'_{T_t}$, because $N_G(s) \neq \emptyset$ and $s$ misses $K_s$, so $s$ has a neighbor in $K'$!)

### 5.2 Canonical Pierced/Free Labeling of $K'$ and Collapsed Scalar Inequalities

Because $K' \subseteq K$ and $P$ pierces $K$, every $v \in K'$ has at least one interval containing a point of $P$. For each $v \in K'$, let $\pi(v) \in [\tau]$ be the smallest index with $p_{\pi(v)} \in f(v)$, label a corresponding interval of $f(v)$ containing $p_{\pi(v)}$ as $J^P(v)$, and (if $|f(v)| = 2$) label the remaining interval as $J^F(v)$. Partition the $J^F$-intervals into:
- $\mathcal{J}^F_b$: those $J^F(v)$ containing at least one point of $P$, assigned to the smallest $b \in [\tau]$ with $p_b \in J^F(v)$;
- $\mathcal{J}^F_{\mathrm{free}}(g)$: those $J^F(v)$ disjoint from $P$ lying strictly inside open gap $G_g$ ($g \in \{0, \dots, \tau\}$).

Notice that any overhang interval $I_s = [l_s, r_s]$ of $s$ with gap label $g_s$ intersects **no** point of $P$ belonging to any interval of $K'$: if $p_a \in J$ for $v \in K'$, then $a \le g_s$ means $p_a$ lies strictly left of $I_s$ (so $J \cap I_s \neq \emptyset \iff r(J) \ge l_s$), while $a > g_s$ means $p_a$ lies strictly right of $I_s$ (so $J \cap I_s \neq \emptyset \iff l(J) \le r_s$). (Even when $I_s$ is a left overhang $[l_s, p_{a_L}]$ of a core, $p_{a_L} \in [p_{a_L}, p_{a_R}]$ implies $p_{a_L} \notin J$ for every $v \in K'$, so $a > g_s = a_L - 1$ implies $a > a_R$ and thus $p_a > p_{a_R} \ge r_s$, giving $J \cap I_s \neq \emptyset \iff l(J) \le r_s$ identically!)

For a fixed pair of overhang slots $(i, j) \in [n_s] \times [n_t]$ with gap labels $(g_s, g_t)$ and intervals $I_s = [l_s, r_s] := I_i(s)$, $I_t = [l_t, r_t] := I_j(t)$, a vertex $v \in K'$ bridges $I_s$ and $I_t$ if and only if at least one of the following four events occurs (all quantified over $v \in K'$):

1. **Event $(P, P)$ ($J^P(v)$ hits both $I_s$ and $I_t$):** Write $a := \pi(v)$, $r^*_a := \max_{\pi(v)=a} r(J^P(v))$, and $l^*_a := \min_{\pi(v)=a} l(J^P(v))$ (with empty $\max = -\infty$, empty $\min = +\infty$).
   - *Same side, right ($a \le \min(g_s, g_t)$):* $\exists v : r(J^P(v)) \ge \max(l_s, l_t) \iff \max(l_s, l_t) \le r^*_a$, whose negation is $(l_s > r^*_a) \lor (l_t > r^*_a)$. Taking the conjunction over all $a \le \min(g_s, g_t)$ gives the exact equivalence:
     $$\forall a \le \min(g_s, g_t),\; (l_s > r^*_a) \lor (l_t > r^*_a) \;\iff\; l_t \;>\; F^R_{g_s, g_t}(l_s) := \max\bigl\{r^*_a : a \le \min(g_s, g_t),\; r^*_a \ge l_s\bigr\}$$
     (**$1$ dominance dimension**; empty max is $-\infty$).
   - *Same side, left ($a > \max(g_s, g_t)$):* symmetrically,
     $$\forall a > \max(g_s, g_t),\; (r_s < l^*_a) \lor (r_t < l^*_a) \;\iff\; r_t \;<\; F^L_{g_s, g_t}(r_s) := \min\bigl\{l^*_a : a > \max(g_s, g_t),\; l^*_a \le r_s\bigr\}$$
     (**$1$ dominance dimension**; empty min is $+\infty$).
   - *Opposite sides, $g_s < a \le g_t$:* $\exists v$ with $\pi(v) = a$ such that $l(J^P(v)) \le r_s$ and $r(J^P(v)) \ge l_t$. Taking the disjunction over all $a \in (g_s, g_t]$ gives the exact equivalence:
     $$\text{no such } v \iff l_t \;>\; M^P_{g_s, g_t}(r_s) := \max\bigl\{r(J^P(v)) : v \in K',\; g_s < \pi(v) \le g_t,\; l(J^P(v)) \le r_s\bigr\}$$
     (**$1$ dominance dimension**; empty max is $-\infty$).
   - *Opposite sides, $g_t < a \le g_s$:* symmetrically, $l_s > M^P_{g_t, g_s}(r_t)$ (**$1$ dominance dimension**).

2. **Event $(F, F)$ ($J^F(v)$ hits both $I_s$ and $I_t$):**
   - For $J^F(v) \in \mathcal{J}^F_b$: identical to Event $(P, P)$ with $\mathcal{J}^F_b$ replacing $\{J^P(v) : \pi(v)=a\}$ (defining $r^{F*}_b := \max_{J \in \mathcal{J}^F_b} r(J)$ and $l^{F*}_b := \min_{J \in \mathcal{J}^F_b} l(J)$). Notice that the same-side right constraints merge directly with Event $(P, P)$'s $F^R$ into a single scalar threshold $\widetilde{F}^R_{g_s, g_t}(l_s) := \max\{x \in \{r^*_a, r^{F*}_a : a \le \min(g_s, g_t)\} : x \ge l_s\} < l_t$, and likewise the same-side left constraints merge into a single scalar threshold $\widetilde{F}^L_{g_s, g_t}(r_s) := \min\{x \in \{l^*_a, l^{F*}_a : a > \max(g_s, g_t)\} : x \le r_s\} > r_t$ (**$0$ extra dimensions** beyond Event $(P, P)$'s $2$ same-side dimensions!). The opposite-side constraint adds **$1$ collapsed dominance dimension** $l_t > M^F_{g_s, g_t}(r_s)$ (if $g_s < g_t$) or $l_s > M^F_{g_t, g_s}(r_t)$ (if $g_t < g_s$).
   - For $J^F(v) \in \mathcal{J}^F_{\mathrm{free}}(g)$: can hit both $I_s$ and $I_t$ only if $g_s = g_t = g$. Since $S$ is an independent set, $I_s$ and $I_t$ are disjoint ($r_s < l_t$ or $r_t < l_s$). If $r_s < l_t$, then $\exists J \in \mathcal{J}^F_{\mathrm{free}}(g)$ hitting both $I_s$ and $I_t$ iff $\exists J : l(J) \le r_s \land r(J) \ge l_t$, whose negation is $l_t > M^{\mathrm{free}}_g(r_s) := \max\{r(J) : J \in \mathcal{J}^F_{\mathrm{free}}(g),\; l(J) \le r_s\}$; symmetrically if $r_t < l_s$, the negation is $l_s > M^{\mathrm{free}}_g(r_t)$. Thus, whenever $g_s = g_t$ and $\mathcal{J}^F_{\mathrm{free}}(g_s) \neq \emptyset$, the negation is:
     $$\bigl(r_s < l_t \land M^{\mathrm{free}}_{g_s}(r_s) < l_t\bigr) \;\lor\; \bigl(r_t < l_s \land M^{\mathrm{free}}_{g_s}(r_t) < l_s\bigr).$$
     Branching over the two orientations for each such pair $(i, j)$ creates at most $2^{n_s n_t} \le 2^{16} = 65{,}536 = \mathcal{O}(1)$ branches, each adding **$2$ dominance dimensions** per such pair $(i, j)$.

3. **Events $(P, F)$ and $(F, P)$ ($J^P(v)$ hits one overhang and $J^F(v)$ hits the other):**
   Crucially, because $J^P(v)$ is always pierced by $p_{\pi(v)}$, the condition $J^P(v) \cap I_s \neq \emptyset$ depends only on a single endpoint of $I_s$ — even when $J^F(v)$ is completely free!
   - *Subcase $\pi(v) \le g_s$:* $J^P(v) \cap I_s \neq \emptyset \iff r(J^P(v)) \ge l_s$. Collapsing over all $a \in \{1, \dots, g_s\}$ yields:
     $$\text{no } v \in K' \text{ with } \pi(v) \le g_s,\; J^P(v) \cap I_s \neq \emptyset,\; J^F(v) \cap I_t \neq \emptyset \iff l_s \;>\; A^R_{g_s}(I_t),$$
     where $A^R_g(I) := \max\{r(J^P(v)) : v \in K',\; |f(v)|=2,\; \pi(v) \le g,\; J^F(v) \cap I \neq \emptyset\}$ (**$1$ dominance dimension**).
   - *Subcase $\pi(v) > g_s$:* symmetrically, $r_s < A^L_{g_s}(I_t) := \min\{l(J^P(v)) : v \in K',\; |f(v)|=2,\; \pi(v) > g_s,\; J^F(v) \cap I_t \neq \emptyset\}$ (**$1$ dominance dimension**).
   - *Event $(F, P)$:* symmetrically, $l_t > A^R_{g_t}(I_s)$ and $r_t < A^L_{g_t}(I_s)$ (**$2$ dominance dimensions**).

   Total for Event $(P, F) \cup (F, P)$: **$4$ dominance dimensions** per pair $(i, j)$.

*(Note why $k = 2$ is sharp for this argument: for $k = 3$, a clique vertex $v \in K$ pierced once by $P$ can retain **two** free intervals $J_2(v), J_3(v)$ encoding an arbitrary non-Ferrers bipartite relation between $I_s$ and $I_t$ that cannot collapse to a 1D comparison of a scalar of $s$ against a scalar of $t$ — see Check 6 in `verify.py`.)*

---

## 6. Complexity Analysis

For every fixed type pair $(T_s, T_t)$ ($\mathcal{O}(\tau^8) = \mathcal{O}(1)$ with $\tau \le 32$):
1. **Prefix/suffix maxima ($M^P, M^F, M^{\mathrm{free}}$):** Each distinct interval list is sorted by left endpoint with prefix maxima of right endpoints in $\mathcal{O}(n \log n)$ time; each query $M(x)$ takes $\mathcal{O}(\log n)$ time by binary search. (Total across $\mathcal{O}(\tau^2)$ lists: $\mathcal{O}(n \log n)$.)
2. **Feature queries ($A^R_g(I), A^L_g(I)$):** For each fixed $g \in \{0, \dots, \tau\}$, store every $v \in K'$ with $|f(v)| = 2$ and $\pi(v) \le g$ as a 2D point $(l(J^F(v)), r(J^F(v)))$ with weight $r(J^P(v))$ in a static 2D orthogonal range-maximum tree ($\mathcal{O}(n \log n)$ build time and space; de Berg et al. 2008, Ch. 5). Since $J^F(v) \cap [l, r] \neq \emptyset \iff l(J^F(v)) \le r \land r(J^F(v)) \ge l$, each query $A^R_g([l, r])$ is a single query on $(-\infty, r] \times [l, +\infty)$, taking $\mathcal{O}(\log^2 n)$ time. Symmetrically for $A^L_g$ (range-minimum on $\pi(v) > g$). Total time for all features of $S'_{T_s} \cup S'_{T_t}$: $\mathcal{O}(n \log^2 n)$.
3. **Exact dominance dimension $D$:** For each pair $(i, j) \in [n_s] \times [n_t]$ ($n_s n_t \le 16$):
   - Same-side (`P,P` and `F,F` pierced merged): $2$ dimensions ($\widetilde{F}^R_{g_s, g_t}(l_s) < l_t$ and $\widetilde{F}^L_{g_s, g_t}(r_s) > r_t$, computed in $\mathcal{O}(\tau) = \mathcal{O}(1)$ time per vertex).
   - If $g_s \neq g_t$: $1$ (`P,P` opp.) $+ 1$ (`F,F` pierced opp.) $+ 0$ (`F,F` free) $+ 4$ (`P,F`/`F,P`) $= 6$ additional dimensions ($8$ total).
   - If $g_s = g_t$: $0$ (`P,P` opp.) $+ 0$ (`F,F` pierced opp.) $+ 2$ (`F,F` free, if nonempty) $+ 4$ (`P,F`/`F,P`) $\le 6$ additional dimensions ($\le 8$ total).

   Hence across every type pair and every orientation branch ($\le 2^{16} = \mathcal{O}(1)$), the dimension satisfies **$D \le 16 \times 8 = 128$** — an absolute constant independent of $n$ and $\tau$.
4. **Dominance emptiness:** Each branch asks whether there exist $s \in S'_{T_s}$ and $t \in S'_{T_t}$ such that $\phi_d(s) \prec_d \psi_d(t)$ for all $d \in [D]$ (where each $\prec_d$ is $<$ or $>$; negate coordinates if needed to make all inequalities $<$). For $D \ge 2$, building a static $D$-dimensional orthogonal range tree on $\{(\psi_1(t), \dots, \psi_D(t)) : t \in S'_{T_t}\}$ takes $\mathcal{O}(n \log^{D-1} n)$ time and space, and answering an open-box emptiness query $\prod_{d=1}^D (\phi_d(s), +\infty)$ takes $\mathcal{O}(\log^{D-1} n)$ time per $s$ (Bentley 1980; de Berg et al. 2008, Ch. 5, with fractional cascading; strict open inequalities are handled directly by upper-bound binary search on each level's sorted coordinate array without coordinate perturbation). For $D \in \{0, 1\}$, this takes $\mathcal{O}(n) = \mathcal{O}(n \log^{\max(0, D-1)} n)$ time (checking nonemptiness for $D = 0$, or comparing $\min_s \phi_1(s) < \max_t \psi_1(t)$ for $D = 1$).

Summing all phases:
$$\mathcal{O}(n \log^3 n) + \mathcal{O}(n \log n) + \mathcal{O}(\tau^8 \cdot 2^{16} \cdot n \log^{127} n) \;=\; \mathcal{O}(n \log^{127} n) \;=\; \mathcal{O}(n^{1+\epsilon}) \quad (\forall \epsilon > 0).$$
This completes the proof of Theorem 1. $\blacksquare$

*(Remark: The exponent $127$ is a worst-case upper bound from keeping all $4 \times 4$ overhang pairs separate and using standard fractional-cascaded range trees; no optimization of the constant factor in $\mathcal{O}(n \log^{O(1)} n)$ is needed to establish quasi-linear time.)*

---

## 7. Verification (`verify.py`)

Running `.venv/bin/python -B -W error -u targets/ducoffe-dmtcs6422-2int-split-diam/verify.py` (pure stdlib, strict AST zero-float and zero-`/` guard) executes 6 independent exact integer checks:
1. **`AST_ZERO_FLOAT_AND_NO_DIV_OK`:** Confirms zero float literals, zero `float` references, zero float libraries, and zero `/` or `/=` operators.
2. **`BG_PIERCING_EXACT_OK`:** Runs deterministic integer-weight `bg_pierce_2int` on non-Helly cliques and `200` random pairwise-intersecting `2`-interval cliques (`C = 8` and `C = 3`), checking `|P| ≤ 4C`, the exact invariant `2C · mw < W`, and the exact integer AM–GM doubling inequalities `∏ w_q ≥ 2^t` and `W_t (2C)^t ≤ m (2C + 1)^t`.
3. **`DEGREE_IE_AND_SPLIT_PARTITION_OK`:** Verifies exact equality between Lemma 1's inclusion–exclusion degree formula and brute-force degrees, and verifies Hammer–Simeone `K ⊔ S` validity on `150` random `2`-interval split graphs (incl. overlapping merged intervals, touching endpoints, and `1`-interval vertices).
4. **`END_TO_END_DIAMETER_EXACT_OK`:** Runs the complete algorithm (merge → IE degree → Hammer–Simeone → BG piercing `P` with `C = 8` → `K_s, K_t` core/overhang splitting → `U_s/U_t` filtering → exact merged same-side `F^R, F^L` + opposite-side `M^P, M^F` + same-gap `M^{free}` + `A^R, A^L` dominance check) against exact brute-force BFS diameter on `11` adversarial edge-case graphs (`diam = 1, 2, 3, ∞`, touching endpoints, universal vertex, overhanging cores, mixed `l = p_{a_L}` vs `l < p_{a_L}` overhangs, pure-core `n_u = 0` vertices, two distinct pierced points, and non-Helly `τ = 2` cliques) plus `250` random `2`-interval split graphs (`0` mismatches).
5. **`EXACT_DIM_BOUND_OK`:** Verifies the exact dominance dimension `D ≤ 128` independently of `n` and `|P|`.
6. **`NEGATIVE_CONTROL_K3_FREE_OK`:** Exhibits an explicit `k = 3` split graph whose pierced clique retains `2` free intervals encoding a `4 × 4` matrix with all `6` row pairs mutually incomparable, certifying that Case 3's scalar collapse is specific to `k = 2`.

---

## 8. References (Verified Live via CrossRef)

1. G. Ducoffe, M. Habib, and L. Viennot, *"Fast Diameter Computation within Split Graphs"*, *DMTCS* **23:3** #11 (2021), `arXiv:1910.03438v5`, `doi:10.46298/dmtcs.6422`.
2. N. Alon, *"Piercing $d$-intervals"*, *Discrete & Comput. Geom.* **19**(3), 333–334 (1998), `doi:10.1007/PL00009349`.
3. T. Kaiser, *"Transversals of $d$-intervals"*, *Discrete & Comput. Geom.* **18**(2), 195–203 (1997), `doi:10.1007/PL00009315`.
4. G. Tardos, *"Transversals of $2$-intervals, a topological approach"*, *Combinatorica* **15**(1), 123–134 (1995), `doi:10.1007/BF01294464`.
5. H. Brönnimann and M. T. Goodrich, *"Almost optimal set covers in finite VC-dimension"*, *Discrete & Comput. Geom.* **14**(4), 463–479 (1995), `doi:10.1007/BF02570718`.
6. P. L. Hammer and B. Simeone, *"The splittance of a graph"*, *Combinatorica* **1**(3), 275–284 (1981), `doi:10.1007/BF02579333`.
7. D. B. West and D. B. Shmoys, *"Recognizing graphs with fixed interval number is NP-complete"*, *Discrete Appl. Math.* **8**(3), 295–305 (1984), `doi:10.1016/0166-218X(84)90127-6`.
8. J. L. Bentley, *"Multidimensional divide-and-conquer"*, *Commun. ACM* **23**(4), 214–229 (1980), `doi:10.1145/358841.358850`.
9. M. de Berg, O. Cheong, M. van Kreveld, and M. Overmars, *Computational Geometry: Algorithms and Applications*, 3rd ed., Springer (2008), `doi:10.1007/978-3-540-77974-2` (Ch. 5).
10. G. Ducoffe, *"The power of interval models for computing graph centralities"*, *Romanian Journal of Information Technology and Automatic Control (RRIA)* **32**(4), 33–44 (2022), `doi:10.33436/v32i4y202203` (Theorem 3: SETH conditional lower bound ruling out truly subquadratic diameter algorithms for general sparse graphs of interval number $\le 2$).
