# Disproof of Eriksson's Conjecture 4 (`arXiv:math/0401175v1`)

**Result:** **FALSE.** There is **no** universal upper bound on the number of vertices of the phylogenetic polytope $P_T$ as $T$ ranges over full (proper) rooted binary trees. Explicitly, we construct a family of full rooted binary trees $\{\widehat{T}_{2r}\}_{r \ge 1}$ (every non-leaf has **exactly $2$ children**; $|V(\widehat{T}_{2r})| = 20r^2 + 14r + 1$) such that
$$|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1 \qquad \text{for every integer } r \ge 1.$$
*(As an immediate corollary, the second sentence of Conjecture 4 — that $|\operatorname{vert}(P_T)|$ is unbounded for arbitrary trees — holds as well.)*

All finite lemmas, closed forms, strict-uniqueness certificates, and explicit witness labelings for $r = 1, \dots, 8$ are verified by the pure-stdlib, exact-integer script [verify.py](file:///Users/kolin/Documents/open-math/targets/eriksson-0401175-binary-polytope/verify.py) (zero floats, zero complex numbers, zero `/`, zero `**`, zero `pow()`, AST self-audited).

---

## 1. Reduction of the Face $P_S \cap \{a_{11} = 0\}$ to a Piecewise-Linear Recurrence

For any finite rooted full binary tree $S$ with root $r_S$, leaf set $V_{\mathrm{leaf}}(S)$, and internal (non-leaf) vertex set $V_{\mathrm{int}}(S)$, each labeling $x : V(S) \to \{0,1\}$ defines an edge-count vector
$$a(S, x) = (a_{00}, a_{01}, a_{10}, a_{11}) \in \mathbb{Z}_{\ge 0}^4, \qquad \sum_{i,j} a_{ij} = |V(S)| - 1.$$
A labeling satisfies $a_{11}(S, x) = 0$ if and only if $I = x^{-1}(1)$ is an independent set of $S$. For any such labeling, set $x_{\mathrm{int}}(S, x) := |I \cap V_{\mathrm{int}}(S)|$ and $y_{\mathrm{leaf}}(S, x) := |I \cap V_{\mathrm{leaf}}(S)|$. Then:
- every vertex in $I \setminus \{r_S\}$ has a $0$-labeled parent, so $a_{01} = x_{\mathrm{int}} + y_{\mathrm{leaf}} - x(r_S)$;
- every vertex in $I \cap V_{\mathrm{int}}(S)$ has two $0$-labeled children, so $a_{10} = 2 x_{\mathrm{int}}$.

For any real $t \in [2, 3]$, define $\Phi_t(S, x) := t \cdot x_{\mathrm{int}}(S, x) + y_{\mathrm{leaf}}(S, x)$ and
$$A_S(t) := \max_{\substack{a_{11}=0 \\ x(r_S)=0}} \Phi_t(S, x), \qquad B_S(t) := \max_{\substack{a_{11}=0 \\ x(r_S)=1}} \Phi_t(S, x),$$
$$M_S(t) := \max\bigl(A_S(t), B_S(t)\bigr), \qquad g_S(t) := B_S(t) - A_S(t).$$
Writing $u^+ := \max(0, u)$, these satisfy the exact DP recurrence:
- For a single leaf $L$: $A_L(t) = 0$, $B_L(t) = 1$, $M_L(t) = 1$, $g_L(t) = 1$.
- For $S = (S_1, S_2)$ (new root $r_S$ with children $r_{S_1}, r_{S_2}$):
  $$A_S(t) = M_{S_1}(t) + M_{S_2}(t), \qquad B_S(t) = t + A_{S_1}(t) + A_{S_2}(t),$$
  $$g_S(t) = t - g_{S_1}^+(t) - g_{S_2}^+(t), \qquad M_S(t) = A_S(t) + g_S^+(t).$$

### Lemma 1 (Supporting Hyperplanes of $P_S$)
Let $S = (L, T)$ be a rooted full binary tree with $g_T(t) \ge 1$ for all $t \in [2, 3]$. Fix any rational $t = p/q \in (2, 3)$ with $p, q \in \mathbb{Z}_{>0}$, choose an integer $M > 2q |V(S)|$, and set
$$w(p, q, M) := (0,\, 2q,\, p - q,\, -M) \in \mathbb{Z}^4.$$
Then every maximizer $x^*$ of $w(p, q, M) \cdot a(S, x)$ over $x \in \{0,1\}^{|V(S)|}$ satisfies $a_{11}(S, x^*) = 0$ and $x^*(r_S) = 0$, with maximum value $2q\bigl(1 + M_T(t)\bigr)$. Moreover, if $M_T$ is locally linear near $t$ with slope $s$, then every maximizer satisfies $a_{10}(S, x^*) = 2s$.

*Proof.* Since $t \in (2, 3)$, we have $0 < q < p - q < 2q$. Any labeling with $a_{11} \ge 1$ gets score at most $2q(|V(S)| - 2) - M < 0 = w \cdot a(S, \mathbf{0})$ (as each non-$11$ edge contributes at most $2q$), so every maximizer has $a_{11} = 0$. For any labeling with $a_{11} = 0$,
$$w \cdot a(S, x) = 2q\bigl(x_{\mathrm{int}} + y_{\mathrm{leaf}} - x(r_S)\bigr) + 2(p - q) x_{\mathrm{int}} = 2q\bigl(\Phi_t(S, x) - x(r_S)\bigr).$$
Since $g_T(t) \ge 1$ and $g_L(t) = 1$, we have $g_S(t) = t - 1 - g_T(t) \le t - 2 < 1$, so $B_S(t) - 1 = A_S(t) + g_S(t) - 1 < A_S(t)$. Hence every maximizer has $x^*(r_S) = 0$, attaining $2q A_S(t) = 2q(1 + M_T(t))$. Finally, if $x^*$ maximizes $w \cdot a(S, x)$ at $t$ and $M_T$ is linear with slope $s$ on $[t - \varepsilon, t + \varepsilon] \subset (2, 3)$, then for all $t' \in [t - \varepsilon, t + \varepsilon]$,
$$1 + M_T(t') \ge \Phi_{t'}(S, x^*) = \Phi_t(S, x^*) + (t' - t) x_{\mathrm{int}}(S, x^*) = 1 + M_T(t) + (t' - t) x_{\mathrm{int}}(S, x^*).$$
Since both sides agree at $t$ and $M_T(t') - M_T(t) = s(t' - t)$, letting $t' \to t^{\pm}$ yields $x_{\mathrm{int}}(S, x^*) = s$, so $a_{10}(S, x^*) = 2s$. $\square$

---

## 2. Explicit Construction of $\widehat{T}_{2r}$ and Closed-Form Proof

Define full rooted binary trees recursively using the binary join $(S_1, S_2)$:
- $C_1 := (L, L)$ ($3$ vertices), $C_2 := (C_1, C_1)$ ($7$ vertices).
- $U_0 := L$; for $k \ge 1$, set $V_{k-1} := (L, U_{k-1})$ and $U_k := (C_2, V_{k-1})$ ($|V(U_k)| = 10k + 1$).
- $T_1 := U_1$; for $m \ge 2$, set $T_m := (U_m, T_{m-1})$.
- For every integer $r \ge 1$, set $\widehat{T}_{2r} := (L, T_{2r})$.

Every non-leaf of $\widehat{T}_{2r}$ has exactly $2$ children, and
$$|V(\widehat{T}_{2r})| = 2 + \sum_{k=1}^{2r} (10k + 1) + (2r - 1) = 20r^2 + 14r + 1.$$

### Lemma 2 (Closed Form of $U_k$ on $[2, 3]$)
For every $t \in [2, 3]$, set $h_k(t) := \max\bigl(0,\, k(t - 3) + 1\bigr)$ for $k \ge 2$. Then on all of $[2, 3]$:
1. $g_{C_1}(t) = t - 2 \ge 0$, $M_{C_1}(t) = t$; $g_{C_2}(t) = 4 - t \in [1, 2]$, $M_{C_2}(t) = t + 4$.
2. $g_{U_1}(t) = t - 2 \ge 0$, $A_{U_1}(t) = 2t + 4$, $M_{U_1}(t) = 3t + 2$.
3. For every $k \ge 2$,
   $$g_{U_k}(t) = \begin{cases} t - 3 & \text{if } 2 \le t \le 3 - \frac{1}{k-1}, \\ k(t - 3) + 1 & \text{if } 3 - \frac{1}{k-1} \le t \le 3, \end{cases}$$
   hence $g_{U_k}^+(t) = h_k(t)$, and $A_{U_k}(t) = 2kt + 4k$, $M_{U_k}(t) = 2kt + 4k + h_k(t)$.

*Proof.* (1) $A_{C_1} = 2$, $B_{C_1} = t$, so $g_{C_1} = t - 2 \ge 0$ and $M_{C_1} = t$. Then $g_{C_2} = t - 2(t-2) = 4 - t \in [1, 2]$, $A_{C_2} = 2t$, and $M_{C_2} = 2t + (4-t) = t + 4$.

(2) $g_{V_0} = t - 1 - 1 = t - 2 \ge 0$, so $g_{U_1} = t - (4-t) - (t-2) = t - 2 \ge 0$, $A_{U_1} = M_{C_2} + (1 + 1 + (t-2)) = 2t + 4$, and $M_{U_1} = A_{U_1} + g_{U_1} = 3t + 2$.

(3) Induct on $k \ge 2$. First note that for any $k \ge 2$, if $g_{U_{k-1}}^+(t) \in [0, 1]$ on $[2, 3]$, then
$$g_{V_{k-1}}(t) = t - 1 - g_{U_{k-1}}^+(t) \ge 2 - 1 - 1 = 0,$$
so $g_{V_{k-1}}^+(t) = g_{V_{k-1}}(t)$, which gives both
$$g_{U_k}(t) = t - (4 - t) - \bigl(t - 1 - g_{U_{k-1}}^+(t)\bigr) = t - 3 + g_{U_{k-1}}^+(t)$$
and
$$A_{U_k}(t) = M_{C_2}(t) + \bigl(1 + A_{U_{k-1}}(t) + g_{U_{k-1}}^+(t)\bigr) + \bigl(t - 1 - g_{U_{k-1}}^+(t)\bigr) = A_{U_{k-1}}(t) + 2t + 4.$$
Since $A_{U_1}(t) = 2t + 4$, the second identity yields $A_{U_k}(t) = 2kt + 4k$ immediately for all $k \ge 2$!

For $g_{U_k}(t)$: at $k = 2$, $g_{U_1}^+(t) = t - 2 \in [0, 1]$, so $g_{U_2}(t) = (t-3) + (t-2) = 2t - 5 = 2(t-3) + 1$ on all of $[2, 3] = [3 - \frac{1}{1}, 3]$, and $g_{U_2}^+(t) = h_2(t) \in [0, 1]$. For the step $k \to k+1$ ($k \ge 2$), the induction hypothesis gives $g_{U_k}^+(t) = h_k(t) \in [0, 1]$ (since $h_k(t) = 0$ on $[2, 3 - \frac{1}{k}]$ and $h_k(t) = k(t-3)+1 \in [0, 1]$ on $[3 - \frac{1}{k}, 3]$). Therefore:
- on $[2, 3 - \frac{1}{k}]$: $g_{U_{k+1}}(t) = t - 3 + 0 = t - 3 \le 0$;
- on $[3 - \frac{1}{k}, 3]$: $g_{U_{k+1}}(t) = (t - 3) + k(t - 3) + 1 = (k + 1)(t - 3) + 1$, which is $\le 0$ on $[3 - \frac{1}{k}, 3 - \frac{1}{k+1}]$ and lies in $[0, 1]$ on $[3 - \frac{1}{k+1}, 3]$.

Hence $g_{U_{k+1}}^+(t) = h_{k+1}(t) \in [0, 1]$ and $M_{U_{k+1}}(t) = A_{U_{k+1}}(t) + h_{k+1}(t) = 2(k+1)t + 4(k+1) + h_{k+1}(t)$. $\square$

### Lemma 3 (Closed Form of $g_{T_m}$ and $M_{T_{2r}}$ on $[2, 3]$)
For all $t \in [2, 3]$ and every $m \ge 1$:
- if $m = 2r$ is even ($r \ge 1$), then $g_{T_{2r}}(t) = 2 - \sum_{k=2}^{2r} (-1)^k h_k(t) \in [1, 2]$;
- if $m = 2r+1$ is odd ($r \ge 0$), then $g_{T_{2r+1}}(t) = (t - 2) + \sum_{k=2}^{2r+1} (-1)^k h_k(t) \ge t - 2 \ge 0$.

Consequently, for every $r \ge 1$ and all $t \in [2, 3]$,
$$M_{T_{2r}}(t) = (4r^2 + 3r)t + (8r^2 + 4r) + \sum_{i=1}^{r-1} h_{2i+1}(t).$$

*Proof.* Observe that for all $t \in [2, 3]$ and $k \ge 2$, since $t - 3 \le 0$, we have $(k+1)(t-3) + 1 \le k(t-3) + 1$, so
$$1 \ge h_2(t) \ge h_3(t) \ge h_4(t) \ge \dots \ge 0.$$
We induct on $m$. At $m = 1$, $g_{T_1}(t) = g_{U_1}(t) = t - 2 \ge 0$.
- From $m = 2r - 1$ to $2r$: since $g_{T_{2r-1}}(t) \ge 0$ and $g_{U_{2r}}^+(t) = h_{2r}(t)$,
  $$g_{T_{2r}}(t) = t - h_{2r}(t) - \Bigl((t - 2) + \sum_{k=2}^{2r-1} (-1)^k h_k(t)\Bigr) = 2 - \sum_{k=2}^{2r} (-1)^k h_k(t).$$
  Because $(h_k(t))_{k=2}^{2r}$ is nonincreasing and bounded in $[0, 1]$, grouping adjacent pairs gives $0 \le \sum_{k=2}^{2r} (-1)^k h_k(t) \le h_2(t) \le 1$, so $g_{T_{2r}}(t) \in [1, 2]$.
- From $m = 2r$ to $2r+1$: since $g_{T_{2r}}(t) \ge 1 > 0$ and $g_{U_{2r+1}}^+(t) = h_{2r+1}(t)$,
  $$g_{T_{2r+1}}(t) = t - h_{2r+1}(t) - \Bigl(2 - \sum_{k=2}^{2r} (-1)^k h_k(t)\Bigr) = (t - 2) + \sum_{k=2}^{2r+1} (-1)^k h_k(t).$$
  Grouping adjacent pairs $\sum_{j=1}^r (h_{2j}(t) - h_{2j+1}(t)) \ge 0$ yields $g_{T_{2r+1}}(t) \ge t - 2 \ge 0$.

Now expand $M_{T_{2r}}(t) = A_{T_{2r}}(t) + g_{T_{2r}}(t)$ iteratively using $A_{T_j} = M_{U_j} + M_{T_{j-1}}$ and $g_{T_j}^+ = g_{T_j}$ for all $j = 2, \dots, 2r$:
$$M_{T_{2r}}(t) = M_{U_1}(t) + \sum_{k=2}^{2r} M_{U_k}(t) + \sum_{j=2}^{2r} g_{T_j}(t).$$
By Lemma 2, the affine parts sum to:
- $t$-coefficient: $3 + \sum_{k=2}^{2r} 2k + (r - 1) = 3 + (4r^2 + 2r - 2) + (r - 1) = 4r^2 + 3r$;
- constant term: $2 + \sum_{k=2}^{2r} 4k - 2(r - 1) + 2r = 2 + (8r^2 + 4r - 4) + 2 = 8r^2 + 4r$.

For each $k \in \{2, \dots, 2r\}$, the term $h_k(t)$ receives coefficient $+1$ from $M_{U_k}(t)$, plus coefficient $-(-1)^k$ from each even $j \in \{k, \dots, 2r\}$ and $+(-1)^k$ from each odd $j \in \{k, \dots, 2r\}$.
- If $k$ is even, there are $r - k/2 + 1$ even indices and $r - k/2$ odd indices in $\{k, \dots, 2r\}$, so the net coefficient is $1 - (-1)^k = 1 - 1 = 0$.
- If $k$ is odd, there are $(2r - k + 1)/2$ even indices and $(2r - k + 1)/2$ odd indices in $\{k, \dots, 2r\}$, so the contributions from $g_{T_j}$ cancel completely and the net coefficient is $1 + 0 = 1$.

Thus $M_{T_{2r}}(t) = (4r^2 + 3r)t + (8r^2 + 4r) + \sum_{i=1}^{r-1} h_{2i+1}(t)$. $\square$

---

## 3. Theorem (Unbounded Vertex Count for Binary Trees)

**Theorem.** For every integer $r \ge 1$, the full rooted binary tree $\widehat{T}_{2r}$ satisfies
$$|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1.$$

*Proof.* By Lemma 3, $g_{T_{2r}}(t) \in [1, 2]$ for all $t \in [2, 3]$, so Lemma 1 applies to $\widehat{T}_{2r} = (L, T_{2r})$. Partition $(2, 3)$ at the $r - 1$ strictly increasing rational breakpoints
$$t_i := 3 - \frac{1}{2i + 1} \qquad (i = 1, 2, \dots, r - 1)$$
into $r$ disjoint open intervals $I_0 = (2, t_1)$, $I_1 = (t_1, t_2)$, $\dots$, $I_{r-1} = (t_{r-1}, 3)$ (for $r = 1$, $I_0 = (2, 3)$). On $I_j$, exactly $h_3, h_5, \dots, h_{2j+1}$ are positive and $h_{2j+3}, \dots, h_{2r-1}$ vanish, so $M_{T_{2r}}(t)$ is linear with slope
$$s_j = 4r^2 + 3r + \sum_{i=1}^j (2i + 1) = 4r^2 + 3r + j^2 + 2j.$$
Pick any rational $t = p/q \in I_j$ and $M > 2q|V(\widehat{T}_{2r})|$. Since $P_{\widehat{T}_{2r}}$ is a nonempty compact polytope, the linear functional $w(p, q, M)$ attains its maximum on at least one vertex $v^{(j)} \in \operatorname{vert}(P_{\widehat{T}_{2r}})$. By Lemma 1, every such vertex satisfies $a_{11}(v^{(j)}) = 0$ and $a_{10}(v^{(j)}) = 2 s_j$.

Because $s_0 < s_1 < \dots < s_{r-1}$ are pairwise distinct, the $r$ vertices $v^{(0)}, \dots, v^{(r-1)}$ are pairwise distinct. Moreover, the all-$1$ labeling yields the vertex $v_{\mathbf{1}} = (0, 0, 0, |V(\widehat{T}_{2r})| - 1)$ with $a_{11} > 0$, distinct from all $v^{(j)}$. Hence $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r + 1$.

Taking $r \to \infty$ refutes Conjecture 4 of `arXiv:math/0401175v1` (*ISSAC 2004*). $\square$

---

## 4. Honest Non-Claims

- We do **not** refute Conjectures 1, 2, or 3 of `arXiv:math/0401175v1` (degrees of minimal generating sets / Gröbner bases of $I_T$ for $d$-ary trees, binary trees, or paths).
- We do **not** determine the exact value of $|\operatorname{vert}(P_{\widehat{T}_{2r}})|$ (only the rigorous lower bound $r + 1$, which suffices to disprove boundedness).
- As noted above, the second sentence of Conjecture 4 (unboundedness for arbitrary trees) is true and follows immediately from our theorem.
