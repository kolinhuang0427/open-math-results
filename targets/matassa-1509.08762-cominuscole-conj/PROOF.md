# Sharp Dichotomy Resolving Conjecture 1 (`con:conjecture`) in Matassa (arXiv:1509.08762v1)

Let $\mathfrak{g}$ be a finite-dimensional complex simple Lie algebra with simple roots $\Pi = \{\alpha_1, \dots, \alpha_r\}$, and let $\mathfrak{p} = \mathfrak{l} \oplus \mathfrak{u}_+$ be a standard parabolic subalgebra of cominuscule type, omitting a single cominuscule simple root $\alpha_s$ (which occurs with coefficient $1$ in the highest root $\theta$). Let $\alpha_{s^*} := -w_0(\alpha_s)$ be the dual simple root (also cominuscule), and let $\mathfrak{l}^*$ be the standard Levi factor corresponding to $\Pi \setminus \{\alpha_{s^*}\}$. Under Matassa's left-to-right inversion sequence (`main.tex:477`), a reduced decomposition $w_0 = s_{i_1} \cdots s_{i_N}$ defines the convex order $\beta_k = s_{i_1} \cdots s_{i_{k-1}}(\alpha_{i_k})$ ($k = 1, \dots, N$), $\beta_i < \beta_j \iff i < j$.

**Theorem (Sharp Dichotomy).**
- **Part A (Disproof of the literal $w_0 = w' w_{0,\mathfrak{l}}$ claim).** Whenever $-w_0(\alpha_s) \neq \alpha_s$ (so $\mathfrak{l}^* \neq \mathfrak{l}$ — namely in $A_r$ with $t \neq (r+1)/2$, $D_{2k+1}$ with $s \in \{r-1, r\}$, and $E_6$ with $s \in \{1, 6\}$), the factorization $w_0 = w' w_{0,\mathfrak{l}}$ ends in $w'(\Delta^+(\mathfrak{l})) = (-w_0)(\Delta^+(\mathfrak{l})) = \Delta^+(\mathfrak{l}^*) \neq \Delta^+(\mathfrak{l})$, violating $\xi < \alpha$. In both $A_4$ ($s=2$) and $E_6$ ($s=1$), there exist explicit reduced decompositions $w_0 = w' w_{0,\mathfrak{l}}$ admitting $\gamma = 0$ counterexamples to `\autoref{prob:equality}` with $c_\xi \in \{0, 1\}$. *(Under the opposite right-to-left convention, the swapped Levi block occurs in $w_0 = w_{0,\mathfrak{l}} w''$ instead; note that in outer-node cases such as $A_2$ ($s=1,2$), $A_3$ ($s=1,3$), and $A_4$ ($s=1,4$), both halves still hold despite $-w_0(\alpha_s) \neq \alpha_s$, whereas a $\gamma = 0$ failure arises whenever $\Delta^+(\mathfrak{l}^*) \setminus \Delta^+(\mathfrak{l})$ permits a triple as in $A_4$ ($s=2$) and $E_6$ ($s=1$).)*
- **Part B (Complete Proof for all separating factorizations over $\mathbb{Z}_{\ge 0}$).** Let $<$ be the convex total order on $\Delta^+(\mathfrak{g})$ determined by **either** $w_0 = w_{0,\mathfrak{l}} w''$ (so $\alpha < \xi$ for all $\alpha \in \Delta^+(\mathfrak{l}), \xi \in \Delta(\mathfrak{u}_+)$) **or** $w_0 = w' w_{0,\mathfrak{l}^*}$ (so $\xi < \alpha$ for all $\xi \in \Delta(\mathfrak{u}_+), \alpha \in \Delta^+(\mathfrak{l})$; this coincides with $w_0 = w' w_{0,\mathfrak{l}}$ iff $-w_0(\alpha_s) = \alpha_s$). For any two radical roots $\xi_i, \xi_j \in \Delta(\mathfrak{u}_+)$ with $\xi_i > \xi_j$, any nonnegative **integers** $c_\xi \in \mathbb{Z}_{\ge 0}$ for $\xi \in \Delta(\mathfrak{u}_+)$ with $\xi > \xi_i$ or $\xi < \xi_j$, and any linear combination $\gamma$ of non-radical positive roots arising from `eq:commutator`, the equality
  $$\xi_i - \xi_j = \sum_{\xi > \xi_i} c_\xi \xi - \sum_{\xi < \xi_j} c_\xi \xi + \gamma \tag{1}$$
  forces $c_\xi = 0$ for all $\xi > \xi_i$ and all $\xi < \xi_j$. Consequently, $[E_{\xi_i}, F_{\xi_j}] \in U_q(\mathfrak{l})$ for every such reduced decomposition.

*(Remark on integrality: Requiring $c_\xi \in \mathbb{Z}_{\ge 0}$ is essential even under $\xi < \alpha$. In self-dual $C_3$ ($s=3$, $-w_0 = \mathrm{id}$), on the strict poset chain $q = \alpha_3 \prec \xi_j = \alpha_2 + \alpha_3 \prec \xi_i = \alpha_1 + 2\alpha_2 + \alpha_3 \prec p = 2\alpha_1 + 2\alpha_2 + \alpha_3$, we have $\xi_i - \xi_j = \alpha_1 + \alpha_2 = \frac{1}{2}p - \frac{1}{2}q + 0$ with $c_p = c_q = \frac{1}{2} \in \mathbb{R}_{>0}$ and $\gamma = 0$. The exact same identity is checked in [verify.py](verify.py).)*

---

## Part A: Explicit $\gamma = 0$ Counterexamples to Literal $w_0 = w' w_{0,\mathfrak{l}}$

For any length-additive factorization $w_0 = uv$, the left-to-right inversion sequence $\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$ lists $N(u^{-1}) = \{\beta \in \Delta^+(\mathfrak{g}) : u^{-1}(\beta) < 0\}$ first, followed by $u(N(v^{-1}))$. For $v = w_{0,\mathfrak{l}}$ (so $u = w' = w_0 w_{0,\mathfrak{l}}$ and $N(v^{-1}) = N(w_{0,\mathfrak{l}}) = \Delta^+(\mathfrak{l})$), since $w_{0,\mathfrak{l}}$ sends every $\alpha \in \Delta^+(\mathfrak{l})$ to a root in $-\Delta^+(\mathfrak{l})$ and $-w_0$ is a Dynkin diagram automorphism swapping $\alpha_s \leftrightarrow \alpha_{s^*}$, we obtain
$$w'\bigl(\Delta^+(\mathfrak{l})\bigr) = w_0 w_{0,\mathfrak{l}}\bigl(\Delta^+(\mathfrak{l})\bigr) = (-w_0)\bigl(\Delta^+(\mathfrak{l})\bigr) = \Delta^+(\mathfrak{l}^*).$$
Whenever $-w_0(\alpha_s) \neq \alpha_s$, we have $\alpha_{s^*} \in \Delta^+(\mathfrak{l}) \setminus \Delta^+(\mathfrak{l}^*)$ and $\alpha_s \in \Delta^+(\mathfrak{l}^*) \setminus \Delta^+(\mathfrak{l})$, so $\alpha_s$ (a radical root) appears in the final block $\Delta^+(\mathfrak{l}^*)$ while $\alpha_{s^*}$ (a non-radical root) appears in the initial block, violating $\xi < \alpha$.

1. **$A_4$ ($s = 2$, $-w_0(\alpha_2) = \alpha_3 \neq \alpha_2$):**
   Let $w' = s_3 s_4 s_2 s_3 s_1 s_2$ (length $6$) and $w_{0,\mathfrak{l}} = s_1 s_3 s_4 s_3$ (length $4$; $\ell(w_0) = 10$). The inversion sequence $\beta_k = s_{i_1}\cdots s_{i_{k-1}}(\alpha_{i_k})$ is:
   $$\beta_1 = \alpha_3,\; \beta_2 = \alpha_3+\alpha_4,\; \mathbf{\beta_3 = \alpha_2+\alpha_3},\; \mathbf{\beta_4 = \alpha_2+\alpha_3+\alpha_4},\; \mathbf{\beta_5 = \alpha_1+\alpha_2+\alpha_3},$$
   $$\mathbf{\beta_6 = \alpha_1+\alpha_2+\alpha_3+\alpha_4},\; \beta_7 = \alpha_4,\; \beta_8 = \alpha_1,\; \mathbf{\beta_9 = \alpha_1+\alpha_2},\; \mathbf{\beta_{10} = \alpha_2}$$
   (radical roots in bold). With $i = 9 > j = 5$, $\beta_3 < \beta_5 < \beta_9 < \beta_{10}$, and
   $$\beta_9 - \beta_5 = -\alpha_3 = 1\cdot\beta_{10} - 1\cdot\beta_3 + 0 \qquad (c_{\beta_{10}} = c_{\beta_3} = 1 > 0,\; \gamma = 0).$$

2. **$E_6$ ($s = 1$, $-w_0(\alpha_1) = \alpha_6 \neq \alpha_1$, Bourbaki numbering):**
   Let $w' = s_6 s_5 s_4 s_3 s_2 s_4 s_5 s_6 s_1 s_3 s_4 s_5 s_2 s_4 s_3 s_1$ (length $16$) and $w_{0,\mathfrak{l}} = s_2 s_3 s_4 s_2 s_3 s_4 s_5 s_4 s_2 s_3 s_4 s_5 s_6 s_5 s_4 s_2 s_3 s_4 s_5 s_6$ (length $20$; $\ell(w_0) = 36$). Then the radical roots at positions $9 < 10 < 31 < 33$ are $\beta_9 = (1,0,1,1,1,1)$, $\beta_{10} = (1,1,1,1,1,1)$, $\beta_{31} = (1,1,1,1,1,0)$, and $\beta_{33} = (1,0,1,1,1,0)$, satisfying
   $$\beta_{31} - \beta_{10} = -\alpha_6 = 1\cdot\beta_{33} - 1\cdot\beta_9 + 0 \qquad (c_{\beta_{33}} = c_{\beta_9} = 1 > 0,\; \gamma = 0).$$

Both factorizations and $\gamma = 0$ counterexamples are verified directly from the Cartan matrices in [verify.py](verify.py).

---

## Part B, Step 0: Reduction to a Multiset Inequality in the Root Poset

1. **Factorization $w_0 = w' w_{0,\mathfrak{l}^*}$ vs. $w_0 = w_{0,\mathfrak{l}} w''$.**
   By the inversion-sequence formula in Part A, for $w_0 = w' w_{0,\mathfrak{l}^*}$ the final block is $w'(\Delta^+(\mathfrak{l}^*)) = (-w_0)(\Delta^+(\mathfrak{l}^*)) = \Delta^+(\mathfrak{l})$, so all radical roots $\Delta(\mathfrak{u}_+)$ precede all non-radical roots $\Delta^+(\mathfrak{l})$. Thus $\xi < \alpha$ for all $\xi \in \Delta(\mathfrak{u}_+)$ and $\alpha \in \Delta^+(\mathfrak{l})$. Consequently, in the PBW expansion `eq:commutator`, every non-radical root satisfies $\alpha > \xi_i$, so $\gamma = \sum_{\alpha \in \Delta^+(\mathfrak{l})} b_\alpha \alpha \in \mathbb{Z}_{\ge 0}\Delta^+(\mathfrak{l}) \subseteq \mathbb{Z}_{\ge 0}(\Pi \setminus \{\alpha_s\})$.

   For $w_0 = w_{0,\mathfrak{l}} w''$, the initial block is $N(w_{0,\mathfrak{l}}^{-1}) = \Delta^+(\mathfrak{l})$, so every non-radical root satisfies $\alpha < \xi_j$ and $\gamma = -\gamma'$ with $\gamma' \in \mathbb{Z}_{\ge 0}(\Pi \setminus \{\alpha_s\})$. Rearranging (1) gives $\xi_j - \xi_i = \sum_{\xi < \xi_j} c_\xi \xi - \sum_{\xi > \xi_i} c_\xi \xi + \gamma'$. Reversing the convex order ($<' := >$) yields a convex order with $\xi <' \alpha$ for all $\xi \in \Delta(\mathfrak{u}_+)$ and $\alpha \in \Delta^+(\mathfrak{l})$, with $\xi_j >' \xi_i$, reducing identically to the first case.

2. **Compatibility with $\preceq$.**
   By Matassa's lemma in `\autoref{sec:convex-ord}`, since $<$ is convex and $\xi < \alpha$ for all $\xi \in \Delta(\mathfrak{u}_+), \alpha \in \Delta^+(\mathfrak{l})$, we have $\xi \prec \xi' \implies \xi < \xi'$. Taking the contrapositive,
   $$\xi < \xi' \implies \xi \not\succeq \xi', \tag{2}$$
   where $\xi' \succeq \xi$ means $\xi' - \xi \in \mathbb{Z}_{\ge 0}(\Pi \setminus \{\alpha_s\})$ (equivalently, coordinatewise inequality in the simple-root basis).

3. **Balanced size $m$.**
   Because $\mathfrak{p}$ is cominuscule, every radical root $\xi \in \Delta(\mathfrak{u}_+)$ has coefficient $1$ at $\alpha_s$, whereas $\gamma$ has coefficient $0$ at $\alpha_s$. Taking the $\alpha_s$-coefficient of (1) gives
   $$0 = 1 - 1 = \sum_{\xi > \xi_i} c_\xi - \sum_{\xi < \xi_j} c_\xi.$$
   Let $m := \sum_{\xi > \xi_i} c_\xi = \sum_{\xi < \xi_j} c_\xi \in \mathbb{Z}_{\ge 0}$. Suppose for contradiction that $m \ge 1$.
   Form the finite multisets
   $$Q := \{c_\xi \cdot \xi : \xi < \xi_j\}, \qquad P := \{c_\xi \cdot \xi : \xi > \xi_i\}, \qquad I := \{\xi_i\} \cup Q, \qquad J := \{\xi_j\} \cup P.$$
   Then $|Q| = |P| = m \ge 1$, $|I| = |J| = m + 1$, and (1) reads
   $$\sum_{u \in I} u - \sum_{r \in J} r = \gamma \succeq 0 \quad \text{in } \mathbb{Z}_{\ge 0}(\Pi \setminus \{\alpha_s\}). \tag{3}$$
   Moreover, since $q < \xi_j < \xi_i < p$ for all $q \in \mathrm{supp}(Q)$ and $p \in \mathrm{supp}(P)$, property (2) yields:
   $$q \not\succeq \xi_j,\quad q \not\succeq \xi_i,\quad q \not\succeq p,\quad \xi_j \not\succeq \xi_i,\quad \xi_j \not\succeq p,\quad \xi_i \not\succeq p. \tag{4}$$

4. **Classification.**
   The standard cominuscule parabolics of complex simple Lie algebras (up to Dynkin diagram automorphism and low-rank isomorphisms $B_2 \cong C_2$, $D_3 \cong A_3$) are:
   - $A_r$ ($r \ge 1$, any $1 \le t \le r$);
   - $B_r$ ($r \ge 2$, $s = 1$);
   - $C_r$ ($r \ge 2$, $s = r$);
   - $D_r$ ($r \ge 4$, $s = 1$ and $s = r$, with $s = r-1$ isomorphic to $s = r$);
   - $E_6$ ($s = 1$, with $s = 6$ isomorphic to $s = 1$);
   - $E_7$ ($s = 7$).

We derive a contradiction from (3)–(4) in every case (using integrality $c_\xi \in \mathbb{Z}_{\ge 0}$, hence $m \in \mathbb{Z}_{\ge 1}$).

---

## Case 1: Total Order ($A_r$ with $t \in \{1, r\}$, and $B_r$ with $s = 1$)

In $A_1$, $|\Delta(\mathfrak{u}_+)| = 1$, so no $\xi_i > \xi_j$ exists. For $A_r$ ($r \ge 2, t \in \{1, r\}$) and $B_r$ ($r \ge 2, s = 1$), the radical root poset $(\Delta(\mathfrak{u}_+), \preceq)$ is a total order. Thus (2) forces $\xi_q \prec \xi_j \prec \xi_i \prec \xi_p$ for all $q \in Q, p \in P$. Hence
$$\gamma = (\xi_i - \xi_j) + \sum_{q \in Q} \xi_q - \sum_{p \in P} \xi_p = -(m-1)(\xi_i - \xi_j) - \sum_{q \in Q}(\xi_j - \xi_q) - \sum_{p \in P}(\xi_p - \xi_i).$$
Since $m \ge 1$, $\xi_i - \xi_j \succ 0$, $\xi_j - \xi_q \succ 0$, and $\xi_p - \xi_i \succ 0$, the right-hand side is strictly negative in at least one simple-root coordinate, contradicting $\gamma \succeq 0$. $\square$

---

## Case 2: $D_r$ ($r \ge 4$, $s = 1$)

Using Bourbaki simple roots $\alpha_k = e_k - e_{k+1}$ ($1 \le k \le r-1$) and $\alpha_r = e_{r-1} + e_r$, the radical roots are:
- $v_k = e_1 - e_k$ ($2 \le k \le r-1$), with $(c_{r-1}, c_r) = (0, 0)$,
- $B = e_1 - e_r = \alpha_1 + \dots + \alpha_{r-1}$, so $(c_{r-1}, c_r) = (1, 0)$, and $A = e_1 + e_r = \alpha_1 + \dots + \alpha_{r-2} + \alpha_r$, so $(c_{r-1}, c_r) = (0, 1)$,
- $w_k = e_1 + e_k$ ($2 \le k \le r-1$), with $(c_{r-1}, c_r) = (1, 1)$.

The poset is the chain $v_2 \prec \dots \prec v_{r-1} \prec A, B \prec w_{r-1} \prec \dots \prec w_2$, with $A$ and $B$ the unique incomparable pair. Every radical root has $c_{r-1} \in \{0, 1\}$ and $c_r \in \{0, 1\}$.

Consider the relation between $\xi_j$ and $\xi_i$ (using $\xi_j < \xi_i \implies \xi_j \not\succeq \xi_i$):
- **Subcase 2a: $\{\xi_j, \xi_i\} = \{A, B\}$.** By symmetry between $\alpha_{r-1}$ and $\alpha_r$, assume $\xi_j = B$ and $\xi_i = A$. Every $q < B$ must be some $v_k$ ($c_{r-1}(q) = 0$), and every $p > A$ must be some $w_\ell$ ($c_{r-1}(p) = 1$). Taking the $\alpha_{r-1}$-coefficient of (3) gives $0 \le \gamma_{r-1} = 0 + 0 - 1 - m = -(m+1) < 0$, contradiction.
- **Subcase 2b: $\xi_j \prec \xi_i$ and no pair $\{q, \xi_j\}$ or $\{\xi_i, p\}$ equals $\{A, B\}$.** Then $\xi_q \prec \xi_j \prec \xi_i \prec \xi_p$ for all $q \in Q, p \in P$, and the exact identity from Case 1 gives $\gamma \prec 0$, contradiction.
- **Subcase 2c: $\xi_j \prec \xi_i$ and some $q \in Q$ satisfies $\{q, \xi_j\} = \{A, B\}$.** By symmetry assume $\xi_j = B$ ($c_{r-1}=1, c_r=0$) and $q = A$ ($c_{r-1}=0, c_r=1$). Since $\xi_j \prec \xi_i \prec p$ for all $p \in P$, every $\xi_i$ and $p$ is some $w_k$, having $c_{r-1} = 1$. Meanwhile every $q' \in Q$ satisfies $q' \le A$ or $q' < B$, so $q' \in \{v_2,\dots,v_{r-1}, A\}$ and hence $c_{r-1}(q') = 0$. Taking the $\alpha_{r-1}$-coefficient of (3) gives $0 \le \gamma_{r-1} = 1 + 0 - 1 - m = -m < 0$, contradiction.
- **Subcase 2d: $\xi_j \prec \xi_i$ and some $p \in P$ satisfies $\{\xi_i, p\} = \{A, B\}$.** By symmetry assume $\xi_i = A$ ($c_{r-1}=0, c_r=1$) and $p = B$ ($c_{r-1}=1, c_r=0$). Every $q \in Q$ satisfies $q < \xi_j \prec A$, so $q \in \{v_2,\dots,v_{r-1}\}$ ($c_{r-1}=0$), and $\xi_j \in \{v_2,\dots,v_{r-1}\}$ ($c_{r-1}=0$). Every $p' \in P$ satisfies $p' \in \{B, w_{r-1}, \dots, w_2\}$ ($c_{r-1}=1$). Taking the $\alpha_{r-1}$-coefficient of (3) gives $0 \le \gamma_{r-1} = 0 + 0 - 0 - m = -m < 0$, contradiction. $\square$

*(In Subcases 2c and 2d, note that $\xi_j = B \prec \xi_i$ forces $\xi_i, p \in \{w_{r-1},\dots,w_2\}$, and $q' < B$ with $q' \neq A$ forces $q' \in \{v_2,\dots,v_{r-1}\}$, so $\alpha_{r-1}$ works without exception; symmetrically if $\xi_j = A, q = B$ or $\xi_i = B, p = A$, use $\alpha_r$.)*

---

## Case 3: $A_r$ ($r \ge 3$, $2 \le t \le r - 1$)

Let $S := t \ge 2$ and $T := r - t + 1 \ge 2$. The radical roots $\alpha_{a,b} = \sum_{k=a}^b \alpha_k$ ($1 \le a \le t \le b \le r$) biject with pairs $(x, y) := (t - a,\, b - t) \in \{0, \dots, S-1\} \times \{0, \dots, T-1\}$, ordered componentwise. The simple-root coordinates in $\Pi \setminus \{\alpha_t\}$ are:
- at $\alpha_{t-a}$ ($1 \le a \le S-1$): $\mathbf{1}_{x \ge a}$;
- at $\alpha_{t+b}$ ($1 \le b \le T-1$): $\mathbf{1}_{y \ge b}$.

For any two equal-size finite multisets $I, J$ in $\{0,\dots,S-1\}\times\{0,\dots,T-1\}$, define
$$D_x(a) := \#\{u \in I : x_u \ge a\} - \#\{r \in J : x_r \ge a\}, \qquad D_y(b) := \#\{u \in I : y_u \ge b\} - \#\{r \in J : y_r \ge b\}.$$
Inequality (3) says $D_x(a) \ge 0$ for all $a \in \{1,\dots,S-1\}$ and $D_y(b) \ge 0$ for all $b \in \{1,\dots,T-1\}$; trivially $D_x(0) = D_y(0) = 0$ and $D_x(a) = 0$ ($a \ge S$), $D_y(b) = 0$ ($b \ge T$).

### Lemma 3.1 ($A_r$ Pair-Matching Cancellation)
Let $I, J$ be finite multisets of equal size $k \ge 1$ in $\{0,\dots,S-1\}\times\{0,\dots,T-1\}$ with $D_x(a) \ge 0$ and $D_y(b) \ge 0$ for all $a, b \ge 0$. If $q^* = (s, \tau) \in I$ satisfies $q^* \not\succeq r$ for all $r \in J$, then there exists $r^* \in J$ such that $(I \setminus \{q^*\}, J \setminus \{r^*\})$ still satisfies $D'_x(a) \ge 0$ and $D'_y(b) \ge 0$ for all $a, b \ge 0$.

**Proof.** Let $a_0 := \max\{a \in \{0, \dots, s\} : D_x(a) = 0\}$ (well-defined since $D_x(0) = 0$). Then
$$\#\{r \in J : x_r \in [a_0, s]\} - \#\{u \in I : x_u \in [a_0, s]\} = D_x(s+1) - D_x(a_0) = D_x(s+1) \ge 0.$$
Since $q^* \in I$ has $x_{q^*} = s \in [a_0, s]$, there exists $r^* \in J$ with $x_{r^*} \in [a_0, s]$. Because $q^* \not\succeq r^*$ and $x_{r^*} \le s$, we have $y_{r^*} > \tau$. Deleting $(q^*, r^*)$ gives:
- $D'_x(a) = D_x(a) - 1$ for $x_{r^*} < a \le s$ (where $a \in (a_0, s]$, so $D_x(a) \ge 1$ by maximality of $a_0$, hence $D'_x(a) \ge 0$), and $D'_x(a) = D_x(a) \ge 0$ otherwise;
- $D'_y(b) = D_y(b) + 1$ for $\tau < b \le y_{r^*}$, and $D'_y(b) = D_y(b) \ge 0$ otherwise. $\square$

### Completion of Case 3
Let $q^* \in Q$ maximize $x_q$, and write $q^* = (s, \tau)$.

1. We must have $x_i > s$. Otherwise $x_u \le s$ for all $u \in I$, so $D_x(s+1) = -\#\{r \in J : x_r > s\} \ge 0$ forces $x_r \le s$ for all $r \in J$. By (4), $q^* \not\succeq r$ for all $r \in J$, so $y_r > \tau$ for all $r \in J$. Thus $\#\{r \in J : y_r > \tau\} = m + 1$, while $y_{q^*} = \tau$ gives $\#\{u \in I : y_u > \tau\} \le m$, contradicting $D_y(\tau+1) \ge 0$.
2. Hence $x_i > s$, and by choice of $q^*$, $\xi_i$ is the unique element of $I$ with $x > s$. Thus $1 = \#\{u \in I : x_u > s\} \ge \#\{r \in J : x_r > s\}$. Therefore at least $m$ elements $r \in J$ satisfy $x_r \le s$, and hence $y_r > \tau$ by (4). Since $y_{q^*} = \tau$ implies $\#\{u \in I : y_u > \tau\} \le m$, the inequality $D_y(\tau+1) \ge 0$ forces equality:
   - all $m$ elements $u \in I \setminus \{q^*\}$ (in particular $\xi_i$) satisfy $y_u > \tau$, and
   - there is a unique $r^* \in J$ satisfying $x_{r^*} > s$ and $y_{r^*} \le \tau$ (while all other $m$ elements of $J$ satisfy $x_r \le s$ and $y_r > \tau$).
3. We must have $r^* = \xi_j$. If instead $r^* \in P$, then $\xi_i \not\succeq r^*$ by (4). Since $y_i > \tau \ge y_{r^*}$, this forces $x_{r^*} > x_i$. Because $x_i > s \ge x_q$ for all $q \in Q$, we obtain $D_x(x_{r^*}) = 0 - \#\{r \in J : x_r \ge x_{r^*}\} \le -1$, contradicting $D_x \ge 0$.
4. Thus $r^* = \xi_j$. Set $I' := I \setminus \{q^*\} = \{\xi_i\} \cup (Q \setminus \{q^*\})$ and $J' := J \setminus \{\xi_j\} = P$, both of size $m \ge 1$. For every $a \ge 0$, $D'_x(a) - D_x(a)$ equals $0$ for $a \le s$ or $a > x_j$, and $+1$ for $s < a \le x_j$, so $D'_x(a) \ge 0$. For $b \le \tau$, all $m$ elements of $I'$ and all $m$ elements of $J'$ satisfy $y > \tau \ge b$, so $D'_y(b) = m - m = 0$; for $b > \tau$, $D'_y(b) = D_y(b) \ge 0$.
5. By (4), every $u \in I'$ satisfies $u \not\succeq r$ for every $r \in J'$. Applying Lemma 3.1 repeatedly ($m - 1$ times) yields singleton multisets $I'' = \{u\}$, $J'' = \{r\}$ with $u \not\succeq r$ yet $D''_x \ge 0, D''_y \ge 0$, forcing $x_u \ge x_r$ and $y_u \ge y_r$, i.e., $u \succeq r$, contradiction. $\square$

---

## Case 4: $C_r$ ($r \ge 2$, $s = r$) and $D_r$ ($r \ge 4$, $s \in \{r-1, r\}$)

- In $C_r$ ($s = r$), with simple roots $\alpha_k = e_k - e_{k+1}$ ($1 \le k \le r-1$) and $\alpha_r = 2e_r$, the radical roots are $e_a + e_b$ ($1 \le a \le b \le r$). Setting $(x, y) := (r - b,\, r - a)$ gives $0 \le x \le y \le r - 1$ ordered componentwise, and the simple-root coordinate at $\alpha_{r-t}$ ($1 \le t \le r-1$) is $\mathbf{1}_{x \ge t} + \mathbf{1}_{y \ge t}$.
- In $D_r$ ($s = r$; $s = r-1$ follows by the diagram automorphism swapping $\alpha_{r-1} \leftrightarrow \alpha_r$), with $\alpha_k = e_k - e_{k+1}$ ($1 \le k \le r-1$) and $\alpha_r = e_{r-1} + e_r$, the radical roots are $e_a + e_b$ ($1 \le a < b \le r$). Setting $(x, y) := (r - b,\, r - a)$ gives $0 \le x < y \le r - 1$ ordered componentwise. For $2 \le t \le r-1$, the $\alpha_{r-t}$-coordinate is $\mathbf{1}_{x \ge t} + \mathbf{1}_{y \ge t}$; the $\alpha_{r-1}$-coordinate is $\mathbf{1}_{x \ge 1}$. Since $y \ge 1$ for every radical root, for equal-size multisets $I, J$ we have
  $$\sum_{u \in I} \mathbf{1}_{x_u \ge 1} - \sum_{r \in J} \mathbf{1}_{x_r \ge 1} = \sum_{u \in I}(\mathbf{1}_{x_u \ge 1} + \mathbf{1}_{y_u \ge 1}) - \sum_{r \in J}(\mathbf{1}_{x_r \ge 1} + \mathbf{1}_{y_r \ge 1}).$$

Thus in both $C_r$ and $D_r$ ($s=r$), setting $\tilde{I} := \biguplus_{u\in I} \{x_u, y_u\}$ and $\tilde{J} := \biguplus_{r\in J} \{x_r, y_r\}$ and defining
$$D(a) := \#\{z \in \tilde{I} : z \ge a\} - \#\{z \in \tilde{J} : z \ge a\},$$
condition (3) is **identically** $D(a) \ge 0$ for all $a \in \{1, \dots, r-1\}$ (with $D(0) = 0$ and $D(a) = 0$ for $a \ge r$).

### Lemma 4.1 ($C_r / D_r$ Pair-Matching Cancellation)
Let $I, J$ be finite multisets of equal size $k \ge 1$ of pairs $(x, y) \in \mathbb{Z}_{\ge 0}^2$ with $x \le y$ and $D(a) \ge 0$ for all $a \ge 0$. If $q^* = (s, \tau) \in I$ satisfies $q^* \not\succeq r$ for all $r \in J$, then there exists $r^* \in J$ such that $(I \setminus \{q^*\}, J \setminus \{r^*\})$ still satisfies $D'(a) \ge 0$ for all $a \ge 0$.

**Proof.** Let $a_0 := \max\{a \in \{0, \dots, s\} : D(a) = 0\}$. Then
$$\#\{z \in \tilde{J} : z \in [a_0, s]\} - \#\{z \in \tilde{I} : z \in [a_0, s]\} = D(s+1) - D(a_0) = D(s+1) \ge 0.$$
Since $x_{q^*} = s \in [a_0, s]$, there exists $r^* \in J$ contributing some $z \in [a_0, s]$. Because $x_{r^*} \le y_{r^*}$, we have $x_{r^*} \le z \le s \le \tau = y_{q^*}$. If $y_{r^*} \le \tau$ then $r^* \preceq q^*$, contradicting $q^* \not\succeq r^*$. Hence $y_{r^*} > \tau \ge s \ge z$, forcing $z = x_{r^*} \in [a_0, s]$. Deleting $(q^*, r^*)$ changes $D(a)$ by:
- $0$ for $a \le x_{r^*}$ (both lose $2$),
- $-1$ for $x_{r^*} < a \le s$ (where $a \in (a_0, s]$, so $D(a) \ge 1 \implies D'(a) \ge 0$),
- $0$ for $s < a \le \tau$ (both lose $1$),
- $+1$ for $\tau < a \le y_{r^*}$,
- $0$ for $a > y_{r^*}$.
Hence $D'(a) \ge 0$ for all $a \ge 0$. $\square$

### Completion of Case 4
Let $q^* = (s, \tau) \in Q$ maximize $y_q$ (so $s \le \tau$, and $x_q \le y_q \le \tau$ for all $q \in Q$). Let $S_J := \{r \in J : y_r > \tau\}$. Notice that every $r \in J \setminus S_J$ satisfies $y_r \le \tau$; by (4), $q^* \not\succeq r$, so $x_r > s$, and therefore $y_r \ge x_r > s$ (contributing $2$ elements $> s$ to $\tilde{J}$).

Also note that for any $r \in S_J$ with $r = \xi_j$ (or any $r \in J$), if $S_J = \{r^*\}$ with $x_{r^*} \le s$, then deleting $(q^*, r^*)$ preserves $D' \ge 0$: letting $a_0 := \max\{a \in \{0,\dots,s\} : D(a) = 0\}$, we get $\#\{z \in \tilde{J} : z \in [a_0, s]\} \ge \#\{z \in \tilde{I} : z \in [a_0, s]\} \ge 1$ (since $x_{q^*} = s$), and the **only** element of $\tilde{J}$ that can lie in $[a_0, s]$ is $x_{r^*}$ (every $r \in J \setminus \{r^*\}$ has $s < x_r \le y_r \le \tau$, and $y_{r^*} > \tau$). Thus $x_{r^*} \in [a_0, s]$, and the exact calculation of Lemma 4.1 gives $D'(a) \ge 0$ for all $a \ge 0$.

Now split on the position of $\xi_i = (x_i, y_i)$ relative to $\tau$ (remembering $q^*$ gives $x_{q^*} = s$, so $\#\{z \in \tilde{I} : z > s\} \le 2m + 1$):

- **Subcase 4a: $y_i \le \tau$.** Then $\tilde{I}$ has $0$ elements $> \tau$. By $D(\tau+1) \ge 0$, $S_J = \emptyset$. Thus every $r \in J$ has both coordinates $> s$, giving $\#\{z \in \tilde{J} : z > s\} = 2m + 2 > 2m + 1 \ge \#\{z \in \tilde{I} : z > s\}$, contradicting $D(s+1) \ge 0$.

- **Subcase 4b: $x_i \le \tau < y_i$.** Then $\tilde{I}$ has exactly $1$ element $> \tau$ (namely $y_i$). By $D(\tau+1) \ge 0$, $|S_J| \le 1$.
  - If $S_J = \emptyset$, then $\#\{z \in \tilde{J} : z > s\} = 2m + 2$, contradicting $D(s+1) \ge 0$.
  - Thus $S_J = \{r^*\}$ for a unique $r^* \in J$. If $x_{r^*} > s$, then $r^*$ contributes $2$ elements $> s$ and all $m$ elements of $J \setminus \{r^*\}$ contribute $2$ elements $> s$, giving $2m + 2 > 2m + 1$, contradicting $D(s+1) \ge 0$. Hence $x_{r^*} \le s$.
  - Could $r^* \in P$? If $r^* \in P$, then $\xi_i \not\succeq r^*$ by (4), so either $y_{r^*} > y_i$ or $x_{r^*} > x_i$. If $y_{r^*} > y_i$, then $\tilde{I}$ has $0$ elements $\ge y_{r^*}$ (since $y_q \le \tau < y_i < y_{r^*}$), giving $D(y_{r^*}) \le -1$, contradiction. If $x_{r^*} > x_i$, then $x_i < x_{r^*} \le s$, so $\tilde{I}$ contains both $x_i \le s$ and $x_{q^*} = s$ (giving $\#\{z \in \tilde{I} : z > s\} \le 2m$), whereas $\tilde{J}$ has only one element $\le s$ (namely $x_{r^*}$, giving $\#\{z \in \tilde{J} : z > s\} = 2m + 1$), contradicting $D(s+1) \ge 0$.
  - Hence $r^* = \xi_j$ (with $x_j \le s < \tau < y_j$ or $x_j \le s = \tau < y_j$). Deleting $(q^*, \xi_j)$ gives $(I', J')$ with $I' = \{\xi_i\} \cup (Q \setminus \{q^*\})$, $J' = P$, size $m \ge 1$, $D' \ge 0$, and $u \not\succeq r$ for all $u \in I', r \in J'$ by (4). Repeatedly applying Lemma 4.1 ($m - 1$ times) yields singleton $\{u\}, \{r\}$ with $u \not\succeq r$ and $D'' \ge 0$, forcing $u \succeq r$, contradiction.

- **Subcase 4c: $\tau < x_i \le y_i$.** Then $\tilde{I}$ has exactly $2$ elements $> \tau$ (namely $x_i, y_i$). By $D(\tau+1) \ge 0$, $\#\{z \in \tilde{J} : z > \tau\} \le 2$, so $|S_J| \le 2$ and every $r \in S_J$ has $x_r \le \tau$ if $|S_J| = 2$.
  - If $|S_J| = 0$: $\#\{z \in \tilde{J} : z > s\} = 2m + 2$, contradicting $D(s+1) \ge 0$.
  - If $|S_J| = 1$, say $S_J = \{r^*\}$: if $x_{r^*} > s$, then $r^*$ contributes $2$ elements $> s$, giving $\#\{z \in \tilde{J} : z > s\} = 2m + 2$, contradicting $D(s+1) \ge 0$. Hence $x_{r^*} \le s$. If $r^* \in P$, then $\xi_i \not\succeq r^*$ and $x_{r^*} \le s \le \tau < x_i$ force $y_{r^*} > y_i$, whence $\tilde{I}$ has $0$ elements $\ge y_{r^*}$ and $D(y_{r^*}) \le -1$, contradiction. Thus $r^* = \xi_j$. Deleting $(q^*, \xi_j)$ gives $(I', J')$ with $D' \ge 0$ and $u \not\succeq r$ for all $u \in I', r \in J'$, contradicting Lemma 4.1 as in Subcase 4b.
  - If $|S_J| = 2$, say $S_J = \{r_1, r_2\}$: then $x_{r_1}, x_{r_2} \le \tau$ (else $\#\{z \in \tilde{J} : z > \tau\} \ge 3 > 2$). Since $\xi_j$ can equal at most one of $r_1, r_2$, at least one element $p \in S_J$ lies in $P$. Then $\xi_i \not\succeq p$ by (4) and $x_p \le \tau < x_i$ force $y_p > y_i$. Since $y_q \le \tau < x_i \le y_i < y_p$ for all $q \in Q$, $\tilde{I}$ has $0$ elements $\ge y_p$, so $D(y_p) \le -1$, contradiction. $\square$

---

## Case 5: Exceptional Types $E_6$ ($s \in \{1, 6\}$) and $E_7$ ($s = 7$)

By the Dynkin diagram automorphism of $E_6$ swapping nodes $1 \leftrightarrow 6$ and $3 \leftrightarrow 5$, $s = 6$ is isomorphic to $s = 1$.

In Bourbaki numbering:
- $E_6$ ($s = 1$): $\Delta(\mathfrak{u}_+)$ consists of the $16$ positive roots with $c_1 = 1$, projected to $\mathbb{Z}_{\ge 0}^5$ on $(\alpha_2, \alpha_3, \alpha_4, \alpha_5, \alpha_6)$.
- $E_7$ ($s = 7$): $\Delta(\mathfrak{u}_+)$ consists of the $27$ positive roots with $c_7 = 1$, projected to $\mathbb{Z}_{\ge 0}^6$ on $(\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5, \alpha_6)$.

Let $\mathrm{ht}(u) := \sum_t u_t$ denote the projected height in $\Pi \setminus \{\alpha_s\}$. Given any putative solution (3)–(4) with $m \ge 1$, choose $q^* \in Q$ maximizing $\mathrm{ht}(q)$. Then:
1. $(q^*, \xi_j, \xi_i)$ is an **admissible triple**: $q^* \not\succeq \xi_j$, $q^* \not\succeq \xi_i$, and $\xi_j \not\succeq \xi_i$.
2. Every $u \in Q \setminus \{q^*\}$ belongs to
   $$Q_{\mathrm{pool}}(q^*, \xi_j, \xi_i) := \{u \in \Delta(\mathfrak{u}_+) : \mathrm{ht}(u) \le \mathrm{ht}(q^*),\; u \not\succeq \xi_j,\; u \not\succeq \xi_i\}.$$
3. Every $p \in P$ belongs to
   $$P_{\mathrm{pool}}(q^*, \xi_j, \xi_i) := \{p \in \Delta(\mathfrak{u}_+) : q^* \not\succeq p,\; \xi_j \not\succeq p,\; \xi_i \not\succeq p\}.$$
   In particular, since $|P| = m \ge 1$, $P_{\mathrm{pool}}(q^*, \xi_j, \xi_i) \neq \emptyset$.

**Certificate criterion.** If there exists $(y, \tau) \in \mathbb{Z}_{\ge 0}^d \times \mathbb{Z}$ such that
$$\text{(i)}\;\; \forall u \in Q_{\mathrm{pool}}:\; y \cdot u \le \tau, \qquad \text{(ii)}\;\; \forall p \in P_{\mathrm{pool}}:\; y \cdot p \ge \tau, \qquad \text{(iii)}\;\; y \cdot (q^* + \xi_i - \xi_j) < \tau,$$
then taking the dot product of (3) with $y \in \mathbb{Z}_{\ge 0}^d$ yields the immediate contradiction
$$0 \le y \cdot \gamma = y \cdot (q^* + \xi_i - \xi_j) + \sum_{u \in Q \setminus \{q^*\}} (y \cdot u) - \sum_{p \in P} (y \cdot p) < \tau + (m-1)\tau - m\tau = 0.$$
*(This argument uses integrality $m \in \mathbb{Z}_{\ge 1}$ so that removing one copy of $q^*$ leaves $|Q \setminus \{q^*\}| = m - 1 \ge 0$.)*

By exact exhaustive verification in [verify.py](verify.py):
- For **$E_6$**, all **$585$** admissible triples $(q^*, \xi_j, \xi_i)$ with $P_{\mathrm{pool}} \neq \emptyset$ are covered by the following **$12$** explicit pairs $(y, \tau) \in \{0,1\}^5 \times \mathbb{Z}$:
  $$([0,1,0,0,0],1),\; ([0,0,0,0,1],1),\; ([0,0,0,1,0],2),\; ([0,1,0,0,0],2),$$
  $$([0,0,1,0,0],1),\; ([0,1,0,0,1],2),\; ([0,0,1,0,0],2),\; ([1,0,0,0,0],2),$$
  $$([1,0,0,0,0],1),\; ([0,0,0,1,0],1),\; ([1,0,0,0,0],0),\; ([1,0,0,0,1],1).$$
- For **$E_7$**, all **$3{,}250$** admissible triples $(q^*, \xi_j, \xi_i)$ with $P_{\mathrm{pool}} \neq \emptyset$ are covered by the following **$26$** explicit pairs $(y, \tau) \in \{0,1\}^6 \times \mathbb{Z}$:
  $$([0,0,0,1,0,0],1),\; ([0,0,0,0,0,1],1),\; ([1,0,0,0,0,0],1),\; ([0,0,1,0,0,0],2),\; ([0,0,0,1,0,0],3),\; ([0,1,0,0,1,0],4),$$
  $$([0,1,0,0,0,0],2),\; ([0,0,0,0,1,0],3),\; ([0,0,0,1,0,0],4),\; ([0,0,1,0,0,0],3),\; ([1,0,0,0,0,0],2),\; ([0,0,0,0,1,0],1),$$
  $$([1,0,0,0,1,0],2),\; ([0,0,1,0,0,1],3),\; ([0,0,0,0,1,0],2),\; ([1,0,0,1,0,0],2),\; ([0,0,0,1,0,0],2),\; ([0,1,0,0,0,1],3),$$
  $$([0,0,0,0,0,1],2),\; ([0,0,1,0,0,0],1),\; ([0,1,0,0,0,0],1),\; ([0,1,0,0,0,0],0),\; ([1,1,0,0,0,0],1),\; ([1,0,0,0,0,1],2),$$
  $$([0,0,1,0,1,0],3),\; ([0,0,0,1,0,1],4).$$

Hence (3)–(4) is impossible for $m \ge 1$ in every cominuscule parabolic of every complex simple Lie algebra. Thus $m = 0$, i.e., $c_\xi = 0$ for all $\xi > \xi_i$ and all $\xi < \xi_j$. $\blacksquare$
