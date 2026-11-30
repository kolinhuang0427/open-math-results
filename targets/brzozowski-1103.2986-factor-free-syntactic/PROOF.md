# Complete Proof of Brzozowski–Li–Ye Conjecture 2 (Factor-Free Regular Languages, All $n \ge 5$) and Uniqueness of $\mathcal{W}_{\mathrm{ff}}(n)$

*(Settling Janusz A. Brzozowski, Baiyu Li, and Yuli Ye, `"Syntactic complexity of prefix-, suffix-, bifix-, and factor-free regular languages"`, `arXiv:1103.2986v2`, `BLY_arXiv_r.tex` Section 6, Conjecture 2 `con:ff`, ll. 1045–1047; *Theoretical Computer Science* **449** (2012), 37–53.)*

---

## 1. Main Theorems

**Theorem 1 (Complete Affirmative Settlement of Conjecture 2 for All $n \ge 5$).**
*For every factor-free regular language $L$ with quotient complexity $\kappa(L) = n \ge 5$, its syntactic complexity satisfies*
$$\sigma(L) \le \mathfrak{w}_{\mathrm{ff}}(n) := (n-1)^{n-3} + (n-3)2^{n-3} + 1,$$
*and this bound is tight for every $n \ge 5$.*

**Theorem 2 (Strict Uniqueness of the Extremal Transition Semigroup $\mathcal{W}_{\mathrm{ff}}(n)$ for All $n \ge 5$).**
*For every $n \ge 5$, up to permuting the middle states $Q_M = \{1, \dots, n-3\}$ of the minimal quotient DFA $\mathcal{D}_n = (Q, \Sigma, \delta, 0, \{n-2\})$ with dead state $n-1$, $\mathcal{W}_{\mathrm{ff}}(n)$ is the unique subsemigroup of $\mathcal{B}_{\mathrm{ff}}(n)$ of cardinality $\ge \mathfrak{w}_{\mathrm{ff}}(n)$.*

*(For $2 \le n \le 4$, Brzozowski–Li–Ye proved $\mathcal{B}_{\mathrm{ff}}(n) = \mathcal{W}_{\mathrm{ff}}(n)$ is already a semigroup of sizes $1, 2, 6$, which is tight and trivially unique.)*

---

## 2. Preliminaries, Indexing, and Structural Lemmas

Following Szykuła–Wittnebel (`arXiv:1604.06936`), we label the $n$ states of the minimal quotient DFA $\mathcal{D}_n = (Q, \Sigma, \delta, 0, \{n-2\})$ of a factor-free regular language $L$ by $Q := \{0, 1, \dots, n-1\}$ (via the shift $q_{\mathrm{here}} = q_{\mathrm{BLY}} - 1$):
- $0$ is the initial state ($L$), $n-2$ is the unique accepting state ($\{\varepsilon\}$), $n-1$ is the empty/dead state ($\emptyset$), and $Q_M := \{1, \dots, n-3\}$ (`|Q_M| = n-3`).
- Transformations act on the right: $q(st) = (qs)t$.
- In the underlying digraph $(Q, \{(q, qt) \mid q \in Q\})$ of $t \in \mathcal{T}_n$, $\mathrm{indeg}_t(q) := |\{x \in Q \mid xt = q\}|$; a *fixed point* satisfies $qt = q$; a *cycle* is a directed cycle of length $\ge 2$; the *orbit* of $q$ is its weakly connected component $\{x \in Q \mid \exists i, j \ge 0,\; xt^i = qt^j\}$; and if $q$ is not in a cycle, its *tree* is $\{x \in Q \mid \exists i \ge 0,\; xt^i = q\}$.

Every factor-free language is bifix-free. In 0-indexed states, the bifix-free and factor-free transformation sets (`BLY_arXiv_r.tex` ll. 940–941) are:
$$\mathcal{B}_{\mathrm{bf}}(n) := \bigl\{ t \in \mathcal{T}_n \;\big|\; 0 \notin Qt,\; (n-2)t = (n-1)t = n-1,\; \forall j \ge 1,\; \bigl(0t^j = n-1 \;\vee\; \forall q \in Q \setminus \{0, n-1\},\; 0t^j \neq qt^j\bigr) \bigr\},$$
$$\mathcal{B}_{\mathrm{ff}}(n) := \bigl\{ t \in \mathcal{B}_{\mathrm{bf}}(n) \;\big|\; \forall j \ge 1,\; \bigl(0t^j = n-2 \implies \forall i \in Q_M,\; it^j = n-1\bigr) \bigr\}.$$
By Brzozowski–Li–Ye Proposition 9 (`prop:ff`), the transition semigroup $T := T(\mathcal{D}_n)$ of any minimal $n$-state DFA of a factor-free regular language satisfies $T \subseteq \mathcal{B}_{\mathrm{ff}}(n) \subseteq \mathcal{B}_{\mathrm{bf}}(n)$.

An unordered pair $\{p_1, p_2\} \subseteq Q_M$ ($p_1 \neq p_2$) is *colliding* in $T$ if there exist $u \in T$ and $r \in Q_M$ with $0u = p_1$ and $ru = p_2$. A transformation $v \in \mathcal{T}_n$ *focuses* $\{p_1, p_2\}$ to $w \in Q_M \cup \{n-2\}$ if $p_1 v = p_2 v = w$. No $v \in T$ can focus a colliding pair $\{p_1, p_2\}$ of $T$, since then $0(uv) = r(uv) = w \neq n-1$, contradicting $uv \in T \subseteq \mathcal{B}_{\mathrm{bf}}(n)$.

Define $\mathcal{W}_{\mathrm{bf}}(n) := \mathcal{U}_n^1 \cup \mathcal{T}_n^{(2)} \cup \mathcal{U}_n^3 \subseteq \mathcal{B}_{\mathrm{bf}}(n)$ and $\mathcal{W}_{\mathrm{ff}}(n) := \mathcal{U}_n^1 \cup \{t_0\} \cup \mathcal{U}_n^3 \subseteq \mathcal{B}_{\mathrm{ff}}(n)$, where:
- $\mathcal{U}_n^1$ (*Type 1*): $0t = n-1$, $(n-2)t = (n-1)t = n-1$, $Q_M t \subseteq Q \setminus \{0\}$ (`|\mathcal{U}_n^1| = (n-1)^{n-3}`);
- $\mathcal{T}_n^{(2)}$ (*Type 2*): $0t = n-2$, $(n-2)t = (n-1)t = n-1$, $Q_M t \subseteq Q \setminus \{0, n-2\}$ (`|\mathcal{T}_n^{(2)}| = (n-2)^{n-3}`); and $t_0 \in \mathcal{T}_n^{(2)}$ is the unique transformation with $0t_0 = n-2$ and $qt_0 = n-1$ for all $q \neq 0$;
- $\mathcal{U}_n^3$ (*Type 3*): $0t \in Q_M$, $(n-2)t = (n-1)t = n-1$, $Q_M t \subseteq \{n-2, n-1\}$ (`|\mathcal{U}_n^3| = (n-3)2^{n-3}`).

Hence $|\mathcal{W}_{\mathrm{ff}}(n)| = (n-1)^{n-3} + (n-3)2^{n-3} + 1 = \mathfrak{w}_{\mathrm{ff}}(n)$. By Brzozowski–Li–Ye Proposition `prop:Uncard` and Theorem `thm:ffaut`, $\mathcal{W}_{\mathrm{ff}}(n)$ is a subsemigroup of $\mathcal{B}_{\mathrm{ff}}(n)$ realized as the transition semigroup of the minimal factor-free $n$-state DFA $\mathcal{A}_n$ for every $n \ge 5$, establishing tightness in Theorem 1.

---

**Lemma 1 (Exact Intersection and Supercase Partition).**
*For all $n \ge 5$, $\mathcal{W}_{\mathrm{bf}}(n) \cap \mathcal{B}_{\mathrm{ff}}(n) = \mathcal{W}_{\mathrm{ff}}(n)$. Furthermore, every $t \in \mathcal{B}_{\mathrm{ff}}(n)$ belongs to exactly one of:*
- **Supercase 1:** $t \in \mathcal{W}_{\mathrm{ff}}(n)$ (equivalently $t \in \mathcal{W}_{\mathrm{bf}}(n)$);
- **Supercase 2:** $t \notin \mathcal{W}_{\mathrm{ff}}(n)$ and $pt^{k+1} = n-1$, where $p := 0t \in Q_M$ and $k \ge 0$ is the maximal integer with $pt^k \in Q_M$;
- **Supercase 3:** $t \notin \mathcal{W}_{\mathrm{ff}}(n)$ and $pt^{k+1} = n-2$, with $p := 0t \in Q_M$ and $k \ge 0$ maximal with $pt^k \in Q_M$.

*Proof.* Clearly $\mathcal{W}_{\mathrm{ff}}(n) \subseteq \mathcal{W}_{\mathrm{bf}}(n) \cap \mathcal{B}_{\mathrm{ff}}(n)$. Conversely, if $t \in \mathcal{W}_{\mathrm{bf}}(n) \cap \mathcal{B}_{\mathrm{ff}}(n)$ has $0t \neq n-2$, then $t \in \mathcal{U}_n^1 \cup \mathcal{U}_n^3 \subseteq \mathcal{W}_{\mathrm{ff}}(n)$; if $0t = n-2$, the condition of $\mathcal{B}_{\mathrm{ff}}(n)$ at $j = 1$ forces $it = n-1$ for all $i \in Q_M$, so $t = t_0 \in \mathcal{W}_{\mathrm{ff}}(n)$. For any $t \in \mathcal{B}_{\mathrm{ff}}(n) \setminus \mathcal{W}_{\mathrm{ff}}(n)$, $p = 0t$ cannot be $n-1$ (else $t \in \mathcal{U}_n^1$) or $n-2$ (else $t = t_0$), so $p \in Q_M$. If $0t^a = 0t^b \in Q_M$ for some $1 \le a < b$, then $q := 0t^{b-a} \in Q_M$ satisfies $qt^a = 0t^b = 0t^a \in Q_M$, contradicting $t \in \mathcal{B}_{\mathrm{bf}}(n)$ (`j = a`). Hence by pigeonhole on $Q_M$, $pt^k$ must reach $\{n-2, n-1\}$ for some minimal $k+1 \ge 1$. $\square$

---

**Lemma 2 (Orbit Isolation Lemma — Szykuła–Wittnebel).**
*Let $t, \hat{t} \in T \subseteq \mathcal{B}_{\mathrm{bf}}(n)$ and $s \in \mathcal{U}_n^1$ (in particular $(n-2)s = (n-1)s = n-1$) satisfy:*
1. *All $q \in Q_M$ with $qs \neq qt$ lie in $C$, where $C$ is an orbit or a tree in $s$;*
2. *All $q \in Q_M$ with $qs \neq q\hat{t}$ lie in $\hat{C}$, where $\hat{C}$ is an orbit or a tree in $s$;*
3. *For some $i, j \ge 0$, $s^i t^j$ focuses a colliding pair $\{p_1, p_2\} \subseteq C$ of $T$.*
*Then either $C \subseteq \hat{C}$ or $\hat{C} \subseteq C$. In particular, if $C$ and $\hat{C}$ are both orbits in $s$, or both trees of states mapped by $s$ to $n-1$, then $C = \hat{C}$.*

*Proof.* Every $q \in (Q_M \cup \{n-2, n-1\}) \setminus \hat{C}$ has $qs = q\hat{t}$, and necessarily $qs \in (Q_M \cup \{n-2, n-1\}) \setminus \hat{C}$ (for if $qs \in \hat{C}$, then $q \in \hat{C}$ since $\hat{C}$ is an orbit or tree). By induction, for every $q \notin \hat{C} \cup \{0\}$, $q s^i = q \hat{t}^i \notin \hat{C} \cup \{0\}$. If $C \cap \hat{C} = \emptyset$, then $p_1, p_2 \notin \hat{C} \cup \{0\}$, so $p_1 \hat{t}^i t^j = p_1 s^i t^j = p_2 s^i t^j = p_2 \hat{t}^i t^j \in Q_M \cup \{n-2\}$ (if $s^i t^j$ maps both to $w \in Q_M \cup \{n-2\}$, $\hat{t}^i t^j \in T$ focuses $\{p_1, p_2\}$, impossible). Thus $C \cap \hat{C} \neq \emptyset$; since two orbits or trees in $s$ are either disjoint or nested, $C \subseteq \hat{C}$ or $\hat{C} \subseteq C$. If both are orbits (connected components), they must coincide; if both are trees of states mapped to $n-1$ (neither root lies strictly inside the other's tree without sharing the root), they coincide. $\square$

---

**Lemma 3 (Collapse of Supercase 3 in $\mathcal{B}_{\mathrm{ff}}(n)$).**
*Let $t \in \mathcal{B}_{\mathrm{ff}}(n)$ fall in Supercase 3, so $p = 0t \in Q_M$, $p, pt, \dots, pt^k \in Q_M$, and $pt^{k+1} = n-2$ ($k \ge 0$). Then:*
1. *For every $q \in Q_M$, $qt^{k+2} = n-1$. Consequently, $t$ has **zero cycles** and **zero fixed points** in $Q_M$, and $p, pt, \dots, pt^k$ are pairwise distinct.*
2. *$t$ falls into exactly one of the following three exhaustive cases:*
   - **Case 3.5:** $k \ge 1$.
   - **Case 3.2.2:** $k = 0$ and $\mathrm{indeg}_t(z) \ge 2$, where $x_0 := \min\{q \in Q_M \mid qt \in Q_M\}$ and $z := x_0 t$.
   - **Case 3.2.3:** $k = 0$ and $\mathrm{indeg}_t(z) = 1$, with $x_0, z$ as above.
   *In Cases 3.2.2 and 3.2.3: $pt = n-2$, $zt = n-1$, $\mathrm{indeg}_t(x_0) = 0$, and $p, x_0, z \in Q_M$ are pairwise distinct. In Case 3.2.2, setting $y := \min\{q \in Q_M \setminus \{x_0\} \mid qt = z\}$, we also have $y \in Q_M \setminus \{p, x_0, z\}$, $x_0 < y$, and $\mathrm{indeg}_t(y) = 0$.*

*Proof.* (1) $0t^{k+2} = pt^{k+1} = n-2$, so by $\mathcal{B}_{\mathrm{ff}}(n)$ ($j = k+2$), $qt^{k+2} = n-1$ for all $q \in Q_M$, ruling out cycles and fixed points in $Q_M$ and forcing $p, \dots, pt^k$ distinct.
(2) When $k = 0$, $pt = n-2$ and $qt^2 = n-1$ for all $q \in Q_M$. Since $t \notin \mathcal{U}_n^3$, $\{q \in Q_M \mid qt \in Q_M\} \neq \emptyset$, so $x_0$ and $z = x_0 t \in Q_M$ exist, with $zt = x_0 t^2 = n-1$ (hence $z \neq p, x_0$). Any $w \in Q$ with $wt = x_0$ would lie in $Q_M$ (as $0t = p \neq x_0$ and $(n-2)t = (n-1)t = n-1$) and satisfy $wt^2 = z \neq n-1$, impossible; so $\mathrm{indeg}_t(x_0) = 0$. If $\mathrm{indeg}_t(z) \ge 2$, every preimage of $z$ in $Q$ lies in $Q_M \setminus \{p\}$, so $y \in Q_M \setminus \{p, x_0, z\}$ exists with $x_0 < y$ (by minimality of $x_0$) and $\mathrm{indeg}_t(y) = 0$ (again $wt^2 = z \neq n-1$). $\square$

---

## 3. Complete Self-Contained Proof of Theorems 1 and 2 for All $n \ge 8$

Fix $n \ge 8$ and any subsemigroup $T \subseteq \mathcal{B}_{\mathrm{ff}}(n)$ (e.g., $T = T(\mathcal{D}_n)$). We construct $\varphi : T \to \mathcal{W}_{\mathrm{ff}}(n)$ and prove it is injective on $T$. Throughout, for any two compared elements $t, \hat{t} \in T$, $\hat{p} := 0\hat{t}$, $\hat{k}$, $\hat{x}$, etc. denote the parameters of $\hat{t}$.

### 3.1. Definition of $\varphi$

- **Supercase 1 ($t \in \mathcal{W}_{\mathrm{ff}}(n)$):** $\varphi(t) := t$.
- **Supercase 2 ($t \notin \mathcal{W}_{\mathrm{ff}}(n)$, $pt^{k+1} = n-1$):** Define $s = \varphi(t) \in \mathcal{U}_n^1 \subseteq \mathcal{W}_{\mathrm{ff}}(n)$ by $0s := n-1$ and the first applicable case below (following Szykuła–Wittnebel `arXiv:1604.06936`):
  - **Case 2.1 ($t$ has a cycle):** Let $r := \min\{q \in Q_M \mid q \text{ lies in a cycle of } t\}$ and let $z$ be the cycle state with $zt = r$. Set $ps := r$, $(pt^i)s := pt^{i-1}$ ($1 \le i \le k$), and $qs := qt$ elsewhere.
  - **Case 2.2 ($t$ has no cycles and $k \ge 1$):** Set $ps := p$, $(pt^i)s := pt^{i-1}$ ($1 \le i \le k$), and $qs := qt$ elsewhere.
  - **Case 2.3 (Not in 2.1–2.2, and $\ge 2$ fixed points of in-degree 1 in $Q_M$):** Let $f_1 < f_2$ be the two smallest fixed points in $Q_M$ with $\mathrm{indeg}_t(f_1) = \mathrm{indeg}_t(f_2) = 1$. Set $f_1 s := f_2$, $f_2 s := f_1$, $ps := f_2$, and $qs := qt$ elsewhere.
  - **Case 2.4 (Not in 2.1–2.3, and $\exists x \in Q_M$ with $\mathrm{indeg}_t(x) = 0$ and $xt \notin \{x, n-2, n-1\}$):** Among all such $x$, choose one maximizing $\ell \ge 1$ such that $xt^\ell \notin \{xt^{\ell-1}, n-2, n-1\}$, breaking ties by smallest $x$. Note $xt^{\ell+1} \in \{xt^\ell, n-2, n-1\}$. (Note: here $k=0$, so $pt = n-1$.)
    - **Subcase 2.4.1 ($\ell \ge 2$ and $xt^{\ell+1} = n-1$):** $ps := xt^\ell$, $qs := qt$ elsewhere.
    - **Subcase 2.4.2 ($\ell = 1$, $xt^2 = n-1$, $\mathrm{indeg}_t(xt) \ge 2$):** Let $y := \min\{q \in Q \setminus \{x\} \mid qt = xt\}$ (so $y \in Q_M \setminus \{p\}$, $x < y$, $\mathrm{indeg}_t(y) = 0$). Set $ps := y$, $(xt)s := x$, $xs := y$, $qs := qt$ elsewhere.
    - **Subcase 2.4.3 ($\ell = 1$, $xt^2 = n-1$, $\mathrm{indeg}_t(xt) = 1$):** Set $ps := x$, $(xt)s := x$, and $xs := n-2$ if $p < xt$ **(i)** or $xs := n-1$ if $p > xt$ **(ii)**; $qs := qt$ elsewhere.
    - **Subcase 2.4.4 ($xt^{\ell+1} = n-2$):** Set $ps := n-2$, $qs := qt$ elsewhere.
    - **Subcase 2.4.5 ($xt^{\ell+1} = xt^\ell$):** Set $ps := xt^\ell$, $qs := qt$ elsewhere.
  - **Case 2.5 (Remaining transformations in Supercase 2):** Here $k = 0$, there are no cycles and no $x \in Q_M$ with $xt \notin \{x, n-2, n-1\}$, and there is a unique fixed point $f \in Q_M$ (otherwise $t \in \mathcal{U}_n^3 \subseteq \mathcal{W}_{\mathrm{ff}}(n)$). All $q \in Q_M \setminus \{p, f\}$ map to $\{n-2, n-1\}$ and have $\mathrm{indeg}_t(q) = 0$. Since $n \ge 8$, $|Q_M \setminus \{p, f\}| = n - 5 \ge 3$.
    - **Subcase 2.5.1 ($\ge 2$ states $r_1 < \dots < r_u$ in $Q_M \setminus \{p, f\}$ with $r_i t = n-1$):** Set $ps := f$, $r_i s := r_{i+1}$ ($1 \le i < u$), $r_u s := r_1$, $qs := qt$ elsewhere.
    - **Subcase 2.5.2 ($u \le 1$, hence $v \ge 2$ states $q_1 < \dots < q_v$ in $Q_M \setminus \{p, f\}$ with $q_i t = n-2$):** Set $ps := f$, $q_i s := q_{i-1}$ ($2 \le i \le v$), $q_1 s := q_v$, $qs := qt$ elsewhere.
- **Supercase 3 ($t \notin \mathcal{W}_{\mathrm{ff}}(n)$, $pt^{k+1} = n-2$):** Set $0s := n-1$ and:
  - **Case 3.5 ($k \ge 1$):** $ps := n-2$, $(pt^i)s := pt^{i-1}$ ($1 \le i \le k$), $qs := qt$ elsewhere.
  - **Case 3.2.2 ($k = 0$, $\mathrm{indeg}_t(z) \ge 2$):** $x_0 s := z$, $zs := y$, $ys := x_0$, $ps := y$, $qs := qt$ elsewhere.
  - **Case 3.2.3 ($k = 0$, $\mathrm{indeg}_t(z) = 1$):** $ps := x_0$, $zs := x_0$, $x_0 s := z$, $qs := qt$ elsewhere.

Every $s = \varphi(t)$ in Supercase 2 or Supercase 3 satisfies $0s = (n-2)s = (n-1)s = n-1$ and $Q_M s \subseteq Q \setminus \{0\}$, so $\varphi(T) \subseteq \mathcal{W}_{\mathrm{ff}}(n)$.

---

### 3.2. Self-Contained Verification of Supercase 1 and Supercase 2 (All 10 Subcases)

We verify (1) disjointness of each Supercase 2 subcase from Supercase 1 (`s not in T`), (2) pairwise disjointness among the 10 subcases (`external injectivity`), and (3) `internal injectivity` on $T$:

First, check **Supercase 2 vs. Supercase 1** (in each of the 10 subcases, $s$ or $st$ focuses a colliding pair of $T$ whose states lie in the changed orbit/tree $C$ of $s$):
- `2.1`: Let $z' \in Q_M$ be the cycle predecessor of $z$ in $t$ ($z't = z$, which exists since $z$ lies in a cycle of length $\ge 2$), so $z \notin \{p, \dots, pt^k\}$ and $zs = zt = r = ps$. Since $0t = p$ and $z't = z$, $\{p, z\}$ is colliding in $T$ and focused by $s$ to $r \in Q_M$.
- `2.2`: $\{p, pt\}$ is colliding (by $t$: $0t=p, pt=pt$) and focused by $s$ to $p \in Q_M$.
- `2.3`: $\{p, f_1\}$ is colliding (by $t$: $0t=p, f_1 t = f_1$) and focused by $s$ to $f_2 \in Q_M$ (since $ps = f_1 s = f_2$).
- `2.4.1`: Since $\ell \ge 2$, $xt^{\ell-2} \in Q_M$ satisfies $(xt^{\ell-2})t = xt^{\ell-1}$; hence $\{p, xt^{\ell-1}\}$ is colliding (by $t$: $0t=p,\; (xt^{\ell-2})t = xt^{\ell-1}$) and focused by $s$ to $xt^\ell \in Q_M$.
- `2.4.2`: Since $0t = p$ and $yt = xt \in Q_M$, $\{p, xt\}$ is colliding in $T$, and $p(st) = yt = xt = (xt)(st)$, so $st$ focuses $\{p, xt\}$ to $xt \in Q_M$ (all states in $C = \mathrm{orbit}_s(x, y, xt)$).
- `2.4.3`: $\{p, xt\}$ is colliding (by $t$: $0t=p, xt=xt$) and focused by $s$ to $x \in Q_M$.
- `2.4.4`: $\{p, xt^\ell\}$ is colliding (by $t$: $0t=p, (xt^{\ell-1})t = xt^\ell$) and focused by $s$ to $n-2$.
- `2.4.5`: $\{p, xt^\ell\}$ is colliding (by $t$: $0t=p, (xt^\ell)t = xt^\ell$) and focused by $s$ to $xt^\ell \in Q_M$.
- `2.5.1` & `2.5.2`: $\{p, f\}$ is colliding (by $t$: $0t=p, ft=f$) and focused by $s$ to $f \in Q_M$.

Hence in every one of the 10 subcases, $s \notin T$ (disjoint from Supercase 1), and Lemma 2 applies directly to Cases `2.1`–`2.4.5` (whose changed states in $Q_M$ each lie in a single orbit or tree of $s$).

Now verify **external and internal injectivity across Cases `2.1`–`2.5.2`** (each compared against earlier subcases and itself; assume $t$ in the current subcase and $\hat{t}$ in the compared subcase both yield $s$):
1. **`2.1`:** $C = \mathrm{orbit}_s(r)$ has a cycle with smallest state $r = \min\{\text{states in cycles of } s\}$ and unique cycle predecessor $z$ ($zs = r$, $z$ in the cycle), determining $\hat{r} = r$ and $\hat{z} = z$. Moreover, $\{p, z\}$ is the **unique** colliding pair **containing $z$** (with the other vertex outside the cycle of $r$) focused by $s$ to $r$: any $w \in Q_M \setminus \{p, z\}$ with $ws = r$ cannot lie in $\{p, \dots, pt^k\}$ (since $(pt^i)s = pt^{i-1}$ reaches $n-1$ in $t$, whereas $r$ lies in a cycle), so $wt = ws = r = zt$ prevents $\{w, z\}$ from colliding in $T$; hence $\hat{p} = p$. Because $0t = p$, $|\{q \in Q_M \mid qt = p\}| = 0$ (by $\mathcal{B}_{\mathrm{bf}}(n)$ at $j=1$), so $\mathrm{indeg}_s(p) = 0 \iff k = 0 = \hat{k}$ (giving $pt = n-1 = \hat{p}\hat{t}$), while when $k \ge 1$ we have $\mathrm{indeg}_s(p) = 1$ and $pt = p\hat{t}$ is the unique preimage of $p$ in $s$. Inductively for $1 \le i < k$: $pt^{i+1}$ is the unique $q$ colliding with $pt^{i-1}$ and mapped by $s$ to $pt^i$ (if $q \neq pt^{i+1}$, then $qt = qs = pt^i$, so $t$ focuses the colliding pair $\{q, pt^{i-1}\}$ witnessed by $t^i$, impossible). For $i = k$, no $q$ colliding with $pt^{k-1}$ maps to $pt^k$ in $s$, so $\hat{k} = k$ and $pt^{k+1} = n-1 = \hat{p}\hat{t}^{k+1}$. Hence $\hat{t} = t$.
2. **`2.2`:** $s$ has no cycles (distinguishing from `2.1`), and $C = \mathrm{orbit}_s(p)$ is a fixed point $p$ with $\mathrm{indeg}_s(p) = 2$ (from $p, pt$). By Lemma 2, $\hat{C} = C$, so $\hat{p} = p$, $p\hat{t} = pt$, and the same colliding-pair induction on $1 \le i \le k$ gives $\hat{t} = t$.
3. **`2.3`:** $s$ has unique cycle $(f_1, f_2)$ of length 2 ($f_1 < f_2$, $\mathrm{indeg}_s(f_1) = 1$, $\mathrm{indeg}_s(f_2) = 2$, $ps = f_2$), distinguishing from `2.2` (no cycles) and `2.1` (if $\hat{t} \in 2.1$ yielded $s$, then $(f_1, f_2)$ would be a cycle of $\hat{t}$ and $\hat{p} \notin \{f_1, f_2\}$ would map under $s$ to $\min\{f_1, f_2\} = f_1$, contradicting $\mathrm{indeg}_s(f_1) = 1$). Internally, $\hat{f}_1 = f_1$ and $\hat{f}_2 = f_2$ (by in-degree), so the preimages of $f_2$ outside $f_2$ in $s$ satisfy $\{p, f_1\} = \{\hat{p}, f_1\} \implies \hat{p} = p$ and $\hat{t} = t$.
4. **`2.4.1`:** $s$ has no cycles (`!= 2.1, 2.3`), and $C = \mathrm{tree}_s(n-1)$ (`!= 2.2` by Lemma 2). Internally, $p$ is the unique changed state in $Q_M$, so every focused colliding pair contains $p$; if $\ge 2$ focused pairs exist, $p$ is their unique common vertex, and if only $\{xt^{\ell-1}, p\}$ exists, $\mathrm{indeg}_s(xt^{\ell-1}) \ge 1$ ($\ell \ge 2$) whereas $\mathrm{indeg}_s(p) = 0$, giving $\hat{p} = p$ and $\hat{t} = t$.
5. **`2.4.2`:** $s$ has unique cycle $(x, y, xt)$ of length 3 ($x < y$, $\mathrm{indeg}_s(x) = 1$, $\mathrm{indeg}_s(y) = 2$, $ps = y$), distinguishing from `2.2, 2.4.1` (no cycles) and `2.3` (cycle length 2). Against **`2.1`**: if $\hat{t} \in 2.1$ yielded $s$, then $(x, y, xt)$ is a cycle of $\hat{t}$ ($x\hat{t} = y$, $y\hat{t} = xt$, $(xt)\hat{t} = x$) and $\hat{p}s = \min\{x, y, xt\}$ with $\hat{p} \notin \{x, y, xt\}$. Since $x < y$, $\hat{p}s \neq y = ps$, so $\hat{p} \neq p$; moreover $p \notin \{\hat{p}\hat{t}^j : j \ge 1\}$ (otherwise $y = ps = \hat{p}\hat{t}^{j-1}$ would reach $n-1$ in $\hat{t}$, outside the cycle), so $p\hat{t} = ps = y$. Since $\mathrm{indeg}_s(x) = 1$ (only $xt$), $\hat{p}s \neq x$, forcing $\hat{p}s = xt$ and $\hat{p}t = \hat{p}s = xt$. Then $w := t\hat{t}t \in T$ satisfies $0w = p\hat{t}t = yt = xt$ and $xw = (xt)\hat{t}t = xt \in Q_M$, contradicting $w \in \mathcal{B}_{\mathrm{bf}}(n)$. Internally, $y$ is uniquely identified in the 3-cycle as the vertex of $\mathrm{indeg}_s = 2$ preceded by the vertex $x$ of $\mathrm{indeg}_s = 1$ (since $\mathrm{indeg}_s(y) = 2 \neq 1$), giving $\hat{y} = y, \hat{x} = x$, and $\{\hat{p}\} = \{q \notin (x, y, xt) : qs = y\} = \{p\}$, so $\hat{t} = t$.
6. **`2.4.3`:** $s$ has no cycles (`!= 2.1, 2.3, 2.4.2`), changed orbit is $\mathrm{tree}_s(n-1)$ (`!= 2.2` by Lemma 2), and $x$ receives $\{p, xt\}$ which both have $\mathrm{indeg}_s = 0$. Against **`2.4.1`**: if $\hat{t} \in 2.4.1$ yields $s$, then because $\hat{t}$ changes only $\hat{p}$ in $Q_M$ (so $qs = q\hat{t}$ for $q \in Q_M \setminus \{\hat{p}\}$) and $\hat{t}$ cannot focus the colliding pair $\{p, xt\}$ to $x$, we must have $\hat{p} \in \{p, xt\}$, whence $\hat{x}\hat{t}^{\hat{\ell}} = \hat{p}s = x$; yet the only preimages of $x$ in $s$ are $\{p, xt\}$, both having $\mathrm{indeg}_s = 0$, contradicting $\mathrm{indeg}_s(\hat{x}\hat{t}^{\hat{\ell}-1}) \ge 1$ ($\hat{\ell} \ge 2$). Internally, if $\hat{t} \in 2.4.3$ gives $s$ with $\hat{x} \neq x$, then $p, xt \notin \{\hat{p}, \hat{x}\hat{t}\}$ (as $ps = (xt)s = x \neq \hat{x}$) and $p, xt \neq \hat{x}$ (as $\mathrm{indeg}_s(p) = \mathrm{indeg}_s(xt) = 0 \neq 2 = \mathrm{indeg}_s(\hat{x})$), whence $p\hat{t} = x = (xt)\hat{t}$, contradicting that $\hat{t} \in T$ cannot focus the colliding pair $\{p, xt\}$. Thus $\hat{x} = x$, $\{p, xt\} = \{\hat{p}, \hat{x}\hat{t}\}$, and $xs \in \{n-2, n-1\}$ separates $p < xt$ from $p > xt$, giving $\hat{p} = p$ and $\hat{t} = t$.
7. **`2.4.4`:** $s$ has no cycles (`!= 2.1, 2.3, 2.4.2`), changed orbit is $\mathrm{tree}_s(n-1)$ (`!= 2.2`), and $p$ is the only changed state in $Q_M$ with $ps = n-2$, so every focused colliding pair contains $p$ and maps to $n-2$ (`!= 2.4.1`, where $ps \in Q_M$, and `!= 2.4.3`, where $\{p, xt\}$ is focused to $x \in Q_M$). Internally, if $\ge 2$ colliding pairs map to $n-2$ via $p$, $p$ is their common element; if only $\{xt^\ell, p\}$ does, $\mathrm{indeg}_s(p) = 0$ while $\mathrm{indeg}_s(xt^\ell) \ge 1$ ($\ell \ge 1$), giving $\hat{p} = p$ and $\hat{t} = t$.
8. **`2.4.5`:** $s$ has no cycles (`!= 2.1, 2.3, 2.4.2`), and its changed orbit is the fixed point $xt^\ell$ of $\mathrm{indeg}_s(xt^\ell) \ge 3$ (from $xt^{\ell-1}, xt^\ell, p$), distinguishing by Lemma 2 from `2.4.1, 2.4.3, 2.4.4` ($\mathrm{tree}_s(n-1)$) and `2.2` (fixed point of $\mathrm{indeg}_s = 2$). Internally, Lemma 2 gives $\hat{x}\hat{t}^{\hat{\ell}} = xt^\ell$; if $\hat{p} \neq p$, then $\hat{p}t = \hat{p}s = xt^\ell = (xt^\ell)t$, so $t$ focuses $\{\hat{p}, xt^\ell\}$ (which collides by $\hat{t}$), impossible. Thus $\hat{p} = p$ and $\hat{t} = t$.
9. **`2.5.1`:** $s$ has a **unique** cycle $(r_1, \dots, r_u)$ ($u \ge 2$, $r_1 < \dots < r_u$) in which **every** cycle vertex has $\mathrm{indeg}_s = 1$, and a **unique** fixed point $f \in Q_M$, which has $\mathrm{indeg}_s(f) = 2$ with preimages $\{p, f\}$ (all remaining $q \in Q_M$ satisfy $\mathrm{indeg}_s(q) = 0$ and $qs \in \{n-2, n-1\}$). This directly distinguishes `2.5.1` from `2.2, 2.4.1, 2.4.3, 2.4.4, 2.4.5` (which have zero cycles) and from `2.1, 2.3, 2.4.2` (each having a cycle vertex of $\mathrm{indeg}_s \ge 2$, namely $r, f_2, y$). Internally, uniqueness of the fixed point in $Q_M$ forces $\hat{f} = f$, uniqueness of the non-$f$ preimage of $f$ in $s$ forces $\hat{p} = p$, and uniqueness of the cycle forces $(\hat{r}_1, \dots, \hat{r}_{\hat{u}}) = (r_1, \dots, r_u)$; hence $\hat{t} = t$ directly without invoking Lemma 2.
10. **`2.5.2`:** Same cycle/fixed-point signature as `2.5.1`, except the unique cycle is $(q_v, \dots, q_1)$ ($v \ge 2$ since $n \ge 8$). Disjointness from `2.1`–`2.4.5` and internal injectivity ($\hat{f} = f$, $\hat{p} = p$, $(\hat{q}_{\hat{v}}, \dots, \hat{q}_1) = (q_v, \dots, q_1)$, so $\hat{t} = t$) follow by the identical direct argument. Against **`2.5.1`**: $(r_1, \dots, r_u)$ strictly increases ($r_1 < \dots < r_u$) while $(q_v, \dots, q_1)$ strictly decreases ($q_v > \dots > q_1$), so they can match only if $u = v = 2$. Since $n \ge 8$, $|Q_M \setminus \{p, f\}| = n - 5 \ge 3$, leaving a state $w \in Q_M \setminus \{p, f\}$ outside the 2-cycle: in `2.5.1`, $ws = wt = n-2$, whereas in `2.5.2`, $ws = wt = n-1$, impossible.

---

### 3.3. Complete Proof of Supercase 3 (`3.5`, `3.2.2`, `3.2.3`)

#### Step A: Case 3.5 ($k \ge 1$)
Let $t \in T \cap \text{Case 3.5}$ (`0t = p`, `pt^k \in Q_M`, `pt^{k+1} = n-2`) and $s = \varphi(t)$ (`0s = n-1`, `ps = n-2`, `(pt^i)s = pt^{i-1}` for $1 \le i \le k$, `qs = qt` elsewhere).

1. **Disjoint from Supercase 1:** $0(ts) = ps = n-2$ while $p(ts) = (pt)s = p \in Q_M$ ($p \neq n-1$), so $ts \notin \mathcal{B}_{\mathrm{ff}}(n)$ and $s \notin T$.
2. **Cycle/fixed-point absence in $s$:** By Lemma 3(1), $t$ has no cycles and no fixed points in $Q_M$, and $p, pt, \dots, pt^k$ are distinct. In $s$, $ps = n-2 \neq p$, $(pt^i)s = pt^{i-1} \neq pt^i$, and $qs = qt \neq q$ elsewhere, so $s$ has zero fixed points in $Q_M$. Moreover, $\{p, \dots, pt^k\}$ forms a path $pt^k \to \dots \to p \to n-2 \to n-1$ in $s$, so no cycle can intersect it; any cycle outside $\{p, \dots, pt^k\}$ would be a cycle of $t$, impossible.
3. **Disjoint from Supercase 2 (`2.1`–`2.5.2`):** Suppose $\hat{t} \in T \cap \text{Supercase 2}$ satisfies $\varphi(\hat{t}) = s$.
   - `2.1, 2.3, 2.4.2, 2.5.1, 2.5.2` all have a cycle in $s$, and `2.2, 2.4.5` have a fixed point in $Q_M$; all seven are excluded by (2).
   - Against **`2.4.1`** ($\hat{p}s = \hat{x}\hat{t}^{\hat{\ell}} \in Q_M$, $(\hat{x}\hat{t}^{\hat{\ell}})s = n-1$, $qs = q\hat{t}$ for $q \notin \{0, \hat{p}\}$):
     Since $\hat{p}s \in Q_M$ and $ps = n-2$, $\hat{p} \neq p$, so $p\hat{t} = ps = n-2$. Also $\hat{p} \neq pt$, because $(\hat{p}s)s = n-1$ in `2.4.1` whereas $(pt)s = p$ and $ps = n-2 \neq n-1$. Hence $(pt)\hat{t} = (pt)s = p$. Then $0(t\hat{t}) = p\hat{t} = n-2$ while $p(t\hat{t}) = (pt)\hat{t} = p \neq n-1$, contradicting $t\hat{t} \in \mathcal{B}_{\mathrm{ff}}(n)$.
   - Against **`2.4.3`** ($\hat{p}s = \hat{x}$, $(\hat{x}\hat{t})s = \hat{x}$ with $\hat{x} \in Q_M$, $\mathrm{indeg}_s(\hat{x}) = 2$, $\hat{x}s \in \{n-2, n-1\}$ while $\hat{x}\hat{t} \in Q_M$, and $qs = q\hat{t}$ for $q \notin \{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$):
     Since $ps = n-2 \neq \hat{x}$, $p \notin \{\hat{p}, \hat{x}\hat{t}\}$. Since $|\{q \in Q_M \mid qt = p\}| = 0$ (by $\mathcal{B}_{\mathrm{bf}}(n)$ at $j=1$) and $pt$ is the unique state whose image changed to $p$ in $s$, $\mathrm{indeg}_s(p) = 1 \neq 2 = \mathrm{indeg}_s(\hat{x})$, so $p \neq \hat{x}$; hence $p \notin \{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$ and $p\hat{t} = ps = n-2$. Meanwhile $(pt)s = p \in Q_M$, whereas $\hat{x}s \in \{n-2, n-1\}$ (so $pt \neq \hat{x}$) and $\hat{p}s = (\hat{x}\hat{t})s = \hat{x} \neq p$ (so $pt \neq \hat{p}, \hat{x}\hat{t}$); thus $pt \notin \{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$ and $(pt)\hat{t} = (pt)s = p$. Again $0(t\hat{t}) = n-2$ with $p(t\hat{t}) = p \neq n-1$, contradicting $t\hat{t} \in \mathcal{B}_{\mathrm{ff}}(n)$.
   - Against **`2.4.4`** ($\hat{p}s = n-2$, $\hat{p}\hat{t} = n-1$, $qs = q\hat{t}$ for $q \notin \{0, \hat{p}\}$):
     Not $\hat{p} = pt$ ($\hat{p}s = n-2 \neq p = (pt)s$); not $\hat{p} = p$ (else $(pt)\hat{t} = (pt)s = p = 0\hat{t}$, contradicting $\hat{t} \in \mathcal{B}_{\mathrm{bf}}(n)$); and if $\hat{p} \notin \{p, pt\}$, then $p\hat{t} = n-2$ and $(pt)\hat{t} = p$, contradicting $t\hat{t} \in \mathcal{B}_{\mathrm{ff}}(n)$.
4. **Internal injectivity on Case 3.5:** Let $t, \tilde{t} \in T \cap \text{Case 3.5}$ have $\varphi(t) = \varphi(\tilde{t}) = s$.
   - *Step 4a ($p = \tilde{p}$):* If $p \neq \tilde{p}$, then $p \notin \{\tilde{p}, \tilde{p}\tilde{t}, \dots, \tilde{p}\tilde{t}^{\tilde{k}}\}$ (since $ps = n-2$ while $(\tilde{p}\tilde{t}^j)s = \tilde{p}\tilde{t}^{j-1} \in Q_M$ for $j \ge 1$), so $p\tilde{t} = n-2$. Likewise $pt \notin \{\tilde{p}, \dots, \tilde{p}\tilde{t}^{\tilde{k}}\}$ (since $(pt)s = p$, $\tilde{p}s = n-2 \neq p$, and $(\tilde{p}\tilde{t}^j)s = \tilde{p}\tilde{t}^{j-1} = p$ would force $p \in \{\tilde{p}, \dots, \tilde{p}\tilde{t}^{\tilde{k}-1}\}$), so $(pt)\tilde{t} = p$. Thus $t\tilde{t} \notin \mathcal{B}_{\mathrm{ff}}(n)$, contradiction. Hence $p = \tilde{p}$.
   - *Step 4b ($pt^i = \tilde{p}\tilde{t}^i$ for $1 \le i \le \min(k, \tilde{k})$):* By induction on $i$. For $i=1$: if $u := pt \neq \tilde{p}\tilde{t}$, then $us = p = \tilde{p}$, and among $\{\tilde{p}, \dots, \tilde{p}\tilde{t}^{\tilde{k}}\}$ only $\tilde{p}\tilde{t}$ maps to $\tilde{p}$ under $s$, so $u\tilde{t} = us = p = 0\tilde{t}$, contradicting $\tilde{t} \in \mathcal{B}_{\mathrm{bf}}(n)$. For $i \to i+1$ ($1 \le i < \min(k, \tilde{k})$): assume $pt^r = \tilde{p}\tilde{t}^r$ ($0 \le r \le i$) and suppose $u := pt^{i+1} \neq \tilde{p}\tilde{t}^{i+1} =: v$. Since $us = pt^i = \tilde{p}\tilde{t}^i$ and $(\tilde{p}\tilde{t}^j)s = \tilde{p}\tilde{t}^{j-1}$ equals $\tilde{p}\tilde{t}^i$ only at $j = i+1$, $u\tilde{t} = us = pt^i$, and symmetrically $vt = vs = pt^i$. Setting $w := t^i \tilde{t} t \in T$ gives $0w = (pt^{i-1})\tilde{t}t = (\tilde{p}\tilde{t}^i)t = (pt^i)t = u$ and $(pt)w = (pt^{i+1})\tilde{t}t = u\tilde{t}t = (pt^i)t = u \in Q_M$ (with $pt \in Q_M \setminus \{0, n-1\}$), contradicting $w \in \mathcal{B}_{\mathrm{bf}}(n)$.
   - *Step 4c ($k = \tilde{k}$):* If WLOG $k < \tilde{k}$, then $pt^k = \tilde{p}\tilde{t}^k$, $pt^{k+1} = n-2$, and $v := \tilde{p}\tilde{t}^{k+1} \in Q_M$ satisfies $vs = pt^k$, so $v \notin \{p, pt, \dots, pt^k\}$ and $vt = pt^k$. Then $0(\tilde{t}^{k+1} t) = (pt^k)t = n-2$ while $p(\tilde{t}^{k+1} t) = vt = pt^k \neq n-1$, contradicting $\tilde{t}^{k+1} t \in \mathcal{B}_{\mathrm{ff}}(n)$.
   - Thus $k = \tilde{k}$, $pt^i = \tilde{p}\tilde{t}^i$ for $0 \le i \le k+1$, and $t = \tilde{t}$.

#### Step B: Case 3.2.2 ($k = 0$, $\mathrm{indeg}_t(z) \ge 2$)
Let $t \in T \cap \text{Case 3.2.2}$ and $s = \varphi(t)$ (`0s = n-1`, `x_0 s = z`, `zs = y`, `ys = x_0`, `ps = y`, `qs = qt` elsewhere).

1. **Disjoint from Supercase 1:** $0(ts) = ps = y = (yt)s = y(ts) \in Q_M$, so $ts \notin \mathcal{B}_{\mathrm{bf}}(n)$ and $s \notin T$.
2. **Cycle/degree structure of $s$:** By Lemma 3(2) and $\mathcal{B}_{\mathrm{bf}}(n)$ ($j=1$), $\mathrm{indeg}_t(x_0) = \mathrm{indeg}_t(y) = 0$, $|\{q \in Q_M \mid qt = p\}| = 0$, and $qt^2 = n-1$ for all $q \in Q_M$. Hence $(x_0, z, y)$ is the **unique cycle** of $s$, $s$ has **zero fixed points in $Q_M$**, $\mathrm{indeg}_s(x_0) = 1$ (from $y$), $\mathrm{indeg}_s(y) = 2$ (from $p, z$), and $\mathrm{indeg}_s(z) \ge 1$ ($x_0$ plus any $w \notin \{x_0, y\}$ with $wt = z$).
3. **Disjoint from Case 3.5 and Supercase 2:**
   - Not Case 3.5 (`0` cycles), not `2.2, 2.4.1, 2.4.3, 2.4.4, 2.4.5` (`0` cycles), not `2.3` (cycle length `2`), not `2.5.1, 2.5.2` (fixed point in $Q_M$).
   - Against **Case `2.1`** ($\hat{t} \in 2.1$ has unique cycle $(x_0, z, y)$, so $x_0\hat{t} = z, z\hat{t} = y, y\hat{t} = x_0$, and $\hat{p}s = \min\{x_0, z, y\}$):
     $p$ cannot lie in $\{\hat{p}\hat{t}^j : j \ge 1\}$ (else $y = ps = \hat{p}\hat{t}^{j-1}$ would reach $n-1$ in $\hat{t}$, outside the cycle). Since $x_0 < y$, $y \neq \min\{x_0, z, y\}$, so $\hat{p} \neq p$. Thus $p\hat{t} = ps = y = z\hat{t}$, giving $0(t\hat{t}) = y = y(t\hat{t}) \in Q_M$, contradicting $t\hat{t} \in \mathcal{B}_{\mathrm{bf}}(n)$.
   - Against **Subcase `2.4.2`** ($\hat{t} \in 2.4.2$ creates unique 3-cycle $(\hat{x}, \hat{y}, \hat{x}\hat{t})$ with $\mathrm{indeg}_s(\hat{y}) = 2$, $\mathrm{indeg}_s(\hat{x}) = 1$, $\hat{p}s = \hat{y}$, $\hat{p}\hat{t} = n-1$):
     Since $\mathrm{indeg}_s(x_0) = 1 \neq 2$, $\hat{y} \in \{y, z\}$. If $\hat{y} = y$, then $\hat{x} = z$, $\hat{x}\hat{t} = x_0$, and $\{\hat{p}, z\} = \{p, z\} \implies \hat{p} = p$; hence $0(\hat{t}t) = pt = n-2$ while $z(\hat{t}t) = x_0 t = z \neq n-1$, contradicting $\hat{t}t \in \mathcal{B}_{\mathrm{ff}}(n)$. If $\hat{y} = z$, then $\hat{x} = x_0$, $\hat{x}\hat{t} = y$, and $\hat{p} \notin \{p, x_0, y, z\}$ while $z \notin \{\hat{p}, \hat{x}, \hat{x}\hat{t}\}$; hence $p\hat{t} = ps = y$ and $z\hat{t} = zs = y$, giving $0(t\hat{t}) = y = y(t\hat{t}) \in Q_M$, contradicting $t\hat{t} \in \mathcal{B}_{\mathrm{bf}}(n)$.
4. **Internal injectivity on Case 3.2.2:** For any $t, \tilde{t} \in T \cap \text{Case 3.2.2}$ giving $s$, $(\tilde{x}_0, \tilde{z}, \tilde{y})$ is a cyclic shift of $(x_0, z, y)$ with $\mathrm{indeg}_s(\tilde{x}_0) = 1$ and $\mathrm{indeg}_s(\tilde{y}) = 2$. If $\mathrm{indeg}_s(z) = 1$, $y$ is the unique state of in-degree 2 in the cycle ($\tilde{y} = y$); if $\mathrm{indeg}_s(z) \ge 2$, $x_0$ is the unique state of in-degree 1 in the cycle ($\tilde{x}_0 = x_0$). In both cases $(\tilde{x}_0, \tilde{z}, \tilde{y}) = (x_0, z, y)$ and $\{\tilde{p}\} = \{q \notin (x_0, z, y) : qs = y\} = \{p\}$, so $\tilde{t} = t$.

#### Step C: Case 3.2.3 ($k = 0$, $\mathrm{indeg}_t(z) = 1$)
Let $t \in T \cap \text{Case 3.2.3}$ and $s = \varphi(t)$ (`0s = n-1`, `ps = x_0`, `zs = x_0`, `x_0 s = z`, `qs = qt` elsewhere).

1. **Disjoint from Supercase 1:** $0(ts) = ps = x_0 = (x_0 t)s = x_0(ts) \in Q_M$, so $ts \notin \mathcal{B}_{\mathrm{bf}}(n)$ and $s \notin T$.
2. **Cycle/degree structure of $s$:** By Lemma 3(2) and $\mathcal{B}_{\mathrm{bf}}(n)$ ($j=1$), $\mathrm{indeg}_t(x_0) = 0$, $|\{q \in Q_M \mid qt = p\}| = 0$, $\mathrm{indeg}_t(z) = 1$ (only $x_0$), and $qt^2 = n-1$ for all $q \in Q_M$. Thus $(x_0, z)$ is the **unique cycle** of $s$ (length 2), $s$ has **zero fixed points in $Q_M$**, $\mathrm{indeg}_s(z) = 1$ (from $x_0$), and $\mathrm{indeg}_s(x_0) = 2$ (from $p, z$).
3. **Disjoint from Case 3.5, Case 3.2.2, and Supercase 2:**
   - Not Case 3.5 (`0` cycles), not Case 3.2.2 (cycle length `3`), not `2.2, 2.4.1–2.4.5` (`0` cycles or length `3`), not `2.5.1, 2.5.2` (fixed point in $Q_M$).
   - Against **Case `2.1`** ($\hat{t} \in 2.1$ has unique cycle $(x_0, z)$ and $\hat{p}s = \min\{x_0, z\}$ with $\hat{p} \notin \{x_0, z\}$): Since $\mathrm{indeg}_s(z) = 1$ (only $x_0 \in \{x_0, z\}$), we must have $\min\{x_0, z\} = x_0$ and $\hat{p} = p$ (the unique preimage of $x_0$ outside $(x_0, z)$). Thus $0\hat{t} = p$ and $z\hat{t} = x_0$, giving $0(\hat{t}t) = pt = n-2$ while $z(\hat{t}t) = x_0 t = z \neq n-1$, contradicting $\hat{t}t \in \mathcal{B}_{\mathrm{ff}}(n)$.
   - Against **Case `2.3`** ($\hat{t} \in 2.3$ has unique 2-cycle $(\hat{f}_1, \hat{f}_2)$ with $\mathrm{indeg}_s(\hat{f}_1) = 1$, $\mathrm{indeg}_s(\hat{f}_2) = 2$, $\hat{p}s = \hat{f}_2$, $\hat{f}_1\hat{t} = \hat{f}_1, \hat{f}_2\hat{t} = \hat{f}_2$): From $\mathrm{indeg}_s(z) = 1$ and $\mathrm{indeg}_s(x_0) = 2$, $\hat{f}_1 = z$, $\hat{f}_2 = x_0$, and $\hat{p} = p$, so $0(\hat{t}t) = pt = n-2$ while $x_0(\hat{t}t) = x_0 t = z \neq n-1$, contradicting $\hat{t}t \in \mathcal{B}_{\mathrm{ff}}(n)$.
4. **Internal injectivity on Case 3.2.3:** From the unique 2-cycle $(x_0, z)$ of $s$ with $\mathrm{indeg}_s(z) = 1$ and $\mathrm{indeg}_s(x_0) = 2$, we uniquely recover $z = \tilde{z}$, $x_0 = \tilde{x}_0$, and $\{p\} = \{q \notin (x_0, z) : qs = x_0\} = \{\tilde{p}\}$, so $\tilde{t} = t$.

Hence $\varphi : T \hookrightarrow \mathcal{W}_{\mathrm{ff}}(n)$ is injective on $T$, proving Theorem 1 for all $n \ge 8$.

---

### 3.4. Proof of Theorem 2 (Uniqueness of $\mathcal{W}_{\mathrm{ff}}(n)$) for All $n \ge 8$

1. **No colliding pairs:** If $T \subseteq \mathcal{B}_{\mathrm{ff}}(n)$ has no colliding pairs in $Q_M$, then every $t \in T$ with $0t = n-1$ lies in $\mathcal{U}_n^1$, every $t \in T$ with $0t = n-2$ equals $t_0$ by $\mathcal{B}_{\mathrm{ff}}(n)$ (`j=1`), and every $t \in T$ with $0t = p \in Q_M$ satisfies $Q_M t \subseteq \{n-2, n-1\}$ (otherwise $\{p, qt\}$ would collide) and so lies in $\mathcal{U}_n^3$. Thus $T \subseteq \mathcal{W}_{\mathrm{ff}}(n)$.
2. **At least one colliding pair:** Let $\{p_1, p_2\} \subseteq Q_M$ be colliding in $T$. Since $|Q_M| = n-3 \ge 5$, choose three distinct states $r_1, r_2, r_3 \in Q_M \setminus \{p_1, p_2\}$, and define $s^* \in \mathcal{U}_n^1 \subseteq \mathcal{W}_{\mathrm{ff}}(n)$ by:
   $$0s^* = n-1, \quad p_1 s^* = p_2, \quad r_1 s^* = p_2, \quad r_2 s^* = r_3, \quad r_3 s^* = r_2, \quad qs^* = q \text{ for all other } q \in Q \setminus \{0, n-2, n-1\}.$$
   Then $s^* \notin \varphi(T)$:
   - Not Supercase 1, as $s^*$ focuses the colliding pair $\{p_1, p_2\}$ to $p_2 \in Q_M$.
   - Not Supercase 2: only `2.1, 2.3, 2.4.2, 2.5.1, 2.5.2` produce a cycle; `2.1, 2.3, 2.4.2` each have a cycle vertex of in-degree $\ge 2$, whereas $(r_2, r_3)$ has $\mathrm{indeg}_{s^*}(r_2) = \mathrm{indeg}_{s^*}(r_3) = 1$; and `2.5.1, 2.5.2` have a unique fixed point in $Q_M$ of in-degree $2$, whereas $\mathrm{indeg}_{s^*}(p_2) = 3$ (from $p_1, p_2, r_1$).
   - Not Supercase 3: not Case 3.5 (`0` cycles), not Case 3.2.2 (cycle length `3`), and not Case 3.2.3 (unique 2-cycle $(x_0, z)$ has $\mathrm{indeg}_s(x_0) = 2$, whereas both $r_2, r_3$ have $\mathrm{indeg}_{s^*} = 1$).
   Hence $\varphi(T) \subseteq \mathcal{W}_{\mathrm{ff}}(n) \setminus \{s^*\}$, so $|T| < \mathfrak{w}_{\mathrm{ff}}(n)$.

Together, (1) and (2) prove Theorem 2 for all $n \ge 8$.

---

## 4. Base Cases $n = 5, 6, 7$ and Exact Verification (`verify.py`)

For $n \in \{5, 6, 7\}$, for every $u \in \mathcal{B}_{\mathrm{ff}}(n) \setminus \mathcal{W}_{\mathrm{ff}}(n)$, let $N_1(u) := \{v \in \mathcal{B}_{\mathrm{ff}}(n) \setminus \{u\} \mid uv, vu \in \mathcal{B}_{\mathrm{ff}}(n)\}$ and let $M(u)$ be a greedy conflict matching of pairs $\{a, b\} \subseteq N_1(u)$ with $ab \notin \mathcal{B}_{\mathrm{ff}}(n)$ or $ba \notin \mathcal{B}_{\mathrm{ff}}(n)$. Any subsemigroup $T \subseteq \mathcal{B}_{\mathrm{ff}}(n)$ containing $u$ satisfies $|T| \le 1 + |N_1(u)| - |M(u)|$.

Running `.venv/bin/python -u targets/brzozowski-1103.2986-factor-free-syntactic/verify.py` (pure integer/`fractions.Fraction`, AST-verified `floats=[], truedivs=[]`, exit `0`, prints `PASS`) verifies:
- **Suite 1 (BLY12 formulas & generators):** Exact $(N_n, O_n)$ counts for $n=5..12$ and $\langle \mathcal{H}_{\mathrm{ff}}(n) \rangle = \mathcal{W}_{\mathrm{ff}}(n)$ for $n=5, 6$.
- **Suite 2 (Base cases $n = 5, 6, 7$ — Theorems 1 & 2):**
  - $n = 5$: $|\mathcal{B}_{\mathrm{ff}}(5)| = 31$, $|\mathcal{W}_{\mathrm{ff}}(5)| = 25$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}(5)} (1 + |N_1(u)| - |M(u)|) = 21 < 25$;
  - $n = 6$: $|\mathcal{B}_{\mathrm{ff}}(6)| = 246$, $|\mathcal{W}_{\mathrm{ff}}(6)| = 150$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}(6)} (1 + |N_1(u)| - |M(u)|) = 125 < 150$;
  - $n = 7$: $|\mathcal{B}_{\mathrm{ff}}(7)| = 2585$, $|\mathcal{W}_{\mathrm{ff}}(7)| = 1361$, $\max_{u \notin \mathcal{W}_{\mathrm{ff}}(7)} (1 + |N_1(u)| - |M(u)|) = 1145 < 1361$.
  Thus no subsemigroup containing an outside transformation can attain $\mathfrak{w}_{\mathrm{ff}}(n)$, proving both Theorems 1 and 2 for $n = 5, 6, 7$.
- **Suite 3 (Exhaustive $n = 8$ verification of Lemmas 1–3, Theorem 1, and Theorem 2):** Evaluates $\varphi$ across all `33,888` elements of $\mathcal{B}_{\mathrm{ff}}(8)$ (`|W_ff|=16,968`, `Sup2=12,940`, `Sup3=3,980`), confirming Lemma 1, Lemma 3, $ts \notin \mathcal{B}_{\mathrm{ff}}(8)$ for all Supercase 3 elements, `unique_s == 16,968`, **`bad_coexisting_pairs = 0`** across all colliding buckets under 2-generator closure $\langle t_1, t_2 \rangle$, and $\varphi^{-1}(s^*) = \{s^*\}$ across all `20` ordered colliding-pair witnesses $s^*$.
- **Suite 4 (AST purity):** `floats=[]`, `truedivs=[]` — `PASS`.

*(Additionally, `notes/verify_phi_n8_n9.cpp` (`clang++ -O3`) extends Suite 3 exhaustively to $n = 9$ (`533,549` elements of $\mathcal{B}_{\mathrm{ff}}(9)$, `unique_s = 262,529`, `bad_coexisting_pairs = 0`, all `30` uniqueness witnesses passing).)* $\blacksquare$
