# Constant-Factor Thrifty Algorithms for Multistage $k$-Robust Minimum Cut, Steiner Tree, and Steiner Forest

## 1. Problem Statement and Main Results

Let $G = (V, E)$ be an undirected graph with non-negative edge costs $c : E \to \mathbb{R}_{\ge 0}$, let $U$ be a finite universe of $|U| = n$ demands, let $T \in \mathbb{Z}_{\ge 0}$ be the number of stages, let $n = k_0 \ge k_1 \ge \dots \ge k_T \ge 0$ be cardinality bounds, and let $1 = \lambda_0 \le \lambda_1 \le \dots \le \lambda_T$ be inflation parameters. Set $[T] := \{0, 1, \dots, T\}$.

Following Gupta, Nagarajan, and Vazirani (*"Thrifty Algorithms for Multistage Robust Optimization"*, `arXiv:1302.5445v1`, *IPCO 2013*, LNCS **7801**, pp. 217–228, `doi:10.1007/978-3-642-36694-9_19`), a **scenario-sequence** is a tuple $\mathbb{A} = (A_0, A_1, \dots, A_T)$ with $A_0 = U$ and $A_i \in \binom{U}{k_i}$ for all $i \in [T]$. Its prefix through day $i$ is $\mathbb{A}_i := (A_0, \dots, A_i)$, and the set of **active** demands on day $i$ is $\widehat{A}_i := \bigcap_{t=0}^i A_t$. A deterministic adaptive **strategy** $\Phi = (\phi_0, \phi_1, \dots, \phi_T)$ chooses an edge subset $\phi_i(\mathbb{A}_i) \subseteq E$ on day $i$ depending only on $\mathbb{A}_i$. Let $\phi_{\le T}(\mathbb{A}_T) := \bigcup_{i=0}^T \phi_i(\mathbb{A}_i)$. The strategy $\Phi$ is **feasible** if $\phi_{\le T}(\mathbb{A}_T)$ satisfies the covering requirement for $\widehat{A}_T$ on every scenario-sequence $\mathbb{A}$, and its worst-case cost is
$$\mathrm{RobCov}(\Phi) := \max_{\mathbb{A}} \sum_{i=0}^T \lambda_i \cdot c\big(\phi_i(\mathbb{A}_i)\big).$$
Let $\Phi^* = (\phi_0^*, \dots, \phi_T^*)$ denote an optimal feasible strategy and $\mathrm{OPT} := \mathrm{RobCov}(\Phi^*)$. A strategy is **thrifty** if it purchases edges on at most two stages (regardless of $T$).

We consider the three multistage $k$-robust network design problems of `arXiv:1302.5445v1` (§§3–5):
- **Minimum Cut:** A root $\rho \in V$ and terminal set $U \subseteq V \setminus \{\rho\}$ are given; feasibility requires $\phi_{\le T}(\mathbb{A}_T)$ to separate every vertex in $\widehat{A}_T$ from $\rho$ in $G$.
- **(Unrooted) Steiner Tree:** A terminal set $U \subseteq V$ is given; feasibility requires $\phi_{\le T}(\mathbb{A}_T)$ to connect all vertices in $\widehat{A}_T$ into a single connected component.
- **Steiner Forest:** An indexed collection $U = P = \{(s_p, t_p)\}_{p \in P}$ of terminal pairs in $V \times V$ (allowing repeated pairs or $s_p = t_p$) is given; feasibility requires $\phi_{\le T}(\mathbb{A}_T)$ to connect $s_p$ and $t_p$ for every $p \in \widehat{A}_T$.

In `arXiv:1302.5445v1` (Abstract and §1), Gupta, Nagarajan, and Vazirani obtained $O(\min\{T, \log n, \log \lambda_{\max}\})$-approximate thrifty algorithms for these three problems and posed the following open conjecture:

> *"We show similar thrifty algorithms for multi-stage $k$-robust Steiner tree, Steiner forest, and minimum-cut. For these problems our approximation guarantees are $O(\min\{ T, \log n, \log \lambda_{\max} \})$, where $\lambda_{\max}$ is the maximum inflation over all the stages. We conjecture that these problems also admit $O(1)$-approximate thrifty algorithms."*

We settle this conjecture affirmatively for all three problems, with deterministic, strongly polynomial-time thrifty algorithms whose approximation factors are absolute constants independent of $T$, $n$, and $\lambda_{\max}$ (and without requiring geometric inflation scaling $\lambda_{j+1} \ge r \lambda_j$):

- **Theorem 1 (Multistage $k$-Robust Minimum Cut):** Deterministic strongly polynomial-time thrifty algorithm with worst-case approximation ratio at most $\frac{833}{16} < 53$.
- **Theorem 2 (Multistage $k$-Robust Unrooted Steiner Tree):** Deterministic strongly polynomial-time thrifty algorithm with worst-case approximation ratio at most $12$ (and $8$ for the rooted variant).
- **Theorem 3 (Multistage $k$-Robust Steiner Forest):** For any fixed rational $\varepsilon > 0$, deterministic strongly polynomial-time thrifty algorithm with worst-case approximation ratio at most $16(1 + \varepsilon)$ (e.g., $17$ for $\varepsilon = 1/16$).

In all three theorems, the algorithm computes $j^* := \arg\min_{t \in [T]} (\lambda_t k_t)$ in $O(T)$ time (linear in the input specification) and acts only on days $0$ and $j^*$. Whenever $j^* = 0$, days $0$ and $j^*$ coincide and merge into a single stage-$0$ purchase (taking the union of edge sets, whose cost is at most the sum of the two costs since $\lambda_0 = 1$), which acts on at most $1 \le 2$ stages and is therefore still thrifty.

---

## 2. Master Lemma: Bayes-Conditioned Fractional Cover

When $k_T \ge 1$, define
$$j^* := \arg\min_{t \in [T]} (\lambda_t k_t), \qquad \tau_0 := \frac{\mathrm{OPT}}{\lambda_{j^*} k_{j^*}}.$$
For any edge subset $F \subseteq E$, let $\chi(F) \in \{0, 1\}^E$ denote its characteristic vector. For any $v \in V \setminus \{\rho\}$ and $S \subseteq V \setminus \{\rho\}$, let $\mathrm{mc}_G(S)$ denote the minimum cost of an edge set separating $S$ from $\rho$ in $G$, and write $\mathrm{mc}_G(v) := \mathrm{mc}_G(\{v\})$.

**Lemma 1 (Master Lemma — Bayes-Conditioned Fractional Cover).**
Assume $k_T \ge 1$ (and $k_T \ge 2$ for Unrooted Steiner Tree). Let $S \subseteq U$ be any non-empty subset of demands (with $|S| \ge 2$ for Unrooted Steiner Tree). Then there exist fractional edge vectors $x, z \in \mathbb{R}_{\ge 0}^E$ with costs
$$c(x) \le \max\Big(1,\; \frac{|S|}{\lambda_{j^*} k_{j^*}}\Big) \cdot \mathrm{OPT} \le \mathrm{OPT} + |S| \cdot \tau_0, \qquad c(z) \le \max\Big(1,\; \frac{2|S|}{\lambda_{j^*} k_{j^*}}\Big) \cdot \mathrm{OPT} \le \mathrm{OPT} + 2|S| \cdot \tau_0,$$
such that:
1. **(Minimum Cut):** For every $v \in S$ and every $v$-$\rho$ path $P$ in $G$, $\sum_{e \in P} x_e \ge 1$. Consequently,
   $$\mathrm{mc}_G(S) \le c(x) \le \mathrm{OPT} + |S| \cdot \tau_0.$$
2. **(Steiner Forest):** For every pair $p = (s_p, t_p) \in S$ and every cut $C \subsetneq V$ separating $s_p$ and $t_p$ (i.e., $|\{s_p, t_p\} \cap C| = 1$), $\sum_{e \in \partial(C)} x_e \ge 1$. Consequently, the undirected Steiner Forest cut-LP value satisfies
   $$\mathrm{LP}_{\mathrm{SF}}(S) \le c(x) \le \mathrm{OPT} + |S| \cdot \tau_0.$$
3. **(Unrooted Steiner Tree, $k_T \ge 2$):** For every cut $C \subsetneq V$ separating $S$ (i.e., $C \cap S \neq \emptyset$ and $S \setminus C \neq \emptyset$), $\sum_{e \in \partial(C)} z_e \ge 1$. Consequently, the undirected Steiner Tree cut-LP value satisfies
   $$\mathrm{LP}_{\mathrm{ST}}(S) \le c(z) \le \mathrm{OPT} + 2|S| \cdot \tau_0.$$

*Proof.*
**Case 1: $|S| \le k_T$.**
Since $n = k_0 \ge k_1 \ge \dots \ge k_T \ge |S|$, fix any deterministic nested scenario-sequence $\mathbb{A} = (A_0, A_1, \dots, A_T)$ with $U = A_0 \supseteq A_1 \supseteq \dots \supseteq A_T \supseteq S$ and $|A_i| = k_i$. Then $\widehat{A}_T = A_T \supseteq S$. By feasibility of $\Phi^*$, the integral vector $x := z := \sum_{i=0}^T \chi(\phi_i^*(\mathbb{A}_i))$ satisfies all three covering conditions (1)–(3), with cost
$$c(x) = \sum_{i=0}^T c\big(\phi_i^*(\mathbb{A}_i)\big) \le \sum_{i=0}^T \lambda_i c\big(\phi_i^*(\mathbb{A}_i)\big) \le \mathrm{OPT},$$
since $\lambda_i \ge 1$ for all $i \in [T]$.

**Case 2: $|S| > k_T$.**
Since $k_0 = |U| \ge |S| > k_T$, there is a smallest index $j \in \{1, \dots, T\}$ such that $k_j \le |S|$. By minimality of $j$, $k_0 \ge k_1 \ge \dots \ge k_{j-1} \ge |S| \ge k_j \ge \dots \ge k_T \ge 1$.
Fix a deterministic nested prefix $U = A_0 \supseteq A_1 \supseteq \dots \supseteq A_{j-1} \supseteq S$ with $|A_i| = k_i$ for $0 \le i \le j - 1$. Let $\Omega$ be the finite set of all nested chains $(A_j, A_{j+1}, \dots, A_T)$ satisfying
$$S \supseteq A_j \supseteq A_{j+1} \supseteq \dots \supseteq A_T \qquad \text{with } |A_i| = k_i \text{ for all } j \le i \le T,$$
equipped with the uniform probability distribution. Every $\mathbb{A} = (A_0, \dots, A_{j-1}, A_j, \dots, A_T)$ in $\Omega$ is a valid scenario-sequence with active final set $\widehat{A}_T = \bigcap_{i=0}^T A_i = A_T \subseteq S$.

Define $x, z \in \mathbb{R}_{\ge 0}^E$ by
$$x_e := \sum_{i=0}^{j-1} \chi_e\big(\phi_i^*(\mathbb{A}_i)\big) + \sum_{i=j}^T \frac{|S|}{k_i} \cdot \mathbb{E}_{\mathbb{A}}\Big[\chi_e\big(\phi_i^*(\mathbb{A}_i)\big)\Big], \qquad z_e := \sum_{i=0}^{j-1} \chi_e\big(\phi_i^*(\mathbb{A}_i)\big) + 2 \sum_{i=j}^T \frac{|S|}{k_i} \cdot \mathbb{E}_{\mathbb{A}}\Big[\chi_e\big(\phi_i^*(\mathbb{A}_i)\big)\Big].$$

*Cost bounds:* For every realization $\mathbb{A} \in \Omega$, because $\lambda_i \ge 1$ for $0 \le i \le j - 1$ and $\frac{1}{k_i} = \frac{\lambda_i}{\lambda_i k_i} \le \frac{\lambda_i}{\lambda_{j^*} k_{j^*}}$ for $j \le i \le T$, we have
$$\sum_{i=0}^{j-1} c\big(\phi_i^*(\mathbb{A}_i)\big) + \sum_{i=j}^T \frac{|S|}{k_i} c\big(\phi_i^*(\mathbb{A}_i)\big) \le \sum_{i=0}^{j-1} \lambda_i c\big(\phi_i^*(\mathbb{A}_i)\big) + \frac{|S|}{\lambda_{j^*} k_{j^*}} \sum_{i=j}^T \lambda_i c\big(\phi_i^*(\mathbb{A}_i)\big) \le \max\Big(1,\; \frac{|S|}{\lambda_{j^*} k_{j^*}}\Big) \cdot \mathrm{OPT}.$$
Taking expectations over $\mathbb{A} \in \Omega$ gives $c(x) \le \max\big(1, \frac{|S|}{\lambda_{j^*} k_{j^*}}\big)\mathrm{OPT} \le \mathrm{OPT} + |S|\tau_0$. Replacing $|S|$ by $2|S|$ on $j \le i \le T$ gives $c(z) \le \max\big(1, \frac{2|S|}{\lambda_{j^*} k_{j^*}}\big)\mathrm{OPT} \le \mathrm{OPT} + 2|S|\tau_0$.

*Symmetry and Bayes identity:* By invariance of the uniform distribution on $\Omega$ under all permutations of $S$, the marginal of $A_T$ is uniform over $\binom{S}{k_T}$, so $\Pr[p \in A_T] = \frac{k_T}{|S|} > 0$ for every $p \in S$. Likewise, for any $i \in \{j, \dots, T\}$ and any fixed realization of $\mathbb{A}_i = (A_0, \dots, A_i)$ in the support of $\Omega$, the extensions $(A_{i+1}, \dots, A_T)$ are uniform over all nested chains inside $A_i$, so by symmetry under all permutations of $A_i$, the conditional marginal of $A_T$ given $\mathbb{A}_i$ is uniform over $\binom{A_i}{k_T}$. Hence for every $p \in S$ and every $i \in \{j, \dots, T\}$,
$$\Pr[p \in A_T \mid \mathbb{A}_i] = \frac{k_T}{k_i} \cdot \mathbf{1}[p \in A_i].$$
Because $\phi_i^*(\mathbb{A}_i)$ is determined solely by $\mathbb{A}_i$, for any non-negative function $g(\mathbb{A}_i) \ge 0$ the tower property of conditional expectation yields
$$\mathbb{E}\big[g(\mathbb{A}_i) \mid p \in A_T\big] = \frac{\mathbb{E}\big[g(\mathbb{A}_i) \cdot \Pr[p \in A_T \mid \mathbb{A}_i]\big]}{\Pr[p \in A_T]} = \frac{|S|}{k_T} \cdot \mathbb{E}\Big[g(\mathbb{A}_i) \cdot \frac{k_T}{k_i} \mathbf{1}[p \in A_i]\Big] = \frac{|S|}{k_i} \mathbb{E}\big[g(\mathbb{A}_i)\mathbf{1}[p \in A_i]\big] \le \frac{|S|}{k_i} \mathbb{E}\big[g(\mathbb{A}_i)\big]. \tag{$\star$}$$
For $0 \le i \le j - 1$, $\mathbb{A}_i$ is deterministic, so $\mathbb{E}[g(\mathbb{A}_i) \mid \mathcal{E}] = g(\mathbb{A}_i)$ for every positive-probability event $\mathcal{E}$.

*Feasibility for (1) Minimum Cut:* Fix $v \in S$ and any $v$-$\rho$ path $P$. Whenever $v \in A_T$, feasibility of $\Phi^*$ requires $\phi_{\le T}^*(\mathbb{A}_T)$ to separate $v$ from $\rho$, so $\sum_{i=0}^T \sum_{e \in P} \chi_e(\phi_i^*(\mathbb{A}_i)) \ge 1$. Taking conditional expectation given $\{v \in A_T\}$ and applying $(\star)$ to each $g(\mathbb{A}_i) = \chi_e(\phi_i^*(\mathbb{A}_i))$ gives
$$1 \le \sum_{e \in P} \sum_{i=0}^T \mathbb{E}\big[\chi_e(\phi_i^*(\mathbb{A}_i)) \mid v \in A_T\big] \le \sum_{e \in P} x_e.$$
By max-flow/min-cut exactness of the fractional $S$-$\rho$ cut LP, $\mathrm{mc}_G(S) \le c(x) \le \mathrm{OPT} + |S|\tau_0$.

*Feasibility for (2) Steiner Forest:* Fix $p = (s_p, t_p) \in S$ and any cut $C \subsetneq V$ separating $s_p$ and $t_p$. Whenever $p \in A_T$, feasibility of $\Phi^*$ requires $\phi_{\le T}^*(\mathbb{A}_T)$ to connect $s_p$ and $t_p$, so $\sum_{i=0}^T \sum_{e \in \partial(C)} \chi_e(\phi_i^*(\mathbb{A}_i)) \ge 1$. Taking conditional expectation given $\{p \in A_T\}$ and applying $(\star)$ gives $\sum_{e \in \partial(C)} x_e \ge 1$, hence $\mathrm{LP}_{\mathrm{SF}}(S) \le c(x) \le \mathrm{OPT} + |S|\tau_0$.

*Feasibility for (3) Unrooted Steiner Tree ($k_T \ge 2$):* Fix any cut $C \subsetneq V$ separating $S$, and write $S = S_1 \sqcup S_2$ with $S_1 := S \cap C$ and $S_2 := S \setminus C$. Without loss of generality (swapping $C$ with $V \setminus C$ if necessary, which preserves $\partial(C)$), assume $1 \le |S_1| \le |S_2|$, so $|S_1| \le |S|/2$. Fix an arbitrary vertex $u \in S_1$ and define the event
$$\mathcal{E}_u := \{ u \in A_T \;\land\; A_T \cap S_2 \neq \emptyset \}.$$
Whenever $\mathcal{E}_u$ occurs, $C$ separates $A_T$, so by feasibility of $\Phi^*$, $\sum_{i=0}^T \sum_{e \in \partial(C)} \chi_e(\phi_i^*(\mathbb{A}_i)) \ge 1$. Since $A_T$ is uniform over $\binom{S}{k_T}$,
$$\Pr[\mathcal{E}_u] = \Pr[u \in A_T] \cdot \big(1 - \Pr[A_T \subseteq S_1 \mid u \in A_T]\big) = \frac{k_T}{|S|} \left(1 - \frac{\binom{|S_1|-1}{k_T-1}}{\binom{|S|-1}{k_T-1}}\right).$$
If $|S_1| < k_T$, then $\binom{|S_1|-1}{k_T-1} = 0$, so the parenthesized factor is $1 > \frac{1}{2}$. If $|S_1| \ge k_T \ge 2$, then because $2(|S_1| - 1) \le |S| - 2 < |S| - 1$ and $|S_1| \le |S|$,
$$\frac{\binom{|S_1|-1}{k_T-1}}{\binom{|S|-1}{k_T-1}} = \prod_{r=0}^{k_T-2} \frac{|S_1| - 1 - r}{|S| - 1 - r} \le \frac{|S_1| - 1}{|S| - 1} < \frac{1}{2}.$$
Hence in all cases $\Pr[\mathcal{E}_u] > \frac{k_T}{2|S|}$. Meanwhile, since $\mathcal{E}_u \subseteq \{u \in A_T\}$, for every $i \in \{j, \dots, T\}$,
$$\Pr[\mathcal{E}_u \mid \mathbb{A}_i] \le \Pr[u \in A_T \mid \mathbb{A}_i] = \frac{k_T}{k_i} \mathbf{1}[u \in A_i].$$
Therefore, for every $i \in \{j, \dots, T\}$ and $e \in E$,
$$\mathbb{E}\big[\chi_e(\phi_i^*(\mathbb{A}_i)) \mid \mathcal{E}_u\big] = \frac{\mathbb{E}\big[\chi_e(\phi_i^*(\mathbb{A}_i)) \Pr[\mathcal{E}_u \mid \mathbb{A}_i]\big]}{\Pr[\mathcal{E}_u]} \le \frac{k_T / k_i}{k_T / (2|S|)} \mathbb{E}\big[\chi_e(\phi_i^*(\mathbb{A}_i))\big] = \frac{2|S|}{k_i} \mathbb{E}\big[\chi_e(\phi_i^*(\mathbb{A}_i))\big],$$
while for $0 \le i \le j - 1$, $\mathbb{E}[\chi_e(\phi_i^*(\mathbb{A}_i)) \mid \mathcal{E}_u] = \chi_e(\phi_i^*(\mathbb{A}_i))$. Summing over $i \in [T]$ and $e \in \partial(C)$ yields $1 \le \sum_{e \in \partial(C)} z_e$, hence $\mathrm{LP}_{\mathrm{ST}}(S) \le c(z) \le \mathrm{OPT} + 2|S|\tau_0$. $\square$

---

## 3. Theorem 1: $< 53$-Approximate Thrifty Algorithm for Multistage $k$-Robust Minimum Cut

We first prove a self-contained flow-redistribution lemma for undirected graphs (adapted from Gupta, Nagarajan, and Ravi, *ICALP 2010*, `doi:10.1007/978-3-642-14165-2_23`, full version `arXiv:0912.1045v3` Lemma 4.5, with explicit path-pruning before star collapse and a compactness limit as $P \to \infty$ handling arbitrary real supplies $\varepsilon_v \in (0, 1]$ and integer rounding with zero loss).

**Lemma 2 (Undirected Flow Redistribution Lemma).**
Let $H = (V, E, c)$ be a capacitated undirected graph and $X \subseteq V$ a non-empty terminal set such that $\mathrm{mc}_H(u, v) \ge 1$ for all distinct $u, v \in X$. Let $\varepsilon_v \in (0, 1]$ for each $v \in X$, and let $\ell \in \mathbb{Z}$ satisfy $1 \le \ell \le \sum_{v \in X} \varepsilon_v$. Then there exist a subset $W \subseteq X$ with $1 \le |W| \le \ell$, supplies $s(v) \in [0, \varepsilon_v / 4]$ for all $v \in X$, and nonnegative directed arc flows $f = (f(a, b), f(b, a))_{e=\{a, b\} \in E} \in \mathbb{R}_{\ge 0}^{2|E|}$ in $H$ such that:
1. $f(a, b) + f(b, a) \le c(e)$ for every undirected edge $e = \{a, b\} \in E$;
2. for every $u \in X \setminus W$, net outflow $\sum_{b : \{u, b\} \in E} (f(u, b) - f(b, u)) = s(u)$; for every $v \in V \setminus X$, net outflow $\sum_{b : \{v, b\} \in E} (f(v, b) - f(b, v)) = 0$; and for every $w \in W$, net inflow $\mathrm{in}_f(w) := \sum_{a : \{a, w\} \in E} (f(a, w) - f(w, a)) \ge 0$ (hence $\sum_{w \in W} \mathrm{in}_f(w) = \sum_{u \in X \setminus W} s(u)$);
3. the total supply routed to $W$ (counting self-routed supply $s(w)$ at $w \in W$) satisfies
   $$\sum_{v \in X} s(v) \ge \frac{1 - e^{-1}}{4} \cdot \ell.$$

*Proof.*
Fix any integer $P \ge 2|X| + 1$. For each $v \in X$, set $\hat{\varepsilon}_v := \lfloor P \varepsilon_v \rfloor \in \mathbb{Z}_{\ge 0}$, let $X_+ := \{v \in X : \hat{\varepsilon}_v \ge 1\}$, and let $q := \sum_{v \in X_+} \hat{\varepsilon}_v$. Then
$$q > \sum_{v \in X} (P \varepsilon_v - 1) \ge P \ell - |X| \ge (|X| + 1)\ell > \ell.$$
Construct an auxiliary capacitated undirected graph $H^{(P)}$ from $H$ by attaching, to each $v \in X_+$, $\hat{\varepsilon}_v - 1$ new leaf vertices via edges of capacity $1$. For each $v \in X_+$, let $C_v$ denote the star consisting of $v$ and its $\hat{\varepsilon}_v - 1$ new leaves (and set $C_v := \emptyset$ for $v \in X \setminus X_+$), and let $X^{(P)} := \biguplus_{v \in X} C_v$ (so $|X^{(P)}| = q$). Every pair of distinct terminals $x, y \in X^{(P)}$ satisfies $\mathrm{mc}_{H^{(P)}}(x, y) \ge 1$: if they belong to the same star $C_v$, the leaf edge has capacity $1$; otherwise any $x$-$y$ cut either cuts a leaf edge (capacity $1$) or separates their distinct parent vertices in $H$ (capacity $\ge 1$).

*Fractional Steiner-tree packing:* Let $\mathcal{T}$ be the finite family of Steiner trees (connected spanning subgraphs without cycles) in $H^{(P)}$ spanning $X^{(P)}$. Consider the primal packing LP $\max \{ \sum_{T \in \mathcal{T}} \lambda_T : \sum_{T \ni e} \lambda_T \le c(e)\;\forall e \in E(H^{(P)}), \;\lambda \ge 0 \}$ and its dual $\min \{ \sum_e c(e) w_e : \sum_{e \in T} w_e \ge 1\;\forall T \in \mathcal{T}, \; w \ge 0 \}$. (Note that if $c(e) = 0$, then $\lambda_T = 0$ for every $T \ni e$, so the primal is bounded.) For any dual-feasible $w \ge 0$, every Steiner tree on $X^{(P)}$ has $w$-cost at least $1$, so by the integrality gap $\le 2$ of the undirected Steiner Tree cut-LP (Agrawal–Klein–Ravi 1995, `doi:10.1137/S0097539792236237`; Goemans–Williamson 1995, `doi:10.1137/S0097539793242618`), $\mathrm{LP}_{\mathrm{ST}, w}(X^{(P)}) \ge \frac{1}{2}$. Because $\mathrm{mc}_{H^{(P)}}(x, y) \ge 1$ for all distinct $x, y \in X^{(P)}$, every cut separating $X^{(P)}$ has capacity at least $1$, meaning $c$ is feasible for $\mathrm{LP}_{\mathrm{ST}, w}(X^{(P)})$ and hence $\sum_e c(e) w_e \ge \frac{1}{2}$. By strong LP duality (scaling down if strictly larger than $1/2$), there exist $\lambda_T \ge 0$ with $\sum_{T \in \mathcal{T}} \lambda_T = \frac{1}{2}$ and $\sum_{T \in \mathcal{T}} \lambda_T \chi(T) \le c$.

*Random sampling and Euler-tour routing:* Draw $\ell$ terminals independently and uniformly with replacement from $X^{(P)}$ to form $W^{(P)} \subseteq X^{(P)}$ ($1 \le |W^{(P)}| \le \ell$). Set $h := \lfloor q / \ell \rfloor \ge 1$ and $s_P := \min\big(\frac{1}{h}, \frac{1}{P}\big)$. For each tree $T \in \mathcal{T}$ with $\lambda_T > 0$, fix an oriented Euler tour $\tau_T$ of $T$ (traversing each undirected edge of $T$ once in each direction), inducing a cyclic ordering of the $q$ terminals of $X^{(P)}$ by first visit; this partitions $\tau_T$ into $q$ arc-disjoint directed segments between consecutive terminals. Call a terminal $x \in X^{(P)}$ **$T$-close** if at least one of the $h$ consecutive terminals $x, \mathrm{next}(x), \dots, \mathrm{next}^{h-1}(x)$ along $\tau_T$ belongs to $W^{(P)}$. Define a nonnegative directed flow $f_T$ on $\tau_T$ as a sum of directed paths: each $T$-close terminal $x \in X^{(P)}$ routes $s_P$ units of flow forward along $\tau_T$ to its nearest terminal in $W^{(P)}$ (zero hops if $x \in W^{(P)}$; at most $h - 1$ segments otherwise). Each directed segment of $\tau_T$ is traversed by at most $h - 1$ terminals, so every directed arc $(a, b)$ of $\tau_T$ carries at most $(h - 1) s_P < h \cdot \frac{1}{h} = 1$ unit of flow. Consequently, on every undirected edge $e = \{a, b\} \in T$, the scaled nonnegative arc flows $\frac{1}{2} f_T$ satisfy $\frac{1}{2}\big(f_T(a, b) + f_T(b, a)\big) < 1$.

Combine the path-decomposed nonnegative flows as $f^{(P)} := \frac{1}{2} \sum_{T \in \mathcal{T}} \lambda_T f_T$. Because $\sum_T \lambda_T \chi(T) \le c$, every undirected edge $e = \{a, b\} \in E(H^{(P)})$ satisfies
$$f^{(P)}(a, b) + f^{(P)}(b, a) \le \sum_{T \ni e} \lambda_T \le c(e),$$
and each terminal $x \in X^{(P)}$ originates total supply at most $\frac{1}{2}\big(\sum_T \lambda_T\big) s_P = \frac{1}{4} s_P \le \frac{1}{4P}$. For each $T$ and each $x \in X^{(P)}$,
$$\Pr[x \text{ is } T\text{-close}] = 1 - \Big(1 - \frac{h}{q}\Big)^\ell \ge 1 - e^{-\ell h / q}.$$
Therefore, the expected total routed supply across $X^{(P)}$ is at least
$$\frac{1}{4} \cdot q s_P \cdot \big(1 - e^{-\ell h / q}\big) = \frac{1}{4} \cdot \min\Big(\frac{q}{h}, \frac{q}{P}\Big) \cdot \big(1 - e^{-\ell h / q}\big) \ge \frac{1}{4} \cdot \Big(\ell - \frac{|X|}{P}\Big) \cdot \Big(1 - e^{-(1 - \ell/(P\ell - |X|))}\Big),$$
using $\frac{q}{h} \ge \ell$, $\frac{q}{P} > \ell - \frac{|X|}{P}$, and $\frac{\ell h}{q} > 1 - \frac{\ell}{q} > 1 - \frac{\ell}{P\ell - |X|}$. Fix a realization $W^{(P)}$ achieving at least this expectation, and set
$$W_P := \big\{ v \in X : C_v \cap W^{(P)} \neq \emptyset \big\} \qquad (1 \le |W_P| \le |W^{(P)}| \le \ell).$$

*Path pruning before star collapse:* For every $v \in X$, let $s_P(v)$ be the total supply originated in $f^{(P)}$ by all terminals $x \in C_v$, so $0 \le s_P(v) \le \hat{\varepsilon}_v \cdot \frac{1}{4P} \le \frac{\varepsilon_v}{4}$ and $\sum_{v \in X} s_P(v)$ equals the total routed supply of $f^{(P)}$. Before collapsing stars, **delete from $f^{(P)}$ every directed flow path whose start vertex $x$ lies in $C_w$ for any $w \in W_P$** (re-assigning those paths' supply as self-routed at $w \in W_P$ using zero edges of $H$). Let $\widehat{f}^{(P)}$ denote the remaining nonnegative path-flow. Removing nonnegative paths only decreases nonnegative arc flows, so $\widehat{f}^{(P)}(a, b) + \widehat{f}^{(P)}(b, a) \le c(e)$ continues to hold on every edge $e = \{a, b\} \in E(H^{(P)})$. Moreover, every remaining path in $\widehat{f}^{(P)}$ starts at some $x \in C_u$ with $u \in X \setminus W_P$ and ends at some $y \in W^{(P)} \subseteq \bigcup_{w \in W_P} C_w$.

Now collapse each star $C_v$ onto its parent vertex $v \in X$ by discarding all leaf edges of $H^{(P)} \setminus H$, and define the nonnegative directed arc flow $f_P \in \mathbb{R}_{\ge 0}^{2|E|}$ on $H$ by taking the restriction of $\widehat{f}^{(P)}$ to the directed arcs of $H$. Check all constraints on $(s_P, f_P)$:
- For every undirected edge $e = \{a, b\} \in E(H)$, $f_P(a, b) + f_P(b, a) = \widehat{f}^{(P)}(a, b) + \widehat{f}^{(P)}(b, a) \le c(e)$.
- Every directed path in $\widehat{f}^{(P)}$ collapses to a directed walk in $H$ from its parent $u \in X \setminus W_P$ to its destination parent $w \in W_P$. Hence no walk starts or ends in $V \setminus X$ (net outflow $0$ at every $v \in V \setminus X$), no walk ends in $X \setminus W_P$ (net outflow equals $s_P(u)$ at every $u \in X \setminus W_P$), and no walk starts in $W_P$ (net inflow $\mathrm{in}_{f_P}(w) \ge 0$ equals the total weight of walks ending at $w$ for every $w \in W_P$).
- The total supply $\sum_{v \in X} s_P(v) \ge \frac{1}{4}\big(\ell - \frac{|X|}{P}\big)\big(1 - e^{-(1 - \ell/(P\ell - |X|))}\big)$ is unchanged.

*Compactness limit as $P \to \infty$:* Because there are only finitely many subsets $W \subseteq X$ with $1 \le |W| \le \ell$, some fixed $W$ satisfies $W_P = W$ for infinitely many $P \ge 2|X| + 1$. For this fixed $W$, the feasible region $\mathcal{K}_W \subseteq \mathbb{R}^{|X| + 2|E|}$ of pairs $(s, f)$ with $s \in \mathbb{R}_{\ge 0}^X$ and $f = (f(a, b), f(b, a))_{e=\{a, b\} \in E} \in \mathbb{R}_{\ge 0}^{2|E|}$ satisfying $0 \le s(v) \le \varepsilon_v / 4$ ($\forall v \in X$), condition (1) ($f(a, b) + f(b, a) \le c(e)$), and condition (2) (exact linear conservation equations on $V \setminus W$ and $\mathrm{in}_f(w) \ge 0$ on $W$) is closed and bounded (each $s(v) \in [0, 1/4]$ and $f(a, b) \in [0, c(e)]$), hence compact. Passing to a convergent subsequence of $(s_P, f_P) \in \mathcal{K}_W$ as $P \to \infty$ yields $(s, f) \in \mathcal{K}_W$ satisfying (1), (2), and $\sum_{v \in X} s(v) \ge \frac{1 - e^{-1}}{4} \cdot \ell$. $\square$

---

**Theorem 1 (Multistage $k$-Robust Minimum Cut).**
There is a deterministic, strongly polynomial-time thrifty (2-stage) algorithm for multistage $k$-robust minimum cut with worst-case approximation ratio at most $\frac{833}{16} < 53$.

*Algorithm.*
If $k_T = 0$, do nothing (cost $0 = \mathrm{OPT}$). Otherwise ($k_T \ge 1$):
1. Compute $j^* := \arg\min_{t \in [T]} (\lambda_t k_t)$ in $O(T)$ time and compute $\mathrm{mc}_G(v)$ for every $v \in U$ via $n$ max-flow computations. If $\max_{v \in U} \mathrm{mc}_G(v) = 0$, delete all $0$-cost edges on day $0$ (cost $0 = \mathrm{OPT}$).
2. Form the candidate threshold set $\Theta := \{0\} \cup \{\mathrm{mc}_G(v) : v \in U\} \cup \{1 + \max_{v \in U} \mathrm{mc}_G(v)\}$ ($|\Theta| \le n + 2$).
3. For each $\theta \in \Theta$, define $N_\theta := \{v \in U : \mathrm{mc}_G(v) \ge \theta\}$, compute a minimum $N_\theta$-$\rho$ cut $F_\theta := \mathrm{MinCut}_G(N_\theta)$, and compute the exact worst-case upper bound
   $$\mathrm{UB}(\theta) := c(F_\theta) + \lambda_{j^*} \cdot \max_{A \in \binom{U}{k_{j^*}}} \sum_{u \in A \setminus N_\theta} \mathrm{mc}_G(u),$$
   evaluated in $O(n \log n)$ time by summing the $\min(k_{j^*}, |U \setminus N_\theta|)$ largest values of $\mathrm{mc}_G(u)$ over $u \in U \setminus N_\theta$.
4. Choose $\theta^* := \arg\min_{\theta \in \Theta} \mathrm{UB}(\theta)$, and execute the thrifty strategy:
   - **Day $0$:** delete $F_{\theta^*}$.
   - **Day $j^*$:** for each $u \in A_{j^*} \setminus N_{\theta^*}$, delete a minimum $u$-$\rho$ cut in $G$. *(If $j^* = 0$, take the union of both day-$0$ edge sets in a single stage-$0$ purchase.)*
   - **All other days:** do nothing.

*Proof of Theorem 1.*
*Feasibility and runtime:* Every final active vertex $v \in \widehat{A}_T \subseteq A_{j^*}$ lies either in $N_{\theta^*}$ (separated on day $0$ by $F_{\theta^*}$) or in $A_{j^*} \setminus N_{\theta^*}$ (separated on day $j^*$). The algorithm executes at most $2n + 2$ max-flow computations (strongly polynomial time), acts on at most $2$ stages (only $1$ stage if $j^* = 0$), and has worst-case cost at most $\mathrm{UB}(\theta^*)$.

*Approximation bound:* If $\mathrm{OPT} = 0$, then since $k_T \ge 1$ every $v \in U$ appears in $A_T$ for some scenario-sequence, forcing $\mathrm{mc}_G(v) = 0$ for all $v \in U$, so Step 1 returns cost $0$. Now assume $\mathrm{OPT} > 0$, so $\tau_0 := \frac{\mathrm{OPT}}{\lambda_{j^*} k_{j^*}} > 0$ (and $\tau_0 \le \mathrm{OPT}$ since $\lambda_{j^*} \ge 1, k_{j^*} \ge 1$). Set $C := 17$ and $N := \{v \in U : \mathrm{mc}_G(v) \ge C \tau_0\}$. Then $N = N_{\tilde{\theta}}$ for some $\tilde{\theta} \in \Theta$ (specifically $\tilde{\theta} := \min\{\mathrm{mc}_G(v) : v \in N\}$ if $N \neq \emptyset$, or $1 + \max_{v \in U} \mathrm{mc}_G(v)$ if $N = \emptyset$). Every $u \in U \setminus N$ has $\mathrm{mc}_G(u) < C \tau_0$, so the day-$j^*$ term in $\mathrm{UB}(\tilde{\theta})$ is at most $\lambda_{j^*} k_{j^*} \cdot C \tau_0 = C \cdot \mathrm{OPT} = 17 \cdot \mathrm{OPT}$. It remains to prove $M := \mathrm{mc}_G(N) < \frac{561}{16} \mathrm{OPT}$.

If $N = \emptyset$ or $M = 0$, this is trivial. Otherwise, let $g$ be a maximum flow from $N$ to $\rho$ in $G$ of value $|g| = M$. After canceling opposite arc flows and directed flow cycles, $g$ uses at most one orientation of each undirected edge (hence $g(a, b) + g(b, a) \le c(e)$) and decomposes into simple directed paths $\mathcal{P}$ from $N$ to $\rho$ with positive weights $w(P) > 0$. For each $v \in N$, let $g(v) := \sum_{P \in \mathcal{P} : \mathrm{start}(P) = v} w(P)$, so $\sum_{v \in N} g(v) = M$. Partition $N$ into
$$N_{\mathrm{big}} := \{v \in N : g(v) > C \tau_0\}, \qquad S_{\mathrm{sm}} := \{v \in N \setminus N_{\mathrm{big}} : g(v) > 0\}.$$

1. *Bounding $N_{\mathrm{big}}$:* If $N_{\mathrm{big}} = \emptyset$, then $M_{\mathrm{big}} := 0 \le \frac{17}{16}\mathrm{OPT}$. Otherwise, retaining only the paths of $\mathcal{P}$ starting in $N_{\mathrm{big}}$ yields a feasible $N_{\mathrm{big}}$-$\rho$ flow of value $M_{\mathrm{big}} := \sum_{v \in N_{\mathrm{big}}} g(v) \le \mathrm{mc}_G(N_{\mathrm{big}})$. Since $g(v) > C \tau_0$ for all $v \in N_{\mathrm{big}}$, we have $|N_{\mathrm{big}}| \tau_0 \le \frac{1}{C} M_{\mathrm{big}}$. Applying Lemma 1(1) to $N_{\mathrm{big}}$ gives
   $$M_{\mathrm{big}} \le \mathrm{mc}_G(N_{\mathrm{big}}) \le \mathrm{OPT} + |N_{\mathrm{big}}| \tau_0 \le \mathrm{OPT} + \frac{1}{C} M_{\mathrm{big}} \implies M_{\mathrm{big}} \le \frac{C}{C - 1} \mathrm{OPT} = \frac{17}{16} \mathrm{OPT}.$$

2. *Bounding $S_{\mathrm{sm}}$:* Let $K := \sum_{v \in S_{\mathrm{sm}}} g(v) = M - M_{\mathrm{big}}$. If $K < C \tau_0$, then $K < C \cdot \mathrm{OPT} = 17 \mathrm{OPT} < 34 \mathrm{OPT}$ immediately. Assume now $K \ge C \tau_0$, and set $\varepsilon_v := \frac{g(v)}{C \tau_0} \in (0, 1]$ for all $v \in S_{\mathrm{sm}}$ and integer $\ell := \lfloor \frac{K}{C \tau_0} \rfloor \ge 1$. Then $\ell \le \sum_{v \in S_{\mathrm{sm}}} \varepsilon_v$ and $K < (\ell + 1) C \tau_0$.

   For any two distinct $u, v \in S_{\mathrm{sm}} \subseteq N$, every $u$-$v$ cut in $G$ has $\rho$ on one side and thus separates either $u$ or $v$ from $\rho$; hence $\mathrm{mc}_G(u, v) \ge \min(\mathrm{mc}_G(u), \mathrm{mc}_G(v)) \ge C \tau_0$. Scaling edge capacities of $G$ by $\frac{1}{C \tau_0}$, applying Lemma 2 to $X := S_{\mathrm{sm}}$ with supplies $\varepsilon_v$ and integer $\ell$, and scaling back by $C \tau_0$, we obtain a subset $W \subseteq S_{\mathrm{sm}}$ ($1 \le |W| \le \ell$), supplies $s(v) \in [0, g(v)/4]$ for all $v \in S_{\mathrm{sm}}$, and nonnegative arc flows $f_{\mathrm{red}}$ in $G$ satisfying $f_{\mathrm{red}}(a, b) + f_{\mathrm{red}}(b, a) \le c(e)$, net outflow $s(u)$ at every $u \in S_{\mathrm{sm}} \setminus W$, net outflow $0$ at every $v \in V \setminus S_{\mathrm{sm}}$ (including $\rho$), net inflow $\mathrm{in}_{f_{\mathrm{red}}}(w) \ge 0$ at every $w \in W$, and
   $$\sum_{v \in S_{\mathrm{sm}}} s(v) \ge \frac{1 - e^{-1}}{4} \cdot \ell \cdot C \tau_0.$$

   Construct a feasible $W$-$\rho$ flow $h$ in $G$:
   - Let $\widetilde{g}$ be obtained from the paths of $\mathcal{P}$ starting in $S_{\mathrm{sm}}$ by scaling the weight of every path starting at $v \in S_{\mathrm{sm}}$ by $\frac{4 s(v)}{g(v)} \in [0, 1]$. Then $\widetilde{g}(a, b) + \widetilde{g}(b, a) \le c(e)$ on every edge $e = \{a, b\}$, with net outflow $4 s(v)$ at each $v \in S_{\mathrm{sm}}$, net inflow $4 \sum_{v \in S_{\mathrm{sm}}} s(v)$ at $\rho$, and $0$ everywhere else.
   - Let $\widetilde{f}$ be obtained by reversing every directed arc of $f_{\mathrm{red}}$ and multiplying by $4$, i.e., $\widetilde{f}(a, b) := 4 f_{\mathrm{red}}(b, a)$. Then $\widetilde{f}(a, b) + \widetilde{f}(b, a) \le 4 c(e)$ on every edge $e = \{a, b\}$, with net inflow $4 s(u)$ at each $u \in S_{\mathrm{sm}} \setminus W$, net outflow $4 \mathrm{in}_{f_{\mathrm{red}}}(w) \ge 0$ at each $w \in W$, and $0$ everywhere else (including $\rho$).
   - Set $h := \frac{1}{5}(\widetilde{g} + \widetilde{f})$. For every edge $e = \{a, b\}$, $h(a, b) + h(b, a) \le \frac{1}{5}(c(e) + 4c(e)) = c(e)$. At every $u \in S_{\mathrm{sm}} \setminus W$, net outflow is $\frac{1}{5}(4 s(u) - 4 s(u)) = 0$; at every $v \notin S_{\mathrm{sm}} \cup \{\rho\}$, net outflow is $0$; at every $w \in W$, net outflow is $\frac{4}{5}(s(w) + \mathrm{in}_{f_{\mathrm{red}}}(w)) \ge 0$; and the total inflow at $\rho$ is
     $$|h| = \frac{4}{5} \sum_{v \in S_{\mathrm{sm}}} s(v) \ge \frac{1 - e^{-1}}{5} \cdot C \cdot \ell \tau_0.$$

   Since $e > 1 + 1 + \frac{1}{2} = \frac{5}{2}$, we have $1 - e^{-1} > \frac{3}{5}$, and thus for $C = 17$, $\frac{1 - e^{-1}}{5} C > \frac{3 \cdot 17}{25} = \frac{51}{25} > 2$. Combining weak max-flow/min-cut duality with Lemma 1(1) applied to $W$ ($|W| \le \ell$) yields
   $$2 \ell \tau_0 < |h| \le \mathrm{mc}_G(W) \le \mathrm{OPT} + |W| \tau_0 \le \mathrm{OPT} + \ell \tau_0 \implies \ell \tau_0 < \mathrm{OPT}.$$
   Hence $K < (\ell + 1) C \tau_0 = C(\ell \tau_0) + C \tau_0 < 2 C \cdot \mathrm{OPT} = 34 \cdot \mathrm{OPT}$.

Combining (1) and (2), $M = M_{\mathrm{big}} + K < \big(\frac{17}{16} + 34\big)\mathrm{OPT} = \frac{561}{16}\mathrm{OPT}$, so
$$\mathrm{UB}(\theta^*) \le \mathrm{UB}(\tilde{\theta}) < \frac{561}{16}\mathrm{OPT} + 17\mathrm{OPT} = \frac{833}{16}\mathrm{OPT} < 53 \cdot \mathrm{OPT}. \qquad \square$$

---

## 4. Theorem 2: $12$-Approximate Thrifty Algorithm for Multistage $k$-Robust Steiner Tree

We first record the exact metric ball-packing dual bound used for both Steiner Tree and Steiner Forest.

**Lemma 3 (Disjoint Metric Ball-Packing Dual Bound).**
Let $G = (V, E, c)$ be an undirected edge-weighted graph, $R > 0$, and $W \subseteq V$ a subset such that $d_G(u, v) \ge 2R$ for all distinct $u, v \in W$.
1. *(Steiner Tree):* If $|W| \ge 2$, then $\mathrm{LP}_{\mathrm{ST}}(W) \ge R \cdot |W|$.
2. *(Steiner Forest):* If $S_r$ is a set of terminal pairs such that every $w \in W$ is an endpoint of some pair $(s, t) \in S_r$ with $d_G(s, t) > R$, then $\mathrm{LP}_{\mathrm{SF}}(S_r) \ge R \cdot |W|$.

*Proof.*
For each $u \in W$ and $t \in [0, R)$, define the cut $B(u, t) := \{z \in V : d_G(u, z) \le t\}$. Because $d_G(u, v) \ge 2R > t$ for all $v \in W \setminus \{u\}$, every $B(u, t)$ contains $u$ and misses $W \setminus \{u\}$ (separating $W$ when $|W| \ge 2$), and in (2) misses $u$'s mate since $d_G(s, t) > R > t$ (separating a pair in $S_r$).

Integrating unit dual weight over $t \in [0, R)$ for each $u \in W$ (equivalently, discretizing at the finitely many breakpoints $\{d_G(u, z) : z \in V, d_G(u, z) < R\} \cup \{0, R\}$) yields a non-negative dual vector $y$ of total objective value $\sum_C y_C = R \cdot |W|$. For any edge $e = \{a, b\} \in E$, a fixed $u \in W$ with $d_G(u, a) \le d_G(u, b)$ satisfies $e \in \partial(B(u, t))$ iff $d_G(u, a) \le t < d_G(u, b)$, contributing dual load $\mu_u(e) := \max\big(0, \min(R, d_G(u, b)) - d_G(u, a)\big)$.
- No two distinct $u, v \in W$ can both satisfy $d_G(u, a) < R$ and $d_G(v, a) < R$, else $d_G(u, v) \le d_G(u, a) + d_G(v, a) < 2R$, a contradiction; similarly at most one vertex of $W$ lies at distance $< R$ from $b$.
- If at most one $u \in W$ has $\mu_u(e) > 0$, then $\sum_{w \in W} \mu_w(e) = \mu_u(e) \le d_G(u, b) - d_G(u, a) \le c(e)$.
- If two distinct $u, v \in W$ have $\mu_u(e) > 0$ and $\mu_v(e) > 0$, then without loss of generality $d_G(u, a) < R$, $d_G(v, b) < R$, $d_G(u, b) \ge R$, and $d_G(v, a) \ge R$. By the triangle inequality, $2R \le d_G(u, v) \le d_G(u, a) + c(e) + d_G(v, b)$, so
  $$\mu_u(e) + \mu_v(e) = \big(R - d_G(u, a)\big) + \big(R - d_G(v, b)\big) = 2R - \big(d_G(u, a) + d_G(v, b)\big) \le c(e).$$
Thus $y$ is dual-feasible, and LP weak duality gives $\mathrm{LP}_{\mathrm{ST}}(W) \ge R \cdot |W|$ (resp. $\mathrm{LP}_{\mathrm{SF}}(S_r) \ge R \cdot |W|$). $\square$

---

**Theorem 2 (Multistage $k$-Robust Unrooted Steiner Tree).**
There is a deterministic, strongly polynomial-time thrifty (2-stage) algorithm for multistage $k$-robust (unrooted) Steiner tree with worst-case approximation ratio at most $12$. *(For rooted Steiner tree with root $r \in V$, the same method gives an $8$-approximation.)*

*Algorithm.*
If $k_T \le 1$, do nothing (cost $0 = \mathrm{OPT}$). Otherwise ($k_T \ge 2$); for any feasible instance, all terminals in $U$ lie in one connected component of $G$, so $d_G(u, v) < \infty$ for all $u, v \in U$.
1. Fix an arbitrary ordering $u_1, \dots, u_n$ of $U$, compute $j^* := \arg\min_{t \in [T]} (\lambda_t k_t)$ in $O(T)$ time, and compute all-pairs shortest-path distances $d_G(u, v)$ for $u, v \in U$. If $\max_{u, v \in U} d_G(u, v) = 0$, buy a $0$-cost spanning forest on the $0$-cost edges on day $0$ (cost $0 = \mathrm{OPT}$).
2. Form the candidate threshold set $\Theta := \{0\} \cup \{d_G(u, v) : u, v \in U\}$ ($|\Theta| \le \binom{n}{2} + 1$).
3. For each $\theta \in \Theta$, build the greedy maximal $\theta$-net $N_\theta \subseteq U$ by scanning $u_1, \dots, u_n$ in order and adding $u_t$ to $N_\theta$ iff $d_G(u_t, v) > \theta$ for all previously added $v \in N_\theta$. Compute a minimum spanning tree $\mathrm{MST}_G(N_\theta)$ in the metric completion $(N_\theta, d_G)$ (realized as a union of shortest paths $F_\theta \subseteq E$ with $c(F_\theta) \le c(\mathrm{MST}_G(N_\theta))$), and evaluate the exact worst-case upper bound
   $$\mathrm{UB}(\theta) := c(\mathrm{MST}_G(N_\theta)) + \lambda_{j^*} \cdot \max_{A \in \binom{U}{k_{j^*}}} \sum_{u \in A} d_G(u, N_\theta),$$
   computed in $O(n \log n)$ time by summing the $k_{j^*}$ largest values of $d_G(u, N_\theta)$ over $u \in U$.
4. Choose $\theta^* := \arg\min_{\theta \in \Theta} \mathrm{UB}(\theta)$, and execute the thrifty strategy:
   - **Day $0$:** buy $F_{\theta^*}$.
   - **Day $j^*$:** for each $u \in A_{j^*}$, buy a shortest path in $G$ from $u$ to a nearest vertex in $N_{\theta^*}$. *(If $j^* = 0$, buy the union of both edge sets in a single stage-$0$ purchase.)*
   - **All other days:** do nothing.

*Proof of Theorem 2.*
*Feasibility and runtime:* Since $U \neq \emptyset$, $N_{\theta^*} \neq \emptyset$, and $F_{\theta^*}$ connects all vertices of $N_{\theta^*}$ into a single component (trivially if $|N_{\theta^*}| = 1$). On day $j^*$, every vertex of $\widehat{A}_T \subseteq A_{j^*}$ is connected to $N_{\theta^*}$, connecting all of $\widehat{A}_T$. There are at most $\binom{n}{2} + 1$ thresholds, so the algorithm runs in strongly polynomial time and achieves worst-case cost at most $\mathrm{UB}(\theta^*)$.

*Approximation bound:* If $\mathrm{OPT} = 0$, every pair $\{u, v\} \subseteq U$ appears in $A_T$ for some scenario-sequence ($k_T \ge 2$), forcing $d_G(u, v) = 0$ for all $u, v \in U$, and Step 1 returns cost $0$. Now assume $\mathrm{OPT} > 0$, so $\tau_0 := \frac{\mathrm{OPT}}{\lambda_{j^*} k_{j^*}} > 0$. Snap $6 \tau_0$ down to
$$\tilde{\theta} := \max\big(\{0\} \cup \{d_G(u, v) : u, v \in U,\; d_G(u, v) \le 6 \tau_0\}\big) \in \Theta.$$
For every pair $u, v \in U$, $d_G(u, v) > \tilde{\theta} \iff d_G(u, v) > 6\tau_0$. Hence the deterministic greedy loop produces the exact same maximal net $N := N_{\tilde{\theta}}$ satisfying $d_G(u, v) > 6 \tau_0 = 2(3 \tau_0)$ for all distinct $u, v \in N$ and $d_G(w, N) \le \tilde{\theta} \le 6 \tau_0$ for all $w \in U$.

The day-$j^*$ term in $\mathrm{UB}(\tilde{\theta})$ is therefore at most $\lambda_{j^*} k_{j^*} \cdot 6 \tau_0 = 6 \cdot \mathrm{OPT}$. For day $0$:
- If $|N| = 1$, then $c(\mathrm{MST}_G(N)) = 0$, so $\mathrm{UB}(\theta^*) \le \mathrm{UB}(\tilde{\theta}) \le 6 \cdot \mathrm{OPT} \le 12 \cdot \mathrm{OPT}$.
- If $|N| \ge 2$, Lemma 3(1) with $R := 3\tau_0$ gives $\mathrm{LP}_{\mathrm{ST}}(N) \ge 3 |N| \tau_0$, while Lemma 1(3) applied to $S := N$ gives $\mathrm{LP}_{\mathrm{ST}}(N) \le \mathrm{OPT} + 2|N|\tau_0$. Combining both inequalities yields
  $$3 |N| \tau_0 \le \mathrm{LP}_{\mathrm{ST}}(N) \le \mathrm{OPT} + 2|N|\tau_0 \implies |N|\tau_0 \le \mathrm{OPT} \implies \mathrm{LP}_{\mathrm{ST}}(N) \le 3 \cdot \mathrm{OPT}.$$
  By the parsimonious property (Goemans–Bertsimas 1993, `doi:10.1007/BF01580607`, Thm. 1), $\mathrm{LP}_{\mathrm{ST}}(N)$ equals the undirected spanning-tree cut-LP on the metric completion $(N, d_G)$ (any feasible $\tilde{x}$ satisfies $\tilde{x}(E(V_1, \dots, V_p)) \ge p/2 \ge (p-1)/2$ for every $p$-partition of $N$, so $2\tilde{x}$ lies in Edmonds' spanning-tree dominant), yielding $c(\mathrm{MST}_G(N)) \le 2 \cdot \mathrm{LP}_{\mathrm{ST}}(N) \le 6 \cdot \mathrm{OPT}$. *(Equivalently, one may run the $2$-approximate Steiner tree algorithm of Agrawal–Klein–Ravi 1995 / Goemans–Williamson 1995 on $N$, also costing $\le 2\,\mathrm{LP}_{\mathrm{ST}}(N) \le 6 \cdot \mathrm{OPT}$.)*

Thus $\mathrm{UB}(\theta^*) \le \mathrm{UB}(\tilde{\theta}) \le 6 \cdot \mathrm{OPT} + 6 \cdot \mathrm{OPT} = 12 \cdot \mathrm{OPT}$.

*(Remark on Rooted Steiner Tree: When a fixed root $r \in V$ is given and every $v \in \widehat{A}_T$ must be connected to $r$ with $k_T \ge 1$, initialize $N := \{r\}$ before running the greedy $4\tau_0$-net loop over $U$. Then $d_G(u, r) > 4\tau_0$ for all $u \in N \setminus \{r\}$, so the disjoint $2\tau_0$-balls around $N \setminus \{r\}$ all exclude $r$ and separate $N$ (giving $\mathrm{LP}_{\mathrm{ST}}(N) \ge 2|N \setminus \{r\}|\tau_0$), while conditioning on $\{v \in A_T\}$ in Lemma 1 removes the factor of $2$ on $N \setminus \{r\}$ (giving $\mathrm{LP}_{\mathrm{ST}}(N) \le \mathrm{OPT} + |N \setminus \{r\}|\tau_0$). Hence $|N \setminus \{r\}|\tau_0 \le \mathrm{OPT}$, $\mathrm{MST}_G(N) \le 2\,\mathrm{LP}_{\mathrm{ST}}(N) \le 4\cdot\mathrm{OPT}$, and day $j^*$ costs at most $4\cdot\mathrm{OPT}$, for a total $8$-approximation.)* $\square$

---

## 5. Theorem 3: $16(1 + \varepsilon)$-Approximate Thrifty Algorithm for Multistage $k$-Robust Steiner Forest

For Steiner Forest, the demand universe $U = P = \{(s_p, t_p)\}_{p \in P}$ is an indexed collection of terminal pairs in $V \times V$ (allowing duplicate pairs or $s_p = t_p$). The graph $G$ may be disconnected; for any feasible instance with $k_T \ge 1$, each pair $(s_p, t_p) \in P$ lies in a single connected component ($d_G(s_p, t_p) < \infty$). For any collection $Q$ of vertex pairs, $G / Q$ denotes the graph obtained by adding zero-cost edges connecting each pair in $Q$.

**Subroutine $\mathsf{SFNet}(G, P, \widehat{\mathrm{OPT}})$** (following `arXiv:0912.1045v3` §6 and `arXiv:1302.5445v1` §5, using stage-independent constant thresholds):
Given a positive guess $\widehat{\mathrm{OPT}} > 0$, set $\widehat{\tau} := \frac{\widehat{\mathrm{OPT}}}{\lambda_{j^*} k_{j^*}}$, $\gamma := 4 \widehat{\tau}$, $\beta := 8 \widehat{\tau} = 2\gamma$, and initialize $S_r \gets \emptyset$, $W \gets \emptyset$, and multiset (or deduplicated set) $S_f \gets \emptyset$:
1. While there exists a pair $p = (s_p, t_p) \in P$ with $d_{G / (S_r \cup S_f)}(s_p, t_p) > \beta$:
   - Add $p$ to $S_r$.
   - If there exists $w \in W$ with $d_G(s_p, w) < \gamma$, add the fake pair $(s_p, w)$ to $S_f$; otherwise add $s_p$ to $W$.
   - If there exists $w' \in W$ with $d_G(t_p, w') < \gamma$, add $(t_p, w')$ to $S_f$; otherwise add $t_p$ to $W$.
2. Compute a $2$-approximate Steiner forest $F_r \subseteq E$ for $S_r$ using the strongly polynomial primal-dual algorithm of Agrawal–Klein–Ravi (1995) / Goemans–Williamson (1995) (satisfying $c(F_r) \le 2 \cdot \mathrm{LP}_{\mathrm{SF}}(S_r)$), and let $F_f \subseteq E$ be the union of shortest paths in $G$ connecting each pair in $S_f$. Output $\phi_0(\widehat{\mathrm{OPT}}) := F_r \cup F_f$.

**Lemma 4 (Witness Counting, cf. `arXiv:0912.1045v3` Lemma 6.3).**
In any execution of $\mathsf{SFNet}(G, P, \widehat{\mathrm{OPT}})$ with $\beta = 2\gamma$, the final sets satisfy $|W| \ge |S_r| \ge |S_f|$ (whether $S_f$ is tracked as a multiset or deduplicated set) and every distinct $w, w' \in W$ satisfy $d_G(w, w') \ge \gamma$.

*Proof.*
A vertex is added to $W$ only when its distance in $G$ to every previously added vertex in $W$ is at least $\gamma$, so $d_G(w, w') \ge \gamma$ for all distinct $w, w' \in W$. Build an auxiliary multigraph $H = (W, E_H)$ incrementally as each pair $p = (s_p, t_p)$ is added to $S_r$: let $x \in W$ be $s_p$ (if $s_p$ was added to $W$) or its blocker $w \in W$ with $d_G(s_p, w) < \gamma$; similarly let $y \in W$ be $t_p$ or its blocker $w' \in W$ with $d_G(t_p, w') < \gamma$; add edge $(x, y)$ to $E_H$.

By induction on iterations, any two vertices in the same connected component of $H$ have distance $0$ in $G / (S_r \cup S_f)$ (each iteration adds $p$ to $S_r$ and adds $(s_p, x)$ or $(t_p, y)$ to $S_f$ whenever $x \neq s_p$ or $y \neq t_p$, identifying $x$ and $y$ in $G / (S_r \cup S_f)$). Suppose for contradiction that some iteration creates a cycle (or self-loop) in $H$; then immediately prior to adding $p = (s_p, t_p)$, $x$ and $y$ already belonged to the same connected component of $H$, so $d_{G/(S_r \cup S_f)}(x, y) = 0$. By the triangle inequality,
$$d_{G/(S_r \cup S_f)}(s_p, t_p) \le d_G(s_p, x) + d_{G/(S_r \cup S_f)}(x, y) + d_G(y, t_p) < \gamma + 0 + \gamma = 2\gamma = \beta,$$
contradicting the while-loop condition $d_{G/(S_r \cup S_f)}(s_p, t_p) > \beta$. Thus $H$ is acyclic, so $|S_r| = |E_H| \le |W|$ (in fact $|S_r| \le |W| - 1$ whenever $S_r \neq \emptyset$). Finally, each of the $|S_r|$ pairs contributes two endpoints, each placed either in $W$ or in $S_f$; hence $|W| + |S_f| = 2|S_r|$ as a multiset (and $|W| + |S_f| \le 2|S_r|$ as a set), yielding $|S_f| \le 2|S_r| - |W| \le |S_r|$. $\square$

---

**Theorem 3 (Multistage $k$-Robust Steiner Forest).**
For any fixed rational $\varepsilon > 0$, there is a deterministic, strongly polynomial-time thrifty (2-stage) algorithm for multistage $k$-robust Steiner forest with worst-case approximation ratio at most $16(1 + \varepsilon)$ (in particular, $17$ for $\varepsilon = 1/16$).

*Algorithm.*
If $k_T = 0$, do nothing (cost $0 = \mathrm{OPT}$). Otherwise ($k_T \ge 1$):
1. Compute $j^* := \arg\min_{t \in [T]} (\lambda_t k_t)$ in $O(T)$ time. If $d_G(s_p, t_p) = 0$ for all $p \in P$, buy all $0$-cost edges on day $0$ (cost $0 = \mathrm{OPT}$).
2. Let $m := |E|$ and form the strongly polynomial grid of guesses
   $$\mathcal{G} := \Big\{\, c(e) \cdot (1 + \varepsilon)^q \;\Big|\; e \in E,\; c(e) > 0,\; q \in \big\{0, 1, \dots, \lceil \log_{1+\varepsilon} m \rceil\big\} \,\Big\}, \qquad |\mathcal{G}| = O\Big(\frac{m \log m}{\varepsilon}\Big).$$
   *(For fixed rational $\varepsilon > 0$, every $(1 + \varepsilon)^q$ with $0 \le q \le \lceil \log_{1+\varepsilon} m \rceil$ has $O(\log m)$-bit numerator and denominator, so all arithmetic is strongly polynomial.)*
3. For each guess $\widehat{\mathrm{OPT}} \in \mathcal{G}$, run $\mathsf{SFNet}(G, P, \widehat{\mathrm{OPT}})$ to obtain $\phi_0(\widehat{\mathrm{OPT}})$ and compute the explicit worst-case upper bound $\mathrm{UB}(\widehat{\mathrm{OPT}}) := c(\phi_0(\widehat{\mathrm{OPT}})) + 8 \widehat{\mathrm{OPT}}$.
4. Choose $\widehat{\mathrm{OPT}}^* := \arg\min_{\widehat{\mathrm{OPT}} \in \mathcal{G}} \mathrm{UB}(\widehat{\mathrm{OPT}})$, and execute the thrifty strategy:
   - **Day $0$:** buy $\phi_0(\widehat{\mathrm{OPT}}^*)$.
   - **Day $j^*$:** for each $p = (s_p, t_p) \in A_{j^*}$, buy a shortest $(s_p, t_p)$-path in $G / \phi_0(\widehat{\mathrm{OPT}}^*)$. *(If $j^* = 0$, buy the union of both edge sets in a single stage-$0$ purchase.)*
   - **All other days:** do nothing.

*Proof of Theorem 3.*
*Feasibility, runtime, and upper-bound validity:* Because $\phi_0(\widehat{\mathrm{OPT}})$ connects every pair in $S_r \cup S_f$, upon termination of the while loop we have $d_{G / \phi_0(\widehat{\mathrm{OPT}})}(s_p, t_p) \le d_{G / (S_r \cup S_f)}(s_p, t_p) \le \beta = 8 \widehat{\tau}$ for every $p \in P$. Hence on day $j^*$, connecting all $k_{j^*}$ pairs in $A_{j^*}$ (which contains $\widehat{A}_T$) costs at most $\lambda_{j^*} k_{j^*} \cdot 8 \widehat{\tau} = 8 \widehat{\mathrm{OPT}}$, so every candidate $\widehat{\mathrm{OPT}} \in \mathcal{G}$ produces a feasible thrifty strategy of worst-case cost at most $\mathrm{UB}(\widehat{\mathrm{OPT}})$. Each call to $\mathsf{SFNet}$ runs in strongly polynomial time and $|\mathcal{G}| = O(\frac{m \log m}{\varepsilon})$, so the overall algorithm is strongly polynomial.

*Correctness of the guess grid $\mathcal{G}$:* Assume $\mathrm{OPT} > 0$. Let $e^* \in E$ be a maximum-cost edge ever bought by the optimal strategy $\Phi^*$ on any scenario-sequence. Since $\lambda_i \ge 1$ for all $i$, $\mathrm{OPT} \ge c(e^*) > 0$. Conversely, let $E_{\le e^*} := \{e \in E : c(e) \le c(e^*)\}$; because every $p \in P$ appears in $A_T$ for some scenario-sequence ($k_T \ge 1$) and $\Phi^*$ connects $p$ using only edges in $E_{\le e^*}$, buying all of $E_{\le e^*}$ on day $0$ (at inflation $\lambda_0 = 1$) is a feasible strategy of cost at most $|E_{\le e^*}| \cdot c(e^*) \le m \cdot c(e^*)$. Therefore $c(e^*) \le \mathrm{OPT} \le m \cdot c(e^*)$, so some guess $\widehat{\mathrm{OPT}} \in \mathcal{G}$ satisfies $\mathrm{OPT} \le \widehat{\mathrm{OPT}} \le (1 + \varepsilon)\mathrm{OPT}$.

*Approximation bound at $\widehat{\mathrm{OPT}} \in [\mathrm{OPT}, (1 + \varepsilon)\mathrm{OPT}]$:* Set $\widehat{\tau} := \frac{\widehat{\mathrm{OPT}}}{\lambda_{j^*} k_{j^*}} \ge \tau_0$, $\gamma = 4\widehat{\tau}$, $\beta = 8\widehat{\tau}$. In $\mathsf{SFNet}(G, P, \widehat{\mathrm{OPT}})$:
- Every $w \in W$ is an endpoint of some pair $(s, t) \in S_r$ whose residual distance in the then-current contracted graph exceeded $\beta = 8\widehat{\tau}$ when $(s, t)$ was added to $S_r$, so $d_G(s, t) > 8\widehat{\tau} > 2\widehat{\tau}$. Moreover, every distinct $w, w' \in W$ satisfy $d_G(w, w') \ge \gamma = 4\widehat{\tau} = 2(2\widehat{\tau})$ (Lemma 4). Applying Lemma 3(2) with $R := 2\widehat{\tau}$ and Lemma 4 ($|W| \ge |S_r|$) gives
  $$\mathrm{LP}_{\mathrm{SF}}(S_r) \ge 2 |W| \widehat{\tau} \ge 2 |S_r| \widehat{\tau}.$$
- On the other hand, Lemma 1(2) applied to $S := S_r$ (trivially $0$ if $S_r = \emptyset$) gives
  $$\mathrm{LP}_{\mathrm{SF}}(S_r) \le \mathrm{OPT} + |S_r| \tau_0 \le \widehat{\mathrm{OPT}} + |S_r| \widehat{\tau}.$$
- Combining these two inequalities:
  $$2 |S_r| \widehat{\tau} \le \mathrm{LP}_{\mathrm{SF}}(S_r) \le \widehat{\mathrm{OPT}} + |S_r| \widehat{\tau} \implies |S_r| \widehat{\tau} \le \widehat{\mathrm{OPT}} \quad \text{and} \quad \mathrm{LP}_{\mathrm{SF}}(S_r) \le 2 \widehat{\mathrm{OPT}}.$$
- Since every fake pair in $S_f$ has $G$-distance $< \gamma = 4\widehat{\tau}$ and $|S_f| \le |S_r|$ (Lemma 4), the day-$0$ cost is
  $$c\big(\phi_0(\widehat{\mathrm{OPT}})\big) \le 2 \cdot \mathrm{LP}_{\mathrm{SF}}(S_r) + |S_f| \cdot 4\widehat{\tau} \le 4\widehat{\mathrm{OPT}} + 4|S_r|\widehat{\tau} \le 8\widehat{\mathrm{OPT}}.$$

Therefore $\mathrm{UB}(\widehat{\mathrm{OPT}}^*) \le \mathrm{UB}(\widehat{\mathrm{OPT}}) \le 8\widehat{\mathrm{OPT}} + 8\widehat{\mathrm{OPT}} = 16\widehat{\mathrm{OPT}} \le 16(1 + \varepsilon)\mathrm{OPT}$. $\square$

---

## 6. Computational Verification (`verify.py`)

The standalone zero-float Python verification script `verify.py` (executed with `.venv/bin/python -B -W error -u targets/gupta-1302.5445-thrifty-robust-steiner/verify.py`) verifies the algebraic and algorithmic components of the proof using exact `fractions.Fraction` arithmetic:
1. **Strict AST zero-float & zero-`/` guard:** Bans floating-point literals, `float` references, and `/` or `/=` operators throughout `verify.py`.
2. **Exact rational constants & unrooted probability bound:** Verifies $1 - e^{-1} > \frac{3}{5}$, Min-Cut bound $\frac{833}{16} < 53$, Steiner Tree bound $12$, Steiner Forest bound $16(1 + \varepsilon)$, and $\Pr[\mathcal{E}_u] > \frac{k_T}{2|S|}$ across all $2{,}366$ triples ($2 \le k_T < |S| \le 25$, $1 \le |S_1| \le \lfloor |S|/2 \rfloor$).
3. **Exact multistage minimax `OPT` & Master Lemma exhaustion (including $0 < j^* < T$, $j^* = 0$, $j^* = T$, and non-nested scenario-sequences):** Solves concrete $T = 3$ instances exactly via minimax DP for all three problems (including instances where `OPT` acts on all $4$ stages `[0, 1, 2, 3]` and interior $j^* = 1$ / boundary $j^* = 0$), verifying Lemma 1's path/cut feasibility and cost bounds over every subset $S \subseteq U$, exact feasibility and worst-case cost across all non-nested scenario-sequences, and nontrivial net / fake-pair blocking with dual ball-packing checks (Lemma 3 & Lemma 4).
4. **Lemma 2 path-pruning & combined flow verification:** Explicitly demonstrates on the $3$-cycle ($P = 7, q = 21, \ell = 3$) why un-pruned star collapse yields negative net inflow ($-\frac{5}{28}$), verifies that deleting paths starting in $\bigcup_{w \in W_P} C_w$ restores $\mathrm{in}_{f_P}(w) \ge 0$ for all $w \in W_P$ with exact capacity constraints and preserved supply, and verifies exact conservation and edge capacities of the combined flow $h = \frac{1}{5}(\widetilde{g} + \widetilde{f})$.
5. **Full Theorem 3 guess-grid $\mathcal{G}$ & primal-dual Goemans–Williamson verification:** Runs the complete Theorem 3 guess-grid algorithm with an exact primal-dual Goemans–Williamson $2$-approximation subroutine on a disconnected graph with zero-cost edges, $s_p = t_p$, duplicate pairs, interior $j^* = 1$, and all non-nested scenario-sequences.

---

## References

- A. Agrawal, P. Klein, and R. Ravi, *"When Trees Collide: An Approximation Algorithm for the Generalized Steiner Problem on Networks"*, *SIAM Journal on Computing* **24**(3):440–456, 1995 (`doi:10.1137/S0097539792236237`).
- M. X. Goemans and D. J. Bertsimas, *"Survivable Networks, Linear Programming Relaxations and the Parsimonious Property"*, *Mathematical Programming* **60**(1–3):145–166, 1993 (`doi:10.1007/BF01580607`).
- M. X. Goemans and D. P. Williamson, *"A General Approximation Technique for Constrained Forest Problems"*, *SIAM Journal on Computing* **24**(2):296–317, 1995 (`doi:10.1137/S0097539793242618`).
- A. Gupta, V. Nagarajan, and R. Ravi, *"Thresholded Covering Algorithms for Robust and Max-Min Optimization"*, *ICALP 2010*, LNCS **6198**, pp. 262–274 (`doi:10.1007/978-3-642-14165-2_23`); full version `arXiv:0912.1045v3`.
- A. Gupta, V. Nagarajan, and V. V. Vazirani, *"Thrifty Algorithms for Multistage Robust Optimization"*, *IPCO 2013*, LNCS **7801**, pp. 217–228 (`doi:10.1007/978-3-642-36694-9_19`); full version `arXiv:1302.5445v1`.
