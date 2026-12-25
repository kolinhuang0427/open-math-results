# Counterexample: A 3-Connected Dyadic Oriented Matroid Refuting Lee's Conjecture ($k = 1$)

## Result

**Theorem.** *There exists a $3$-connected, rank-$4$, $10$-element dyadic oriented matroid $M_1^+$ such that*
1. *for every signed circuit $X = (X_+, X_-)$ and signed cocircuit $Y = (Y_+, Y_-)$ of $M_1^+$ with $(X_+ \cap Y_-) \cup (X_- \cap Y_+) \neq \emptyset$,*
   $$\frac{1}{4} \le \frac{|(X_+ \cap Y_+) \cup (X_- \cap Y_-)|}{|(X_+ \cap Y_-) \cup (X_- \cap Y_+)|} \le 4,$$
2. *yet $M_1^+$ is **not** dyadic of order $1$ (in fact, no reorientation of $M_1^+$ is dyadic of order $1$, and the argument even holds if "totally dyadic" is weakened to require only nonzero maximal minors to lie in $\{\pm 2^m : m \in \mathbb{Z}\}$).*

This answers **Question 1** of Matt Scobee (*"On a conjecture concerning dyadic oriented matroids"*, *Electron. J. Combin.* **6** (1999), `#R23`, p. 5, `doi:10.37236/1455`) in the **negative**.

---

## Construction

Take Scobee's $k = 1$ matrix $A_1 = (D_1 \mid I_4)$ on ground elements $(e_1, \dots, e_8)$ and $S_1 = B_1 A_1$ (where $(B_1)_{ii} = 1$, $(B_1)_{i,i-1} = -1$ for $i = 2, 3, 4$, and $0$ otherwise), and append two columns $f_1 = (0, 1, -1, -1)^T = e_6 - e_8$ and $f_2 = (1, -1, 2, 0)^T = e_1 - e_3$ to $S_1$:
$$S_1^+ = \begin{pmatrix}
e_1 & e_2 & e_3 & e_4 & e_5 & e_6 & e_7 & e_8 & f_1 & f_2 \\
1 & 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 & 1 \\
0 & 1 & 1 & 0 & -1 & 1 & 0 & 0 & 1 & -1 \\
0 & 0 & -2 & 1 & 0 & -1 & 1 & 0 & -1 & 2 \\
0 & 0 & 0 & 1 & 0 & 0 & -1 & 1 & -1 & 0
\end{pmatrix} \in \mathbb{Z}^{4 \times 10}.$$
Equivalently, since $B_1$ is lower unitriangular ($\det B_1 = 1$, and $B_1^{-1}$ is the lower triangular all-ones matrix), $A_1^+ = B_1^{-1} S_1^+ = (D_1 \mid I_4 \mid w_1 \mid w_2)$ is
$$A_1^+ = \begin{pmatrix}
e_1 & e_2 & e_3 & e_4 & e_5 & e_6 & e_7 & e_8 & f_1 & f_2 \\
1 & 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 & 1 \\
1 & 2 & 1 & 0 & 0 & 1 & 0 & 0 & 1 & 0 \\
1 & 2 & -1 & 1 & 0 & 0 & 1 & 0 & 0 & 2 \\
1 & 2 & -1 & 2 & 0 & 0 & 0 & 1 & -1 & 2
\end{pmatrix} \in \mathbb{Z}^{4 \times 10}.$$
Let $M_1^+$ be the oriented matroid on $E = \{e_1, \dots, e_8, f_1, f_2\}$ represented by $A_1^+$ (equivalently by $S_1^+$, since $S_1^+ = B_1 A_1^+$ with $B_1 \in \mathrm{GL}_4(\mathbb{Q})$). Note that $\operatorname{rk}(M_1^+) = 4$ because the submatrix on $B = \{e_5, e_6, e_7, e_8\}$ is $I_4$.

---

## Proof of All Four Properties

### 1. $M_1^+$ is dyadic
Exhaustive exact integer computation of all $\sum_{r=1}^4 \binom{4}{r}\binom{10}{r} = \binom{14}{4} - 1 = 1000$ square subdeterminants of $S_1^+$ and $A_1^+$ in [verify.py](verify.py) confirms that every nonzero subdeterminant of either matrix lies in $\{\pm 1, \pm 2, \pm 4\} \subseteq \{\pm 2^m : m \in \mathbb{Z}\}$. Thus both $S_1^+$ and $A_1^+$ are totally dyadic, and $M_1^+$ is a dyadic oriented matroid.

*(Remark: $S_1^+$ even has all $4 \times 4$ basis determinants in $\{\pm 1, \pm 2, \pm 4\}$, so $M_1^+$ is dyadic of order $2$.)*

### 2. $M_1^+$ is $3$-connected
Recall that a matroid $M$ on ground set $E$ is $3$-connected if it has no $1$-separation or $2$-separation, i.e., for every partition $E = U \uplus V$:
- if $|U| \ge 1$ and $|V| \ge 1$, then $\operatorname{rk}(U) + \operatorname{rk}(V) - \operatorname{rk}(E) \ge 1$;
- if $|U| \ge 2$ and $|V| \ge 2$, then $\operatorname{rk}(U) + \operatorname{rk}(V) - \operatorname{rk}(E) \ge 2$.

Exhaustive rank computation in [verify.py](verify.py) over all $\frac{1}{2}(2^{10} - 2) = 511$ unordered nontrivial bipartitions $E = U \uplus V$ verifies that both inequalities hold (no loops, no coloops, no parallel pairs, no series pairs, minimum circuit size $3$, minimum cocircuit size $4$, and no $2$-separation).

### 3. $M_1^+$ satisfies Lee's sign-ratio condition for $k = 1$
Since $\operatorname{rk}(M_1^+) = 4$, every circuit $X$ of $M_1^+$ satisfies $|X| \le \operatorname{rk}(M_1^+) + 1 = 5$. Let $X = (X_+, X_-)$ be any signed circuit and $Y = (Y_+, Y_-)$ be any signed cocircuit with
$$d = |(X_+ \cap Y_-) \cup (X_- \cap Y_+)| \ge 1, \qquad a = |(X_+ \cap Y_+) \cup (X_- \cap Y_-)|.$$
By oriented-matroid orthogonality ($\perp$), $d \ge 1$ implies $a \ge 1$. Moreover, $a + d = |X \cap Y| \le |X| \le 5$. Therefore $1 \le a \le 4$ and $1 \le d \le 4$, which immediately gives
$$4^{-1} = \frac{1}{4} \le \frac{a}{d} \le 4 = 4^1.$$
[verify.py](verify.py) also confirms this directly on all $72$ signed circuits (up to negation) and $28$ signed cocircuits (up to negation) of $M_1^+$ (zero orthogonality violations, exact maximum ratio $4/1$).

### 4. $M_1^+$ is not dyadic of order $1$

We give a completely self-contained proof requiring **no** external uniqueness theorem (not even Proposition 5.3 of Lee 1990).

Suppose for contradiction that $A' \in \mathbb{Q}^{r \times 10}$ is a full-row-rank totally dyadic matrix representing $M_1^+$ (or even any reorientation of $M_1^+$) such that
$$\frac{1}{2} \le \left|\frac{\det(A'[B'])}{\det(A'[B''])}\right| \le 2 \tag{1}$$
for every pair of adjacent bases $B', B''$ of $M_1^+$. (We only use that every nonzero maximal minor of $A'$ lies in $\{\pm 2^m : m \in \mathbb{Z}\}$.)

Since $B = (e_5, e_6, e_7, e_8)$ is a basis of $M_1^+$, we have $r = \operatorname{rk}(M_1^+) = 4$ and $A'[B] \in \mathrm{GL}_4(\mathbb{Q})$. Set $Z = (A'[B])^{-1} A' \in \mathbb{Q}^{4 \times 10}$. Then $Z[:, B] = I_4$, and by Cramer's rule, for each $i \in \{0, 1, 2, 3\}$ (indexing $b_0 = e_5, b_1 = e_6, b_2 = e_7, b_3 = e_8$) and each $x \in E \setminus B = \{e_1, e_2, e_3, e_4, f_1, f_2\}$,
$$Z_{i, x} = \frac{\det(A'[B_{i \leftarrow x}])}{\det(A'[B])},$$
where $B_{i \leftarrow x}$ is the ordered $4$-tuple obtained from $B = (e_5, e_6, e_7, e_8)$ by replacing $b_i$ in position $i$ with $x$. Thus:
- $Z_{i, x} = 0$ if and only if $(B \setminus \{b_i\}) \cup \{x\}$ is dependent, which matches the zero entries of the $4 \times 6$ block $X = A_1^+[:, (e_1, e_2, e_3, e_4, f_1, f_2)]$:
  $$X = \begin{pmatrix}
  e_1 & e_2 & e_3 & e_4 & f_1 & f_2 \\
  1 & 1 & 0 & 0 & 0 & 1 \\
  1 & 2 & 1 & 0 & 1 & 0 \\
  1 & 2 & -1 & 1 & 0 & 2 \\
  1 & 2 & -1 & 2 & -1 & 2
  \end{pmatrix}.$$
- Every nonzero entry $Z_{i, x}$ is a quotient of two nonzero $4 \times 4$ minors of $A'$, so $Z_{i, x} \in \{\pm 2^m : m \in \mathbb{Z}\}$.

Define the diagonal row-scaling matrix $D_r = \operatorname{diag}(Z_{0,e_1}^{-1}, Z_{1,e_1}^{-1}, Z_{2,e_1}^{-1}, Z_{3,e_1}^{-1})$ and diagonal column-scaling matrix $D_c$ with entries $D_r^{-1} = \operatorname{diag}(Z_{0,e_1}, Z_{1,e_1}, Z_{2,e_1}, Z_{3,e_1})$ on $B = (e_5, e_6, e_7, e_8)$, $1$ on $e_1$, and $Z_{0,e_2}^{-1} Z_{0,e_1}$, $Z_{1,e_3}^{-1} Z_{1,e_1}$, $Z_{2,e_4}^{-1} Z_{2,e_1}$, $Z_{1,f_1}^{-1} Z_{1,e_1}$, $Z_{0,f_2}^{-1} Z_{0,e_1}$ on $e_2, e_3, e_4, f_1, f_2$ respectively (so $Y_{0,e_2} = Y_{1,e_3} = Y_{2,e_4} = Y_{1,f_1} = Y_{0,f_2} = 1$). Putting $Y = D_r Z D_c \in \mathbb{Q}^{4 \times 10}$, we have $Y[:, (e_5, e_6, e_7, e_8)] = D_r I_4 D_r^{-1} = I_4$ and
$$Y[:, (e_1, e_2, e_3, e_4, f_1, f_2)] = \begin{pmatrix}
e_1 & e_2 & e_3 & e_4 & f_1 & f_2 \\
1 & 1 & 0 & 0 & 0 & 1 \\
1 & a & 1 & 0 & 1 & 0 \\
1 & a' & d & 1 & 0 & h \\
1 & a'' & d' & f & g & h'
\end{pmatrix}$$
with all entries $a, a', a'', d, d', f, g, h, h' \in \mathbb{Q}^\times$. (We write $a', a'', d', h'$ here for distinct unknowns to avoid symbol collision.)

**Step A: Dependent $4$-subsets force $Y$ to be a two-parameter family $(a, f)$.**

Since $Y = D_r (A'[B])^{-1} A' D_c$ is obtained from $A'$ by invertible row operations and nonzero column scaling, a $4$-subset of $E$ has zero determinant in $Y$ if and only if it is dependent in $M_1^+$ (i.e., has zero determinant in $A_1^+$). Seven dependent $4$-subsets verified in [verify.py](verify.py) yield:
1. $\{e_5, e_8, e_1, e_2\}$ dependent $\implies \det \begin{pmatrix} 1 & a \\ 1 & a' \end{pmatrix} = a' - a = 0 \implies a' = a$ (from rows $1, 2$, cols $e_1, e_2$);
2. $\{e_5, e_7, e_1, e_2\}$ dependent $\implies a'' - a = 0 \implies a'' = a$ (from rows $1, 3$, cols $e_1, e_2$);
3. $\{e_5, e_6, e_1, e_3\}$ dependent $\implies d' - d = 0 \implies d' = d$ (from rows $2, 3$, cols $e_1, e_3$);
4. $\{e_5, e_6, e_1, f_2\}$ dependent $\implies h' - h = 0 \implies h' = h$ (from rows $2, 3$, cols $e_1, f_2$);
5. $\{e_8, e_1, e_3, f_2\}$ dependent $\implies \det \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 1 & d & h \end{pmatrix} = h + d - 1 = 0 \implies d = 1 - h$ (from rows $0, 1, 2$, cols $e_1, e_3, f_2$);
6. $\{e_8, e_2, f_1, f_2\}$ dependent $\implies \det \begin{pmatrix} 1 & 0 & 1 \\ a & 1 & 0 \\ a & 0 & h \end{pmatrix} = h - a = 0 \implies h = a$, hence $d = d' = 1 - a$ and $h' = a$ (from rows $0, 1, 2$, cols $e_2, f_1, f_2$);
7. $\{e_5, e_1, e_4, f_1\}$ dependent $\implies \det \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 1 & f & g \end{pmatrix} = g + f - 1 = 0 \implies g = 1 - f$ (from rows $1, 2, 3$, cols $e_1, e_4, f_1$).

Thus
$$Y[:, (e_1, e_2, e_3, e_4, f_1, f_2)] = \begin{pmatrix}
1 & 1 & 0 & 0 & 0 & 1 \\
1 & a & 1 & 0 & 1 & 0 \\
1 & a & 1 - a & 1 & 0 & a \\
1 & a & 1 - a & f & 1 - f & a
\end{pmatrix}.$$

**Step B: Dyadicity and reorientation-invariant chirotope signs force $a = 2$ and $f = 2$.**

By construction, each parameter $a, d = 1 - a, f, g = 1 - f$ equals a cross-ratio of the form
$$\frac{Z_{i, x} Z_{p, e_1}}{Z_{p, x} Z_{i, e_1}} = \frac{\det(A'[B_{i \leftarrow x}]) \det(A'[B_{p \leftarrow e_1}])}{\det(A'[B_{p \leftarrow x}]) \det(A'[B_{i \leftarrow e_1}])},$$
specifically:
- $a$ uses $(i, p, x) = (1, 0, e_2)$,
- $1 - a = d$ uses $(i, p, x) = (2, 1, e_3)$,
- $f$ uses $(i, p, x) = (3, 2, e_4)$,
- $1 - f = g$ uses $(i, p, x) = (3, 1, f_1)$.

Two consequences follow immediately for each of these four ratios:
1. Because every nonzero $4 \times 4$ minor of $A'$ lies in $\{\pm 2^m : m \in \mathbb{Z}\}$, all four numbers $a, 1 - a, f, 1 - f$ lie in $\{\pm 2^m : m \in \mathbb{Z}\}$.
2. In each ratio, every ground element of $E$ appears an **even** number of times across the four ordered bases (namely $B \setminus \{b_i, b_p\}$ appears $4$ times, and $b_i, b_p, x, e_1$ each appear $2$ times; in the exact column positions $i$ and $p$, swapping $b_i$ or $b_p$ introduces no extra sign change between numerator and denominator). Therefore, the sign of each ratio is invariant under **all** nonzero row operations, **all** nonzero column scalings, **and all reorientations** of $M_1^+$. Evaluating on $A_1^+$ (verified in [verify.py](verify.py)) gives
   $$\operatorname{sgn}(a) = +1, \quad \operatorname{sgn}(1 - a) = -1, \quad \operatorname{sgn}(f) = +1, \quad \operatorname{sgn}(1 - f) = -1.$$

Hence $a > 1$ and $f > 1$. Write $a = 2^u$ ($u \in \mathbb{Z}$); since $a > 1$, we have $u \ge 1$, so $a - 1 = 2^u - 1$ is an odd positive integer. Since $a - 1 = -(1 - a) \in \{2^v : v \in \mathbb{Z}\}$, we must have $2^u - 1 = 2^0 = 1$, forcing $u = 1$ and $a = 2$. By the exact same argument, $f = 2$.

**Step C: Contradiction from two pairs of adjacent bases.**

Consider Scobee's four bases of $M_1^+$ (using the ordered tuples):
- $B_1 = (e_5, e_2, e_3, e_8)$ and $B_2 = (e_5, e_7, e_3, e_8)$ (adjacent: differ only in $e_2$ vs. $e_7$),
- $B_3 = (e_1, e_2, e_4, e_6)$ and $B_4 = (e_1, e_7, e_4, e_6)$ (adjacent: differ only in $e_2$ vs. $e_7$).

Since $Y[:, B] = I_4$ and $Y[:, (e_1, e_2, e_3, e_4, f_1, f_2)] = X$ at $a = f = 2$, we have $Y = A_1^+$ identically. Direct expansion of the $4 \times 4$ determinants on $Y$ gives:
$$\det(Y[B_1]) = -4, \qquad \det(Y[B_2]) = -1, \qquad \det(Y[B_3]) = 1, \qquad \det(Y[B_4]) = 2.$$
Because $Y = D_r (A'[B])^{-1} A' D_c$, we have $A' = (A'[B] D_r^{-1}) Y D_c^{-1}$. Since the multisets $B_1 \uplus B_4$ and $B_2 \uplus B_3$ coincide ($B_1 \uplus B_4 = \{e_1, e_2, e_3, e_4, e_5, e_6, e_7, e_8\} = B_2 \uplus B_3$, with $e_7$ occurring once in $B_4$ on the left and once in $B_2$ on the right), both $\det(A'[B] D_r^{-1})$ and all column scalars of $D_c^{-1}$ cancel identically in the cross-ratio:
$$\left|\frac{\det(A'[B_1])}{\det(A'[B_2])}\right| \cdot \left|\frac{\det(A'[B_4])}{\det(A'[B_3])}\right| = \left|\frac{\det(Y[B_1]) \det(Y[B_4])}{\det(Y[B_2]) \det(Y[B_3])}\right| = \left|\frac{(-4)(2)}{(-1)(1)}\right| = 8.$$
However, $(1)$ implies that each factor on the left-hand side is at most $2$, so their product is at most $4 < 8$, a contradiction. Therefore $M_1^+$ is not dyadic of order $1$. $\blacksquare$

*(Consistency check with Scobee's proof: in the equivalent-representation framework of Lee (1990) Proposition 5.3, scaling the columns of $A_1^+$ by $c_1, \dots, c_{10} \in \mathbb{Q}^\times$ yields $|\det(B_1)/\det(B_2)| = 4|c_2/c_7|$ and $|\det(B_3)/\det(B_4)| = \frac{1}{2}|c_2/c_7|$; imposing $[1/2, 2]$ on both forces $1 \le |c_2/c_7| \le 1/2$, the same contradiction.)*

## Verification Summary

[verify.py](verify.py) (exact division-free integer arithmetic, strict import allowlist `{"ast", "itertools", "pathlib"}`, zero floats/rationals/divisions/powers) independently verifies:
1. All $1000$ square subdeterminants of orders $1, 2, 3, 4$ of both $S_1^+$ and $A_1^+$ lie in $\{0, \pm 1, \pm 2, \pm 4\}$, and $S_1^+ = B_1 A_1^+$ with $\det(B_1) = 1$.
2. All $511$ nontrivial unordered bipartitions of $E = \{e_1, \dots, e_8, f_1, f_2\}$ confirm that $M_1^+$ is $3$-connected (no $1$-separation and no $2$-separation).
3. All $72$ signed circuits (up to negation; sizes $3, 4, 5$) and $28$ signed cocircuits (up to negation; sizes $\ge 4$) satisfy orthogonality ($\perp$) and Lee's sign-ratio bound $1/4 \le a/d \le 4$ (max ratio $4/1$).
4. Every zero entry of $X$, all $7$ dependent $4$-subsets used in Step A, all $4$ reorientation-invariant cross-ratio signs in Step B (checking even element multiplicities explicitly), the algebraic identities $\det(Y[B_1]) = -a^2$, $\det(Y[B_2]) = -1$, $\det(Y[B_3]) = (a - 1)(f - 1)$, $\det(Y[B_4]) = f$ across multiple integer pairs $(a, f)$, the exact values $(-4, -1, 1, 2)$ at $(a, f) = (2, 2)$, and the matching element multiplicities of $B_1 \uplus B_4$ and $B_2 \uplus B_3$ in Step C.
