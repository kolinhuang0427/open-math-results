# Computing a Symmetric Nash Equilibrium in a Symmetric Rank-4 (and Positive Rank-5) Bimatrix Game Is $\mathsf{PPAD}$-Complete

**Target:** Garg–Mehta–Vazirani (`arXiv:1412.0969v1` / *Algorithmica* 2018, §1 L141–142 & §5 `symNash.tex` L806–809) and Mehta (`arXiv:1402.3350v2` / *STOC 2014* / *SICOMP* 2018, Corollary `cor.symm` L1262–1264 & §1 L279–283): complexity of finding a symmetric Nash equilibrium (NE) in a symmetric bimatrix game $(M, M^\top)$ of rank $k \in \{2, 3, 4, 5\}$, where $\mathrm{rank}(M, M^\top) := \mathrm{rank}(M + M^\top)$.

**Theorem 1.**
1. *(Exact rank $4$ over $\mathbb{Q}$.)* Computing an exact symmetric Nash equilibrium of a symmetric bimatrix game $(M_4, M_4^\top)$ with rational payoffs $M_4 \in \mathbb{Q}^{N \times N}$ and exact rank $\mathrm{rank}(M_4 + M_4^\top) = 4$ is $\mathsf{PPAD}$-complete under deterministic polynomial-time many-one reductions.
2. *(Exact rank $5$ with strictly positive payoffs in $(0, 1]$.)* Computing an exact symmetric Nash equilibrium of a symmetric bimatrix game $(M_5, M_5^\top)$ with strictly positive rational payoffs $M_5 \in (0, 1]^{N \times N}$ and exact rank $\mathrm{rank}(M_5 + M_5^\top) = 5$ is $\mathsf{PPAD}$-complete under deterministic polynomial-time many-one reductions.

Consequently, computing a symmetric NE in symmetric bimatrix games of rank $\le k$ is $\mathsf{PPAD}$-complete for every fixed $k \ge 4$ over $\mathbb{Q}$ (and for every fixed $k \ge 5$ with payoffs restricted to $(0, 1]$), lowering Mehta's (2014) threshold from $k \ge 6$ to $k \ge 4$ (and $k \ge 5$ for strictly positive payoffs).

*(Explicit scope exclusions: symmetric rank $k \in \{2, 3\}$ over $\mathbb{Q}$, symmetric rank $4$ restricted to $[0, 1]^{N \times N}$, and general non-symmetric rank-$2$ bimatrix games are NOT claimed here. Our reduction builds solely on Mehta's published `arXiv:1402.3350v2` Theorem `thm.kdlf` and §4.1–4.2 and does not rely on any unpublished manuscript.)*

---

## 1. Preliminaries from Mehta (`arXiv:1402.3350v2`)

By Mehta (`arXiv:1402.3350v2`, Theorem `thm.kdlf`), computing an exact fixed point of a $2$D-Linear-FIXP function $F : [0, 1]^2 \to [0, 1]^2$ represented by a linear arithmetic circuit $C$ (gates in $\{\max, +, *\zeta\}$ with $\zeta \in \mathbb{Q}$) is $\mathsf{PPAD}$-hard.

Given $C$ (with $k = 2$), prepend two dummy, unreferenced max-gates
$$g_1 : x_1 = \max\{0, \lambda_1\}, \qquad g_2 : x_2 = \max\{0, \lambda_2\}$$
before applying Mehta's §4.1–4.2 transformation (`constRankHard.tex` L791–1078), so that $n \ge 2$ and $m = n + 4 \ge 6$. (These two gates do not feed into any subsequent gate, so the fixed points of $F$ are unchanged.) Let $A \in \mathbb{Q}^{m \times m}$, $b, u^1, u^2 \in \mathbb{Q}^m$, $c = \mathrm{ConstructCost}(A) \in \mathbb{Q}^m$ (with auxiliary vector $\beta \in \mathbb{Q}^m$), $H_{ij} = A_{ij}/c_j$, $v^\ell = e_{n+2\ell} \in \mathbb{Q}^m$ ($\ell \in \{1, 2\}$), and
$$H' = H - \sum_{\ell=1}^2 u^\ell (v^\ell)^\top$$
be the resulting rational system of Mehta §4.1–4.2. It has bit complexity polynomial in $\mathrm{size}[C]$ (Lemma `lem.size`) and satisfies:
- **(T1) Lower-triangularity & ConstructCost:** $A$ is lower-triangular with ones on the diagonal ($a_{ii} = 1$, $a_{ij} = 0$ for $i < j$). The vectors $c, \beta$ satisfy $c_m = \beta_m = 1$ and, for $i = m-1, \dots, 1$,
  $$c_i = \sum_{j > i} |a_{ji}| \beta_j + 1, \qquad \beta_i = c_i + \sum_{j > i} |a_{ji}| \beta_j.$$
  In particular, $c_i \ge 1$ and $\beta_i \ge 1$ for all $i \in [m]$.
- **(T2) Properties ($P_1$)–($P_4$) (`constRankHard.tex` L1068–1077):** For each $\ell \in \{1, 2\}$, $c_{n+2\ell} = 1$, $v^\ell = e_{n+2\ell}$, $b_{n+2\ell} = 1$, $u^{\ell'}_{n+2\ell} = 0$ for all $\ell' \in \{1, 2\}$, $(H^\top y)_{n+2\ell} = y_{n+2\ell}$, and
  $$(H' x)_{n+2\ell} = (H x)_{n+2\ell} = \frac{x_{n+2\ell-1}}{c_{n+2\ell-1}} + x_{n+2\ell}.$$
- **(T3) Linear independence of $u^1, u^2$:** By the two prepended dummy gates, $(u^1_1, u^1_2) = (1, 0)$ and $(u^2_1, u^2_2) = (0, 1)$, so $u^1, u^2$ are linearly independent.
- **(T4) $\mathrm{LCP}_C$ equivalence (Lemmas `lem.flp` and `lem.lcp`):** A pair $(x, y) \in \mathbb{R}_{\ge 0}^m \times \mathbb{R}_{\ge 0}^m$ solves
  $$\mathrm{LCP}_C : \quad H' x \ge b, \quad H^\top y \le \mathbf{1}, \quad x, y \ge 0, \quad y^\top(H' x - b) = 0, \quad x^\top(H^\top y - \mathbf{1}) = 0$$
  if and only if $\lambda = (x_{n+2}, x_{n+4}) \in [0, 1]^2$ is a fixed point of $F$ (with $x_j = c_j x^{\mathrm{raw}}_j$ capturing the $j$-th gate output $x^{\mathrm{raw}}_j$).

Recall (Mehta Lemma `lem.symnash`) that $z \in \Delta_N := \{z \in \mathbb{R}_{\ge 0}^N : \mathbf{1}^\top z = 1\}$ is a symmetric NE of $(M, M^\top)$ with payoff $\pi = z^\top M z$ iff $(M z)_i \le \pi$ and $z_i((M z)_i - \pi) = 0$ for all $i \in [N]$.

---

## 2. Explicit Symmetric Rank-4 and Positive Rank-5 Constructions

Define the positive rational constants $X_1, \dots, X_m$ recursively by
$$X_j := |b_j| + |u^1_j| + |u^2_j| + 1 + \sum_{i=1}^{j-1} |a_{ji}| X_i \qquad (j = 1, \dots, m),$$
and set
$$B_{\mathrm{tot}} := 1 + \sum_{j=1}^m \bigl(c_j X_j + 2\beta_j\bigr), \qquad K_S := 10\bigl(3 + \|b\|_\infty\bigr) B_{\mathrm{tot}} + 10.$$
Set $N := 2m + 3$, indexing coordinates of $z = (x, y, s, r, w) \in \mathbb{R}^N$ by $x \in \mathbb{R}^m$, $y \in \mathbb{R}^m$, and scalars $s, r, w \in \mathbb{R}$.

Define the matrix $M_4 \in \mathbb{Q}^{N \times N}$ in block form $(m, m, 1, 1, 1)$ by
$$M_4 := \begin{bmatrix}
0 & H^\top & -2\mathbf{1} & 2\mathbf{1} & 0 \\
-H' & 0 & b - \mathbf{1} & 2\mathbf{1} & 0 \\
2\mathbf{1}^\top & -(b - \mathbf{1})^\top & 0 & -K_S & 1 \\
-2\mathbf{1}^\top & -2\mathbf{1}^\top & K_S & 0 & -2 \\
0^\top & 0^\top & -1 & 2 & 0
\end{bmatrix}.$$
For the strictly positive rank-$5$ game, choose the positive integer $L := \bigl\lceil \max_{p, q \in [N]} |(M_4)_{pq}| \bigr\rceil + 1$ and define
$$M_5 := \frac{1}{S_{\max}}\bigl(M_4 + L\,\mathbf{1}\mathbf{1}^\top\bigr), \qquad S_{\max} := \max_{p, q \in [N]} \bigl((M_4)_{pq} + L\bigr) > 0.$$

---

## 3. Proof of Theorem 1

### Lemma 1 (Exact ranks, positivity, and polynomial size)
1. $\mathrm{size}[M_4], \mathrm{size}[M_5] \le \mathrm{poly}(\mathrm{size}[C])$ and $M_5 \in (0, 1]^{N \times N}$.
2. $\mathrm{rank}(M_4 + M_4^\top) = 4$ and $\mathrm{rank}(M_5 + M_5^\top) = 5$.
3. $z \in \Delta_N$ is a symmetric NE of $(M_5, M_5^\top)$ iff $z$ is a symmetric NE of $(M_4, M_4^\top)$.

*Proof.*
1. Since $L > \max_{p,q}|(M_4)_{pq}|$, every entry of $M_4 + L\mathbf{1}\mathbf{1}^\top$ is strictly positive, so $M_5 \in (0, 1]^{N \times N}$. Writing $A = \tilde{A}/D$, $b = \tilde{b}/D$, $u^\ell = \tilde{u}^\ell/D$ with common integer denominator $D \ge 1$, the integers $\tilde{X}_j := D^j X_j$ satisfy $\tilde{X}_j = D^{j-1}(|\tilde{b}_j| + |\tilde{u}^1_j| + |\tilde{u}^2_j| + D) + \sum_{i<j}|\tilde{a}_{ji}| D^{j-1-i}\tilde{X}_i$, so $\mathrm{size}[X_j] = O(m\,\mathrm{size}[D, \tilde{A}, \tilde{b}, \tilde{u}^1, \tilde{u}^2]) = \mathrm{poly}(\mathrm{size}[C])$. Together with Lemma `lem.size` for $c, \beta, H, H'$, this yields $\mathrm{size}[B_{\mathrm{tot}}, K_S, L, S_{\max}, M_4, M_5] \le \mathrm{poly}(\mathrm{size}[C])$.
2. Every off-diagonal block of $M_4$ is skew-symmetric except the $(1, 2)$ and $(2, 1)$ blocks, which sum to $H^\top - (H')^\top = v^1(u^1)^\top + v^2(u^2)^\top$ and its transpose $H - H' = u^1(v^1)^\top + u^2(v^2)^\top$. Thus
   $$M_4 + M_4^\top = \begin{bmatrix} 0 & v^1(u^1)^\top + v^2(u^2)^\top & 0_{m \times 3} \\ u^1(v^1)^\top + u^2(v^2)^\top & 0 & 0_{m \times 3} \\ 0_{3 \times m} & 0_{3 \times m} & 0_{3 \times 3} \end{bmatrix}.$$
   Its $(1, 2)$ block has rank $2$ because $v^1 = e_{n+2}, v^2 = e_{n+4}$ are linearly independent and $u^1, u^2$ are linearly independent by (T3); its $(2, 1)$ block is the transpose of rank $2$; and the two blocks occupy disjoint rows and columns. Hence $\mathrm{rank}(M_4 + M_4^\top) = 2 + 2 = 4$.

   For $M_5$, we have $M_5 + M_5^\top = \frac{1}{S_{\max}}(R_4 + 2L\,\mathbf{1}\mathbf{1}^\top)$ where $R_4 := M_4 + M_4^\top$. Since row $s$ of $R_4$ is identically zero while $2L \neq 0$, we have $\mathbf{1} \notin \mathrm{col}(R_4)$, and since $R_4$ is symmetric, $\ker(R_4 + 2L\,\mathbf{1}\mathbf{1}^\top) = \ker(R_4) \cap \mathbf{1}^\perp$ has codimension $1$ in $\ker(R_4)$. (Explicitly, if $R_4 v + 2L(\mathbf{1}^\top v)\mathbf{1} = 0$, the $s$-th coordinate gives $2L(\mathbf{1}^\top v) = 0$, so $\mathbf{1}^\top v = 0$ and $R_4 v = 0$.) Therefore $\mathrm{rank}(M_5 + M_5^\top) = 4 + 1 = 5$.
3. For any $z \in \Delta_N$ ($\mathbf{1}^\top z = 1$), $(M_4 + L\mathbf{1}\mathbf{1}^\top)z = M_4 z + L\mathbf{1}$, shifting every pure payoff and $z^\top M_4 z$ by the same constant $L$. Scaling by $1/S_{\max} > 0$ preserves all inequalities and complementarities identically. $\square$

---

### Equilibrium Conditions for $(M_4, M_4^\top)$

A vector $z = (x, y, s, r, w) \in \Delta_N$ is a symmetric NE of $(M_4, M_4^\top)$ with payoff $\pi = z^\top M_4 z$ iff:
$$\begin{aligned}
\text{(R1)}\quad & (H^\top y)_i - 2s + 2r \le \pi, && x_i\bigl((H^\top y)_i - 2s + 2r - \pi\bigr) = 0 &&\forall i \in [m], \\
\text{(R2)}\quad & -(H' x)_j + (b_j - 1)s + 2r \le \pi, && y_j\bigl(-(H' x)_j + (b_j - 1)s + 2r - \pi\bigr) = 0 &&\forall j \in [m], \\
\text{(R3)}\quad & 2\mathbf{1}^\top x - (b - \mathbf{1})^\top y - K_S r + w \le \pi, && \text{eq. if } s > 0, \\
\text{(R4)}\quad & -2(\mathbf{1}^\top x + \mathbf{1}^\top y) + K_S s - 2w \le \pi, && \text{eq. if } r > 0, \\
\text{(R5)}\quad & -s + 2r \le \pi, && \text{eq. if } w > 0.
\end{aligned}$$
Set $\delta := \pi - (2r - s)$. By (R5), $\delta \ge 0$, and $w > 0 \implies \delta = 0$. Rewriting (R1)–(R4) in terms of $\delta$:
$$\begin{aligned}
\text{(R1')}\quad & H^\top y \le (s + \delta)\mathbf{1}, && x_i\bigl((H^\top y)_i - (s+\delta)\bigr) = 0 &&\forall i \in [m], \\
\text{(R2')}\quad & H' x \ge s b - \delta\mathbf{1}, && y_j\bigl((H' x)_j - (sb_j - \delta)\bigr) = 0 &&\forall j \in [m], \\
\text{(R3')}\quad & 2\mathbf{1}^\top x - (b - \mathbf{1})^\top y + s + w \le (K_S + 2)r + \delta, && \text{eq. if } s > 0, \\
\text{(R4')}\quad & K_S s + s - 2(\mathbf{1}^\top x + \mathbf{1}^\top y) - 2w \le 2r + \delta, && \text{eq. if } r > 0.
\end{aligned}$$
Moreover, since $M_4$ is skew-symmetric outside $(1, 2)$ and $(2, 1)$,
$$\pi = z^\top M_4 z = \tfrac{1}{2} z^\top(M_4 + M_4^\top)z = y^\top(H - H')x. \tag{$\star$}$$

---

### Lemma 2 (Linear bound on $x, y$ in terms of $s$)
Suppose $z = (x, y, s, r, w) \in \Delta_N$ satisfies (R1')–(R2') with $s > 0$, $0 \le \delta \le s$, and $x_{n+2\ell} \le s$ for both $\ell \in \{1, 2\}$. Then $\mathbf{1}^\top x + \mathbf{1}^\top y \le B_{\mathrm{tot}} s$.

*Proof.*
First we prove by downward induction on $j = m, m-1, \dots, 1$ that (a) $0 \le y_j \le \beta_j(s + \delta)$, and (b) $x_j > 0 \implies y_j > 0$. By (R1') and $H_{ij} = A_{ij}/c_j$, $(A^\top y)_j \le c_j(s + \delta)$ with equality if $x_j > 0$. Since $A^\top$ is upper-triangular with ones on the diagonal:
- For $j = m$: $y_m = (A^\top y)_m \le c_m(s+\delta) = \beta_m(s+\delta)$, and if $x_m > 0$ then $y_m = s + \delta > 0$.
- For $j < m$, assuming (a) for all $i > j$: $(A^\top y)_j = y_j + \sum_{i > j} a_{ij} y_i \le c_j(s+\delta)$ yields
  $$y_j \le c_j(s+\delta) + \sum_{i > j} |a_{ij}| \beta_i (s+\delta) = \beta_j(s+\delta).$$
  If $x_j > 0$, equality holds and
  $$y_j = c_j(s+\delta) - \sum_{i > j} a_{ij} y_i \ge \Bigl(c_j - \sum_{i > j} |a_{ij}| \beta_i\Bigr)(s+\delta) = s + \delta > 0$$
  (by (T1) and $s > 0, \delta \ge 0$).

Since $\delta \le s$, we obtain $\mathbf{1}^\top y \le \sum_{j=1}^m 2\beta_j s$.

Next set $\lambda_\ell := x_{n+2\ell}/s \in [0, 1]$ ($\ell = 1, 2$) and $x^{\mathrm{raw}}_j := x_j/c_j \ge 0$, so $(H' x)_j = (A x^{\mathrm{raw}})_j - s\sum_{\ell=1}^2 \lambda_\ell u^\ell_j$. We prove by forward induction on $j = 1, \dots, m$ that $0 \le x^{\mathrm{raw}}_j \le X_j s$. If $x_j = 0$, this is trivial. If $x_j > 0$, then (b) gives $y_j > 0$, so (R2') holds with equality:
$$x^{\mathrm{raw}}_j + \sum_{i=1}^{j-1} a_{ji} x^{\mathrm{raw}}_i = s\Bigl(\sum_{\ell=1}^2 \lambda_\ell u^\ell_j + b_j\Bigr) - \delta.$$
Using $0 \le \lambda_\ell \le 1$, $0 \le \delta \le s$, and the induction hypothesis $0 \le x^{\mathrm{raw}}_i \le X_i s$ ($i < j$),
$$x^{\mathrm{raw}}_j \le \Bigl(|b_j| + |u^1_j| + |u^2_j| + 1 + \sum_{i=1}^{j-1} |a_{ji}| X_i\Bigr) s = X_j s.$$
Thus $x_j = c_j x^{\mathrm{raw}}_j \le c_j X_j s$ for all $j$, so $\mathbf{1}^\top x + \mathbf{1}^\top y \le \sum_{j=1}^m (c_j X_j + 2\beta_j) s \le B_{\mathrm{tot}} s$. $\square$

---

### Lemma 3 (Zero-variable exclusion at $s = r = \pi = 0$)
No $z = (x, y, 0, 0, w) \in \Delta_N$ with $\pi = 0$ can be a symmetric NE of $(M_4, M_4^\top)$.

*Proof.* When $s = r = \pi = 0$, (R1) gives $H^\top y \le 0$, i.e., $(A^\top y)_j \le 0$ for all $j \in [m]$. Since $A^\top$ is upper-triangular with ones on the diagonal, downward induction on $j = m, \dots, 1$ forces $y_j = 0$ for all $j$. Substituting $y = 0, s = r = \pi = 0$ into (R3) gives $2\mathbf{1}^\top x + w \le 0$, forcing $x = 0$ and $w = 0$ since $x, w \ge 0$, contradicting $z \in \Delta_N$. $\square$

---

### Lemma 4 (Soundness: every symmetric NE gives an exact fixed point)
If $z = (x, y, s, r, w) \in \Delta_N$ is a symmetric NE of $(M_4, M_4^\top)$, then $s, r, w > 0$, $\delta = 0$, $(x/s, y/s)$ solves $\mathrm{LCP}_C$, and $(x_{n+2}/s, x_{n+4}/s) \in [0, 1]^2$ is an exact fixed point of $F$.

*Proof.* Consider two exhaustive cases.

**Case 1: $x_{n+2} = x_{n+4} = 0$.**
Then $H' x = H x$, so $y^\top(H - H')x = 0$, and ($\star$) gives $\pi = 0$. By (R5), $2r - s \le 0$, hence $0 \le 2r \le s$ and
$$0 \le \delta = s - 2r \le s.$$
- If $s = 0$, then $0 \le 2r \le s$ gives $r = 0$, contradicting Lemma 3 ($\pi = 0$).
- Thus $s > 0$. Since $x_{n+2} = x_{n+4} = 0 \le s$ and $0 \le \delta \le s$, Lemma 2 gives $\mathbf{1}^\top x + \mathbf{1}^\top y \le B_{\mathrm{tot}} s$.
- If $w = 0$, then (R4) yields $K_S s - 2B_{\mathrm{tot}} s \le -2(\mathbf{1}^\top x + \mathbf{1}^\top y) + K_S s \le \pi = 0$, contradicting $s > 0$ and $K_S > 2B_{\mathrm{tot}}$.
- Hence $w > 0$, so $\delta = 0$ by (R5), giving $s = 2r$ and thus $r = s/2 > 0$.

**Case 2: $x_{n+2\ell^*} > 0$ for some $\ell^* \in \{1, 2\}$.**
By (R1') and (T2), $y_{n+2\ell^*} = (H^\top y)_{n+2\ell^*} = s + \delta$.
- If $s + \delta = 0$, then $s = \delta = 0$ (since $s, \delta \ge 0$), so $\pi = 2r$. Then (R4') gives $-2(\mathbf{1}^\top x + \mathbf{1}^\top y) - 2w \le 2r$ with equality if $r > 0$; since the LHS is $\le 0$, we must have $r = 0$ and $\pi = 0$, contradicting Lemma 3.
- Thus $s + \delta > 0$, so $y_{n+2\ell^*} = s + \delta > 0$. By (R2') and (T2) at $j = n + 2\ell^*$,
  $$0 \le \frac{x_{n+2\ell^*-1}}{c_{n+2\ell^*-1}} + x_{n+2\ell^*} = (H' x)_{n+2\ell^*} = s - \delta.$$
  Hence $0 \le \delta \le s$, and since $s + \delta > 0$, we have $s > 0$. For *each* $\ell \in \{1, 2\}$, if $x_{n+2\ell} > 0$, the same two lines give $y_{n+2\ell} = s + \delta > 0$ and $x_{n+2\ell} \le s - \delta \le s$; thus $x_{n+2\ell} \le s$ for both $\ell \in \{1, 2\}$.
- Lemma 2 therefore yields $\mathbf{1}^\top x + \mathbf{1}^\top y \le B_{\mathrm{tot}} s$.
- Suppose for contradiction that $w = 0$. Since $\delta \le s$, we have $\pi = 2r - s + \delta \le 2r$. Substituting into (R4) yields
  $$K_S s - 2B_{\mathrm{tot}} s \le -2(\mathbf{1}^\top x + \mathbf{1}^\top y) + K_S s \le \pi \le 2r \implies r \ge \tfrac{1}{2}(K_S - 2B_{\mathrm{tot}}) s.$$
  On the other hand, equality in (R3') ($s > 0, w = 0$) gives
  $$(K_S + 2)r + \delta = 2\mathbf{1}^\top x - (b - \mathbf{1})^\top y + s \le (3 + \|b\|_\infty) B_{\mathrm{tot}} s + s.$$
  Since $B_{\mathrm{tot}} \ge 1$ and $K_S = 10(3 + \|b\|_\infty)B_{\mathrm{tot}} + 10$, we have $\frac{1}{2}(K_S - 2B_{\mathrm{tot}}) > 4B_{\mathrm{tot}} \ge 4$, so
  $$(K_S + 2)r + \delta > 4K_S s > 40(3 + \|b\|_\infty)B_{\mathrm{tot}} s > (3 + \|b\|_\infty)B_{\mathrm{tot}} s + s,$$
  a contradiction! Thus $w > 0$, forcing $\delta = 0$ and $\pi = 2r - s$.
- Finally, suppose for contradiction that $r = 0$. Then $\pi = -s$. By (R4),
  $$K_S s - 2B_{\mathrm{tot}} s - 2w \le -s \implies 2w \ge (K_S + 1 - 2B_{\mathrm{tot}}) s.$$
  By equality in (R3) ($s > 0, r = 0$),
  $$w = -2\mathbf{1}^\top x + (b - \mathbf{1})^\top y - s \le (\|b\|_\infty + 1) B_{\mathrm{tot}} s.$$
  Hence $2(\|b\|_\infty + 1)B_{\mathrm{tot}} s \ge 2w \ge (K_S + 1 - 2B_{\mathrm{tot}}) s$, contradicting $s > 0$ and $K_S = 10(3 + \|b\|_\infty)B_{\mathrm{tot}} + 10$. Thus $r > 0$.

In both cases we have $s, r, w > 0$ and $\delta = 0$. Then (R1') and (R2') state precisely that $(x/s, y/s) \in \mathbb{R}_{\ge 0}^m \times \mathbb{R}_{\ge 0}^m$ solves $\mathrm{LCP}_C$, so by (T4), $(x_{n+2}/s, x_{n+4}/s)$ is an exact fixed point of $F$. $\square$

---

### Lemma 5 (Completeness: every fixed point yields a symmetric NE)
If $\lambda \in [0, 1]^2$ is a fixed point of $F$, then there exists a symmetric NE $z = (x, y, s, r, w) \in \Delta_N$ of $(M_4, M_4^\top)$ with $s, r, w > 0$ and $(x_{n+2}/s, x_{n+4}/s) = \lambda$.

*Proof.* By (T4), $\lambda$ gives a solution $(\hat{x}, \hat{y}) \in \mathbb{R}_{\ge 0}^m \times \mathbb{R}_{\ge 0}^m$ of $\mathrm{LCP}_C$ with $\hat{x}_{n+2\ell} = \lambda_\ell \in [0, 1]$ ($\ell = 1, 2$). Applying Lemma 2 to $(\hat{x}, \hat{y}, 1, 0, 0)$ (with $s = 1, \delta = 0$) gives $\Sigma := 2(\mathbf{1}^\top \hat{x} + \mathbf{1}^\top \hat{y}) \le 2B_{\mathrm{tot}} \le \frac{1}{5} K_S$. Set
$$\hat{\Delta} := 2\mathbf{1}^\top \hat{x} - (b - \mathbf{1})^\top \hat{y} + 1.$$
Then $|\hat{\Delta}| \le (3 + \|b\|_\infty)B_{\mathrm{tot}} + 1 \le \frac{1}{10} K_S$. Define
$$r_0 := \frac{K_S + 1 + 2\hat{\Delta} - \Sigma}{2K_S + 6}, \qquad w_0 := \frac{K_S + 1 - \Sigma - 2r_0}{2}.$$
Then $K_S + 1 + 2\hat{\Delta} - \Sigma \ge \frac{3}{5} K_S + 1 > 0$ and $K_S + 1 + 2\hat{\Delta} - \Sigma \le \frac{6}{5} K_S + 1 < 2K_S + 6$, so $0 < r_0 < 1$. Consequently $K_S + 1 - \Sigma - 2r_0 > \frac{4}{5} K_S - 1 > 0$ (since $K_S \ge 10$), so $w_0 > 0$.

Set $Z := \mathbf{1}^\top \hat{x} + \mathbf{1}^\top \hat{y} + 1 + r_0 + w_0 > 0$ (note $Z = \frac{K_S + 3}{2}$ identically), $z := (\hat{x}, \hat{y}, 1, r_0, w_0)/Z \in \Delta_N$, and $\pi := (2r_0 - 1)/Z$. Checking (R1)–(R5) multiplied by $Z$:
- **(R5):** $-1 + 2r_0 = Z\pi$ (exact).
- **(R4):** $-\Sigma + K_S - 2w_0 = -\Sigma + K_S - (K_S + 1 - \Sigma - 2r_0) = 2r_0 - 1 = Z\pi$ (exact).
- **(R3):** $2\mathbf{1}^\top \hat{x} - (b - \mathbf{1})^\top \hat{y} - K_S r_0 + w_0 = \hat{\Delta} - 1 - K_S r_0 + w_0$. Subtracting $Z\pi = 2r_0 - 1$ gives
  $$\hat{\Delta} - (K_S + 2)r_0 + \frac{K_S + 1 - \Sigma - 2r_0}{2} = \frac{2\hat{\Delta} + K_S + 1 - \Sigma - (2K_S + 6)r_0}{2} = 0$$
  (exact).
- **(R1):** $(H^\top \hat{y})_i - 2 + 2r_0 \le 1 - 2 + 2r_0 = Z\pi$, with equality whenever $\hat{x}_i > 0$.
- **(R2):** $-(H' \hat{x})_j + (b_j - 1) + 2r_0 \le -b_j + b_j - 1 + 2r_0 = Z\pi$, with equality whenever $\hat{y}_j > 0$.

Thus $z$ is a symmetric NE of $(M_4, M_4^\top)$ with $s = 1/Z > 0$, $r = r_0/Z > 0$, $w = w_0/Z > 0$, and $(x_{n+2}/s, x_{n+4}/s) = \lambda$. $\square$

---

### Proof of Theorem 1
Membership of computing a symmetric NE of a symmetric bimatrix game $(M, M^\top)$ in $\mathsf{PPAD}$ is standard (Papadimitriou 1994; see Garg–Mehta–Vazirani `arXiv:1412.0969v1` §1 and Mehta `arXiv:1402.3350v2` §2.1). For $\mathsf{PPAD}$-hardness, given any $2$D-Linear-FIXP instance $F$, Lemmas 1, 4, and 5 construct in deterministic polynomial time both $(M_4, M_4^\top)$ with $M_4 \in \mathbb{Q}^{N \times N}$, $\mathrm{rank}(M_4 + M_4^\top) = 4$, and $(M_5, M_5^\top)$ with $M_5 \in (0, 1]^{N \times N}$, $\mathrm{rank}(M_5 + M_5^\top) = 5$, having the exact same symmetric NE set; every symmetric NE $z = (x, y, s, r, w) \in \Delta_N$ satisfies $s, r, w > 0$ and yields an exact fixed point $(x_{n+2}/s, x_{n+4}/s) \in [0, 1]^2$ of $F$, while every fixed point of $F$ gives rise to such a symmetric NE. Since exact rank $4$ (resp. $5$) implies rank $\le k$ for every fixed $k \ge 4$ (resp. $k \ge 5$), both claims follow immediately. $\blacksquare$

*(Remark on the algebra of $Z$ and $\pi$ in Lemma 5: since $Z = \frac{K_S + 3}{2}$ and $2\hat{\Delta} - \Sigma - 2 = 2(\mathbf{1}^\top \hat{x} - b^\top \hat{y}) = 2\hat{y}^\top(H - H')\hat{x}$, we have $(2r_0 - 1)Z = \frac{2\hat{\Delta} - \Sigma - 2}{K_S + 3} \cdot \frac{K_S + 3}{2} = \hat{y}^\top(H - H')\hat{x}$, matching ($\star$) identically — eliminating any diagonal term $e_r e_r^\top$ and saving a full unit of rank!)*
