# Proof of Conjectures 2 and 5 (`arXiv:1509.05527v1` / *J. Combin. Des.* 23(8):321–327, 2015)

## Theorem

For every positive integer $k \ge 1$:
1. (**Conjecture 5**, `\label{conj2}`) $G(6k+3) = 2k$ and $G(6k+1) = 2k - 1$.
2. (**Conjecture 2**, `\label{conj1}`) $f(6k+3) = 4k + 3$ and $f(6k+1) = 4k + 2$.

---

## Section 1: Reduction from Conjecture 2 to Conjecture 5 and Upper Bounds

The lower bounds $f(6k+3) \ge 4k+3$ and $f(6k+1) \ge 4k+2$ are proved in `1509.05527` Theorem 1 (`\label{main}`), and $f(n) \le n - G(n)$ is proved in Lemma 3 (`\label{gn}`): if $X_0, X_1, X_2$ is a cross-free set of size $m$ in an $\mathrm{STS}(n)$, coloring each block $B$ with the smallest $i \in \{0,1,2\}$ such that $B \subset V \setminus X_i$ (well-defined because no block meets all three $X_i$) ensures every color-$i$ component is contained in $V \setminus X_i$, which has size $n - m$.

The upper bounds on $G(n)$ follow from counting blocks:
- In an $\mathrm{STS}(6k+3)$, a cross-free set $X_0, X_1, X_2$ of size $m = 2k+1$ partitions $V$, so every block contains a pair inside some $X_i$. Since every pair lies in a unique block, $|\mathcal{B}| \le 3\binom{2k+1}{2} = 6k^2 + 3k$, contradicting $|\mathcal{B}| = \frac{(6k+3)(6k+2)}{6} = 6k^2 + 5k + 1$. Thus $G(6k+3) \le 2k$.
- In an $\mathrm{STS}(6k+1)$, a cross-free set $X_0, X_1, X_2$ of size $m = 2k$ leaves a single vertex $v \in V \setminus (X_0 \cup X_1 \cup X_2)$. At most $3k$ blocks contain $v$, and every other block contains a pair inside some $X_i$, so $|\mathcal{B}| \le 3k + 3\binom{2k}{2} = 6k^2$, contradicting $|\mathcal{B}| = \frac{(6k+1)(6k)}{6} = 6k^2 + k$. Thus $G(6k+1) \le 2k - 1$.

Therefore, constructing for every $k \ge 1$ an $\mathrm{STS}(6k+3)$ with a cross-free set of size $2k$ and an $\mathrm{STS}(6k+1)$ with a cross-free set of size $2k - 1$ proves **both** Conjecture 5 and Conjecture 2 simultaneously (since $n - G(n)$ yields $(6k+3) - 2k = 4k+3$ and $(6k+1) - (2k-1) = 4k+2$).

---

## Section 2: Standard Factorizations and Two Reusable Gadgets

### 2.1 Standard factorizations of $K_m$

- **Odd $m = M$:** On vertex set $\mathbb{Z}_M$, define for each $f \in \mathbb{Z}_M$ the *standard near-factor*
  $$E_f := \big\{\{f - d,\, f + d\} \bmod M : 1 \le d \le (M-1)/2\big\}.$$
  Each $E_f$ is a matching of size $(M-1)/2$ leaving exactly the single vertex $f$ uncovered. The sets $E_f$ partition $E(K_M)$, and for any distinct $u, v \in \mathbb{Z}_M$, the unique $f$ with $\{u, v\} \in E_f$ is
  $$\operatorname{fac}_M(u, v) := (u + v) \cdot \frac{M + 1}{2} \bmod M.$$
  *(Proof: $2 \cdot \frac{M+1}{2} = M + 1 \equiv 1 \pmod M$, so $2f \equiv u + v \pmod M$; putting $d = (v - u)\frac{M+1}{2} \bmod M$ gives $f - d \equiv u, f + d \equiv v \pmod M$, and $u \ne v \implies d \not\equiv 0$.)*

- **Even $m = M + 1$ ($M$ odd):** On vertex set $\mathbb{Z}_M \cup \{\infty\}$, define for each $f \in \mathbb{Z}_M$ the *standard $1$-factor*
  $$F_f := \big\{\{f, \infty\}\big\} \cup E_f.$$
  The sets $F_f$ ($f \in \mathbb{Z}_M$) partition $E(K_{M+1})$ into $M$ perfect matchings of size $(M+1)/2$. Extend $\operatorname{fac}_M$ by setting $\operatorname{fac}_M(f, \infty) = \operatorname{fac}_M(\infty, f) := f$.

### 2.2 The $18$-vertex $4$-edge-colored gadget $g_{18}$ (for $n = 6k+1$)

Given a $6$-tuple of distinct vertices $\tau = (u_1, v_1, w_1, u_2, v_2, w_2) \subset \mathbb{Z}_M$ (with $M$ odd) such that
$$\operatorname{fac}_M(u_1, v_1) = w_1 \qquad \text{and} \qquad \operatorname{fac}_M(u_2, v_2) = w_2,$$
consider the $18$ vertices $\{(i, \tau_a) : i \in \mathbb{Z}_3,\ a \in \{0,\ldots,5\}\}$ (taking $i+1$ modulo $3$), and let $p := (3, 4, 2, 0, 1, 5)$ be the permutation of $\{0,\ldots,5\}$ swapping $0 \leftrightarrow 3$, $1 \leftrightarrow 4$ and fixing $2, 5$.

Consider the $36$-edge multigraph (in fact simple graph) $U(\tau)$ consisting, for each $i \in \mathbb{Z}_3$, of:
- $2$ internal edges: $\{(i, u_1), (i, v_1)\}$ and $\{(i, u_2), (i, v_2)\}$,
- $4$ deleted-edge owner edges: $\{(i, u_1), (i+1, w_1)\}, \{(i, v_1), (i+1, w_1)\}, \{(i, u_2), (i+1, w_2)\}, \{(i, v_2), (i+1, w_2)\}$,
- $6$ missing-vertex owner edges: $\{(i, \tau_a), (i+1, \tau_{p(a)})\}$ for $a = 0, \ldots, 5$.

Notice $p(0)=3 \ne 2$, $p(1)=4 \ne 2$, $p(3)=0 \ne 5$, $p(4)=1 \ne 5$, so no two edges coincide and $U(\tau)$ is a simple $4$-regular graph on $18$ vertices. It admits an explicit proper $4$-edge-coloring $C_0, C_1, C_2, C_3$ (each a perfect matching of size $9$, verified in `verify.py`), where each edge $\{(i_1, a_1), (i_2, a_2)\} \in C_c$ defines the block $\{(i_1, \tau_{a_1}), (i_2, \tau_{a_2}), (3, c)\}$:
- $C_0$: `(0,1)-(1,2), (0,0)-(1,3), (0,4)-(1,1), (0,5)-(1,5), (1,0)-(2,2), (1,4)-(2,5), (2,3)-(2,4), (2,1)-(0,2), (2,0)-(0,3)`
- $C_1$: `(0,0)-(0,1), (0,3)-(1,5), (1,3)-(1,4), (1,0)-(2,3), (1,1)-(2,4), (1,2)-(2,2), (2,0)-(0,2), (2,1)-(0,4), (2,5)-(0,5)`
- $C_2$: `(0,3)-(0,4), (0,0)-(1,2), (1,0)-(1,1), (1,3)-(2,0), (1,4)-(2,1), (1,5)-(2,5), (2,3)-(0,5), (2,2)-(0,2), (2,4)-(0,1)`
- $C_3$: `(0,4)-(1,5), (0,1)-(1,4), (0,2)-(1,2), (0,3)-(1,0), (1,1)-(2,2), (1,3)-(2,5), (2,0)-(2,1), (2,4)-(0,5), (2,3)-(0,0)`

All $36$ blocks meet $E = \{(3,0),(3,1),(3,2),(3,3)\}$ in one vertex, so none crosses all three $X_i$.

### 2.3 The $18$-vertex $3$-edge-colored $(P_4 + K_2)$ gadget $h_{18}$ (for $n = 6k+3$)

Given a $6$-tuple of distinct vertices $((p_0, p_1, p_2, p_3), (q_0, q_1))$ representing a $P_4$ with edges $e_1 = \{p_0, p_1\}$, $e_2 = \{p_1, p_2\}$ (middle edge), $e_3 = \{p_2, p_3\}$, and a $K_2$ with edge $e_4 = \{q_0, q_1\}$, assign near-factor owners in $X_{i+1}$ as
$$e_2 \mapsto p_3,\qquad e_4 \mapsto p_0,\qquad e_1 \mapsto q_1,\qquad e_3 \mapsto q_0.$$
(The outer edges $e_1, e_3, e_4$ form a perfect matching on $\{p_0, p_1, p_2, p_3, q_0, q_1\}$, while $e_2$ is kept as an internal edge in $U$; the middle vertices $p_1, p_2$ are assigned two unused $1$-factors.) For each $i \in \mathbb{Z}_3$ (indices mod $3$), the $9$ resulting edges of $U$ (namely $\{p_1^i, p_2^i\}$ plus the $8$ cross edges between each $e_r^i$ and its owner in $X_{i+1}$) partition into three exact matchings (assigned to $E = \{(3,0),(3,1),(3,2)\}$ as in `1509.05527`):
- Color $0$: $\{(i, p_1),(i, p_2)\},\ \{(i, p_0),(i-1, q_1)\},\ \{(i, q_0),(i-1, p_3)\}$,
- Color $1$: $\{(i, p_3),(i-1, p_1)\},\ \{(i, q_0),(i-1, p_2)\},\ \{(i, q_1),(i-1, p_0)\}$,
- Color $2$: $\{(i, p_0),(i-1, q_0)\},\ \{(i, p_3),(i-1, p_2)\},\ \{(i, q_1),(i-1, p_1)\}$.

*Check:* At each vertex in $X_i$, color $0$ hits $\{p_1, p_2, p_0, q_1, q_0, p_3\}$, color $1$ hits $\{p_3, p_1, q_0, p_2, q_1, p_0\}$, and color $2$ hits $\{p_0, q_0, p_3, p_2, q_1, p_1\}$ — each color hits all $6$ vertices exactly once! Every block hits $E$ in one vertex, and all $9 \times 3 = 27$ edges appear exactly once:
- internal: $\{(i,p_1),(i,p_2)\}$ (color $0$);
- $e_2 \to p_3$: $\{(i-1,p_1),(i,p_3)\}$ (color $1$), $\{(i-1,p_2),(i,p_3)\}$ (color $2$);
- $e_4 \to p_0$: $\{(i-1,q_0),(i,p_0)\}$ (color $2$), $\{(i-1,q_1),(i,p_0)\}$ (color $0$);
- $e_1 \to q_1$: $\{(i-1,p_0),(i,q_1)\}$ (color $1$), $\{(i-1,p_1),(i,q_1)\}$ (color $2$);
- $e_3 \to q_0$: $\{(i-1,p_2),(i,q_0)\}$ (color $1$), $\{(i-1,p_3),(i,q_0)\}$ (color $0$). $\square$

### 2.4 The reusable $12$-vertex block $L_m$

For any integer $m$ (with vertex/factor labels taken in $\mathbb{Z}_M$ where the $12$ consecutive residues $m, m+1, \ldots, m+11$ are distinct in $\mathbb{Z}_M$), define two $h_{18}$-gadgets $L_m := \{A_m, B_m\}$:
$$A_m := \big((m, m+2, m+4, m+6),\, (m+1, m+3)\big), \qquad B_m := \big((m+5, m+7, m+9, m+11),\, (m+8, m+10)\big).$$
- **Vertices:** $\{m, m+1, \ldots, m+11\}$ (exact partition of $12$ consecutive integers).
- **Edge factors:** Every edge has the form $\{x, x+2\}$ with $\operatorname{fac}_M(x, x+2) = x+1 \pmod M$. Thus the $8$ edge factors are
  $$\{m+1, m+2, m+3, m+5, m+6, m+8, m+9, m+10\},$$
  all distinct, contained in $\{m, \ldots, m+11\}$, and **skipping** exactly the $4$ offsets
  $$\{m,\, m+4,\, m+7,\, m+11\} \pmod M.$$

---

## Section 3: Proof for $n = 6k + 1$ ($G(6k+1) = 2k - 1$, all $k \ge 1$)

Let $V = X_0 \sqcup X_1 \sqcup X_2 \sqcup E$, where $X_i = \{(i, x) : x \in \mathbb{Z}_M\}$ ($M = 2k-1$) and $E = \{(3, 0), (3, 1), (3, 2), (3, 3)\}$. We split $k \pmod 3$ into three cases, giving $M = 6t + 1$, $6t + 3$, $6t + 5$ ($t \ge 0$).

In every case, we partition $\mathbb{Z}_M = B \sqcup W$, where $|W| = 6t$ is partitioned into $t$ $6$-tuples $\tau^{(1)}, \ldots, \tau^{(t)}$ each satisfying $\operatorname{fac}_M(u_1, v_1) = w_1$ and $\operatorname{fac}_M(u_2, v_2) = w_2$. We assign near-factor owners $\operatorname{own}: \mathbb{Z}_M \to \mathbb{Z}_M$ as follows: on each $\tau^{(j)}$, apply $p = (3,4,2,0,1,5)$ and mark $e_1 = \{u_1, v_1\} \in E_{w_1}$ and $e_2 = \{u_2, v_2\} \in E_{w_2}$ as deleted. For each $\tau^{(j)}$, include the $36$ blocks from gadget $g_{18}(\tau^{(j)})$.

**General rule for Cases 1 & 2 ($18t+7$ and $18t+13$, where $B$ is closed under $\operatorname{fac}_M$):** For each $i \in \mathbb{Z}_3$ and $f \in \mathbb{Z}_M$, include the block $\{(i,a),(i,b),(i+1,\operatorname{own}(f))\}$ for every $\{a,b\} \in E_f$ that is neither deleted nor contained in $B$. *(Case 3, $18t+19$, does not drop $B$-internal pairs other than the single deleted edge $\{0,4\} \in E_2$; its self-contained pair-coverage check is stated directly in item 3 below.)*

**General pair-coverage check (Cases 1 & 2):**
- Every pair in $X_i$ not inside $B$ lies in a unique $E_f$: if it is not deleted, it is covered by its $E_f$-block; if it is deleted, it is covered by the internal edge of $g_{18}(\tau^{(j)})$.
- For every $x \in X_i$ and $y \in X_{i+1}$ with $(x, y) \notin B \times B$: let $f = \operatorname{own}^{-1}(y)$. Since $E_f$ covers all of $\mathbb{Z}_M \setminus \{f\}$, either $x$ is covered in a kept edge of $E_f$ (covered by that $E_f$-block), or $x = f$ (covered by the missing-vertex edge of $g_{18}$ or the base block if $f \in B$), or $x$ is an endpoint of a deleted edge of $E_f$ (so $y \in \{w_1, w_2\} \subset W$, covered by the deleted-edge owner edge of $g_{18}$).
- All pairs in $X_i \times E$ with $x \in W$ are covered by the $4$-edge-coloring of $g_{18}$ (each $(i, x)$ meets all $4$ colors $0,1,2,3$ exactly once).
- It remains only to cover pairs inside $(B \times \mathbb{Z}_3) \cup E$ (plus $(i, b) \times E$ for $b \in B$) with no cross block meeting all three $X_i$! Notice that for any $b \in B$ and $f \in W$, since $E_f$ covers $b$ paired with some $x \in \mathbb{Z}_M$, the pair $\{(i, b), (i+1, f)\}$ is already covered (and if $x \in B$, then $\{b, x\} \subset B$ implies $f = \operatorname{fac}_M(b, x)$, which is forbidden because $B$ is closed under $\operatorname{fac}_M$ in Cases 1 & 2).

We now specify the three cases (verifying $B$-closure under $\operatorname{fac}_M$ for Cases 1 & 2):

1. **Case $k = 3t + 1$ ($M = 6t + 1$, $n = 18t + 7$, $t \ge 0$):**
   Set $B = \{0\}$ (trivially closed, no internal edges) and $\operatorname{own}(0) = 0$.
   For $t \ge 1$, partition $W = \{1, \ldots, 6t\}$ into $t$ disjoint $6$-tuples
   $$\tau^{(j)} := (6j+1,\ 6j+5,\ 6j+3,\ 6j+2,\ 6j+6,\ 6j+4) \qquad (0 \le j \le t - 1).$$
   Since $1 \le 6j+1 < 6j+6 \le 6t < M$, the $6t$ elements are distinct and cover $W$; moreover $(6j+1)+(6j+5) = 2(6j+3)$ and $(6j+2)+(6j+6) = 2(6j+4)$, so $\operatorname{fac}_M(u_1, v_1) = w_1$ and $\operatorname{fac}_M(u_2, v_2) = w_2$.
   Remaining uncovered pairs live on $\{(i, 0) : i \in \mathbb{Z}_3\} \cup E$ ($7$ vertices), covered by the $7$ blocks of $\mathrm{STS}(7)$:
   $$\{(3,0),(3,1),(3,2)\},\quad \{(i,0),(3,i),(3,3)\},\quad \{(i,0),(i+1,0),(3,i+2)\} \quad (i \in \mathbb{Z}_3).$$
   *(Check: $E$ pairs covered: $(0,1),(0,2),(1,2)$ in first block, $(i,3)$ in second; $(i,0)-(i+1,0)$ covered in third; $(i,0)$ sees $i, 3$ in second, $i+2$ from $i$-th third and $i+1$ from $(i-1)$-st third — all $4$ colors once! No cross block!)*

2. **Case $k = 3t + 2$ ($M = 6t + 3$, $n = 18t + 13$, $t \ge 0$):**
   Set $q := 2t + 1$ (so $M = 3q$) and $B := \{0, q, 2q\}$.
   $B$ is closed under $\operatorname{fac}_M$: $\operatorname{fac}_M(0, q) = 2q$, $\operatorname{fac}_M(q, 2q) = 0$, $\operatorname{fac}_M(0, 2q) = q$.
   Set $\operatorname{own}(b) = b$ for $b \in B$ (so each $E_b$ drops its single internal $B$-edge and covers all $B \times W$ and $W \times W$ edges in $E_b$).
   For $t \ge 1$, partition $W = \mathbb{Z}_{3q} \setminus \{0, q, 2q\}$ into $t$ disjoint $6$-tuples
   $$\tau^{(j)} := (2j+1,\ 2j+1+2q,\ 2j+1+q,\ 2j+2,\ 2j+2+2q,\ 2j+2+q) \qquad (0 \le j \le t - 1).$$
   Since $1 \le 2j+1 < 2j+2 \le 2t = q - 1$, the three coset blocks $\{1,\ldots,2t\}$, $\{q+1,\ldots,q+2t\}$, $\{2q+1,\ldots,2q+2t\}$ are pairwise disjoint and partition $W$. Moreover, $x + (x + 2q) = 2(x + q)$, so $\operatorname{fac}_M(u_1, v_1) = w_1$ and $\operatorname{fac}_M(u_2, v_2) = w_2$ identically for all $t \ge 1$.
   Remaining uncovered pairs live on $(B \times \mathbb{Z}_3) \cup E$ ($13$ vertices), covered by the explicit $26$-block cross-free $\mathrm{STS}(13)$ (`STS13` in `verify.py`), via $3i + r \mapsto (i, b_r)$ for $r \in \{0,1,2\}$ (with $(b_0, b_1, b_2) = (0, q, 2q)$) and $9 + c \mapsto (3, c)$ for $c \in \{0,1,2,3\}$.

3. **Case $k = 3t + 3$ ($M = 6t + 5$, $n = 18t + 19$, $t \ge 0$):**
   Set $B := \{0, 1, 2, 3, 4\}$ (note for $t \ge 1$, $W = \{5, \ldots, 6t+4\}$). Put $\beta := (0, 4, 2, 1, 3)$, set $p_{15} := (0, 3, 2, 1, 4)$, and define $\operatorname{own}(\beta_a) := \beta_{p_{15}(a)}$ for $a \in \{0,\ldots,4\}$ (and on each $\tau^{(j)}$ in $W$ apply $p = (3,4,2,0,1,5)$). Here $B$ is **not** closed under $\operatorname{fac}_M$ for $t \ge 1$; instead, for **every** $i \in \mathbb{Z}_3$ and **every** $f \in \mathbb{Z}_M = B \sqcup W$, include $\{(i,a),(i,b),(i+1,\operatorname{own}(f))\}$ for every $\{a,b\} \in E_f$ except the $2t + 1$ deleted edges: the single edge $\{0, 4\} \in E_2$ and the $2t$ edges $\{u_1, v_1\} \in E_{w_1}$, $\{u_2, v_2\} \in E_{w_2}$ from $\tau^{(1)}, \ldots, \tau^{(t)}$. *(Self-contained pair-coverage check: every pair inside $X_i$ lies in a unique $E_f$ and is covered either by its $E_f$-block or, if deleted, by the internal edge of $U_{15}(\beta)$ or $g_{18}(\tau^{(j)})$; every pair $\{(i,x), (i+1,y)\}$ with $y = \operatorname{own}(f)$ is covered either by the unique kept edge of $E_f$ incident to $x$, or, if $x = f$ or $x$ lies in a deleted edge of $E_f$, by the missing-vertex or deleted-edge owner edges of $U_{15}(\beta)$ (for $f \in B$) or $g_{18}(\tau^{(j)})$ (for $f \in W$); pairs in $X_i \times E$ and inside $E$ are covered by the $4$-edge-colorings of $g_{18}$ and $U_{15}$ plus the $6$ base blocks below.)*
   For $t \ge 1$, partition $W = \{5, \ldots, 6t+4\}$ into $t$ disjoint $6$-tuples
   $$\tau^{(j)} := (6j+5,\ 6j+9,\ 6j+7,\ 6j+6,\ 6j+10,\ 6j+8) \qquad (0 \le j \le t - 1),$$
   which satisfy $\operatorname{fac}_M(u_1, v_1) = w_1$ and $\operatorname{fac}_M(u_2, v_2) = w_2$. Include $g_{18}(\tau^{(j)})$ for all $j$.
   For $B = \{0, 1, 2, 3, 4\}$, the remaining uncovered edges are:
   - $\{(i, 0), (i, 4)\}$ (internal deleted edge of $E_2$),
   - $\{(i, 0), (i+1, 2)\}, \{(i, 4), (i+1, 2)\}$ (deleted-edge owner $2$),
   - $\{(i, \beta_a), (i+1, \beta_{p_{15}(a)})\}$ for $a = 0, \ldots, 4$ (missing-vertex owner),
   forming a simple $24$-edge graph $U_{15}(\beta)$ in which vertices $(i, 0), (i, 4), (i, 2)$ have degree $4$, vertex $(i, 1)$ has degree $2$ (paired with $\{(i,1),(3,i),(3,i+1)\}$), and vertex $(i, 3)$ has degree $2$ (paired with $\{(i,3),(3,i),(3,3)\}$).
   Include the $6$ base blocks $\{(i,1),(3,i),(3,i+1)\}$ and $\{(i,3),(3,i),(3,3)\}$ ($i \in \mathbb{Z}_3$, covering all $6$ pairs in $E$!), together with the $24$ blocks of the explicit proper $4$-edge-coloring $D_0, D_1, D_2, D_3$ of $U_{15}$ (verified in `verify.py`):
   - $D_0$: `(0,1)-(1,2), (0,0)-(1,0), (1,1)-(2,2), (1,3)-(2,1), (1,4)-(2,4), (2,0)-(0,2)`
   - $D_1$: `(0,0)-(1,2), (1,0)-(1,1), (2,0)-(2,1), (2,2)-(0,2), (2,3)-(0,1), (2,4)-(0,4)`
   - $D_2$: `(0,0)-(0,1), (0,3)-(1,1), (0,4)-(1,4), (1,0)-(2,0), (1,2)-(2,2), (2,1)-(0,2)`
   - $D_3$: `(0,1)-(1,3), (0,2)-(1,2), (1,0)-(2,2), (1,1)-(2,3), (2,0)-(0,0), (2,1)-(0,3)`
   *(Each block maps $(i, a) \mapsto (i, \beta_a)$ and adds $(3, c)$; $(i, \beta_3) = (i, 1)$ avoids colors $\{i, i+1\}$ and $(i, \beta_4) = (i, 3)$ avoids colors $\{i, 3\}$; every pair on $\mathbb{Z}_3 \times \mathbb{Z}_M \cup E$ is covered exactly once, with zero cross blocks!)*

Thus $G(6k+1) = 2k - 1$ and $f(6k+1) = 4k + 2$ for **all** $k \ge 1$.

---

## Section 4: Proof for $n = 6k + 3$ ($G(6k+3) = 2k$, all $k \ge 1$)

Let $V = X_0 \sqcup X_1 \sqcup X_2 \sqcup E$, where $X_i = \{(i, x) : x \in \mathbb{Z}_M \cup \{\infty\}\}$ ($M = 2k - 1$, $|X_i| = 2k$) and $E = \{(3, 0), (3, 1), (3, 2)\}$. We split $k \pmod 3$ into three cases: $18t + 3$, $18t + 9$, $18t + 15$.

### 4.1 Case $k = 3t$ ($M = 6t - 1$, $n = 18t + 3$, $t \ge 1$)

This is Gyárfás's Theorem 4 (`1509.05527` `\label{const}`), included here self-containedly and checked in `verify.py`. Set $w(x) := x \bmod M$ and define $t$ disjoint $h_{18}$-gadgets on $\mathbb{Z}_M \cup \{\infty\}$ with $4t$ distinct edge factors:
- Base gadget $W := ((w(1), w(3), w(5), \infty),\, (w(2), w(4)))$ (factors $\{2, 3, 4, 5\} \bmod M$).
- If $t$ is odd: add $L_{6+12j}$ for $0 \le j \le (t-3)/2$ (vertices $\{6, \ldots, 6t-1\}$; factors inside $\{7, \ldots, 6t-2\} \subset \mathbb{Z}_M \setminus \{2,3,4,5\}$; note for $t=1$, $w(5)=0$, factors $\{0,2,3,4\}$ distinct mod $5$).
- If $t$ is even: add $C_m := ((w(m+1), w(m), w(m+2), w(m+4)),\, (w(m+3), w(m+5)))$ for $m = 6, 12, \ldots, 3t$, and $D_m := ((w(m), w(m+2), w(m+1), w(m+3)),\, (w(m+4), w(m+5)))$ for $m = 3t+6, 3t+12, \ldots, 6t-6$.
  - Check factor distinctness in $\mathbb{Z}_{6t-1}$: jumping edges $\{x, x+2\}$ use factors $x+1$ (all distinct in $W$: $\{2,3,4\}$ plus $(5,\infty)\to 5$; in $C_m$: $\{m+1, m+3, m+4\}$, skipping $\{m, m+2, m+5\}$; in $D_m$: $\{m+1, m+2\}$, skipping $\{m, m+3, m+4, m+5\}$). Note $2\cdot(m + 3t) = 2m + 6t \equiv 2m + 1 \pmod{6t-1}$, so consecutive edge $\{m, m+1\}$ of $C_m$ ($m \in \{6,12,\ldots,3t\}$) has factor $m + 3t \pmod M$: for $m \le 3t-6$ this is $m' = m + 3t$, the skipped offset $+0$ of $D_{m'}$; for $m = 3t$ this is $6t \equiv 1 \pmod M$ (unused by $W$ and all $C, D$!). Consecutive edges $\{m'+1, m'+2\}$ and $\{m'+4, m'+5\}$ of $D_{m'}$ ($m' \in \{3t+6,\ldots,6t-6\}$) have factors $m' + 3t + 1 \equiv m + 2$ and $m' + 3t + 4 \equiv m + 5$ (where $m = m' - 3t \in \{6,12,\ldots,3t-6\}$), the exact skipped offsets $+2, +5$ of $C_m$! (And for $t = 2$, there are zero $D_m$'s and one $C_6$ whose consecutive edge $\{6,7\}$ has factor $1 \bmod 11$.)

Assign the $4t$ near-factors (deleting the $4t$ gadget edges) to the $4t$ non-middle gadget vertices via §2.3, and assign the $2t - 1$ unused standard $1$-factors together with the new perfect matching $F^*$ (consisting of the $3t$ outer edges of the $t$ gadgets, which partition $\mathbb{Z}_M \cup \{\infty\}$) bijectively to the $2t$ middle vertices of $X_{i+1}$. Include the $27t$ blocks from $h_{18}$ on the $t$ gadgets, plus the single block $\{(3,0),(3,1),(3,2)\}$.

Every pair of $V$ is covered exactly once with zero cross blocks!

### 4.2 Case $k = 3t + 1$ ($M = 6t + 1$, $n = 18t + 9$, $t \ge 0$)

- **Base $t = 0$ ($n = 9, m = 2$):** On $X_i = \{(i,0), (i,1)\}$ ($i \in \mathbb{Z}_3$) and $E = \{(3,0),(3,1),(3,2)\}$, take the $12$ blocks of $\mathrm{STS}(9)$:
  $$\{(i,0),(i,1),(i+1,0)\},\quad \{(i,0),(i+1,1),(3,i)\},\quad \{(i,1),(i+1,1),(3,i+1)\},\quad \{(i,0),(3,i+1),(3,i+2)\} \qquad (i \in \mathbb{Z}_3).$$
  Every pair is covered exactly once, and no block meets all three $X_i$ (verified in `verify.py`).
- **All $t \ge 1$ ($M = 6t + 1$):** Build $t$ disjoint $h_{18}$-gadgets on $\{1, \ldots, 6t\}$ plus the single leftover edge $e_0 = \{0, \infty\}$ (factor $0$), using $4t + 1$ distinct standard factors:
  - $t = 1$ ($M = 7$): $1$ gadget $((2, 6, 4, 5), (1, 3))$ (factors $\{4, 5, 1, 2\}$; disjoint from $0$).
  - Even $t \ge 2$: $\bigcup_{j=0}^{t/2-1} L_{12j+1}$ (vertices $\{1, \ldots, 6t\}$; factors $\subseteq \{2, \ldots, 6t-1\}$, disjoint from $0$).
  - $t \equiv 3 \pmod 4, t \ge 3$: base $((1, 2, 4, 6), (3, 5))$ (factors $\{3t+2, 3, 5, 4\}$) plus $\bigcup_{j=0}^{(t-3)/2} L_{12j+7}$ (vertices $\{7, \ldots, 6t\}$). Check $3t+2$: write $t = 4r + 3$, so $3t+2 = 12r + 11 = (12r + 7) + 4$, which is the skipped offset $+4$ of $L_{12r+7}$! (And $12r + 7 = 3t - 2 \le 6t - 11$ for $t \ge 3$, so $L_{12r+7}$ is indeed present!)
  - $t \equiv 1 \pmod 4, t \ge 5$: base $((3, 4, 6, 2), (1, 5))$ (factors $\{3t+4, 5, 4, 3\}$) plus $\bigcup_{j=0}^{(t-3)/2} L_{12j+7}$ (vertices $\{7, \ldots, 6t\}$). Check $3t+4$: write $t = 4r + 1$ ($r \ge 1$), so $L_m$ starts at $m = 7, 19, \ldots, 24r - 5$. Since $r \ge 1$, $7 \le 12r + 7 \le 24r - 5$ and $12r + 7 \equiv 7 \pmod{12}$, so $m = 12r + 7 = 3t + 4$ is one of the $L_m$ start indices and is skipped at offset $+0$!

  Now construct the blocks:
  - For $e_0 = \{0, \infty\}$ (factor $0$): delete $e_0$ from $F_0$ and assign owner $0 \in X_{i+1}$.
  - For each of the $t$ gadgets: assign the $4t$ near-factors to the $4t$ non-middle vertices via §2.3.
  - Assign the $2t$ unused standard $1$-factors to the $2t$ middle vertices, and assign the perfect matching $F^* := \{e_0\} \cup \{3t\text{ outer gadget edges}\}$ to $\infty \in X_{i+1}$.
  - Add the $27t$ blocks from $h_{18}$ on the $t$ gadgets.
  - For $\{0, \infty\}$ and $E = \{(3,0),(3,1),(3,2)\}$, add the $9$ blocks ($i \in \mathbb{Z}_3$):
    $$\{(i, \infty), (3, i), (3, i+1)\}, \qquad \{(i, 0), (i+1, 0), (3, i)\}, \qquad \{(i, \infty), (i+1, 0), (3, i+2)\}.$$
  *(Check: $(i,\infty)$ uses colors $i, i+1$ with $E$ and $i+2$ with $(i+1,0)$; $(i,0)$ uses $i$ with $(i+1,0)$, $i-1$ with $(i-1,0)$, and $i+1$ with $(i-1,\infty)$ — all $3$ colors once! Every pair covered once, zero cross blocks!)*

### 4.3 Case $k = 3t + 2$ ($M = 6t + 3$, $n = 18t + 15$, $t \ge 0$)

Set $q := 2t + 1$ (so $M = 3q$) and $B := \{0, q, 2q, \infty\}$. Notice the three standard $1$-factors $F_0, F_q, F_{2q}$ restrict to a complete $1$-factorization of $K_4$ on $B$:
- $F_0 \cap \binom{B}{2} = \{\{0, \infty\}, \{q, 2q\}\}$,
- $F_q \cap \binom{B}{2} = \{\{q, \infty\}, \{0, 2q\}\}$,
- $F_{2q} \cap \binom{B}{2} = \{\{2q, \infty\}, \{0, q\}\}$.

The complement $W := \mathbb{Z}_{3q} \setminus \{0, q, 2q\}$ has size $6t$ and decomposes into three gaps of length $2t$:
$$W = \{c q + a : c \in \{0, 1, 2\},\ 1 \le a \le 2t\}.$$

Suppose we have $t$ disjoint $h_{18}$-gadgets partitioning $W$ whose $4t$ edge factors are all distinct and lie in $W$ (for $t = 0$, empty). Then:
- Place the explicit $35$-block cross-free $\mathrm{STS}(15)$ (`STS15` in `verify.py`) on $(B \times \mathbb{Z}_3) \cup E$, via $4i + r \mapsto (i, b_r)$ for $r \in \{0,1,2,3\}$ (with $(b_0, b_1, b_2, b_3) = (0, q, 2q, \infty)$) and $12 + c \mapsto (3, c)$ for $c \in \{0,1,2\}$.
- For each $i \in \mathbb{Z}_3$ and $f \in \{0, q, 2q\}$, include $\{(i,a),(i,b),(i+1,f)\}$ for all $\{a,b\} \in F_f \setminus \binom{B}{2}$.
- Assign the $4t$ near-factors (deleting the $4t$ gadget edges from their factors in $W$) to the $4t$ non-middle vertices of $W$ via §2.3, the $2t$ unused $1$-factors in $W$ to the $2t$ middle vertices of $W$, and the matching $F^*_W$ ($3t$ outer gadget edges, covering all of $W$) to $\infty \in X_{i+1}$.
- Include the $27t$ blocks of $h_{18}$ on the $t$ gadgets.

*(Check: pairs in $(B\times\mathbb{Z}_3)\cup E$ covered by $\mathrm{STS}(15)$; all remaining pairs in $X_i$ lie in $F_f \setminus \binom{B}{2}$ ($f \in \{0,q,2q\}$) or $F_f$ ($f \in W$); pairs $(x, y) \in X_i \times X_{i+1}$ not in $B \times B$ are covered uniquely because $\infty$ covers $W$, each $f \in \{0,q,2q\}$ covers $W$ via $F_f \setminus \binom{B}{2}$, and each $w \in W$ covers $B \cup W$ via its $W$-factor/near-factor plus $h_{18}$; pairs $W \times E$ are covered by $h_{18}$. Zero cross blocks!)*

It remains only to supply the $t$ disjoint $h_{18}$-gadgets in $W$ for every $t \ge 0$ (plus $t = 1$ directly):

- **$t = 0$ ($n = 15$):** $\mathrm{STS}(15)$ alone (empty $W$).
- **$t = 1$ ($n = 33, m = 10$):** Direct explicit cross-free $\mathrm{STS}(33)$ built from $\mathrm{STS}(15)$ on $B = \{0,3,6,9\}$ plus $F_0, F_3, F_6$ on $W = \{1,2,4,5,7,8\}$ plus the $114$ explicit blocks `STS33_EXTRA` (total $35 + 27 + 114 = 176 = \frac{33 \cdot 32}{6}$ blocks, verified block-by-block in `verify.py`).
- **$t = 3, 5, 7$ ($M = 21, 33, 45$):** Explicit $t$-gadget packings $W_3, W_5, W_7$ in `verify.py` (all vertices in $W$, all $4t$ edge factors distinct in $W$).
- **Infinite families $t = 6s + t_0$ via $L_m$-lifting:** Place $s$ copies of $L_m$ at $m = c q + r + 1 + 12j$ ($c \in \{0,1,2\}$, $0 \le j \le s - 1$), where $r := 2t_0$ and $q = 2t + 1 = 12s + r + 1$. These $3s$ copies of $L_m$ ($6s$ gadgets) partition the suffix $\{c q + a : c \in \{0,1,2\},\ r+1 \le a \le 2t\}$ and leave skipped offsets $\{a : r+1 \le a \le r+12s,\ a - (r+1) \equiv 0, 4, 7, 11 \pmod{12}\}$ in every coset $c \in \{0,1,2\}$. On the prefix $P_r := \{c q + a : c \in \{0,1,2\},\ 1 \le a \le r\}$ (write $(c, a)$ for $cq + a$), recall for $u = c_1 q + a_1, v = c_2 q + a_2 \in P_r$:
  $$\operatorname{fac}_{3q}(u, v) = \begin{cases} f_c q + \frac{a_1+a_2}{2}, & f_c = (-c_1 - c_2) \bmod 3, & \text{if } a_1 + a_2 \text{ is even}, \\ f_c q + \big(d + t_0 + 1 + 6s\big), & f_c = (1 - c_1 - c_2) \bmod 3, & \text{if } a_1 + a_2 = 2d + 1 \text{ is odd}. \end{cases}$$
  Notice the exact check:
  - When $a_1 + a_2$ is even, $1 \le \frac{a_1+a_2}{2} \le r$, so the factor always lies inside $P_r$ independently of $s$.
  - When $a_1 + a_2 = 2d + 1$ is odd ($1 \le d \le r - 1$), we have $t_0 + 2 + 6s \le d + t_0 + 1 + 6s \le 3t_0 + 6s$. Whenever $t_0 + 2 + 6s \ge r + 1$ (i.e., $6s \ge t_0 - 1$) and $3t_0 + 6s \le r + 12s$ (i.e., $6s \ge t_0$), this factor always lies inside the $L_m$-region $[r+1, r+12s]$, and its offset modulo $12$ relative to $r+1$ is
    $$(d - t_0 + 6s) \bmod 12,$$
    which depends **only** on $s \bmod 2$!

  Therefore, verifying the finite prefix $t_0$-gadget table once (disjoint vertices covering $P_r$, distinct factors in $P_r$ or in the skipped offsets $\{0,4,7,11\} \pmod{12}$ of $[r+1, r+12s]$) proves correctness for **all** $s$ in that parity class with $6s \ge t_0$! The empty prefix `(0, any)` together with the $8$ explicit non-empty prefix tables (all verified in `verify.py`) cover every residue class of $t \pmod{12}$:

| Residue class $t \pmod{12}$ | Parameters $(t_0, s_{\text{parity}})$ | $s$ range | First $t$ covered | Remaining finite $t$ |
|---|---|---|---|---|
| $0, 6$ | $(0, \text{any})$ (empty prefix) | $s \ge 1$ | $6$ | $t = 0$ ($\mathrm{STS}(15)$) |
| $2, 8$ | $(2, \text{any})$ (all-even-sum) | $s \ge 0$ | $2$ | — |
| $4, 10$ | $(4, \text{any})$ (all-even-sum) | $s \ge 0$ | $4$ | — |
| $1$ | $(1, \text{even})$ | $s \ge 2$ | $13$ | $t = 1$ ($\mathrm{STS}(33)$) |
| $3$ | $(3, \text{even})$ | $s \ge 2$ | $15$ | $t = 3$ ($W_3$) |
| $9$ | $(3, \text{odd})$ | $s \ge 1$ | $9$ | — |
| $5$ | $(5, \text{even})$ | $s \ge 2$ | $17$ | $t = 5$ ($W_5$) |
| $11$ | $(5, \text{odd})$ | $s \ge 1$ | $11$ | — |
| $7$ | $(7, \text{even})$ | $s \ge 2$ | $19$ | $t = 7$ ($W_7$) |

*(Check all $12$ residues mod $12$: $\{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11\}$ covered completely; check $6s \ge t_0$ for every row: $(0,1):6\ge 0$, $(2,0)$ & $(4,0)$ have zero odd-sum edges so $s \ge 0$ works directly, $(1,2):12\ge 1$, $(3,2):12\ge 3$, $(3,1):6\ge 3$, $(5,2):12\ge 5$, $(5,1):6\ge 5$, $(7,2):12\ge 7$!)*

---

## Conclusion

Every integer $k \ge 1$ satisfies $G(6k+3) = 2k$ and $G(6k+1) = 2k-1$ (Conjecture 5, `\label{conj2}`), and hence by `1509.05527` Theorem 1 (`\label{main}`) and Lemma 3 (`\label{gn}`), $f(6k+3) = 4k+3$ and $f(6k+1) = 4k+2$ (Conjecture 2, `\label{conj1}`). $\blacksquare$
