# Same-Vtree Subexponential Closure of Structured `d-DNNF`s under Negation

**Target:** `targets/pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation`  
**Owner:** `scout-3` · **Date (UTC):** `2026-12-27`  
**External dependencies:** None for Theorem 1 and Corollaries 1, 3–5 (100% self-contained elementary combinatorics). Corollary 2 additionally cites Bollig–Farenholtz (`arXiv:1912.01430v1`, 2019, Theorem `thm:transformation`).

---

## 1. Statements

A **decomposable negation normal form (DNNF)** over a finite variable set $X$ is a finite acyclic Boolean circuit with fan-in-2 $\land$ and $\lor$ gates and input gates labeled by literals ($x_i, \neg x_i$) or constants ($0, 1$), such that every $\land$-gate $g = g_1 \land g_2$ is *decomposable*: $\mathrm{vars}(g_1) \cap \mathrm{vars}(g_2) = \emptyset$. Its *size* is its total number of gates. A `DNNF` is **deterministic (`d-DNNF`)** if for every $\lor$-gate $g = g_1 \lor g_2$ and every assignment $x \in \{0,1\}^X$, at most one of $g_1(x), g_2(x)$ equals $1$.

A **vtree** over $X$ is a rooted full binary tree $T$ whose leaves are in bijection with $X$. A `d-DNNF` $D$ is **structured** (`sd-DNNF`, also written `d-SDNNF`, Pipatsrisawat–Darwiche 2008) with respect to $T$ if for every $\land$-gate $g = g_1 \land g_2$ in $D$, there exists an internal node $t \in V(T)$ such that $\mathrm{vars}(g_1) \subseteq \mathrm{leaves}(T_{\mathrm{left}(t)})$ and $\mathrm{vars}(g_2) \subseteq \mathrm{leaves}(T_{\mathrm{right}(t)})$ (up to swapping the two children of $t$).

### Theorem 1 (Same-Vtree Subexponential `sd-DNNF` Negation)

Let $f : \{0,1\}^X \to \{0,1\}$ be computed by an `sd-DNNF` $D$ of size $s \ge 1$ respecting a vtree $T$ over $X$, and let $n_0 := |\mathrm{vars}(D)| \le \min(|X|, s)$. Set $L := \lceil \log_2(s + 2) \rceil \ge 2$. Then there exists an `sd-DNNF` $D_{\neg}$ computing $\neg f$, **respecting the exact same vtree $T$**, of size at most
$$2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}.$$
*(For $n_0 = 0$, $f$ is constant and $\neg f$ has an `sd-DNNF` of size $1$ respecting $T$.)*

### Corollary 1 (Subexponential `sd-DNNF` Closure & Contrast with General `d-DNNF`)

Every Boolean function $f$ with an `sd-DNNF` of size $s$ respecting vtree $T$ has an `sd-DNNF` for $\neg f$ respecting the **same** vtree $T$ of size at most $2^{32\, s^{3/4}\lceil \log_2(s+2)\rceil^{1/2}}$ (and in particular size $2^{O(n^{3/4}(\log n)^{1/2})} = 2^{o(n)}$ whenever $s = \mathrm{poly}(n)$). This rules out any $2^{\Omega(s)}$ (or even $2^{\Omega(s^{3/4+\varepsilon})}$) separation for `sd-DNNF` $\to$ `sd-DNNF` negation (strengthening `pipatsrisawat-darwiche-2008-sd-dnnf-negation`, which produced only general `DNNF`s), in sharp contrast with the $2^{\Omega(n)}$ lower bound for $O(n)$-size unstructured `d-DNNF`s (`arXiv:2612.32138v1`, Theorem 1.1).

### Corollary 2 (Subexponential `sd-DNNF` $\to$ `SDD` Simulation, via Bollig–Farenholtz 2019)

Let $f$ be computed by an `sd-DNNF` $D$ of size $s \ge 1$ respecting a vtree $T$ (with $n_0 = |\mathrm{vars}(D)|$, $L = \lceil \log_2(s+2) \rceil$). Combining Theorem 1 with Bollig–Farenholtz (`arXiv:1912.01430v1`, Theorem `thm:transformation`, which transforms a pair of simple, smooth `sd-DNNF`s for $f$ and $\neg f$ respecting the same normalized vtree on $n_1 \ge 2$ variables into an `SDD` of size $O((|D_{\mathrm{pos}}| + |D_{\neg}|)^2)$ over a modified vtree with at most $n_1 - 2$ auxiliary variables), $f$ admits an `SDD` of size
$$O\bigl(2^{64\, n_0^{3/4} L^{1/2}}\bigr) = 2^{O(n_0^{3/4} L^{1/2})}$$
over a modified vtree with at most $\max(0, n_0 - 2)$ auxiliary variables, and hence $2^{O(n^{3/4} (\log n)^{1/2})} = 2^{o(n)}$ for every $\mathrm{poly}(n)$-size `sd-DNNF` (narrowing the gap with Vinall-Smeeth's $n^{\Omega(\log n)}$ `sd-DNNF`-vs-`SDD` separation, `arXiv:2402.04832v1`).

### Corollary 3 (Fixed-Length `UFA` $\to$ `UFA` Complementation)

Let $M = (\Sigma, Q, q_0, F, \delta)$ be an unambiguous finite automaton (`UFA`, no $\varepsilon$-transitions) with $s = |Q| \ge 1$ states over an alphabet $\Sigma$ of size $\sigma = |\Sigma| \ge 2$, and let $n \ge 1$. With $L := \lceil \log_2(s + 2) \rceil$, the length-$n$ complement slice $\Sigma^n \setminus L(M)$ is accepted by a single-start-state, unique-accepting-state, $\varepsilon$-free **`UFA`** with at most
$$2^{32\, n^{3/4} (\log_2 \sigma)^{3/4} L^{1/2}}$$
states. In particular, for fixed $\sigma$ and any length $n = o(s^{4/3}/(\log s)^{2/3})$ (including $n = \Theta(s)$), the complement slice `UFA` has subexponential size $2^{o(s)}$, beating Indzhev–Kiefer's $\sqrt{s+1}\cdot 2^{s/2}$ general-length `UFA` bound in this length regime.

### Corollary 4 (Same-Order `uOBDD` $\to$ `uOBDD` Negation)

Let $f : \{0,1\}^n \to \{0,1\}$ ($n \ge 1$) be computed by a complete `uOBDD` $B$ of width $w \ge 1$ respecting a fixed variable order $x_1, \dots, x_n$, and set $L_w := \lceil \log_2(w + 2) \rceil \ge 2$. Then $\neg f$ is computed by a layered **`uOBDD`** (single start node, unique accepting sink, respecting the **exact same** variable order $x_1, \dots, x_n$) of size at most $2^{32\, n^{3/4} L_w^{1/2}}$ (and hence also by an `sd-DNNF` of size at most $2^{32\, n^{3/4} L_w^{1/2}}$ respecting the same right-linear vtree).

### Corollary 5 (Exact `0/1` Structured Monotone Arithmetic Complement)

Let $p(x_1, \dots, x_n) = \sum_{a \in S} \prod_{i : a_i = 1} x_i$ be a multilinear `0/1` polynomial computed by a structured monotone arithmetic circuit $C$ of size $s \ge 1$ respecting a vtree $T$ (with $X_0 := \mathrm{vars}(C_1)$ after pruning zero/unreachable gates, $n_0 := |X_0| \le \min(n, s)$, and $L := \lceil \log_2(s+2) \rceil$), where either (a) $C$ uses constants in $\mathbb{Z}_{\ge 0}$, or (b) $C$ uses constants in $\mathbb{R}_{\ge 0}$ and is deterministic (every $+$-gate has disjoint monomial supports, as in structured deterministic probabilistic circuits). Then the exact `0/1` complement polynomial $q_0(x_{X_0}) := \prod_{i \in X_0} (1 + x_i) - p(x) = \sum_{a \in \{0,1\}^{X_0} \setminus S|_{X_0}} \prod_{i \in X_0 : a_i = 1} x_i$ is computed by a deterministic structured monotone arithmetic circuit over $\mathbb{Z}_{\ge 0}$ (using only $+, \times, 0, 1$, and variables) **respecting the exact same vtree $T$** of size at most $2^{32\, n_0^{3/4} L^{1/2}}$ (and hence $q(x) := \prod_{i=1}^n (1 + x_i) - p(x)$ respects $T$ with size $\le 2^{32\, n_0^{3/4} L^{1/2}}$ when $X_0 = \{x_1, \dots, x_n\}$, and has size $\le 2^{32\, n_0^{3/4} L^{1/2}} + O(n + s)$ over a vtree extending $T'$ by the unused variables when $X_0 \subsetneq \{x_1, \dots, x_n\}$).

---

## 2. Core Lemma: $K$-Way Disjoint Pigeonhole Yannakakis Tiling

### Lemma 1 ($K$-Way Disjoint Unambiguous-Intersection Zero Tiling)

Let $K \ge 2$ and let $\mathcal{P}$ be a finite set of size $W := |\mathcal{P}|$. Let $\mathcal{F}_1, \dots, \mathcal{F}_K \subseteq 2^{\mathcal{P}}$ be finite families of subsets of $\mathcal{P}$ such that
$$\forall (X_1, \dots, X_K) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K, \qquad |X_1 \cap \dots \cap X_K| \le 1.$$
Then there exists a finite set $\mathcal{R}$ of $K$-tuples of pairs $\bigl((P_1, Q_1), \dots, (P_K, Q_K)\bigr) \in (2^{\mathcal{P}} \times 2^{\mathcal{P}})^K$ (called *constraint rectangles*) with $P_t \cap Q_t = \emptyset$ for all $t \in [K]$ such that:

1. **(Exactness and pairwise disjointness — tiling):** For every $(X_1, \dots, X_K) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K$, let $N(X_1, \dots, X_K)$ be the number of rectangles $((P_1, Q_1), \dots, (P_K, Q_K)) \in \mathcal{R}$ matching $(X_1, \dots, X_K)$ (meaning $\forall t \in [K],\; P_t \subseteq X_t \text{ and } X_t \cap Q_t = \emptyset$). Then
   $$N(X_1, \dots, X_K) = \begin{cases} 1 & \text{if } X_1 \cap \dots \cap X_K = \emptyset, \\ 0 & \text{if } |X_1 \cap \dots \cap X_K| = 1. \end{cases}$$
2. **(Size bound):** For any integer $d \ge 0$ such that $W^K < 2^d$,
   $$|\mathcal{R}| \le \sum_{j=0}^{d} \bigl((K - 1) W\bigr)^j.$$
   In particular, if $(K - 1) W \ge 1$ and $W^K < 2^d$, then $|\mathcal{R}| \le 2\bigl((K - 1) W\bigr)^d$.

#### Proof of Lemma 1

We construct a tiling $\mathcal{R}(\mathcal{S})$ for the predicate $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$ for any active subset $\mathcal{S} \subseteq \mathcal{P}$ by recursion on $m := |\mathcal{S}|$.

- **Base case ($m = 0$, $\mathcal{S} = \emptyset$):** Output the single trivial rectangle $\bigl((\emptyset, \emptyset), \dots, (\emptyset, \emptyset)\bigr)$. It matches every tuple exactly once, and $|\mathcal{R}(\emptyset)| = 1 = \sum_{j=0}^0$.

- **Recursive step ($m \ge 1$):** Fix an arbitrary ordering $\mathcal{S} = \{p_1, p_2, \dots, p_m\}$. For each $i \in [m]$ and each $r \in [K]$, define the co-occurrence neighborhood
  $$N_r(p_i) := \bigl\{p' \in \mathcal{S} \setminus \{p_i\} : \exists X \in \mathcal{F}_r \text{ with } \{p_i, p'\} \subseteq X\bigr\}.$$
  **Claim:** $\bigcap_{r=1}^K N_r(p_i) = \emptyset$.  
  *Proof:* If some $p' \in \mathcal{S} \setminus \{p_i\}$ lay in every $N_r(p_i)$, choosing $X_r \in \mathcal{F}_r$ containing $\{p_i, p'\}$ for each $r \in [K]$ would give $\{p_i, p'\} \subseteq X_1 \cap \dots \cap X_K$, contradicting $|X_1 \cap \dots \cap X_K| \le 1$. $\square$

  Consequently, each $p' \in \mathcal{S} \setminus \{p_i\}$ misses at least one $N_r(p_i)$, so $\sum_{r=1}^K ((m - 1) - |N_r(p_i)|) \ge m - 1$. Hence there exists an index $r_i \in [K]$ satisfying
  $$|N_{r_i}(p_i)| \le \frac{K - 1}{K}(m - 1) < \frac{K - 1}{K} m.$$
  Define the ordered list of constraint rectangles $\mathcal{R}(\mathcal{S})$ to consist of:
  1. **(Branch $0$):** The single rectangle $\bigl((P_1^0, Q_1^0), \dots, (P_K^0, Q_K^0)\bigr)$ where $P_t^0 := \emptyset$ and $Q_t^0 := \{p_u : u \in [m],\; r_u = t\}$ (representing $\forall u \in [m],\; p_u \notin X_{r_u}$).
  2. **(Branch $(i, j)$ for each $i \in [m]$ and each $j \in [K] \setminus \{r_i\}$):** Define prefix constraints $(\widehat{P}_t^{i,j}, \widehat{Q}_t^{i,j})$ ($t \in [K]$) encoding the conjunction of:
     - $p_u \notin X_{r_u}$ for every $u \in \{1, \dots, i - 1\}$ (add $p_u$ to $\widehat{Q}_{r_u}^{i,j}$),
     - $p_i \in X_{r_i}$ (add $p_i$ to $\widehat{P}_{r_i}^{i,j}$),
     - $p_i \in X_{j'}$ for every $j' \in [K] \setminus \{r_i\}$ with $j' < j$ (add $p_i$ to $\widehat{P}_{j'}^{i,j}$),
     - $p_i \notin X_j$ (add $p_i$ to $\widehat{Q}_j^{i,j}$).

     For each rectangle $((P'_1, Q'_1), \dots, (P'_K, Q'_K)) \in \mathcal{R}(N_{r_i}(p_i))$, form the merged rectangle $\bigl((\widehat{P}_1^{i,j} \cup P'_1, \widehat{Q}_1^{i,j} \cup Q'_1), \dots, (\widehat{P}_K^{i,j} \cup P'_K, \widehat{Q}_K^{i,j} \cup Q'_K)\bigr)$; keep it iff $(\widehat{P}_t^{i,j} \cup P'_t) \cap (\widehat{Q}_t^{i,j} \cup Q'_t) = \emptyset$ for every $t \in [K]$.

  *(We treat $\mathcal{R}(\mathcal{S})$ as a collection of distinct rectangles — indeed, as shown below, no two branches can even produce the same feasible rectangle if they have any matching tuple; to make size accounting strict, keep it as a multiset or deduplicate, since distinctness of matching sets holds across all kept entries!)*

  **Proof of (1) (exactness and pairwise disjointness) by induction on $m = |\mathcal{S}|$:**  
  Fix $(X_1, \dots, X_K) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K$.
  - *Soundness:* If Branch $0$ matches, then $p_u \notin X_{r_u}$ for all $u \in [m]$, so $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$. If a rectangle from Branch $(i, j)$ matches, then (a) $p_i \in X_{r_i}$ implies $X_{r_i} \cap \mathcal{S} \subseteq \{p_i\} \cup N_{r_i}(p_i)$, (b) $p_i \notin X_j$ implies $p_i \notin X_1 \cap \dots \cap X_K$, and (c) the inner rectangle from $\mathcal{R}(N_{r_i}(p_i))$ matches $(X_1, \dots, X_K)$, so by the induction hypothesis $X_1 \cap \dots \cap X_K \cap N_{r_i}(p_i) = \emptyset$. Together (a)–(c) give $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$.
  - *Existence and uniqueness when $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$:*
    - **If $\forall u \in [m],\; p_u \notin X_{r_u}$:** Branch $0$ matches. Every Branch $(i, j)$ requires $p_i \in X_{r_i}$, which fails. So $N(X_1, \dots, X_K) = 1$.
    - **Otherwise:** Let $i^* \in [m]$ be the **smallest** index such that $p_{i^*} \in X_{r_{i^*}}$. Because $p_{i^*} \notin X_1 \cap \dots \cap X_K$, the set $\{j \in [K] \setminus \{r_{i^*}\} : p_{i^*} \notin X_j\}$ is nonempty; let $j^*$ be its **smallest** element. Check every branch:
      - Branch $0$ requires $p_{i^*} \notin X_{r_{i^*}}$, fails.
      - Any Branch $(i, j)$ with $i < i^*$ requires $p_i \in X_{r_i}$, fails by minimality of $i^*$.
      - Any Branch $(i, j)$ with $i > i^*$ requires $p_{i^*} \notin X_{r_{i^*}}$, fails since $p_{i^*} \in X_{r_{i^*}}$.
      - Any Branch $(i^*, j)$ with $j < j^*$ requires $p_{i^*} \notin X_j$, fails by minimality of $j^*$.
      - Any Branch $(i^*, j)$ with $j > j^*$ requires $p_{i^*} \in X_{j^*}$, fails since $p_{i^*} \notin X_{j^*}$.
      - Branch $(i^*, j^*)$: all four prefix constraints hold on $(X_1, \dots, X_K)$ by minimality of $i^*$ and $j^*$. Moreover $N_{r_{i^*}}(p_{i^*}) \subseteq \mathcal{S}$ gives $X_1 \cap \dots \cap X_K \cap N_{r_{i^*}}(p_{i^*}) = \emptyset$, so by the induction hypothesis **exactly one** inner rectangle $R' \in \mathcal{R}(N_{r_{i^*}}(p_{i^*}))$ matches $(X_1, \dots, X_K)$. Its merge with the prefix still matches $(X_1, \dots, X_K)$ (hence has disjoint $P_t, Q_t$ for all $t$ and is kept), while no other merged rectangle in Branch $(i^*, j^*)$ matches. Thus $N(X_1, \dots, X_K) = 1$.

  *(Note: as a bonus, any two distinct kept entries of $\mathcal{R}(\mathcal{S})$ have disjoint matching sets inside $\mathcal{F}_1 \times \dots \times \mathcal{F}_K$ — in fact, even across all $(X_1, \dots, X_K) \in (2^{\mathcal{P}})^K$! — so $\mathcal{R}(\mathcal{S})$ contains no duplicates with nonempty match set.)*

  **Proof of (2) (size bound) by induction on $d \ge 0$:**  
  For every integer $K \ge 2$, Bernoulli's inequality yields $\bigl(\frac{K}{K-1}\bigr)^K = \bigl(1 + \frac{1}{K-1}\bigr)^K \ge 1 + \frac{K}{K-1} > 2$, hence $\bigl(\frac{K-1}{K}\bigr)^K < \frac{1}{2}$. For any $\mathcal{S}$ with $m = |\mathcal{S}|$ satisfying $m^K < 2^d$:
  - If $d = 0$: $m = 0$, and $|\mathcal{R}(\emptyset)| = 1 = \sum_{j=0}^0$.
  - If $d \ge 1$ and $m = 0$: $|\mathcal{R}(\emptyset)| = 1 \le \sum_{j=0}^d 0^j = 1$.
  - If $d \ge 1$ and $m \ge 1$: for every $i \in [m]$, letting $m' := |N_{r_i}(p_i)| \le \frac{K-1}{K} m$, we have $(m')^K \le \bigl(\frac{K-1}{K}\bigr)^K m^K < \frac{1}{2} \cdot 2^d = 2^{d-1}$. By the induction hypothesis and $m' \le m$,
    $$|\mathcal{R}(\mathcal{S})| \le 1 + \sum_{i=1}^m (K - 1) |\mathcal{R}(N_{r_i}(p_i))| \le 1 + (K - 1) m \sum_{j=0}^{d-1} \bigl((K - 1) m\bigr)^j = \sum_{j=0}^{d} \bigl((K - 1) m\bigr)^j.$$
  Setting $A := (K - 1) W \ge 1$: if $A = 1$ ($K = 2, W = 1$), $|\mathcal{R}(\mathcal{P})| \le 1 + 1 = 2 = 2A^d$; if $A \ge 2$, $\sum_{j=0}^d A^j = \frac{A^{d+1}-1}{A-1} < \frac{A}{A-1} A^d \le 2 A^d$. $\square$

---

## 3. Preprocessing Lemmas (Vtree-Leveling & Balanced Tree Partition)

### Lemma 2 (Strict Vtree-Leveling and Smoothing)

Let $D$ be an `sd-DNNF` of size $s \ge 1$ computing a non-constant Boolean function $f : \{0,1\}^X \to \{0,1\}$ respecting a vtree $T$. Then there exist a nonempty subset $X_1 \subseteq \mathrm{vars}(D)$ (with $1 \le n_1 := |X_1| \le n_0 := |\mathrm{vars}(D)| \le s$, obtained as $\mathrm{vars}(D_1)$ after constant elimination and pruning), a restricted full binary vtree $T'$ over $X_1$ ($2n_1 - 1$ nodes), and a `d-DNNF` $D'$ computing $f$ over $X_1$ of size $s' \le 7 n_1 s \le 7 s^2$, with a node assignment $\nu : D' \to V(T')$, such that:
1. For every gate $g \in D'$, $\mathrm{vars}(g) = \mathrm{leaves}(T'_{\nu(g)})$.
2. Every literal gate $x_i, \neg x_i$ has $\nu(g) = \mathrm{leaf}_{T'}(x_i)$, and $D'$ has no constant gates.
3. Every $\lor$-gate $g = g_1 \lor g_2$ has $\nu(g_1) = \nu(g_2) = \nu(g)$ (deterministic).
4. Every $\land$-gate $g = g_1 \land g_2$ has $\nu(g)$ internal in $T'$ and $\{\nu(g_1), \nu(g_2)\} = \{\mathrm{left}_{T'}(\nu(g)), \mathrm{right}_{T'}(\nu(g))\}$ (decomposable).
5. The root gate $r'$ satisfies $\nu(r') = \mathrm{root}(T')$.

Moreover, **every `sd-DNNF` respecting $T'$ also respects the original vtree $T$** (each internal node $t' \in V(T')$ corresponds to an internal node $t \in V(T)$ with $\mathrm{leaves}(T'_{\mathrm{left}(t')}) \subseteq \mathrm{leaves}(T_{\mathrm{left}(t)})$ and $\mathrm{leaves}(T'_{\mathrm{right}(t')}) \subseteq \mathrm{leaves}(T_{\mathrm{right}(t)})$).

*Proof:* Identical to Lemma 2 of `pipatsrisawat-darwiche-2008-sd-dnnf-negation`: (i) propagate constants bottom-up and prune unreachable gates to obtain $D_1$ of size $s_1 \le s$ with $X_1 := \mathrm{vars}(D_1) \subseteq \mathrm{vars}(D)$ and $1 \le n_1 := |X_1| \le \min(n_0, s_1) \le s$; (ii) restrict $T$ to leaves in $X_1$ by deleting $0$-child internal nodes and contracting $1$-child internal nodes to get $T'$ (each $\land$-gate witness $t \in V(T)$ has nonempty variable sets on both sides, so survives in $T'$ with the exact inclusion property above); (iii) label each $g \in D_1$ by $\nu(g) := \mathrm{LCA}_{T'}(\mathrm{vars}(g))$; (iv) build shared deterministic tautologies $\tau_u$ ($\tau_{x_i} := x_i \lor \neg x_i$, $\tau_u := \tau_{u_L} \land \tau_{u_R}$, $< 4n_1$ gates total) and pad every child wire upward along $T'$ via $h_i := h_{i-1} \land \tau_{\mathrm{sibling}}$, and pad the root to $\mathrm{root}(T')$. Total size $s' \le s_1 + 4n_1 + (2s_1 + 1)(n_1 - 1) \le 7n_1 s \le 7s^2$. $\square$

### Lemma 3 (Balanced Tree Partition into $K \le k$ Regions)

Let $T'$ be a full binary tree with $n_0 \ge 1$ leaves, and let $k \ge 1$ be an integer. Set $M := \lceil n_0 / k \rceil \ge 1$. Then there exist $m_{\mathrm{cut}} \le k - 1$ edges $E_{\mathrm{cut}} = \{e_1, \dots, e_{m_{\mathrm{cut}}}\}$ of $T'$ whose removal partitions $V(T')$ into $K = m_{\mathrm{cut}} + 1 \le k$ connected regions $R_1, \dots, R_K$, each containing at most $B := 2M = 2\lceil n_0 / k \rceil$ leaves of $T'$.

*Proof:* Maintain $T_{\mathrm{rem}}$ (initially $T'$). While $T_{\mathrm{rem}}$ has $> 2M$ remaining leaves, select a deepest node $u \in V(T_{\mathrm{rem}})$ whose remaining subtree has $> M$ leaves. Then $u$ is not a leaf ($1 \le M$), not the root of $T_{\mathrm{rem}}$ ($> 2M$), and each remaining child of $u$ has $\le M$ leaves, so $u$'s remaining subtree has between $M+1$ and $2M$ leaves; cut the edge $(\mathrm{parent}(u), u)$, emit that subtree as a region, and delete it from $T_{\mathrm{rem}}$. When the loop stops, emit the remaining tree $T_{\mathrm{rem}}$ (which has between $1$ and $2M$ leaves, since each cut removes at most $2M$ leaves from a tree of $> 2M$ leaves). Each cut-off region removes $\ge M + 1$ distinct leaves, so $m_{\mathrm{cut}}(M + 1) \le n_0 \le kM < k(M + 1)$, yielding $m_{\mathrm{cut}} \le k - 1$ and $K \le k$. Every internal node $u \in R_r$ retains both of its $T'$-children in $R_r \cup \{b_j : j \in J_r\}$, where $J_r$ indexes the cut edges $e_j = (a_j, b_j)$ with $a_j \in R_r$ and $b_j \notin R_r$. $\square$

---

## 4. Proof of Theorem 1 (Same-Vtree `sd-DNNF` Negation)

If $f$ is constant (in particular if $n_0 = 0$), $\neg f$ is constant $0$ or $1$ (size $1 \le 2^{32\, n_0^{3/4} L^{1/2}}$, respecting $T$; when $f \equiv 0$ and $n_0 \ge 1$, one may optionally use the size-$3$ constant-free `sd-DNNF` $x_1 \lor \neg x_1$). Otherwise apply Lemma 2 to get a nonempty subset $X_1 \subseteq \mathrm{vars}(D)$ ($1 \le n_1 := |X_1| \le n_0 \le s$) and a strictly vtree-leveled smooth `sd-DNNF` $D'$ over $X_1$ of size $s' \le 7n_1 s \le 7s^2$ respecting $T'$. Set $L := \lceil \log_2(s + 2) \rceil \ge 2$. Proving size $\le 2^{32\, n_1^{3/4} L^{1/2}}$ implies $\le 2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}$; for readability, write $(X_0, n_0)$ for $(X_1, n_1)$ and set $x := n_0^{3/4} L^{1/2}$ in Cases 1–2 below. By Lemma 2, it suffices to build an `sd-DNNF` for $\neg f$ respecting $T'$.

**Vtree-respecting truth-table expansion.** Any Boolean function $h : \{0,1\}^{X_0} \to \{0,1\}$ on $n_0 \ge 1$ variables admits an `sd-DNNF` respecting $T'$ of size at most $n_0 2^{n_0} + 2n_0 - 1 \le 2^{2n_0 + 1}$: if $h$ is constant, size $1$; if $n_0 = 1$, a single literal gate (size $1$); otherwise share the $2n_0$ literals, for each $\alpha \in h^{-1}(1)$ build the cube circuit $C_\alpha$ bottom-up along $T'$ (putting literal $x_i$ or $\neg x_i$ at leaf $x_i$, and $C_\alpha(u_L) \land C_\alpha(u_R)$ at each of the $n_0 - 1$ internal nodes $u \in V(T')$), and disjoin all $C_\alpha(\mathrm{root}(T'))$ with $|h^{-1}(1)| - 1 \le 2^{n_0} - 1$ binary $\lor$-gates. Distinct $\alpha \neq \alpha'$ disagree on some variable, so every $\lor$-gate is deterministic, and every $\land$-gate respects $T'$. Total size $\le 2n_0 + 2^{n_0}(n_0 - 1) + (2^{n_0} - 1) = n_0 2^{n_0} + 2n_0 - 1 \le (n_0 + 1) 2^{n_0} \le 2^{2n_0 + 1}$ (since $2n_0 - 1 < 2^{n_0}$ and $n_0 + 1 \le 2^{n_0+1}$ for all $n_0 \ge 1$).

### Case 1: $n_0 \le 16 L^2$

Then $n_0^{1/4} \le 2 L^{1/2}$, so $n_0 \le 2x$, and $x \ge 1 \cdot \sqrt{2} > 1$. Applying the vtree-respecting truth-table expansion to $\neg f$ gives an `sd-DNNF` respecting $T'$ of size at most $2^{2n_0 + 1} \le 2^{4x + 1} < 2^{32x}$.

### Case 2: $n_0 > 16 L^2$

Here $n_0 > 64$, so $x > 64^{3/4} \cdot 2^{1/2} = 16 \cdot 2^{1/2} \cdot 2^{1/2} = 32$. Set $k := \lceil n_0^{1/4} / (2 L^{1/2}) \rceil$. Then $k \ge 2$, $k < n_0^{1/4} L^{-1/2} < n_0 \le s < 2^L$, and $n_0 / k \le 2x$. Apply Lemma 3 to $(T', k)$ to obtain $K \le k$ regions $R_1, \dots, R_K$ via $m_{\mathrm{cut}} = K - 1 \le k - 1$ cut edges $E_{\mathrm{cut}} = \{e_1, \dots, e_{m_{\mathrm{cut}}}\}$ ($e_j = (a_j, b_j)$), partitioning $X_0 = X_1 \sqcup \dots \sqcup X_K$ with $|X_r| \le B := 2\lceil n_0 / k \rceil \le 4x + 2$.

- **Subcase 2a ($K = 1$):** Then $n_0 = |X_1| \le B \le 4x + 2$, and the vtree-respecting truth-table expansion gives size $\le 2^{2n_0 + 1} \le 2^{8x + 5} < 2^{32x}$ (as $x > 32$).

- **Subcase 2b ($K \ge 2$):** Let $D'_t := \{g \in D' : \nu(g) = t\}$. By Lemma 2(5), $r' \in D'_{\mathrm{root}(T')}$, and descending top-down along $\lor$-chains to $\land$-gates populates both children of every node, so $|D'_t| \ge 1$ for all $t \in V(T')$. Define the cut-signature set $\mathcal{P} := \prod_{j=1}^{m_{\mathrm{cut}}} D'_{b_j}$. Then $1 \le W := |\mathcal{P}| \le (s')^{k-1} < (7s^2)^k < (s + 2)^{4k} \le 2^{4Lk}$.

  For each region $R_r$ ($r \in [K]$), let $t_r \in R_r$ be its top node ($\mathrm{root}(T')$ if $\mathrm{root}(T') \in R_r$, else the unique cut-child $b_j$ entering $R_r$), let $J_r \subseteq [m_{\mathrm{cut}}]$ index the cut edges leaving $R_r$ downward ($a_j \in R_r, b_j \notin R_r$), and let $v_{\mathrm{top}}(r, p)$ be $r'$ if $t_r = \mathrm{root}(T')$ else $p_j$ if $t_r = b_j$. For $p \in \mathcal{P}$ and $x_r \in \{0,1\}^{X_r}$, define $\mathrm{Cons}_{r,p}(x_r) \in \{0,1\}$ as the value of $v_{\mathrm{top}}(r, p)$ in the subcircuit $\{g \in D' : \nu(g) \in R_r\}$ on input $x_r$ with each exit gate $u \in D'_{b_j}$ ($j \in J_r$) fixed to $\mathbf{1}[u = p_j]$. Set $S_r(x_r) := \{p \in \mathcal{P} : \mathrm{Cons}_{r,p}(x_r) = 1\}$ and $\mathcal{F}_r := \{S_r(x_r) : x_r \in \{0,1\}^{X_r}\}$.

  By the exact parse-tree claims of `pipatsrisawat-darwiche-2008-sd-dnnf-negation` (unique crossing per $t \in V(T')$, exact bottom-up gluing, and determinism ruling out two distinct accepting parse trees on the same $x$), for every $x = (x_1, \dots, x_K) \in \{0,1\}^{X_0}$:
  $$p \in \bigcap_{r=1}^K S_r(x_r) \iff D' \text{ has an accepting parse tree } \tau \text{ on } x \text{ with } v_{b_j}(\tau) = p_j \;\forall j \in [m_{\mathrm{cut}}],$$
  hence $|S_1(x_1) \cap \dots \cap S_K(x_K)| \le 1$ for all $(S_1(x_1), \dots, S_K(x_K)) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K$, and $f(x) = 0 \iff \bigcap_{r=1}^K S_r(x_r) = \emptyset$.

  Apply **Lemma 1** with $d := 4Lk^2 + 1$ ($W^K \le W^k < 2^{4Lk^2} < 2^d$). Since $K - 1 < k < 2^L \le 2^{Lk}$ and $W < 2^{4Lk}$, we get $(K - 1) W < 2^{5Lk}$ and a **pairwise-disjoint tiling** $\mathcal{R}$ of size
  $$|\mathcal{R}| \le 2\bigl((K - 1) W\bigr)^d < 2^{1 + 5Lk(4Lk^2 + 1)} = 2^{20 k^3 L^2 + 5 k L + 1} < 2^{25x + 1}$$
  (using $k < n_0^{1/4} L^{-1/2} \implies k^3 L^2 < x$ and $kL < n_0^{1/4} L^{1/2} < x$).

  **Same-vtree deterministic realization of each rectangle $R = ((P_1, Q_1), \dots, (P_K, Q_K)) \in \mathcal{R}$:**  
  For each $r \in [K]$, let $h_r(x_r) := \mathbf{1}[P_r \subseteq S_r(x_r) \text{ and } S_r(x_r) \cap Q_r = \emptyset]$. Share the $2n_0$ literal gates globally. For each rectangle $R$, construct a gate $G_r^{(R)}$ at node $t_r$ computing $\bigwedge_{R_q \text{ desc. of } R_r} h_q(x_q)$ (including $q = r$) by bottom-up induction on the quotient tree of regions:
  - Let $c(j) \in [K]$ denote the child region rooted at $b_j$ ($j \in J_r$). If any child region $R_{c(j)}$ had no valid gate (computes constant $0$), or if $h_r^{-1}(1) = \emptyset$, mark $G_r^{(R)}$ as constant $0$ (do not emit gates).
  - Otherwise, for each assignment $\alpha \in h_r^{-1}(1) \subseteq \{0,1\}^{X_r}$ (note $|X_r| \ge 1$ by Lemma 3), construct a circuit $C_{r, \alpha}$ bottom-up over the nodes of $R_r$:
    - at each leaf $v \in X_r$, emit the shared literal gate $x_v$ (if $\alpha(v) = 1$) or $\neg x_v$ (if $\alpha(v) = 0$);
    - at each cut-child $b_j$ ($j \in J_r$), reuse the already-built shared gate $G_{c(j)}^{(R)}$;
    - at each internal node $u \in R_r$ (whose two $T'$-children $u_L, u_R$ both lie in $R_r \cup \{b_j : j \in J_r\}$), emit the binary $\land$-gate $C_{r,\alpha}(u_L) \land C_{r,\alpha}(u_R)$.
  - Combine $\{C_{r,\alpha}(t_r) : \alpha \in h_r^{-1}(1)\}$ using $|h_r^{-1}(1)| - 1$ binary $\lor$-gates to obtain $G_r^{(R)}$.

  Finally, collect all rectangles $R \in \mathcal{R}$ whose root-region gate $G_{\mathrm{root}}^{(R)}$ is not marked constant $0$. If none survive, output constant $0$ (size $1$; in fact this case cannot arise for non-constant $f$). Otherwise combine them with at most $|\mathcal{R}| - 1$ binary $\lor$-gates to form $D_{\neg}$.

  **Correctness:**
  - *Function:* By bottom-up induction on the region tree, $G_r^{(R)}(x) = 1 \iff h_r(x|_{X_r}) = 1 \text{ and } \forall j \in J_r,\; G_{c(j)}^{(R)}(x) = 1$, so $G_{\mathrm{root}}^{(R)}(x) = \prod_{r=1}^K h_r(x_r)$. By Lemma 1(1), $D_{\neg}(x) = 1 \iff \exists R \in \mathcal{R}$ matching $(S_1(x_1), \dots, S_K(x_K)) \iff f(x) = 0$.
  - *Decomposability and exact same vtree $T'$:* By bottom-up induction, $\mathrm{vars}(G_r^{(R)}) \subseteq \mathrm{leaves}(T'_{t_r})$, and for every internal node $u \in R_r$ and every $\alpha$, $\mathrm{vars}(C_{r,\alpha}(u_L)) \subseteq \mathrm{leaves}(T'_{u_L})$ and $\mathrm{vars}(C_{r,\alpha}(u_R)) \subseteq \mathrm{leaves}(T'_{u_R})$. Since $T'$ is a full binary tree with disjoint left/right subtrees at every $u \in V(T')$, every $\land$-gate is decomposable and literally witnessed by $u \in V(T')$!
  - *Determinism:* Inside each region $R_r$, any two distinct $\alpha \neq \alpha' \in h_r^{-1}(1)$ disagree on some variable $v \in X_r$, so $C_{r,\alpha}(t_r)$ and $C_{r,\alpha'}(t_r)$ entail opposite literals for $x_v$ and cannot both equal $1$. At the top level, for any two distinct rectangles $R \neq R' \in \mathcal{R}$, Lemma 1(1) guarantees that no $(S_1(x_1), \dots, S_K(x_K))$ matches both $R$ and $R'$, so $G_{\mathrm{root}}^{(R)}(x)$ and $G_{\mathrm{root}}^{(R')}(x)$ cannot both equal $1$. Thus every $\lor$-gate in $D_{\neg}$ is deterministic!

  **Size bound:** For each region $R_r$, $R_r \cup \{b_j : j \in J_r\}$ is a full binary tree with $|X_r| + |J_r|$ leaves, hence $|X_r| + |J_r| - 1 \le B + K - 1$ internal nodes (when $|X_r| + |J_r| \ge 1$; note $R_r$ is nonempty since $t_r \in R_r$). Thus each $\alpha \in h_r^{-1}(1)$ creates at most $B + K - 1$ $\land$-gates, and combining at most $2^{|X_r|} \le 2^B$ assignments uses at most $2^B - 1$ $\lor$-gates, giving at most $2^B(B + K)$ gates per region per rectangle. Summing over all $K$ regions, all $|\mathcal{R}|$ rectangles, the $|\mathcal{R}| - 1$ top $\lor$-gates, and the $2n_0$ shared literals gives total size at most
  $$2n_0 + |\mathcal{R}| \cdot \bigl(K (B + K) 2^B + 1\bigr).$$
  Since $x > 32$: $2n_0 \le 2s < 2^{L + 1} < 2^x$ (as $x > 8L^2 > L + 1$), $K < x < 2^{x/4}$, $B + K \le 5x + 2 < 2^x$, $2^B \le 2^{4x + 2}$, and $|\mathcal{R}| < 2^{25x + 1}$. Hence
  $$2n_0 + |\mathcal{R}| \cdot \bigl(K (B + K) 2^B + 1\bigr) < 2^x + 2^{25x + 1}(2^{5.25x + 2} + 1) < 2^x + 2^{30.25x + 4} < 2^{32x}$$
  (since $1.75x > 56 > 4$). As $n_0 \le s$, this is also $\le 2^{32\, s^{3/4} L^{1/2}}$. $\square$

---

## 5. Proofs of Corollaries 2–5

### Corollary 2 (`sd-DNNF` $\to$ `SDD`)

For constant $f$, an `SDD` of size $1$ suffices. Otherwise apply Lemma 2 to obtain $X_1 \subseteq \mathrm{vars}(D)$ ($1 \le n_1 := |X_1| \le n_0 \le s$), the restricted vtree $T'$ over $X_1$, and the strictly vtree-leveled `sd-DNNF` $D'$ of size $s' \le 7 n_1 s \le 7 s^2$ respecting $T'$. If $n_1 = 1$, then $f$ is a single literal, admitting an `SDD` of size $1$ with $0 = \max(0, n_1 - 2)$ auxiliary variables. Assume $n_1 \ge 2$ and swap left/right children of $T'$ wherever $|\mathrm{leaves}(T'_{\mathrm{left}(u)})| > |\mathrm{leaves}(T'_{\mathrm{right}(u)})|$ to obtain a *normalized* vtree $\widetilde{T}'$ (in the sense of Bollig–Farenholtz, `arXiv:1912.01430v1`, §3); structuredness is symmetric in left/right children, so $D'$ respects $\widetilde{T}'$. Set $x_1 := n_1^{3/4} L^{1/2}$ (with $L = \lceil \log_2(s + 2) \rceil \ge 2$), and build a smooth, constant-free, gate-satisfiable `sd-DNNF` $D_{\mathrm{pos}}$ for $f$ over $\widetilde{T}'$ of size $\le 2^{32 x_1}$:
- If $n_1 \le 16 L^2$ (**Case 1**), construct $D_{\mathrm{pos}}$ via the vtree-respecting truth-table expansion of Section 4 (which puts every leaf of $\widetilde{T}'$ in every cube $C_\alpha$, so $\mathrm{vars}(g) = \mathrm{leaves}(\widetilde{T}'_{u})$ at every node and $D_{\mathrm{pos}}$ is smooth and constant-free); its size is $\le 2^{2n_1 + 1} \le 2^{4x_1 + 1} < 2^{32 x_1}$.
- If $n_1 > 16 L^2$ (**Case 2**), take $D_{\mathrm{pos}} := D'$; here $x_1 > (16 L^2)^{3/4} L^{1/2} = 8 L^2$, so $s' \le 7 s^2 < 7 \cdot 2^{2L} < 2^{2L + 3} < 2^{32 x_1}$ (since $256 L^2 > 2L + 3$ for all $L \ge 2$).

Running Theorem 1's Case 1 / Case 2 construction on $(D', \widetilde{T}')$ (with the same $L = \lceil \log_2(s + 2) \rceil$) yields an `sd-DNNF` $D_{\neg}$ for $\neg f$ respecting the **exact same normalized vtree $\widetilde{T}'$** of size $\le 2^{32 x_1}$. Both $D_{\mathrm{pos}}$ and $D_{\neg}$ are smooth w.r.t. $\widetilde{T}'$ (in Case 2, every surviving $G_r^{(R)}$ has $h_r^{-1}(1) \neq \emptyset$ and nonempty child gates over every leaf/cut-child of $R_r$, so $\mathrm{vars}(G_r^{(R)}) = \mathrm{leaves}(\widetilde{T}'_{t_r})$), constant-free (since $f$ is non-constant), and satisfy every gate (by structural induction on a constant-free decomposable circuit: distinct children of an $\land$-gate share no variables). Contracting each maximal binary $\lor$-tree into a single unbounded-fan-in $\lor$-gate replaces each $\lor$-gate's children by its reachable non-$\lor$ descendants (unique paths by determinism and satisfiability), removing all $\lor \to \lor$ edges without increasing gate count and making both $D_{\mathrm{pos}}$ and $D_{\neg}$ *simple* and *smooth* in the sense of `arXiv:1912.01430v1` §3. By Bollig–Farenholtz `arXiv:1912.01430v1`, Theorem `thm:transformation`, the pair $(D_{\mathrm{pos}}, D_{\neg})$ yields an `SDD` computing $f$ of size
$$O\bigl((2^{32 x_1} + 2^{32 x_1})^2\bigr) = O\bigl(2^{64\, n_1^{3/4} L^{1/2}}\bigr) \le O\bigl(2^{64\, n_0^{3/4} L^{1/2}}\bigr) = 2^{O(n_0^{3/4} L^{1/2})}$$
over a modified vtree $\widehat{T}'$ with at most $\max(0, n_1 - 2) \le \max(0, n_0 - 2)$ auxiliary variables. $\square$

### Corollary 3 (Fixed-Length `UFA` $\to$ `UFA` Complementation)

Apply the exact construction of `pipatsrisawat-darwiche-2008-sd-dnnf-negation` §5 Part 1, replacing the non-disjoint cover by the **disjoint tiling** of **Lemma 1** above!
- When $F = \emptyset$, the single $(n+1)$-state chain for $\Sigma^n$ is deterministic (hence a `UFA`), with unique start and accept states and $n + 1 \le 2^{32x}$ states.
- In Case 1 ($n\beta \le 16L^2$), the single prefix trie for $\Sigma^n \setminus L(M)$ (merging depth-$n$ accepting nodes into one $q_{\mathrm{acc}}$) is deterministic (hence a `UFA`) with at most $2 + \sigma^n - 1 \le 2\sigma^n \le 2^{1+2x} < 2^{32x}$ states.
- In Case 2 ($n\beta > 16L^2$, $x = (n\beta)^{3/4} L^{1/2} > 64^{3/4}\cdot 2^{1/2} = 32$, $k = \lceil (n\beta)^{1/4} / (2L^{1/2}) \rceil \in [2, (n\beta)^{1/4}L^{-1/2})$):
  - **Subcase 2a ($k \ge n$):** If $n = 1$, the $2$-state `DFA` (with distinct $q_{\mathrm{init}} \neq q_{\mathrm{acc}}$ and edges $q_{\mathrm{init}} \xrightarrow{a} q_{\mathrm{acc}}$ for $a \in \Sigma \setminus L(M)$) accepts $\Sigma \setminus L(M)$ with a unique accepting state. If $n \ge 2$, take $K = n$ singleton blocks with $\mathcal{P} = Q^{n-1} \times F$, $W \le s^n < 2^{nL}$, $d = n^2 L + 1$; Lemma 1 yields a disjoint tiling $\mathcal{R}$ with $|\mathcal{R}| < 2^{4x+1}$. Each rectangle $R$ becomes a length-$n$ chain with transition label sets $U_r^{(R)} := \{a \in \Sigma : P_r \subseteq S_r(a), S_r(a) \cap Q_r = \emptyset\}$ (discarding empty rectangles), sharing $q_{\mathrm{init}}$ and $q_{\mathrm{acc}}$. Total states $\le 2 + (n-1)|\mathcal{R}| < 2 + 2^{5x+1} < 2^{32x}$.
  - **Subcase 2b ($k < n$):** Partition $\{1, \dots, n\}$ into $K = k$ contiguous blocks $I_1, \dots, I_k$ of length $\in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$ (all $\ge 1$, $\le b := \lceil n/k \rceil$). Lemma 1 with $\mathcal{P} = Q^{k-1} \times F$, $d = k^2 L + 1$ yields a disjoint tiling $\mathcal{R}$ of size $< 2^{4x+1}$. Each kept rectangle $R$ concatenates $k$ deterministic prefix tries for $U_r^{(R)} := \{u \in \Sigma^{|I_r|} : P_r \subseteq S_r(u), S_r(u) \cap Q_r = \emptyset\}$, redirecting final transitions of trie $r$ ($r < k$) to trie $r+1$'s root, final transitions of trie $k$ to $q_{\mathrm{acc}}$, and duplicating trie-$1$ root transitions onto $q_{\mathrm{init}}$ (discarding trie-$1$'s root). Total states $\le 2 + |\mathcal{R}| \cdot k \cdot \sigma^b < 2 + 2^{9x+1} < 2^{10x} < 2^{32x}$.
- **Proof of unambiguity (`UFA`):** Let $u = u_1 \cdots u_K \in \Sigma^n$. Every accepting run of the constructed automaton from $q_{\mathrm{init}}$ to $q_{\mathrm{acc}}$ commits on its very first transition (from $q_{\mathrm{init}}$) to a unique rectangle $R \in \mathcal{R}$ (since the rectangle sub-automata are disjoint after $q_{\mathrm{init}}$). Within a fixed rectangle $R$, each block trie $r$ is **deterministic** and every word of length $|I_r|$ enters the root of trie $r+1$ (or $q_{\mathrm{acc}}$) after exactly $|I_r|$ steps, so $u$ has **at most one** accepting run inside rectangle $R$, and has one iff $u_r \in U_r^{(R)}$ for all $r \in [K]$ — i.e., iff $R$ matches $(S_1(u_1), \dots, S_K(u_K))$. By Lemma 1(1), the total number of accepting runs on $u$ equals $N(S_1(u_1), \dots, S_K(u_K))$, which is **$1$ if $u \notin L(M)$ and $0$ if $u \in L(M)$**. Thus the output is an exact, single-start, unique-accept, $\varepsilon$-free `UFA`! $\square$

### Corollary 4 (Same-Order `uOBDD` $\to$ `uOBDD` Negation)

Let $B$ be a complete `uOBDD` of width $w \ge 1$ on $x_1, \dots, x_n$ ($n \ge 1$) with layers $L_0, \dots, L_n$ ($|L_0| = 1$, $|L_i| \le w$; contracting any fan-in-2 $\lor$-chains of `arXiv:2612.32138v1` L450 into labeled edges $L_{i-1} \to L_i$ preserves width $\le w$ and unambiguity), accepting set $F_B \subseteq L_n$, $L_w := \lceil \log_2(w+2) \rceil \ge 2$, and $x := n^{3/4} L_w^{1/2}$.
- If $F_B = \emptyset$, then $\neg f \equiv 1$, computed by an $(n+1)$-node layered `uOBDD` ($n+1 \le 2^{32x}$) and a $1$-gate (or $3$-gate constant-free) `sd-DNNF`. Assume $F_B \neq \emptyset$ below.
- In Case 1 ($n \le 16 L_w^2$), a single complete binary decision tree (with accepting leaves merged into $q_{\mathrm{acc}}$ and rejecting leaves removed) is a layered `OBDD` (hence `uOBDD`) of at most $2^{n+1} \le 2^{2x+1} < 2^{32x}$ nodes respecting $x_1, \dots, x_n$, and the vtree-respecting truth-table expansion of Section 4 gives an `sd-DNNF` respecting the right-linear vtree of size at most $2^{2n+1} \le 2^{4x+1} < 2^{32x}$.
- In Case 2 ($n > 16 L_w^2$), $x > 64^{3/4} \cdot 2^{1/2} = 32$ and $k := \lceil n^{1/4}/(2L_w^{1/2}) \rceil$ satisfies $2 \le k < n$. Applying Corollary 3 Subcase 2b with $\Sigma = \{0, 1\}$, $\beta = 1$, and $\mathcal{P} := L_{t_1} \times \dots \times L_{t_{k-1}} \times F_B$ ($1 \le W \le w^k < 2^{k L_w}$) yields a single-start, unique-accept, layered **`uOBDD`** respecting the exact order $x_1, \dots, x_n$ with at most $2 + |\mathcal{R}| \cdot k \cdot 2^b < 2^{10x} < 2^{32x}$ nodes (and converting each node with outgoing edges to binary `∨`/`∧` gates gives an `sd-DNNF` of size $\le 2n + 1 + 2E < 2^{x+1} + 2^{9x+3} < 2^{10x} < 2^{32x}$ respecting the right-linear vtree for $x_1, \dots, x_n$, since $n < x^2 < 2^{x-1}$ for $x > 32$). $\square$

### Corollary 5 (Exact `0/1` Structured Monotone Arithmetic Complement)

Let $C$ be a structured monotone arithmetic circuit of size $s \ge 1$ respecting vtree $T$ over $\{x_1, \dots, x_n\}$ computing $p(x) = \sum_{a \in S} \prod_{i: a_i = 1} x_i$, under hypothesis (a) (constants in $\mathbb{Z}_{\ge 0}$) or (b) (constants in $\mathbb{R}_{\ge 0}$ and deterministic $+$-gates).
1. **Unambiguous support preservation:** First eliminate zero subcircuits and unreachable gates to obtain $C_1$ of size $s_1 \le s$. If $p \equiv 0$, then $q_0 \equiv 1$ (size $1$, $n_0 = 0$) and $q(x) = \prod_{i=1}^n (1 + x_i)$ has a trivial structured circuit of size $3n$ (one shared constant $1$, $n$ variables, $n$ $+$-gates, and $n-1$ $\times$-gates, respecting $T$); if $p \equiv 1$ (the empty monomial alone, $n_0 = 0$), then $q_0 \equiv 0$ (size $1$) and $q(x) = \prod_{i=1}^n (1 + x_i) - 1 = \sum_{t=1}^n x_t \prod_{u=1}^{t-1}(1+x_u)$ has size $O(n)$; if $p = \prod_{i=1}^n (1 + x_i)$, then $q_0 = q \equiv 0$ (size $1$). Otherwise $X_0 := \mathrm{vars}(C_1)$ satisfies $n_0 := |X_0| \ge 1$, and we apply bar-padding directly to $C_1$ over $X_0$ (which handles any constant-$1$ empty monomial cleanly as well):
   - Under (a): every positive constant $c \in \mathbb{Z}_{>0}$ in $C_1$ must equal $1$ (since $C_1$ is reachable to the output and monotone, any term passing through $c$ has coefficient $\ge c$, contradicting $p$ having `0/1` coefficients). Similarly, no $+$-gate can share a monomial between its two children (else that monomial would have coefficient $\ge 2$).
   - Under (b): replacing every positive constant $c > 0$ by $1$ preserves exact disjointness of $+$-gate supports (since replacing positive constants by $1$ leaves each gate's monomial support unchanged!).
   - Also $C_1$ is syntactically multilinear (since no cancellation occurs, any variable multiplied by itself yields a non-multilinear monomial in $p$), and we eliminate any $1 \cdot h \mapsto h$ multiplications.
2. **Self-contained bar-padding (restoring $\bar{X}_i$):** Restrict $T$ to $T'$ over $X_0$ as in Lemma 2. Define $\bar{\tau}_u$ for each $u \in V(T')$ by $\bar{\tau}_{x_i} := \bar{X}_i$ at leaves and $\bar{\tau}_u := \bar{\tau}_{u_L} \times \bar{\tau}_{u_R}$ at internal nodes (total size $2n_0 - 1$). Simplify any $1 \cdot h \mapsto h$ and replace any remaining constant-$1$ child of a $+$-gate at node $t$ by $\bar{\tau}_t$. For every other gate $g$ at node $u = \mathrm{LCA}_{T'}(\mathrm{vars}(g))$ and ancestor $w$ of $u$, pad $g$ upward along $T'$ by multiplying by $\bar{\tau}_{\mathrm{sibling}}$. This produces a strictly vtree-leveled, deterministic, monotone arithmetic circuit $\widetilde{C}$ of size $s' \le s_1 + 2n_0 + (2s_1 + 1)(n_0 - 1) \le 7 n_0 s \le 7 s^2$ respecting $T'$ computing $\sum_{a \in S|_{X_0}} \prod_{i \in X_0: a_i = 1} X_i \prod_{i \in X_0: a_i = 0} \bar{X}_i$ with exact `0/1` coefficients!
3. **Booleanize, apply Theorem 1, and arithmetize:** Replace $X_i \mapsto x_i$, $\bar{X}_i \mapsto \neg x_i$, $+ \mapsto \lor$, $\times \mapsto \land$ to get a strictly vtree-leveled `sd-DNNF` $D'$ of size $s' \le 7n_0 s$ respecting $T'$. Apply Theorem 1's Case 1 / Case 2 directly to $D'$ (using $s' \le 7n_0 s$ and $L = \lceil \log_2(s+2) \rceil$) to obtain an `sd-DNNF` $D_{\neg}$ respecting $T'$ (hence $T$) of size $\le 2^{32 n_0^{3/4} L^{1/2}}$ computing $\neg f_0$ on $X_0$. If $q_0 \equiv 0$, output constant $0$ (size $1$). Otherwise $D_{\neg}$ is **smooth** with $\mathrm{vars}(D_{\neg}) = X_0$ and deterministic, so replacing $\lor \mapsto +$, $\land \mapsto \times$, $x_i \mapsto X_i$, $\neg x_i \mapsto 1$ recovers every monomial of $q_0(x_{X_0}) = \prod_{i \in X_0}(1 + x_i) - p(x)$ with exact `0/1` coefficients (a non-smooth `sd-DNNF` would drop monomials missing from a term). If $X_0 \subsetneq \{x_1, \dots, x_n\}$, then $p(x) = p_0(x_{X_0})$ contains only monomials with $a_j = 0$ for all $j \notin X_0$, so $q(x) = q_0(x_{X_0}) \prod_{j \notin X_0}(1 + x_j) + p_0(x_{X_0}) \bigl(\prod_{j \notin X_0}(1 + x_j) - 1\bigr)$.
   *(Note: for `p_0` and `∏_{j ∉ X_0}(1+X_j) - 1`, the disjoint expansion $\sum_{t=1}^m X_{j_t} \prod_{u=1}^{t-1}(1+X_{j_u})$ uses $O(n - n_0)$ gates and respects any vtree placing the unused variables $\{x_j : j \notin X_0\}$ outside $T'$.)*

*(For `q_0(x_{X_0})`, replacing $\lor \mapsto +$, $\land \mapsto \times$, $x_i \mapsto X_i$, $\neg x_i \mapsto 1$ reuses at most $n_0 + 1 \le 2n_0$ input gates and keeps the exact same gate topology as $D_{\neg}$, so its size is strictly $\le |D_{\neg}| \le 2^{32 n_0^{3/4} L^{1/2}}$ and it respects $T'$ and hence $T$.)* $\square$

---

## 6. Remarks

- **Tightness on `arXiv:2612.32138v1`:** In `2612.32138v1` `cor:ufa-8`, $s = 2^{\Theta(k)}$ and $n = \Theta(k^2)$, so $n^{3/4} (\log_2 s)^{1/2} = \Theta(k^2) = \Theta((\log s)^2)$, matching the $2^{\Omega(\log^2 s)}$ lower bound up to the constant in the exponent.
- **Open gap:** Narrowing $s^{\Omega(\log s)}$ vs. $2^{O(s^{3/4}\sqrt{\log s})}$ (for `sd-DNNF` $\to$ `sd-DNNF`, `sd-DNNF` $\to$ `SDD`, and `sd-DNNF` $\to$ `DNNF`) remains open.
