# Proof: Polynomial-Size Downward-Closure NFAs for Fixed-$k$ Blind Counter Automata

## 1. Setup and Main Theorem

Recall Zetzsche (*ICALP 2016*, §2, p. 123:4): a **blind $k$-counter automaton** is a tuple $A = (Q, X, q_0, \Delta, Q_f)$ where $Q$ is a finite set of states ($n = |Q|$), $X$ is a finite input alphabet, $q_0 \in Q$, $Q_f \subseteq Q$, and $\Delta \subseteq Q \times (X \cup \{\varepsilon\}) \times \{-1, 0, 1\}^k \times Q$. A walk $\rho = \delta_1 \cdots \delta_m \in \Delta^*$ with $\delta_j = (p_j, x_j, d_j, p'_j)$ and $p'_j = p_{j+1}$ has **effect** $e(\rho) = \sum_{j=1}^m d_j \in \mathbb{Z}^k$ and **input** $\iota(\rho) = x_1 \cdots x_m \in X^*$. It is accepting if $m = 0$ and $q_0 \in Q_f$, or if $p_1 = q_0$, $p'_m \in Q_f$, and $e(\rho) = 0$. Let $L(A)$ be the set of inputs of accepting walks, and $L(A)\downarrow = \{u \in X^* : \exists w \in L(A),\ u \preceq w\}$ its subword downward closure.

*(Degenerate cases.)* Throughout, $\mathbb{N} = \{1, 2, \dots\}$ and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$. If $n = 0$ or $Q_f = \emptyset$, a $1$-state NFA accepts $\emptyset = L(A)\downarrow$. If $k = 0$, replacing each transition label $a$ by $\{a, \varepsilon\}$ gives an $n$-state NFA for $L(A)\downarrow$. Assume henceforth $k \ge 1$ and $n \ge 1$.

**Main Theorem.** For every fixed $k \ge 1$, given an $n$-state blind $k$-counter automaton $A = (Q, X, q_0, \Delta, Q_f)$, there exists an NFA $B$ (with $\varepsilon$-transitions, which may be eliminated without adding states) such that $L(B) = L(A)\downarrow$ and
$$|B| = n^{O(k^3)}$$
(explicit polynomial bound in $n$ given in §5), and $B$ can be constructed in time $\mathrm{poly}(n, |\Delta|)$ (for fixed $k$).

**Corollary.** For fixed $k, r \ge 0$, every $n$-state $(k, r)$-reversal-bounded counter automaton admits a polynomial-size downward-closure NFA constructible in polynomial time (via the logspace reduction of *ICALP 2016*, §2, p. 123:4 to a blind $kr$-counter automaton).

---

## 2. Elementary Lemmas

### Lemma 1 (Cycle–Tree Decomposition of Walks)
1. Every nonempty walk $\rho$ from $q_0$ to $q_f$ in $A$ decomposes into a simple path $\pi$ (length $\le n - 1$, visiting distinct states $s_0, s_1, \dots, s_\ell$ with $s_0 = q_0$, $s_\ell = q_f$) together with finite (possibly empty) sequences of nonempty **prime** $s_j$-cycles (cycles starting and ending at $s_j$ with no intermediate visit to $s_j$) inserted at each $s_j$, occurring in pairwise disjoint time intervals of $\rho$.
2. Every prime cycle $c$ visiting a state set $S \subseteq Q$ admits an insertion tree $t$ (whose vertices $v$ carry simple cycles $\gamma(v)$ of length $1 \le |\gamma(v)| \le n$ and effect in $[-n, n]^k$, each nested inside its parent at $\sigma(\gamma(v))$, with $\alpha(t) = c$) such that every root-to-leaf path in $t$ contains at most $|S| \le n$ vertices.

**Proof.**
1. Write $\rho = \delta_1 \cdots \delta_m$ ($m \ge 1$) with state sequence $q_0 = p_0, p_1, \dots, p_m = q_f$, where $\delta_t = (p_{t-1}, x_t, d_t, p_t)$. Starting at $i = 0$ with $s_0 = p_0$, let $j_0 \ge i$ be the *last* index in $\{i, \dots, m\}$ with $p_{j_0} = s_0$. Splitting $\delta_{i+1} \cdots \delta_{j_0}$ at every intermediate index $t \in \{i + 1, \dots, j_0 - 1\}$ with $p_t = s_0$ yields a finite (possibly empty) sequence of pairwise disjoint prime $s_0$-cycles. If $j_0 < m$, keep the single edge $\delta_{j_0+1}$ arriving at $s_1 := p_{j_0+1}$ (which is never revisited at or before $j_0$ and never returns to $s_0$ after $j_0$) and repeat from $i := j_0 + 1$. Since states $s_0, \dots, s_\ell$ are pairwise distinct, $\ell \le n - 1$.
2. Induction on $|S| \ge 1$. Let $c = \delta_1 \cdots \delta_m$ ($m \ge 1$) be a prime cycle with state sequence $p_0, p_1, \dots, p_m$ ($p_0 = p_m \in S$, and $p_t \neq p_0$ for $1 \le t \le m - 1$). Initialize the root cycle with $\delta_1$ and set $i := 1$. While $i < m$, set $q := p_i \neq p_0$, let $j \ge i$ be the largest index in $\{i, \dots, m - 1\}$ with $p_j = q$, split $\delta_{i+1} \cdots \delta_j$ at intermediate visits to $q$ into prime $q$-cycles (which only visit states in $\{p_i, \dots, p_j\} \subseteq S \setminus \{p_0\}$), append the single edge $\delta_{j+1}$ (leaving $q$ to $p_{j+1} \neq q$) to the root cycle, and set $i := j + 1$. Note that $p_{j+1} = p_0$ occurs only when $j + 1 = m$, terminating the loop. The kept edges (starting with $\delta_1$) form a simple $p_0$-cycle $\gamma(r)$ containing every attachment state $q$ properly, and each set-aside prime cycle $c'$ visits at most $|S| - 1$ states. By the induction hypothesis, each $c'$ admits an insertion tree with at most $|S| - 1$ vertices per root-to-leaf path; attaching them as children of $r$ at their respective states $q$ yields an insertion tree for $c$ with at most $|S| \le n$ vertices per root-to-leaf path. $\blacksquare$

*(Walk prefix invariant.)* In the decomposition of $\rho$ by Lemma 1, every vertex $v$ across all insertion trees $t_1, \dots, t_L$ is traversed in a contiguous interval (modulo descendant subtrees). Hence at any prefix $\rho'$ of $\rho$, every vertex $v$ is either unstarted, completely finished, or **active** (started and not yet finished). Because the prime cycles occupy disjoint intervals and inside any single tree $t_i$ the active vertices lie on a single root-to-leaf path, **at most $n$ vertices are active at any prefix $\rho'$**. Each active vertex contributes a proper prefix of a simple cycle (length $< n$).

### Lemma 2 (Positive Relations and Lattice Generation)
Let $D \subseteq \mathbb{Z}^k$ be a finite set admitting a strictly positive integer relation $\sum_{u \in D} x_u u = 0$ with $x_u \in \mathbb{N}$ ($x_u \ge 1$) for all $u \in D$, and set $W = \mathrm{span}_{\mathbb{Q}}(D)$ ($r = \dim W \le k$).
1. There exists $D_0 \subseteq D \setminus \{0\}$ with $|D_0| \le r(r + 1) \le k(k + 1)$ such that $\mathrm{span}_{\mathbb{Q}}(D_0) = W$ and $\sum_{v \in D_0} y_v v = 0$ for some $y_v \in \mathbb{N}$ (take $D_0 = \emptyset$ when $r = 0$).
2. For every $w \in W \cap \mathbb{Z}^k$, there exists $c \in \mathbb{N}$ such that $-c w \in \mathrm{cone}_{\mathbb{N}_0}(D_0) := \{\sum_{v \in D_0} m_v v : m_v \in \mathbb{N}_0\}$.
3. If $D_0 \subseteq D' \subseteq W \cap \mathbb{Z}^k$ is finite (with $D_0$ as in (1)), then $\mathrm{cone}_{\mathbb{N}_0}(D') = \mathrm{span}_{\mathbb{Z}}(D')$.

**Proof.**
If $r = 0$, then $W = \{0\}$, $D_0 = \emptyset$, and (1)–(3) hold trivially (taking $c = 1$ in (2)). Assume $r \ge 1$.
1. Pick a $\mathbb{Q}$-basis $b_1, \dots, b_r \in D \setminus \{0\}$ of $W$. For each $i \in [r]$, since $x_{b_i} \ge 1$, we have $-b_i = (x_{b_i} - 1) b_i + \sum_{u \in D \setminus \{0, b_i\}} x_u u \in \mathrm{cone}_{\mathbb{Q}_{\ge 0}}(D \setminus \{0\})$. Since $\dim W = r$, Carathéodory's theorem gives a subset $S_i \subseteq D \setminus \{0\}$ with $|S_i| \le r$ and strictly positive rationals $\alpha_{i, u} > 0$ ($u \in S_i$) such that $-b_i = \sum_{u \in S_i} \alpha_{i, u} u$. Let $D_0 := \{b_1, \dots, b_r\} \cup \bigcup_{i=1}^r S_i \subseteq D \setminus \{0\}$. Then $|D_0| \le r + r^2 = r(r + 1) \le k(k + 1)$, $\mathrm{span}_{\mathbb{Q}}(D_0) = W$, and summing the $r$ relations $b_i + \sum_{u \in S_i} \alpha_{i, u} u = 0$ and clearing denominators yields $\sum_{v \in D_0} y_v v = 0$ with $y_v \in \mathbb{N}$ for all $v \in D_0$.
2. Note first that for every $v \in D_0$, $-v = (y_v - 1) v + \sum_{v' \in D_0 \setminus \{v\}} y_{v'} v' \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$ (as $y_v - 1 \ge 0$). For any $w \in W \cap \mathbb{Z}^k$, since $W = \mathrm{span}_{\mathbb{Q}}(D_0)$, there exist $c \in \mathbb{N}$ and $a_v \in \mathbb{Z}$ with $c w = \sum_{v \in D_0} a_v v$. Thus $-c w = \sum_{v \in D_0} (-a_v) v \in \mathrm{cone}_{\mathbb{N}_0}(D_0)$, because both $+v$ and $-v$ belong to $\mathrm{cone}_{\mathbb{N}_0}(D_0)$.
3. For every $u \in D' \subseteq W \cap \mathbb{Z}^k$, part (2) gives $c \in \mathbb{N}$ with $-c u \in \mathrm{cone}_{\mathbb{N}_0}(D_0) \subseteq \mathrm{cone}_{\mathbb{N}_0}(D')$. Hence $-u = (c - 1) u + (-c u) \in \mathrm{cone}_{\mathbb{N}_0}(D')$. Since $\mathrm{cone}_{\mathbb{N}_0}(D')$ contains $0$, $+u$, and $-u$ for all $u \in D'$ and is closed under addition, $\mathrm{cone}_{\mathbb{N}_0}(D') = \mathrm{span}_{\mathbb{Z}}(D')$. $\blacksquare$

### Lemma 3 (Basis Completion, Adjugate Quotient, and Hadamard Bounds)
Let $D_0 \subseteq [-n, n]^k \setminus \{0\}$ span an $r$-dimensional subspace $W = \mathrm{span}_{\mathbb{Q}}(D_0) \subseteq \mathbb{Q}^k$ ($0 \le r \le k$). Pick a basis $b_1, \dots, b_r \in D_0$ of $W$, and by basis extension pick $k - r$ standard basis vectors $e_{i_1}, \dots, e_{i_{k-r}} \in \mathbb{Z}^k$ so that
$$M := \begin{bmatrix} b_1 & \cdots & b_r & e_{i_1} & \cdots & e_{i_{k-r}} \end{bmatrix} \in \mathbb{Z}^{k \times k}$$
is invertible. Put $\Lambda_0 := \mathrm{span}_{\mathbb{Z}}(b_1, \dots, b_r)$, $M_0 := \mathrm{span}_{\mathbb{Z}}(e_{i_1}, \dots, e_{i_{k-r}})$, $\Lambda_{\mathrm{full}}^0 := M \mathbb{Z}^k = \Lambda_0 \oplus M_0$, and $\Delta := |\det M| \in \mathbb{N}$. Let $\mathrm{adj}(M) \in \mathbb{Z}^{k \times k}$ be the adjugate matrix ($M\,\mathrm{adj}(M) = \mathrm{adj}(M)\,M = (\det M) I_k$), let $H \in \mathbb{Z}^{(k-r) \times k}$ consist of the last $k - r$ rows of $\mathrm{adj}(M)$, and define the homomorphism $\varphi : \mathbb{Z}^k \to (\mathbb{Z}/\Delta\mathbb{Z})^k$ by $\varphi(x) = \mathrm{adj}(M)\,x \bmod \Delta$. Then:
1. $W \cap M_0 = \{0\}$ and $\ker_{\mathbb{Q}}(H) = W$.
2. $\ker(\varphi) = \Lambda_{\mathrm{full}}^0$, so $\mathbb{Z}^k / \Lambda_{\mathrm{full}}^0 \cong \mathrm{im}(\varphi)$ and $|\mathrm{im}(\varphi)| = \Delta$.
3. Every subgroup $\Lambda_{\mathrm{full}}$ with $\Lambda_{\mathrm{full}}^0 \subseteq \Lambda_{\mathrm{full}} \subseteq \mathbb{Z}^k$ corresponds bijectively to a subgroup $G = \varphi(\Lambda_{\mathrm{full}}) \le \mathrm{im}(\varphi)$, and the total number of such subgroups is at most $\Delta^k$.
4. $1 \le \Delta \le (k n^2)^k$ and $|H_{t, j}| \le (k n^2)^k$ for all $t \in [k - r]$, $j \in [k]$.

**Proof.**
1. The columns of $M$ form a $\mathbb{Q}$-basis of $\mathbb{Q}^k$, so $W \cap M_0 = \{0\}$. In $H M$, the first $r$ columns are zero (rows $r+1, \dots, k$ of $(\det M) I_k$ in columns $1, \dots, r$), so $H b_j = 0$ and $W \subseteq \ker_{\mathbb{Q}}(H)$. The last $k - r$ columns of $H M$ equal $(\det M) I_{k-r}$ (rank $k - r$), so $\mathrm{rank}(H) = k - r$ and by rank-nullity $\dim \ker_{\mathbb{Q}}(H) = r = \dim W$, whence $\ker_{\mathbb{Q}}(H) = W$.
2. If $x = M y$ ($y \in \mathbb{Z}^k$), then $\mathrm{adj}(M) x = (\det M) y \equiv 0 \pmod{\Delta}$, so $\varphi(x) = 0$. Conversely, if $\mathrm{adj}(M) x = \Delta z$ ($z \in \mathbb{Z}^k$), multiplying on the left by $M$ gives $(\det M) x = \Delta M z$, so $x = \pm M z \in \Lambda_{\mathrm{full}}^0$. Thus $\mathbb{Z}^k / \Lambda_{\mathrm{full}}^0 \cong \mathrm{im}(\varphi)$, which has cardinality $[\mathbb{Z}^k : \Lambda_{\mathrm{full}}^0] = |\det M| = \Delta$.
3. Bijection is the lattice isomorphism theorem for $\varphi$. Every subgroup $\Lambda_{\mathrm{full}} \le \mathbb{Z}^k$ is free abelian of rank $\le k$, hence generated by $\le k$ elements of $\mathbb{Z}^k$; their $\varphi$-images form a $k$-tuple in $\mathrm{im}(\varphi)^k$ generating $G$, so there are at most $|\mathrm{im}(\varphi)|^k = \Delta^k$ subgroups $G$.
4. Each $b_j \in [-n, n]^k$ has squared Euclidean norm $\|b_j\|_2^2 \le k n^2$, and each $e_{i_t}$ has $\|e_{i_t}\|_2^2 = 1$. By Hadamard's inequality, $\Delta^2 = |\det M|^2 \le (k n^2)^r \le (k n^2)^k$ (since $k n^2 \ge 1$), so $1 \le \Delta \le \Delta^2 \le (k n^2)^k$. Each entry $H_{t, j}$ is $\pm 1$ times the determinant of a $(k - 1) \times (k - 1)$ submatrix of $M$ containing $r$ columns from $b_1, \dots, b_r$ (squared norm $\le k n^2$) and $k - r - 1$ columns from $\{e_{i_t}\}$ (squared norm $\le 1$), so $|H_{t, j}|^2 \le (k n^2)^r \le (k n^2)^k$, giving $|H_{t, j}| \le (k n^2)^k$. $\blacksquare$

---

## 3. Construction of the NFA $B$

First, for each state $q \in Q$, compute in time $O(n \cdot |\Delta| \cdot (2n + 1)^k)$ the set
$$\mathrm{Cyc}(q) := \{u \in [-n, n]^k \setminus \{0\} : \text{there is a cycle in } A \text{ from } q \text{ to } q \text{ of length } 1 \le \ell \le n \text{ and effect } u\}$$
by dynamic programming over $Q \times \{0, 1, \dots, n\} \times [-n, n]^k$ starting from $(q, 0, 0)$. Note that every non-zero-effect simple cycle in $A$ has length $\in [1, n]$ and effect in $\mathrm{Cyc}(q)$ for its start state $q$, and conversely every $u \in \mathrm{Cyc}(q)$ is realized by an actual nonempty cycle $\gamma_{q, u}$ at $q$ in $A$.

Call a pair $(D_0, p)$ **valid** if:
- $D_0 \subseteq [-n, n]^k \setminus \{0\}$ with $|D_0| \le k(k + 1)$,
- there exist $y_v \in \mathbb{N}$ ($v \in D_0$) such that $\sum_{v \in D_0} y_v v = 0$ (vacuously satisfied when $D_0 = \emptyset$), and
- $p : D_0 \to Q$ assigns to each $v \in D_0$ a state $p(v) \in Q$ with $v \in \mathrm{Cyc}(p(v))$.

For each valid pair $(D_0, p)$, apply Lemma 3 to get $W = \mathrm{span}_{\mathbb{Q}}(D_0)$ ($r = \dim W$), $M$, $\Delta$, $H \in \mathbb{Z}^{(k-r) \times k}$, and $\varphi : \mathbb{Z}^k \to (\mathbb{Z}/\Delta\mathbb{Z})^k$ with image $\mathcal{A} := \mathrm{im}(\varphi)$ ($|\mathcal{A}| = \Delta$). (When $r = 0$, $H = I_k$, $\Delta = 1$, $\mathcal{A} = \{0\}$; when $r = k$, $H$ has $0$ rows and $\mathbb{Z}^{k-r} = \{0\}$.) Let $\mathcal{G}$ be the set of all subgroups of $\mathcal{A}$, and define the counter bound:
$$h_{\max} := k (k n^2)^k, \qquad N_H := ((2n + 1)^k + 1) n h_{\max}, \qquad B_{\perp} := \bigl(n + 1 + (1 + N_H)^{k + 1}\bigr) n h_{\max}.$$

Define the component NFA $B_{D_0, p}$ with:
- **States:** tuples $(q, V, G, g, v_\perp)$ where $q \in Q$, $V \subseteq D_0$, $G \in \mathcal{G}$, $g$ is a coset in $\mathcal{A}/G$ (represented canonically by its lexicographically least element in $\mathcal{A}$), and $v_\perp \in [-B_\perp, B_\perp]^{k-r}$.
- **Initial state:** $(q_0, \emptyset, \{0\}, 0 + \{0\}, 0)$.
- **Final states:** $(q, D_0, G, 0 + G, 0)$ with $q \in Q_f$ and any $G \in \mathcal{G}$.
- **Transitions:**
  1. *(Simulate / drop a step of $A$)* For every $(q, a, d, q') \in \Delta$ and every state $(q, V, G, g, v_\perp)$ with $v_\perp + H d \in [-B_\perp, B_\perp]^{k-r}$, add both the $a$-transition and the $\varepsilon$-transition:
     $$(q, V, G, g, v_\perp) \xrightarrow{a,\ \varepsilon} (q', V, G, (g + \varphi(d)) + G, v_\perp + H d).$$
  2. *(Record anchor $v \in D_0$)* For every $v \in D_0$ and every state $(p(v), V, G, g, v_\perp)$ with $v \notin V$, add the $\varepsilon$-transition:
     $$(p(v), V, G, g, v_\perp) \xrightarrow{\varepsilon} (p(v), V \cup \{v\}, G, g, v_\perp).$$
  3. *(Record a $W$-cycle effect)* For every $u \in \mathrm{Cyc}(q)$ with $H u = 0$ and every state $(q, V, G, g, v_\perp)$, let $G' := G + \langle \varphi(u) \rangle \le \mathcal{A}$ and add the $\varepsilon$-transition:
     $$(q, V, G, g, v_\perp) \xrightarrow{\varepsilon} (q, V, G', g + G', v_\perp).$$
     *(Well-defined since $G \le G'$, so $g + G \subseteq g + G'$.)*

Finally, define $B$ to be the disjoint union of all $B_{D_0, p}$ over all valid pairs $(D_0, p)$, together with one fresh initial state $q_{\mathrm{start}}$ having an $\varepsilon$-transition to the initial state of each $B_{D_0, p}$.

---

## 4. Correctness: $L(B) = L(A)\downarrow$

### Soundness ($L(B) \subseteq L(A)\downarrow$)
Suppose $w \in L(B)$. Then $w$ is accepted by some component $B_{D_0, p}$ along a run $\sigma$ from $(q_0, \emptyset, \{0\}, 0, 0)$ to $(q_f, D_0, G_f, 0 + G_f, 0)$ with $q_f \in Q_f$.

Projecting $\sigma$ onto its type-1 transitions yields a valid walk $\rho_0$ of $A$ from $q_0$ to $q_f$ with $w \preceq \iota(\rho_0)$. By induction along $\sigma$, at every state $(q, V, G, g, v_\perp)$ reached after a prefix $\rho'_0$ of $\rho_0$, we have:
- $v_\perp = H e(\rho'_0)$;
- $G = \varphi(\mathrm{span}_{\mathbb{Z}}(U))$ where $U \subseteq W \cap [-n, n]^k$ is the set of effects $u$ recorded by type-3 transitions so far, each at a state $q_u$ visited by $\rho'_0$ with $u \in \mathrm{Cyc}(q_u)$;
- $g = \varphi(e(\rho'_0)) + G$;
- for every $v \in V$, $\rho'_0$ has visited $p(v)$ (with $v \in \mathrm{Cyc}(p(v))$).

At acceptance, $V = D_0$, $v_\perp = 0$, and $g = 0 + G_f$. Let $D' := D_0 \cup U_f \subseteq W \cap \mathbb{Z}^k$ (where $U_f$ is the final set of type-3 effects). Note that $\Lambda_0 = \mathrm{span}_{\mathbb{Z}}(b_1, \dots, b_r) \subseteq \mathrm{span}_{\mathbb{Z}}(D_0) \subseteq \mathrm{span}_{\mathbb{Z}}(D')$.
1. From $H e(\rho_0) = v_\perp = 0$ and Lemma 3(1), $e(\rho_0) \in W \cap \mathbb{Z}^k$.
2. From $\varphi(e(\rho_0)) \in G_f = \varphi(\mathrm{span}_{\mathbb{Z}}(U_f))$ and Lemma 3(2) ($\ker \varphi = \Lambda_{\mathrm{full}}^0 = \Lambda_0 \oplus M_0$), we get
   $$e(\rho_0) \in \Lambda_0 + M_0 + \mathrm{span}_{\mathbb{Z}}(U_f) \subseteq \mathrm{span}_{\mathbb{Z}}(D') + M_0.$$
   Write $e(\rho_0) = y + z$ with $y \in \mathrm{span}_{\mathbb{Z}}(D') \subseteq W$ and $z \in M_0$. Then $z = e(\rho_0) - y \in W \cap M_0 = \{0\}$ (Lemma 3(1)), so $e(\rho_0) = y \in \mathrm{span}_{\mathbb{Z}}(D')$, and hence $-e(\rho_0) \in \mathrm{span}_{\mathbb{Z}}(D')$.
3. By Lemma 2(3), $-e(\rho_0) \in \mathrm{cone}_{\mathbb{N}_0}(D')$, so there exist $m_u \in \mathbb{N}_0$ ($u \in D'$) with $\sum_{u \in D'} m_u u = -e(\rho_0)$.
4. For each $u \in D'$, pick a recorded visit of $\rho_0$ to a state $q_u$ with $u \in \mathrm{Cyc}(q_u)$ (namely $p(u)$ if $u \in D_0$, or the state where $u$ was triggered if $u \in U_f$), and splice $m_u$ copies of the cycle $\gamma_{q_u, u}$ into $\rho_0$ at that visit. This produces a valid walk $\rho$ of $A$ from $q_0$ to $q_f$ with effect $e(\rho_0) + \sum_{u \in D'} m_u u = 0$ and $w \preceq \iota(\rho_0) \preceq \iota(\rho)$. Hence $w \in L(A)\downarrow$.

### Completeness ($L(A)\downarrow \subseteq L(B)$)
Let $w \in L(A)\downarrow$, so there exists an accepting walk $\rho$ of $A$ from $q_0$ to $q_f \in Q_f$ with $e(\rho) = 0$ and $w \preceq \iota(\rho)$. (If $\rho$ is empty, $q_0 \in Q_f$ and $w = \varepsilon$, accepted immediately by $B_{\emptyset, \emptyset}$ in $0$ type-1 steps.)

Decompose $\rho$ by Lemma 1 into a simple path $\pi$ (length $\le n - 1$) and pairwise disjoint prime cycles, each given by an insertion tree with at most $n$ vertices per root-to-leaf path. Let $\mathcal{V}$ be the set of all vertices across all these insertion trees, and let $C(\rho) := \{e(\gamma(v)) : v \in \mathcal{V}\} \subseteq [-n, n]^k$ be the set of their simple-cycle effects.

Define $D \subseteq C(\rho)$ to be the union of all subsets of $C(\rho)$ admitting a strictly positive integer relation summing to $0$. Because summing two strictly positive relations yields a strictly positive relation on the union, $D$ is the **unique largest** subset of $C(\rho)$ admitting a strictly positive integer relation summing to $0$ (possibly $D = \emptyset$, or $D = \{0\}$). Set $W := \mathrm{span}_{\mathbb{Q}}(D)$ ($r = \dim W$).

By Lemma 2(1), pick $D_0 \subseteq D \setminus \{0\}$ with $|D_0| \le k(k + 1)$, $\mathrm{span}_{\mathbb{Q}}(D_0) = W$, and $\sum_{v \in D_0} y_v v = 0$ ($y_v \in \mathbb{N}$). For each $v \in D_0$, since $v \in C(\rho)$, choose a vertex $v^* \in \mathcal{V}$ with $e(\gamma(v^*)) = v$ and put $p(v) := \sigma(\gamma(v^*))$; since $\gamma(v^*)$ is a simple cycle (length $\in [1, n]$), $v \in \mathrm{Cyc}(p(v))$. Thus $(D_0, p)$ is a valid pair; fix the associated $M, \Delta, H, \varphi, \mathcal{A}$ from Lemma 3.

**Claim (Transverse bound along $\rho$).** For every prefix $\rho'$ of $\rho$, $\|H e(\rho')\|_\infty \le B_\perp$.

*Proof of Claim.* Let $O := C(\rho) \setminus D$. For each $u \in O$, let $m_u \in \mathbb{N}$ be the number of vertices $v \in \mathcal{V}$ with $e(\gamma(v)) = u$. Because every $u \in D$ lies in $W = \ker_{\mathbb{Q}}(H)$, projecting $0 = e(\rho) = e(\pi) + \sum_{u \in C(\rho)} m_u u$ by $H$ gives
$$\sum_{u \in O} m_u (H u) = -H e(\pi).$$
Let $A_H \in \mathbb{Z}^{(k-r) \times |O|}$ have columns $H u$ ($u \in O$), and let $b := -H e(\pi)$. (If $O = \emptyset$ or $r = k$, then $\sum_{u \in O} m_u = 0$ trivially, or $H$ has $0$ rows.) Observe that:
- For any $d \in \{-1, 0, 1\}^k$, $\|H d\|_\infty \le k \cdot \max_{t, j} |H_{t, j}| \le k (k n^2)^k = h_{\max}$ (Lemma 3(4)).
- Every simple cycle $\gamma(v)$ has length $\le n$ and $\pi$ has length $\le n - 1$, so $\|H e(\gamma(v))\|_\infty \le n h_{\max}$ and $\|b\|_\infty \le n h_{\max}$.
- Since $|O| \le (2n + 1)^k$, we have $\|(A_H \mid -b)\|_{1, \infty} \le (|O| + 1) n h_{\max} \le N_H$.

By Pottier's theorem (*ICALP 2016*, Theorem 9, p. 123:7) applied to the matrix $(A_H \mid -b)$ (which has $k - r$ rows, so $\mathrm{rank}(A_H \mid -b) \le k - r \le \mathrm{rank}(A_H) + 1 \le k + 1$): since $(m, 1) \in \mathbb{N}_0^{|O| + 1}$ satisfies $(A_H \mid -b)(m, 1) = 0$, expressing $(m, 1)$ as a sum of Hilbert-basis elements of $\ker_{\mathbb{N}_0}(A_H \mid -b)$ yields a unique summand $(y, 1)$ with last coordinate $1$ (and all other summands having last coordinate $0$). Thus $y \in \mathbb{N}_0^{|O|}$ satisfies $y \le m$, $A_H y = b$, and
$$\|y\|_1 \le \|(y, 1)\|_1 \le \bigl(1 + \|(A_H \mid -b)\|_{1, \infty}\bigr)^{\mathrm{rank}(A_H \mid -b)} \le (1 + N_H)^{k - r} \le (1 + N_H)^{k + 1}$$
(which also follows directly from the corollary stated beneath Theorem 9 in *ICALP 2016*, giving $\le (1 + N_H)^{\mathrm{rank}(A_H) + 1} \le (1 + N_H)^{k + 1}$).

We claim $y = m$. Suppose for contradiction that $z := m - y \in \mathbb{N}_0^{|O|} \setminus \{0\}$. Then $A_H z = 0$, so $w_z := \sum_{u \in O} z_u u \in \ker_{\mathbb{Q}}(H) \cap \mathbb{Z}^k = W \cap \mathbb{Z}^k$. By Lemma 2(2), there exists $c \in \mathbb{N}$ such that $-c w_z = \sum_{v \in D_0} a_v v$ for some $a_v \in \mathbb{N}_0$. Adding $\sum_{v \in D} x_v v = 0$ (the strictly positive relation on $D$) to $\sum_{u \in O} (c z_u) u + \sum_{v \in D_0} a_v v = 0$ produces a strictly positive integer relation summing to $0$ on $D \cup \{u \in O : z_u > 0\}$, which strictly contains $D$ (since $z \neq 0$) — contradicting the maximality of $D$! Therefore $m = y$, and hence
$$\sum_{u \in O} m_u \le (1 + N_H)^{k + 1}.$$
Now consider any prefix $\rho'$ of $\rho$. By the walk prefix invariant (Lemma 1), the edges of $\rho'$ partition into:
1. a prefix of $\pi$ (length $\le n - 1$), contributing $\le n h_{\max}$ to $\|H e(\rho')\|_\infty$;
2. completely finished vertices $v \in \mathcal{V}$ with $e(\gamma(v)) \in D$, each contributing $H e(\gamma(v)) = 0$;
3. at most $n$ currently active vertices $v \in \mathcal{V}$ with $e(\gamma(v)) \in D$, each traversed for a proper prefix of length $< n$, contributing $\le n \cdot n h_{\max}$ in total;
4. all (finished or active) vertices $v \in \mathcal{V}$ with $e(\gamma(v)) \in O$, at most $\sum_{u \in O} m_u \le (1 + N_H)^{k + 1}$ in total, each contributing $\le n h_{\max}$.

By the triangle inequality, $\|H e(\rho')\|_\infty \le (1 + n + (1 + N_H)^{k + 1}) n h_{\max} = B_\perp$. *(Claim proved.)*

Finally, we simulate $\rho$ in $B_{D_0, p}$:
- Execute type-1 transitions following $\rho$ (choosing the letter label on positions matching $w$ and $\varepsilon$ on all other positions). By the Claim, every prefix satisfies $v_\perp = H e(\rho') \in [-B_\perp, B_\perp]^{k-r}$, so all transitions exist.
- At the visit of $\rho$ to $p(v) = \sigma(\gamma(v^*))$ for each $v \in D_0$, execute the type-2 $\varepsilon$-transition adding $v$ to $V$. (No type-3 transitions are even required for completeness when $e(\rho) = 0$!)
- At the end of $\rho$: the state is $q_f \in Q_f$, $V = D_0$, $v_\perp = H e(\rho) = 0$, and $g = \varphi(e(\rho)) + \{0\} = 0 + \{0\}$. Thus $B_{D_0, p}$ (and hence $B$) accepts $w$. $\blacksquare$

*(Note: when $r = 0$, $D_0 = \emptyset$ and $v_\perp$ tracks the full counter in $[-B_\perp, B_\perp]^k$; when $r = k$, $H$ is empty, $v_\perp$ is vacuous, and $g$ tracks $e(\rho') \bmod \Lambda_{\mathrm{full}}$.)*

---

## 5. Size and Construction Time (Fixed $k \ge 1$)

Every factor in $|B| = 1 + \sum_{(D_0, p)} |Q_{D_0, p}|$ is polynomial in $n$ for fixed $k$:
- **Number of valid pairs $(D_0, p)$:** $\le \sum_{s=0}^{k(k+1)} \bigl(n (2n + 1)^k\bigr)^s \le \bigl(1 + n (2n + 1)^k\bigr)^{k(k+1)} = O\bigl(n^{k^3 + 2k^2 + k}\bigr)$.
- **Bound $B_\perp$:** $h_{\max} = k (k n^2)^k = O(n^{2k})$, $N_H = ((2n+1)^k + 1) n h_{\max} = O(n^{3k + 1})$, so
  $$B_\perp = \bigl(n + 1 + (1 + N_H)^{k + 1}\bigr) n h_{\max} = O\bigl(n^{(3k+1)(k+1) + 2k + 1}\bigr) = O\bigl(n^{3k^2 + 6k + 2}\bigr).$$
- **Per-component state count $|Q_{D_0, p}|$:**
  - $|Q| = n$;
  - $|2^{D_0}| \le 2^{k(k+1)} = O(1)$;
  - $|\mathcal{G}| \le \Delta^k \le (k n^2)^{k^2} = O(n^{2k^2})$ (Lemma 3(3),(4));
  - $|\mathcal{A}/G| \le |\mathcal{A}| = \Delta \le (k n^2)^k = O(n^{2k})$;
  - $|[-B_\perp, B_\perp]^{k-r}| \le (2 B_\perp + 1)^k = O\bigl(n^{3k^3 + 6k^2 + 2k}\bigr)$.
- **Total NFA size:**
  $$|B| \le 1 + \bigl(1 + n(2n+1)^k\bigr)^{k(k+1)} \cdot n \cdot 2^{k(k+1)} \cdot (kn^2)^{k^2+k} \cdot (2 B_\perp + 1)^k = n^{O(k^3)}.$$
  *(In particular, for $k = 1$, tracking only $(q, d, c \bmod d, \mathrm{vis}_+, \mathrm{vis}_-)$ where $d = \gcd$ of visited nonzero cycle effects gives an even tighter $O(n^3)$-state NFA in the $r = 1$ branch.)*

**Polynomial-time constructibility (fixed $k$):**
1. Computing $\mathrm{Cyc}(q)$ for all $q \in Q$ takes $O(n^2 |\Delta| (2n + 1)^k) = \mathrm{poly}(n, |\Delta|)$ time.
2. Enumerating all candidate $(D_0, p)$ with $|D_0| \le k(k+1)$ takes $\mathrm{poly}(n)$ time; for each $D_0$, testing $\exists y \in \mathbb{N}^{|D_0|}: \sum_{v \in D_0} y_v v = 0$ is solvable in polynomial time by linear programming over $\mathbb{Q}$: writing $y_v = 1 + y'_v$ ($y'_v \ge 0$), test rational feasibility of $V_0 y' = -V_0 \mathbf{1}$ with $y' \in \mathbb{Q}_{\ge 0}^{|D_0|}$; because $V_0 y = 0$ is homogeneous, clearing denominators on $y = \mathbf{1} + y' \in \mathbb{Q}_{>0}^{|D_0|}$ yields an integer solution $y \in \mathbb{N}^{|D_0|}$ (and Pottier's Theorem 9 independently gives a polynomial integer search bound for fixed $k$).
3. Computing $M$, $\det M$, $\mathrm{adj}(M)$, and $H$ takes fixed-dimension $k \times k$ exact arithmetic (polynomial in $\log n$).
4. Computing $\mathcal{A} = \mathrm{im}(\varphi)$ takes $O(\Delta \cdot k^2)$ time (BFS from $0$ adding $\varphi(e_1), \dots, \varphi(e_k)$ mod $\Delta$). Enumerating $\mathcal{G}$ takes time $O(k \Delta^{k+2}) = \mathrm{poly}(n)$ by closing all $k$-tuples in $\mathcal{A}^k$ under addition and deduplicating.
5. Emitting all states and transitions of each $B_{D_0, p}$ takes time polynomial in $|Q_{D_0, p}|, |\Delta|, (2n + 1)^k$, and $|X|$ — overall $\mathrm{poly}(n, |\Delta|)$ for every fixed $k$.
6. If $\varepsilon$-free transitions are desired, compute $\varepsilon$-closures in $O(|B|^3 |X|)$ time without increasing $|B|$. $\blacksquare$
