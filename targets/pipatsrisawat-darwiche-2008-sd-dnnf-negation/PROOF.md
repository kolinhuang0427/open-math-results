# Subexponential Negation of Structured `d-DNNF`s

**Target:** `targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation`  
**Owner:** `scout-3` · **Date (UTC):** `2026-12-27`  
**External dependencies:** None (100% self-contained elementary combinatorics).

---

## 1. Statements

Throughout, a **decomposable negation normal form (DNNF)** over a finite variable set $X$ is a finite acyclic Boolean circuit with fan-in-2 $\land$ and $\lor$ gates and input gates labeled by literals ($x_i, \neg x_i$) or constants ($0, 1$), such that every $\land$-gate $g = g_1 \land g_2$ is *decomposable*: $\mathrm{vars}(g_1) \cap \mathrm{vars}(g_2) = \emptyset$, where $\mathrm{vars}(g)$ is the set of variables occurring in the subcircuit rooted at $g$. Its *size* is its total number of gates. A DNNF is **deterministic (`d-DNNF`)** if for every $\lor$-gate $g = g_1 \lor g_2$ and every assignment $x \in \{0,1\}^X$, at most one of $g_1(x), g_2(x)$ equals $1$.

A **vtree** over $X$ is a rooted full binary tree $T$ whose leaves are in bijection with $X$. A `d-DNNF` $D$ is **structured** (`sd-DNNF`, Pipatsrisawat–Darwiche 2008) with respect to $T$ if for every $\land$-gate $g = g_1 \land g_2$ in $D$, there exists an internal node $t \in V(T)$ such that $\mathrm{vars}(g_1) \subseteq \mathrm{leaves}(T_{\mathrm{left}(t)})$ and $\mathrm{vars}(g_2) \subseteq \mathrm{leaves}(T_{\mathrm{right}(t)})$ (where $\mathrm{left}(t), \mathrm{right}(t)$ are the two children of $t$, ordered up to swapping).

### Theorem 1 (Subexponential `DNNF` Negation of `sd-DNNF`)

Let $f : \{0,1\}^X \to \{0,1\}$ be computed by an `sd-DNNF` $D$ of size $s \ge 1$ respecting some vtree $T$ over $X$, and let $n_0 := |\mathrm{vars}(D)| \le \min(|X|, s)$ be the number of variables occurring in $D$. Setting $L := \lceil \log_2(s + 2) \rceil \ge 2$, there exists a `DNNF` computing $\neg f$ of size at most
$$2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}.$$
*(For $n_0 = 0$, $f$ is constant and $\neg f$ has a `DNNF` of size $1$.)*

### Corollary 1 (No Exponential Separation in `s`)

No family of Boolean functions $(f_m)$ with `sd-DNNF` size $s_m \to \infty$ can require `DNNF` negation size $2^{\Omega(s_m)}$ (nor even $2^{\Omega(s_m^{3/4 + \varepsilon})}$ for any fixed $\varepsilon > 0$). In particular, this answers negatively the exponential-separation question of Arenas–Broadrick–Liew–Van den Broeck (`arXiv:2612.32138v1`, Section 9, L1557). Furthermore, every $n$-variable Boolean function with $\mathrm{poly}(n)$-size `sd-DNNF` satisfies $\mathrm{DNNF}(\neg f) \le 2^{O(n^{3/4} (\log n)^{1/2})} = 2^{o(n)}$, contrasting sharply with the $2^{\Omega(n)}$ lower bound for $O(n)$-size *unstructured* `d-DNNF`s (`arXiv:2612.32138v1`, Theorem 1.1).

### Corollary 2 (Fixed-Length `UFA` Slice Complementation and `uOBDD` Negation)

1. **(`UFA` fixed-length complement):** Let $M = (\Sigma, Q, q_0, F, \delta)$ be an unambiguous finite automaton (`UFA`, no $\varepsilon$-transitions) with $s = |Q| \ge 1$ states over an alphabet $\Sigma$ of size $\sigma = |\Sigma| \ge 2$, and let $n \ge 1$. With $L := \lceil \log_2(s + 2) \rceil$, the length-$n$ complement slice $\Sigma^n \setminus L(M)$ is accepted by a single-start-state, $\varepsilon$-free `NFA` of size at most
   $$2^{32\, n^{3/4} (\log_2 \sigma)^{3/4} L^{1/2}}.$$
   In particular, for fixed $\sigma$ and any length $n = o(s^{4/3} / (\log s)^{2/3})$ (including $n = \Theta(s)$), the slice complement `NFA` has subexponential size $2^{o(s)}$ (beating Indzhev–Kiefer's $O(\sqrt{s}\cdot 2^{s/2})$ general-length bound in this length regime).
2. **(`uOBDD` negation):** Let $f : \{0,1\}^n \to \{0,1\}$ ($n \ge 1$) be computed by a complete `uOBDD` of width $w \ge 1$ (respecting a fixed variable order), and set $L_w := \lceil \log_2(w + 2) \rceil \ge 2$. Then $\neg f$ is computed by a layered `nOBDD` (with a single start node and unique accepting sink) and by a `DNNF`, each of size at most $2^{32\, n^{3/4} L_w^{1/2}}$.

---

## 2. Core Lemma: $K$-Way Unambiguous-Intersection Zero Cover

### Lemma 1 ($K$-Way Pigeonhole Yannakakis Cover)

Let $K \ge 2$ and let $\mathcal{P}$ be a finite set of size $W := |\mathcal{P}|$. Let $\mathcal{F}_1, \dots, \mathcal{F}_K \subseteq 2^{\mathcal{P}}$ be finite families of subsets of $\mathcal{P}$ such that
$$\forall (X_1, \dots, X_K) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K, \qquad |X_1 \cap \dots \cap X_K| \le 1.$$
Define the complement predicate $g(X_1, \dots, X_K) := \mathbf{1}[X_1 \cap \dots \cap X_K = \emptyset]$. Then there exists a collection $\mathcal{R}$ of $K$-tuples of pairs $(P_r, Q_r) \in 2^{\mathcal{P}} \times 2^{\mathcal{P}}$ ($r \in [K]$), called *constraint rectangles*, such that:

1. **(Exactness):** For every $(X_1, \dots, X_K) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K$,
   $$X_1 \cap \dots \cap X_K = \emptyset \iff \exists ((P_1, Q_1), \dots, (P_K, Q_K)) \in \mathcal{R} \text{ s.t. } \forall r \in [K],\; P_r \subseteq X_r \text{ and } X_r \cap Q_r = \emptyset.$$
2. **(Size bound):** For any integer $d \ge 0$ such that $W^K < 2^d$,
   $$|\mathcal{R}| \le \sum_{j=0}^{d} \bigl((K - 1) W\bigr)^j.$$
   In particular, if $(K - 1) W \ge 1$ and $W^K < 2^d$, then $|\mathcal{R}| \le 2 ((K - 1) W)^d$.

#### Proof of Lemma 1

We construct a cover $\mathcal{R}(\mathcal{S})$ for any active subset $\mathcal{S} \subseteq \mathcal{P}$, representing the predicate $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$, by recursion on $m := |\mathcal{S}|$.

- **Base case ($m = 0$, $\mathcal{S} = \emptyset$):** Output the single trivial rectangle $\bigl((\emptyset, \emptyset), \dots, (\emptyset, \emptyset)\bigr)$, which matches every tuple and has size $1 = \sum_{j=0}^0$.

- **Recursive step ($m \ge 1$):** For each $p \in \mathcal{S}$ and each $r \in [K]$, define the co-occurrence neighborhood
  $$N_r(p) := \bigl\{p' \in \mathcal{S} \setminus \{p\} : \exists X \in \mathcal{F}_r \text{ with } \{p, p'\} \subseteq X\bigr\}.$$
  **Claim (Empty common neighborhood):** $\bigcap_{r=1}^K N_r(p) = \emptyset$.  
  *Proof:* If some $p' \in \mathcal{S} \setminus \{p\}$ lay in every $N_r(p)$, then for each $r \in [K]$ we could pick $X_r \in \mathcal{F}_r$ containing both $p$ and $p'$. Then $\{p, p'\} \subseteq X_1 \cap \dots \cap X_K$, contradicting $|X_1 \cap \dots \cap X_K| \le 1$. $\square$

  By the claim, every element $p' \in \mathcal{S} \setminus \{p\}$ is absent from $N_r(p)$ for at least one $r \in [K]$. Counting pairs $(r, p')$ with $p' \notin N_r(p)$ gives
  $$\sum_{r=1}^{K} \bigl((m - 1) - |N_r(p)|\bigr) \ge m - 1,$$
  so there exists an index $r(p) \in [K]$ satisfying
  $$|N_{r(p)}(p)| \le \frac{K - 1}{K}(m - 1) < \frac{K - 1}{K} m.$$
  Partition $\mathcal{S} = \mathcal{S}_1 \sqcup \dots \sqcup \mathcal{S}_K$ by setting $\mathcal{S}_r := \{p \in \mathcal{S} : r(p) = r\}$. Define $\mathcal{R}(\mathcal{S})$ to contain:
  1. **(Case 0 rectangle):** $\bigl((\emptyset, \mathcal{S}_1), (\emptyset, \mathcal{S}_2), \dots, (\emptyset, \mathcal{S}_K)\bigr)$.
  2. **(Recursive rectangles):** For each $r \in [K]$, each $p \in \mathcal{S}_r$, each $j \in [K] \setminus \{r\}$, and each rectangle $((P_1, Q_1), \dots, (P_K, Q_K)) \in \mathcal{R}(N_r(p))$, add the rectangle obtained by replacing $(P_r, Q_r)$ with $(P_r \cup \{p\}, Q_r)$ and $(P_j, Q_j)$ with $(P_j, Q_j \cup \{p\})$ (discarding any rectangle with $P_t \cap Q_t \neq \emptyset$ for some $t$).

  **Proof of exactness (1) by induction on $m = |\mathcal{S}|$:**
  - *Soundness ($\Leftarrow$):* If Case 0 matches $(X_1, \dots, X_K)$, then $X_r \cap \mathcal{S}_r = \emptyset$ for all $r$, so $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \bigcup_{r=1}^K (X_1 \cap \dots \cap X_K \cap \mathcal{S}_r) = \emptyset$. If a recursive rectangle for $(r, p, j)$ matches $(X_1, \dots, X_K)$, then (i) $p \in X_r$ implies $X_r \cap \mathcal{S} \subseteq \{p\} \cup N_r(p)$, (ii) $p \notin X_j$ implies $p \notin X_1 \cap \dots \cap X_K$, and (iii) the inner rectangle from $\mathcal{R}(N_r(p))$ matches $(X_1, \dots, X_K)$, so by the induction hypothesis $X_1 \cap \dots \cap X_K \cap N_r(p) = \emptyset$. Combining (i)–(iii) gives $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$.
  - *Completeness ($\Rightarrow$):* Suppose $X_1 \cap \dots \cap X_K \cap \mathcal{S} = \emptyset$. If $X_r \cap \mathcal{S}_r = \emptyset$ for all $r \in [K]$, then Case 0 matches. Otherwise pick some $r \in [K]$ and $p \in X_r \cap \mathcal{S}_r$. Since $p \notin X_1 \cap \dots \cap X_K$, there exists $j \in [K] \setminus \{r\}$ with $p \notin X_j$. Also $N_r(p) \subseteq \mathcal{S}$ implies $X_1 \cap \dots \cap X_K \cap N_r(p) = \emptyset$, so by the induction hypothesis some rectangle in $\mathcal{R}(N_r(p))$ matches $(X_1, \dots, X_K)$. Augmenting it by $P_r \leftarrow P_r \cup \{p\}$ and $Q_j \leftarrow Q_j \cup \{p\}$ yields a rectangle that still matches $(X_1, \dots, X_K)$ (hence is not discarded, since $p \in X_r \implies p \notin Q_r$ and $p \notin X_j \implies p \notin P_j$).

  **Proof of size bound (2) by induction on $d \ge 0$:**
  First observe that for every integer $K \ge 2$, Bernoulli's inequality yields
  $$\left(\frac{K}{K - 1}\right)^K = \left(1 + \frac{1}{K - 1}\right)^K \ge 1 + \frac{K}{K - 1} = 2 + \frac{1}{K - 1} > 2,$$
  hence $\left(\frac{K - 1}{K}\right)^K < \frac{1}{2}$.

  We prove by induction on $d \ge 0$ that for any $\mathcal{S}$ with $m = |\mathcal{S}|$ satisfying $m^K < 2^d$,
  $$|\mathcal{R}(\mathcal{S})| \le \sum_{j=0}^{d} \bigl((K - 1) m\bigr)^j.$$
  - *Base case ($d = 0$):* $m^K < 2^0 = 1$ forces $m = 0$, and $|\mathcal{R}(\emptyset)| = 1 = \sum_{j=0}^0$.
  - *Inductive step ($d \ge 1$):* If $m = 0$, $|\mathcal{R}(\emptyset)| = 1 \le \sum_{j=0}^d 0^j = 1$. If $m \ge 1$, for every $r \in [K]$ and $p \in \mathcal{S}_r$, letting $m' := |N_r(p)| \le \frac{K-1}{K} m$, we have
    $$(m')^K \le \left(\frac{K - 1}{K}\right)^K m^K < \frac{1}{2} m^K < \frac{1}{2} \cdot 2^d = 2^{d-1}.$$
    By the induction hypothesis (and $m' \le m$),
    $$|\mathcal{R}(N_r(p))| \le \sum_{j=0}^{d-1} \bigl((K - 1) m'\bigr)^j \le \sum_{j=0}^{d-1} \bigl((K - 1) m\bigr)^j.$$
    Summing over Case 0 and all $\sum_{r=1}^K |\mathcal{S}_r| (K - 1) = (K - 1) m$ choices of $(r, p, j)$ gives
    $$|\mathcal{R}(\mathcal{S})| \le 1 + (K - 1) m \sum_{j=0}^{d-1} \bigl((K - 1) m\bigr)^j = \sum_{j=0}^{d} \bigl((K - 1) m\bigr)^j.$$

  Finally, set $A := (K - 1) W \ge 1$. If $A = 1$ (so $K = 2, W = 1$), then directly $|\mathcal{R}(\mathcal{P})| \le 1 + 1 \cdot |\mathcal{R}(\emptyset)| = 2 = 2 A^d$. If $A \ge 2$, then $\sum_{j=0}^d A^j = \frac{A^{d+1} - 1}{A - 1} < \frac{A}{A - 1} A^d \le 2 A^d$. $\square$

---

## 3. Two Elementary Preprocessing Lemmas for `sd-DNNF`

### Lemma 2 (Strict Vtree-Leveling and Smoothing)

Let $D$ be an `sd-DNNF` of size $s \ge 1$ computing a non-constant Boolean function $f : \{0,1\}^X \to \{0,1\}$ with respect to a vtree $T$. Then there exist a nonempty subset $X_1 \subseteq \mathrm{vars}(D)$ (with $1 \le n_1 := |X_1| \le n_0 := |\mathrm{vars}(D)| \le s$), a full binary vtree $T'$ over $X_1$ (with $2n_1 - 1$ nodes), and a `d-DNNF` $D'$ computing $f$ over $X_1$ of size $s' \le 7 n_1 s \le 7 s^2$, together with a node assignment $\nu : D' \to V(T')$, such that:

1. For every gate $g \in D'$, $\mathrm{vars}(g) = \mathrm{leaves}(T'_{\nu(g)})$.
2. Every literal gate $x_i$ or $\neg x_i$ has $\nu(g) = \mathrm{leaf}_{T'}(x_i)$, and $D'$ contains no constant gates.
3. Every $\lor$-gate $g = g_1 \lor g_2$ has $\nu(g_1) = \nu(g_2) = \nu(g)$ (and remains deterministic).
4. Every $\land$-gate $g = g_1 \land g_2$ has $\nu(g)$ internal in $T'$ and $\{\nu(g_1), \nu(g_2)\} = \{\mathrm{left}_{T'}(\nu(g)), \mathrm{right}_{T'}(\nu(g))\}$ (hence remains decomposable).
5. The root gate $r'$ of $D'$ satisfies $\nu(r') = \mathrm{root}(T')$.

#### Proof of Lemma 2

1. **Constant elimination and pruning:** Working bottom-up in $D$, replace any constant gate or any gate whose children simplify to constants by the simplified result ($0 \land h \mapsto 0$, $1 \land h \mapsto h$, $0 \lor h \mapsto h$, $1 \lor h \mapsto 1$). Since $f$ is non-constant, the root does not collapse to a constant. Delete all gates unreachable from the root and all remaining constant gates. The resulting circuit $D_1$ computes $f$, has size $s_1 \le s$, has no constant gates (so $\mathrm{vars}(g) \neq \emptyset$ for every $g \in D_1$), and preserves both determinism and structuredness with respect to $T$ (since $\mathrm{vars}(g)$ can only shrink; and removing one child of an $\land$-gate or $\lor$-gate eliminates that gate). Set $X_1 := \mathrm{vars}(D_1) \subseteq \mathrm{vars}(D)$ and $n_1 := |X_1|$; each variable of $X_1$ appears in at least one literal gate, so $1 \le n_1 \le n_0 \le s$ and $n_1 \le s_1 \le s$.
2. **Vtree restriction:** Delete from $T$ all leaves outside $X_1$, and iteratively delete internal nodes with $0$ children and contract internal nodes with $1$ child (replacing the node by its sole surviving child). The resulting tree $T'$ is a full binary tree with leaves bijectively labeled by $X_1$ ($2n_1 - 1$ nodes). For any $\land$-gate $g = g_1 \land g_2$ in $D_1$, its witness internal node $t \in V(T)$ has $\emptyset \neq \mathrm{vars}(g_1) \subseteq \mathrm{leaves}(T_{\mathrm{left}(t)})$ and $\emptyset \neq \mathrm{vars}(g_2) \subseteq \mathrm{leaves}(T_{\mathrm{right}(t)})$, so both subtrees retain at least one leaf of $X_1$; hence $t$ survives as an internal node $t' \in V(T')$ witnessing the same separation.
3. **LCA labeling:** For every gate $g \in D_1$, set $\nu(g) := \mathrm{LCA}_{T'}(\mathrm{vars}(g))$. Since $\mathrm{vars}(g) \neq \emptyset$, $\nu(g)$ is well defined. For literal gates, $\nu(g)$ is the corresponding leaf. For an $\land$-gate $g = g_1 \land g_2$ with witness $t'$, $\nu(g_1) \in T'_{\mathrm{left}(t')}$ and $\nu(g_2) \in T'_{\mathrm{right}(t')}$, so $\nu(g) = t'$. For an $\lor$-gate $g = g_1 \lor g_2$, $\nu(g) = \mathrm{LCA}_{T'}(\nu(g_1), \nu(g_2))$, so both $\nu(g_1)$ and $\nu(g_2)$ lie in $T'_{\nu(g)}$.
4. **Shared tautologies and padding:** For each node $u \in V(T')$, build a tautology gate $\tau_u$ computing constant $1$ with $\mathrm{vars}(\tau_u) = \mathrm{leaves}(T'_u)$: at a leaf $x_i$, set $\tau_u := x_i \lor \neg x_i$ (using $3$ gates: two literals and one $\lor$); at an internal node $u$ with children $u_L, u_R$, set $\tau_u := \tau_{u_L} \land \tau_{u_R}$ ($1$ gate). Notice $\tau_u$ is deterministic (since $x_i$ and $\neg x_i$ are mutually exclusive) and strictly vtree-leveled! Total size of all $\tau_u$ combined is at most $3n_1 + (n_1 - 1) < 4n_1$.

   For any gate $h$ already constructed at node $u \in V(T')$ and any ancestor $w$ of $u$ in $T'$, define $\mathrm{pad}(h, w)$ recursively along the path $u = u_0, u_1, \dots, u_\ell = w$ in $T'$ (where $u_i$ is the parent of $u_{i-1}$ with sibling $v_i$): set $h_0 := h$ and $h_i := h_{i-1} \land \tau_{v_i}$ (labeled at $u_i$). This adds $\ell \le \mathrm{depth}(T') \le n_1 - 1$ binary $\land$-gates, preserves the Boolean function computed by $h$ (since $\tau_{v_i} \equiv 1$), enforces $\mathrm{vars}(h_i) = \mathrm{leaves}(T'_{u_i})$, and satisfies properties (3) and (4).

   Construct $D'$ in topological order from $D_1$: keep literal gates as-is; for an $\lor$-gate $g = g_1 \lor g_2$ at node $t = \nu(g)$, set $g' := \mathrm{pad}(g_1', t) \lor \mathrm{pad}(g_2', t)$ at node $t$; for an $\land$-gate $g = g_1 \land g_2$ at node $t = \nu(g)$ (with $\nu(g_1) \in T'_{t_1}$, $\nu(g_2) \in T'_{t_2}$, $\{t_1, t_2\} = \{\mathrm{left}(t), \mathrm{right}(t)\}$), set $g' := \mathrm{pad}(g_1', t_1) \land \mathrm{pad}(g_2', t_2)$ at node $t$. Finally set $r' := \mathrm{pad}(r_1', \mathrm{root}(T'))$.
5. **Size & correctness:** Each gate computes the exact same Boolean function as in $D_1$ (hence every $\lor$-gate stays deterministic), and properties (1)–(5) hold immediately by induction. The total gate count is
   $$s' \le s_1 + 4n_1 + (2s_1 + 1)(n_1 - 1) = 2 n_1 s_1 - s_1 + 5n_1 - 1 \le 2 n_1 s + 5 n_1 \le 7 n_1 s \le 7 s^2$$
   (using $s_1 \le s$, $s \ge 1$, and $n_1 \le s$). $\square$

### Lemma 3 (Balanced Tree Partition into $K \le k$ Regions)

Let $T'$ be a full binary tree with $n_0 \ge 1$ leaves, and let $k \ge 1$ be an integer. Let $M := \lceil n_0 / k \rceil \ge 1$. Then there exists a subset of $m_{\mathrm{cut}} \le k - 1$ edges $E_{\mathrm{cut}} = \{e_1, \dots, e_{m_{\mathrm{cut}}}\}$ of $T'$ whose removal partitions $V(T')$ into $K = m_{\mathrm{cut}} + 1 \le k$ connected components (regions) $R_1, \dots, R_K$ such that every region $R_r$ contains at most $B := 2M = 2\lceil n_0 / k \rceil$ leaves of $T'$.

#### Proof of Lemma 3

Maintain a remaining rooted tree $T_{\mathrm{rem}}$ (initially $T'$) and a list of cut-off components (initially empty). While $T_{\mathrm{rem}}$ contains strictly more than $2M$ remaining leaves of $T'$:
- Pick a deepest node $u \in V(T_{\mathrm{rem}})$ whose remaining subtree contains strictly more than $M$ leaves of $T'$. (Such $u$ exists since the root has $> 2M > M$ leaves.)
- Every leaf of $T'$ has weight $1 \le M$, so $u$ cannot be a leaf of $T'$. By maximality of depth, each remaining child of $u$ in $T_{\mathrm{rem}}$ has at most $M$ remaining leaves; since $T'$ is binary, $u$ has at most $2$ children, so the remaining subtree at $u$ has between $M + 1$ and $2M$ leaves.
- Also $u \neq \mathrm{root}(T_{\mathrm{rem}})$ since the root has $> 2M$ leaves. Let $e = (\mathrm{parent}(u), u)$ be the edge immediately above $u$. Add $e$ to $E_{\mathrm{cut}}$, record the remaining subtree at $u$ as a new component $R_j$, and delete this subtree from $T_{\mathrm{rem}}$.

When the loop terminates, record the remaining tree $T_{\mathrm{rem}}$ (which has $\le 2M$ leaves, possibly $0$) as the final component $R_K$. Each cut-off component $R_1, \dots, R_{m_{\mathrm{cut}}}$ removes at least $M + 1$ distinct leaves from the original $n_0$ leaves, so
$$m_{\mathrm{cut}} (M + 1) \le n_0 \le k M < k (M + 1) \implies m_{\mathrm{cut}} < k \implies m_{\mathrm{cut}} \le k - 1,$$
and therefore $K = m_{\mathrm{cut}} + 1 \le k$. Every component is connected and rooted at either $\mathrm{root}(T')$ or the child endpoint $b_j$ of a unique cut edge $e_j = (a_j, b_j) \in E_{\mathrm{cut}}$, and every edge in $E_{\mathrm{cut}}$ connects a parent node $a_j$ in one region to the root $b_j$ of a distinct child region. $\square$

---

## 4. Proof of Theorem 1

If $f$ is constant (in particular if $n_0 = 0$), then $\neg f$ is constant and has a `DNNF` of size $1 \le 2^{32\, n_0^{3/4} L^{1/2}}$ (a single constant gate $0$ or $1$). Otherwise apply Lemma 2 to obtain a nonempty variable set $X_1 \subseteq \mathrm{vars}(D)$ ($1 \le n_1 := |X_1| \le n_0 \le s$) and a strictly vtree-leveled smooth `sd-DNNF` $D'$ over $X_1$ of size $s' \le 7 n_1 s \le 7 s^2$, respecting $T'$. Let $L := \lceil \log_2(s + 2) \rceil \ge 2$, so $s + 2 \le 2^L$. We prove the bound $\le 2^{32\, n_1^{3/4} L^{1/2}}$, which implies $\le 2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}$ since $n_1 \le n_0 \le s$. For readability, write $(X_0, n_0)$ for $(X_1, n_1)$ in Cases 1–2 below.

**Note on trivial DNF size:** Any Boolean function $h : \{0,1\}^Y \to \{0,1\}$ on $b := |Y| \ge 1$ variables admits a `DNNF` (a DNF sharing the $2b$ literal gates) of size at most $2b + 2^b(b - 1) + (2^b - 1) = b \cdot 2^b + 2b - 1 \le (b + 2) 2^b \le (b + 3) 2^b$ (using $2b - 1 < 2 \cdot 2^b$ for all $b \ge 1$; if $h \equiv 0$ or $h \equiv 1$, a single constant gate has size $1$).

### Case 1: $n_0 \le 16 L^2$

Take the trivial DNF of $\neg f$ over $X_0$. Its size is at most $(n_0 + 3) 2^{n_0} \le 2^{n_0 + 1} \cdot 2^{n_0} = 2^{2n_0 + 1}$ (since $n_0 + 3 \le 2^{n_0 + 1}$ holds for all $n_0 \ge 1$ by induction: base $n_0 = 1$ gives $4 \le 4$, and $(n_0 + 1) + 3 = (n_0 + 3) + 1 \le 2^{n_0 + 1} + 1 < 2^{n_0 + 2}$). Since $n_0 \le 16 L^2$, we have $n_0^{1/4} \le 2 L^{1/2}$, so $n_0 = n_0^{3/4} n_0^{1/4} \le 2 n_0^{3/4} L^{1/2}$. Also $n_0^{3/4} L^{1/2} \ge 1 \cdot \sqrt{2} > 1$, so
$$2 n_0 + 1 \le 4 n_0^{3/4} L^{1/2} + 1 \le 5 n_0^{3/4} L^{1/2} \le 32 n_0^{3/4} L^{1/2}.$$

### Case 2: $n_0 > 16 L^2$

Set $k := \lceil n_0^{1/4} / (2 L^{1/2}) \rceil$. Since $n_0^{1/4} / (2 L^{1/2}) > 1$, we have:
- $k \ge 2$,
- $k < n_0^{1/4} / (2 L^{1/2}) + 1 < n_0^{1/4} / L^{1/2}$ (so in particular $k < n_0^{1/4} < n_0 \le s < 2^L$, since $n_0 > 16 \cdot 4 = 64$),
- $n_0 / k \le 2 n_0^{3/4} L^{1/2}$.

Apply Lemma 3 to $(T', k)$ to partition $V(T')$ into $K \le k$ regions $R_1, \dots, R_K$ via $m_{\mathrm{cut}} = K - 1 \le k - 1$ cut edges $E_{\mathrm{cut}} = \{e_1, \dots, e_{m_{\mathrm{cut}}}\}$, with $e_j = (a_j, b_j)$. Let $X_r := X_0 \cap R_r$ be the leaves in region $R_r$; then $X_0 = X_1 \sqcup \dots \sqcup X_K$ is a partition of $X_0$, and every $|X_r| \le B := 2 \lceil n_0 / k \rceil < 2(n_0 / k + 1) \le 4 n_0^{3/4} L^{1/2} + 2$.

- **Subcase 2a ($K = 1$):** Then $n_0 = |X_1| \le B \le 4 n_0^{3/4} L^{1/2} + 2$. The trivial DNF of $\neg f$ has size at most $2^{2n_0 + 1} \le 2^{8 n_0^{3/4} L^{1/2} + 5} < 2^{32 n_0^{3/4} L^{1/2}}$ (since $n_0^{3/4} L^{1/2} > 64^{3/4} \cdot 2^{1/2} = 32$).

- **Subcase 2b ($K \ge 2$):** For each node $t \in V(T')$, let $D'_t := \{g \in D' : \nu(g) = t\}$. Define the **cut-signature set**
  $$\mathcal{P} := \prod_{j=1}^{m_{\mathrm{cut}}} D'_{b_j}.$$
  If $\mathcal{P} = \emptyset$, impossible since by Lemma 2(5) $r' \in D'_{\mathrm{root}(T')}$ exists and by top-down induction on $T'$ following $\lor$-edges inside $D'_t$ reaches an $\land$-gate whose two children populate $D'_{\mathrm{left}(t)}$ and $D'_{\mathrm{right}(t)}$, so $|D'_t| \ge 1$ for every $t \in V(T')$. Thus $W := |\mathcal{P}| \ge 1$. Moreover,
  $$W = \prod_{j=1}^{m_{\mathrm{cut}}} |D'_{b_j}| \le (s')^{m_{\mathrm{cut}}} \le (s')^{k - 1} < (7 s^2)^k < (s + 2)^{4k} \le 2^{4 L k},$$
  where $7 s^2 < (s + 2)^4$ holds for all $s \ge 1$ since $(s + 2)^2 \ge 9 > 7$ and $s^2 < (s + 2)^2$.

  For each region $R_r$ ($r \in [K]$):
  - Let $v_{\mathrm{top}}(r, p)$ denote the root $r'$ of $D'$ if $\mathrm{root}(T') \in R_r$, and otherwise $p_j \in D'_{b_j}$ where $e_j = (a_j, b_j) \in E_{\mathrm{cut}}$ is the unique cut edge entering $R_r$ from above.
  - Let $J_r \subseteq [m_{\mathrm{cut}}]$ be the indices of cut edges $e_j = (a_j, b_j) \in E_{\mathrm{cut}}$ with $a_j \in R_r$ and $b_j \notin R_r$ (outgoing downward from $R_r$).
  - For each $p \in \mathcal{P}$ and $x_r \in \{0,1\}^{X_r}$, define $\mathrm{Cons}_{r, p}(x_r) \in \{0, 1\}$ to be the Boolean value of $v_{\mathrm{top}}(r, p)$ obtained by evaluating the subcircuit of $D'$ on gates $\{g \in D' : \nu(g) \in R_r\}$ on input $x_r$, where for every $j \in J_r$, the gate $p_j \in D'_{b_j}$ is replaced by constant $1$ and every other gate $u \in D'_{b_j} \setminus \{p_j\}$ is replaced by constant $0$.
    *(This is well defined because by Lemma 2(3)–(4), every wire leaving a gate mapped to $R_r$ enters either another gate in $R_r$ or a gate in $D'_{b_j}$ for some $j \in J_r$; no wire skips a cut edge.)*
  - Define the subset map $S_r(x_r) := \{p \in \mathcal{P} : \mathrm{Cons}_{r, p}(x_r) = 1\}$, and let $\mathcal{F}_r := \{S_r(x_r) : x_r \in \{0,1\}^{X_r}\} \subseteq 2^{\mathcal{P}}$.

  **Parse-tree characterization.** Recall that an (unfolded) *parse tree* $\tau$ of a Boolean circuit rooted at gate $g$ is a finite rooted tree obtained by starting at a copy of $g$, keeping copies of both children of every visited $\land$-gate, and choosing exactly one child of every visited $\lor$-gate; $\tau$ *accepts* $x$ if every leaf of $\tau$ evaluates to $1$ on $x$. Clearly $g(x) = 1$ iff there exists a parse tree rooted at $g$ accepting $x$.

  *Claim A (Unique crossing):* Every parse tree $\tau$ of $D'$ rooted at $r'$ visits each node $t \in V(T')$ through a unique entry gate $v_t(\tau) \in D'_t$ (i.e., a gate $v$ with $\nu(v) = t$ whose parent in $\tau$, if any, has $\nu \neq t$).  
  *Proof:* By top-down induction on $T'$. At $\mathrm{root}(T')$, $\tau$ starts at $r' \in D'_{\mathrm{root}(T')}$. Whenever $\tau$ enters a node $t$ at a gate $g \in D'_t$, by Lemma 2(3) it follows a finite chain of $\lor$-edges staying inside $D'_t$ until hitting a single non-$\lor$ gate $h \in D'_t$. If $t$ is a leaf, $h$ is a literal and stops; if $t$ is internal, by Lemma 2(4) $h$ is an $\land$-gate sending one wire to $\mathrm{left}(t)$ and one wire to $\mathrm{right}(t)$, so $\tau$ enters each child of $t$ exactly once. $\square$

  *Claim B (Exact decomposition):* For every $x = (x_1, \dots, x_K) \in \{0,1\}^{X_0}$ and every $p \in \mathcal{P}$, $p \in \bigcap_{r=1}^K S_r(x_r)$ iff $D'$ has an accepting parse tree $\tau$ on $x$ satisfying $v_{b_j}(\tau) = p_j$ for all $j \in [m_{\mathrm{cut}}]$.  
  *Proof:* ($\Leftarrow$) Restricting $\tau$ to nodes in $R_r$ yields a parse tree from $v_{\mathrm{top}}(r, p)$ whose leaves in $X_r$ evaluate to $1$ on $x_r$ and whose exits into each $D'_{b_j}$ ($j \in J_r$) equal $v_{b_j}(\tau) = p_j$ (by Claim A), witnessing $\mathrm{Cons}_{r, p}(x_r) = 1$.  
  ($\Rightarrow$) By bottom-up induction on the rooted tree of regions $\{R_1, \dots, R_K\}$. For every region $R_r$, since $\mathrm{Cons}_{r, p}(x_r) = 1$, there is a local parse tree $\tau_r$ inside $R_r$ rooted at $v_{\mathrm{top}}(r, p)$ whose leaves in $X_r$ evaluate to $1$ on $x_r$ and whose exits into $D'_{b_j}$ ($j \in J_r$) can only hit $p_j$ (all other gates in $D'_{b_j}$ were set to $0$). By the induction hypothesis, each child region rooted at $b_j$ supplies a parse tree $\tilde{\tau}_j$ rooted at $p_j$ accepting $x$ on the descendant subtree and agreeing with $p$ on all descendant cut edges. Gluing $\tilde{\tau}_j$ onto each exit $p_j$ of $\tau_r$ gives a parse tree $\tilde{\tau}_r$ of $D'$ rooted at $v_{\mathrm{top}}(r, p)$ accepting $x$ with matching cut entries. At the root region, this gives $\tau$ rooted at $r'$ accepting $x$ with $v_{b_j}(\tau) = p_j$ for all $j$. $\square$

  *Claim C (Unambiguity):* For every $(S_1(x_1), \dots, S_K(x_K)) \in \mathcal{F}_1 \times \dots \times \mathcal{F}_K$, $|S_1(x_1) \cap \dots \cap S_K(x_K)| \le 1$.  
  *Proof:* Suppose distinct $p, p' \in \bigcap_{r=1}^K S_r(x_r)$. Let $x = (x_1, \dots, x_K)$. By Claim B, $D'$ admits two accepting parse trees $\tau, \tau'$ on $x$ realizing $p$ and $p'$, respectively. Since $p \neq p'$, $\tau \neq \tau'$. Start at the root $r'$ (present in both $\tau$ and $\tau'$) and descend to a gate $g$ present in both $\tau$ and $\tau'$ where they diverge. Because every $\land$-gate retains both children, $g$ must be an $\lor$-gate picking distinct children $c_1$ in $\tau$ and $c_2 \neq c_1$ in $\tau'$. Since both $\tau, \tau'$ accept $x$, both $c_1(x) = 1$ and $c_2(x) = 1$, contradicting determinism of $D'$. $\square$

  By Claim B, $f(x) = 0 \iff S_1(x_1) \cap \dots \cap S_K(x_K) = \emptyset$. By Claim C, Lemma 1 applies to $(\mathcal{P}, \mathcal{F}_1, \dots, \mathcal{F}_K)$!

  Set $d := 4 L k^2 + 1$. Then $W^K \le W^k < 2^{4 L k^2} < 2^d$. Since $K \ge 2$ and $W \ge 1$, Lemma 1 yields a collection $\mathcal{R}$ of constraint rectangles covering $\neg f$ with
  $$|\mathcal{R}| \le 2 \bigl((K - 1) W\bigr)^d.$$
  Since $K - 1 < k < 2^L \le 2^{Lk}$ and $W < 2^{4Lk}$, we have $(K - 1) W < 2^{5Lk}$, so
  $$|\mathcal{R}| < 2^{1 + 5 L k (4 L k^2 + 1)} = 2^{20 k^3 L^2 + 5 k L + 1}.$$
  Because $k < n_0^{1/4} L^{-1/2}$, we have $20 k^3 L^2 < 20 n_0^{3/4} L^{1/2}$ and $5 k L < 5 n_0^{1/4} L^{1/2} < 5 n_0^{3/4} L^{1/2}$, hence
  $$|\mathcal{R}| < 2^{25 n_0^{3/4} L^{1/2} + 1}.$$

  **Realizing $\mathcal{R}$ as a `DNNF` for $\neg f$:** For each rectangle $((P_1, Q_1), \dots, (P_K, Q_K)) \in \mathcal{R}$ and each $r \in [K]$, define the Boolean function $h_r : \{0,1\}^{X_r} \to \{0,1\}$ by $h_r(x_r) = 1 \iff P_r \subseteq S_r(x_r) \text{ and } S_r(x_r) \cap Q_r = \emptyset$. Since $|X_r| \le B$, each $h_r$ has a `DNNF` (trivial DNF, or constant $0/1$ if $|X_r| = 0$ or $h_r$ is constant) of size at most $(B + 3) 2^B$ (for $B \ge 1$). Conjoining $h_1(x_1) \land \dots \land h_K(x_K)$ with $K - 1$ binary $\land$-gates is **decomposable** because $X_1, \dots, X_K$ are pairwise disjoint! Disjoining all $|\mathcal{R}|$ rectangle circuits with $|\mathcal{R}| - 1$ binary $\lor$-gates yields a valid `DNNF` computing $\neg f$ of total size at most
  $$|\mathcal{R}| \cdot \bigl(K (B + 3) 2^B + K - 1\bigr) + |\mathcal{R}| \le |\mathcal{R}| \cdot K (B + 4) 2^B.$$
  *(Check edge case: if $|\mathcal{R}| = 0$, $\neg f \equiv 0$, size $1$; otherwise $|\mathcal{R}| - 1 < |\mathcal{R}|$.)*

  Finally, bound $K(B + 4) 2^B$: letting $x := n_0^{3/4} L^{1/2}$, since $n_0 > 16 L^2 \ge 64$ we have $x > 64^{3/4} \cdot 2^{1/2} = 16 \cdot 2^{1/2} \cdot 2^{1/2} = 32$. Also:
  - $B \le 4x + 2$;
  - $K \le k < n_0^{1/4} L^{-1/2} < x < 2^{x/4}$ (since for every real $t \ge 20$, $m := \lfloor t/4 \rfloor \ge 5$ satisfies $t < 4(m + 1) \le 2^m \le 2^{t/4}$, and $x > 32$);
  - $B + 4 \le 4x + 6 < 5x < 2^x$ (since for every real $t \ge 5$, $m := \lfloor t \rfloor \ge 5$ satisfies $5t < 5(m + 1) \le 2^m \le 2^t$, and $x > 32$).

  Therefore the total `DNNF` size is strictly less than
  $$2^{25x + 1} \cdot 2^{x/4} \cdot 2^x \cdot 2^{4x + 2} = 2^{30.25 x + 3} < 2^{32 x} = 2^{32\, n_0^{3/4} L^{1/2}},$$
  since $1.75 x > 1.75 \cdot 32 = 56 > 3$. Since $n_0 \le s$, this is also $\le 2^{32\, s^{3/4} L^{1/2}}$. $\square$

---

## 5. Proof of Corollary 2 (Fixed-Length `UFA` Slices & `uOBDD`s)

### Part 1: Fixed-Length `UFA` Complement

Let $M = (\Sigma, Q, q_0, F, \delta)$ be a `UFA` with $s = |Q| \ge 1$ states over $\Sigma$ ($|\Sigma| = \sigma \ge 2$), and let $n \ge 1$. Set $L := \lceil \log_2(s + 2) \rceil \ge 2$, $\beta := \log_2 \sigma \ge 1$, and $x := n^{3/4} \beta^{3/4} L^{1/2} = (n\beta)^{3/4} L^{1/2}$. Here `NFA` size denotes the number of states (with a single start state and no $\varepsilon$-transitions).

- **Note on $F = \emptyset$:** If $F = \emptyset$, then $L(M) = \emptyset$, and a single $(n+1)$-state chain accepts $\Sigma^n$ (with $n + 1 \le 2^{32x}$ for all $n \ge 1$, $\beta \ge 1$, $L \ge 2$). Assume $F \neq \emptyset$ below.
- **Prefix-trie bound:** Any subset $U \subseteq \Sigma^\ell$ ($\ell \ge 1$) is accepted by a deterministic prefix trie over $\Sigma$ with root at depth $0$, accepting states at depth $\ell$, and at most $1 + \sigma + \dots + \sigma^{\ell - 1} = \frac{\sigma^\ell - 1}{\sigma - 1} \le \sigma^\ell - 1 < \sigma^\ell$ states of depth $< \ell$ (since $\sigma \ge 2$), and at most $1 + \sigma + \dots + \sigma^\ell < 2\sigma^\ell$ states in total.

- **Case 1 ($n\beta \le 16 L^2$):** Then $(n\beta)^{1/4} \le 2 L^{1/2}$, so $n\beta = (n\beta)^{3/4} (n\beta)^{1/4} \le 2x$. Also $x \ge 1 \cdot \sqrt{2} > 1$. A single prefix trie accepting $\Sigma^n \setminus L(M)$ has at most $2\sigma^n = 2^{1 + n\beta} \le 2^{1 + 2x} < 2^{32x}$ states.

- **Case 2 ($n\beta > 16 L^2$):** Here $x > 64^{3/4} \cdot 2^{1/2} = 32$. Set $k := \lceil (n\beta)^{1/4} / (2 L^{1/2}) \rceil$; since $(n\beta)^{1/4} / (2 L^{1/2}) > 1$, we have $k \ge 2$ and $k < (n\beta)^{1/4} L^{-1/2}$.

  - **Subcase 2a ($k \ge n$):** If $n = 1$, a $2$-state `NFA` (or $1$-state if $\Sigma \subseteq L(M)$) accepts $\Sigma \setminus L(M)$, and $2 < 2^{32x}$. Assume $n \ge 2$, and partition $\{1, \dots, n\}$ into $K := n$ singleton blocks $I_r = \{r\}$. Set $\mathcal{P} := Q^{n-1} \times F$ (boundary states $(q_1, \dots, q_n)$ after reading each symbol, with $q_0$ fixed as the start state of $M$ and $q_n \in F$), so $W := |\mathcal{P}| \le s^n < 2^{nL}$. For $r \in [n]$ and $a \in \Sigma$, set $S_r(a) := \{p \in \mathcal{P} : q_r \in \delta(q_{r-1}, a)\}$ and $\mathcal{F}_r := \{S_r(a) : a \in \Sigma\}$. By unambiguity of $M$, $|S_1(u_1) \cap \dots \cap S_n(u_n)| \le 1$ and $u \in L(M) \iff S_1(u_1) \cap \dots \cap S_n(u_n) \neq \emptyset$ for every $u = u_1 \cdots u_n \in \Sigma^n$.

    Apply Lemma 1 with $d := n^2 L + 1$ ($W^n < 2^{n^2 L} < 2^d$). Since $n - 1 < n < 2^n$ and $L \ge 2$, we have $(n - 1) W < 2^{n + nL} \le 2^{2nL}$, so
    $$|\mathcal{R}| \le 2 \bigl((n - 1) W\bigr)^d < 2^{1 + 2nL(n^2 L + 1)} = 2^{2 n^3 L^2 + 2 n L + 1}.$$
    Because $n \le k < (n\beta)^{1/4} L^{-1/2}$, we have $n^3 L^2 < (n\beta)^{3/4} L^{1/2} = x$ and $n \le nL \le n^3 L^2 < x$ (since $n, L \ge 2$), giving $|\mathcal{R}| < 2^{4x + 1}$. Realize each rectangle $((P_1, Q_1), \dots, (P_n, Q_n)) \in \mathcal{R}$ as a length-$n$ chain of $n$ transitions carrying the symbol sets $U_r := \{a \in \Sigma : P_r \subseteq S_r(a),\; S_r(a) \cap Q_r = \emptyset\}$ (dropping any rectangle with some $U_r = \emptyset$), merging all rectangle start states into one shared start state $q_{\mathrm{init}}$ (zero $\varepsilon$-transitions) and all final states into one accepting state $q_{\mathrm{acc}}$ (or using a single non-accepting start state if no rectangle survives). The total number of states is at most
    $$2 + (n - 1)|\mathcal{R}| < 2 + 2^{n + 4x + 1} < 2 + 2^{5x + 1} < 2^{32x}.$$
    *(Note: this branch handles arbitrarily large $\sigma$, where $\sigma^n$ can exceed $2^{32x}$ even though $n \le k$.)*

  - **Subcase 2b ($k < n$, so $2 \le k \le n - 1$):** Partition $\{1, \dots, n\}$ into $K := k$ contiguous intervals $I_1, \dots, I_k$ of lengths $|I_r| \in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$ (every $|I_r| \ge 1$ since $k < n$, and $|I_r| \le b := \lceil n/k \rceil$). Set $\mathcal{P} := Q^{k-1} \times F$ (writing $p = (q_1, \dots, q_k)$ with $q_0$ fixed as the start state of $M$), so $W := |\mathcal{P}| \le s^k < 2^{kL}$. For each $r \in [k]$ and $u \in \Sigma^{|I_r|}$, let $S_r(u) := \{p \in \mathcal{P} : M \text{ has a run on } u \text{ from } q_{r-1} \text{ to } q_r\}$ and $\mathcal{F}_r := \{S_r(u) : u \in \Sigma^{|I_r|}\}$. If distinct $p, p'$ lay in $S_1(u_1) \cap \dots \cap S_k(u_k)$, concatenating the corresponding runs on $u = u_1 \cdots u_k \in \Sigma^n$ would yield two accepting runs of $M$ on $u$ differing in at least one boundary state $q_r \neq q'_r$, contradicting unambiguity of $M$. Thus $|S_1(u_1) \cap \dots \cap S_k(u_k)| \le 1$ and $u \in L(M) \iff S_1(u_1) \cap \dots \cap S_k(u_k) \neq \emptyset$.

    Apply Lemma 1 with $d := k^2 L + 1$ ($W^k < 2^{k^2 L} < 2^d$). Using $(k - 1) W < 2^{k + kL} \le 2^{2kL}$, we obtain
    $$|\mathcal{R}| \le 2 \bigl((k - 1) W\bigr)^d < 2^{1 + 2kL(k^2 L + 1)} = 2^{2 k^3 L^2 + 2 k L + 1} < 2^{4x + 1},$$
    since $k < (n\beta)^{1/4} L^{-1/2}$ implies $k^3 L^2 < x$ and $kL < (n\beta)^{1/4} L^{1/2} < x$ (as $n\beta > 1$).

    Realize each rectangle $((P_1, Q_1), \dots, (P_k, Q_k)) \in \mathcal{R}$ as a concatenation of $k$ deterministic prefix tries for $U_r := \{u \in \Sigma^{|I_r|} : P_r \subseteq S_r(u),\; S_r(u) \cap Q_r = \emptyset\}$ (discarding any rectangle with some $U_r = \emptyset$). Since every $|I_r| \ge 1$, redirect each final-step transition of trie $r$ ($r < k$) directly to the root of trie $r + 1$, redirect each final-step transition of trie $k$ to a single shared accepting state $q_{\mathrm{acc}}$, and duplicate the outgoing transitions of every rectangle's trie-$1$ root onto a single shared start state $q_{\mathrm{init}}$ (discarding the individual trie-$1$ roots). This introduces zero $\varepsilon$-transitions, keeps at most $\sigma^{|I_r|} \le \sigma^b$ states per block $r$, and gives total state count at most
    $$2 + |\mathcal{R}| \cdot k \cdot \sigma^b.$$
    *(If no rectangle survives, $\Sigma^n \setminus L(M) = \emptyset$, accepted by a $1$-state `NFA`.)* Since $k < n$, we have $b = \lceil n/k \rceil < n/k + 1 < 2n/k$, so $b\beta < 2(n/k)\beta \le 4x$. Also $k < (n\beta)^{1/4} L^{-1/2} < x < 2^x$. Hence the total number of states is strictly less than
    $$2 + 2^{4x + 1} \cdot 2^x \cdot 2^{4x} = 2 + 2^{9x + 1} < 2^{10x} < 2^{32x},$$
    since $x > 32$.

    *(Note on transitions: in Subcase 2b, each non-root trie node has out-degree $\le \sigma$, so the transition count is at most $\sigma \cdot 2^{10x}$, which is also $2^{O(n^{3/4} L^{1/2})}$ for fixed $\sigma$.)*

### Part 2: Complete `uOBDD` Negation

Let $B$ be a complete `uOBDD` of width $w \ge 1$ on $n \ge 1$ Boolean variables in fixed order $x_1, \dots, x_n$, with layers $L_0, L_1, \dots, L_n$ satisfying $|L_0| = 1$, $|L_i| \le w$, and edges strictly from $L_{i-1}$ to $L_i$ labeled $0$ or $1$ (if the `uOBDD` follows the `arXiv:2612.32138v1` L450 convention with fan-in-2 $\lor$-nodes between layers, contracting those $\lor$-chains into labeled edges $L_{i-1} \to L_i$ preserves width $\le w$ and unambiguity). Set $L_w := \lceil \log_2(w + 2) \rceil \ge 2$, $x := n^{3/4} L_w^{1/2}$, and let $F_B \subseteq L_n$ be the accepting nodes of $B$.

- **Note on $F_B = \emptyset$:** If $F_B = \emptyset$, then $f \equiv 0$ and $\neg f \equiv 1$, computed by an $(n + 1)$-node layered `nOBDD` (with $n + 1 \le 2^{32x}$) and a $1$-gate `DNNF` (or $3$-gate constant-free `DNNF` $x_1 \lor \neg x_1$). Assume $F_B \neq \emptyset$ below.
- **Case 1 ($n \le 16 L_w^2$):** Then $n \le 2x$ and $x > 1$. A single binary decision tree (layered `nOBDD`) for $\neg f$ has at most $2^{n+1} \le 2^{2x+1} < 2^{32x}$ nodes, and the trivial DNF for $\neg f$ has at most $(n + 3) 2^n \le 2^{2n+1} \le 2^{4x+1} < 2^{32x}$ gates.
- **Case 2 ($n > 16 L_w^2$):** Here $x > 64^{3/4} \cdot 2^{1/2} = 32$ and $k := \lceil n^{1/4} / (2 L_w^{1/2}) \rceil$ satisfies $2 \le k < n^{1/4} L_w^{-1/2} < n$ (so Subcase 2a never arises). Applying the exact construction of Part 1 Subcase 2b with $\Sigma = \{0, 1\}$ ($\sigma = 2$, $\beta = 1$) and $\mathcal{P} := L_{t_1} \times \dots \times L_{t_{k-1}} \times F_B$ (where $t_r = \sum_{j=1}^r |I_j|$, so $1 \le W := |\mathcal{P}| \le w^k < 2^{k L_w}$), yields a layered `nOBDD` computing $\neg f$ (with single start node $q_{\mathrm{init}}$, unique accepting sink $q_{\mathrm{acc}}$, and variable order $x_1, \dots, x_n$) having at most $2 + |\mathcal{R}| \cdot k \cdot 2^b < 2^{10x} < 2^{32x}$ nodes and (since every binary prefix trie of height $\le b$ has at most $2^{b+1} - 2 < 2^{b+1}$ edges, and copying trie-$1$ root edges preserves the edge count) at most $E \le |\mathcal{R}| \cdot k \cdot 2^{b+1} < 2^{9x + 2}$ edges.

  To obtain a `DNNF` computing $\neg f$, map $q_{\mathrm{acc}}$ to constant $1$ (if no rectangle survives, output constant $0$ of size $1$) and process nodes bottom-up: every non-accepting node $u$ in a surviving rectangle reaches $q_{\mathrm{acc}}$ (so $d^+(u) \ge 1$); each edge $e = (u, v)$ from layer $i - 1$ to layer $i$ labeled $c \in \{0, 1\}$ yields one binary $\land$-gate $\ell_{i, c} \land g_v$ (decomposable because $g_v$ depends only on $\{x_{i+1}, \dots, x_n\}$), and each non-accepting node $u$ combines its $d^+(u)$ outgoing edges with $d^+(u) - 1$ binary $\lor$-gates. Using $2n$ shared literal gates, the total `DNNF` size is at most $2n + 1 + 2E < 2^{x + 1} + 2^{9x + 3} < 2^{10x} < 2^{32x}$ (since for $x > 32$, $m := \lfloor x \rfloor \ge 32$ gives $n = x^{4/3} L_w^{-2/3} < x^2 < (m + 1)^2 \le 2^{m - 1} \le 2^{x - 1}$, so $2n + 1 < 2^x + 1 < 2^{x + 1}$). $\square$

---

## 6. Remarks

- **Tightness on the `2612.32138v1` `UFA` witness:** In `arXiv:2612.32138v1` Corollary `cor:ufa-8`, $s = 2^{\Theta(k)}$ and $n = \Theta(k^2)$, so $n^{3/4} (\log_2 s)^{1/2} = \Theta(k^{3/2} \cdot k^{1/2}) = \Theta(k^2) = \Theta((\log s)^2)$. Thus Corollary 2(1) matches the `2^{\Omega(\log^2 s)}` lower bound of `2612.32138v1` in that regime up to the constant in the exponent!
- **Why general `d-DNNF` escapes Theorem 1:** Unstructured `d-DNNF`s allow different parse trees to partition variables differently, so no single tree partition decomposes all accepting parse trees into $K$ regions simultaneously.
- **Unbounded fan-in `sd-DNNF`:** If `∧`/`∨` gates have unbounded fan-in and size is measured by the number of wires $e$, pruning unreachable and fan-in-1 gates (and replacing fan-in-0 gates by constants) and then binarizing each remaining gate along the vtree (for `∧`) or arbitrarily (for `∨`) produces a binary `sd-DNNF` of size $\le \max(1, 2e)$ respecting the same vtree (for $G = 0$ internal gates, $1$ leaf gate; for $G \ge 1$ internal gates with $L$ leaves, $e \ge L + G - 1$ gives $L + e - G \le 2e - 2G + 1 \le 2e - 1$), so Theorem 1 applies verbatim with $s = \max(1, 2e)$.
- **Open gap:** Whether $2^{O(s^{3/4}(\log s)^{1/2})}$ can be tightened all the way to $s^{O(\log s)} = 2^{O(\log^2 s)}$ remains open.
