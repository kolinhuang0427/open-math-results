# Higher-Dimensional Binary Subshifts with Infinitely Many Period Directions and No Aperiodic Point

**Target:** Anael Grandjean, Benjamin Hellouin de Menibus, and Pascal Vanier, *"Aperiodic Points in $\mathbb{Z}^2$-subshifts"*, *LIPIcs.ICALP.2018.128*, pp. 128:1–128:13 (`doi:10.4230/LIPIcs.ICALP.2018.128`; `arXiv:1805.08829v1`, `HAL: hal-01722008v1`), §5 (*Open problems*, p. 128:12; `icalp.tex:675`).

---

## 1. Exact Problem Statement and Scope

From `icalp.tex:668–677` (§5, *Open problems*):

> "We have made clear that our main result does not hold for subshifts of dimension $d\geq 3$. We do not know, however, whether Theorem~\ref{thm:conjugacy} or Corollary~\ref{cor:entropy} holds in higher dimension, since the counterexample introduced in Section~\ref{S:counter} does not contradict these results.
>
> This counterexample is a subshift containing points with arbitrarily large periods but no aperiodic point. We do not know whether such a counterexample with infinitely many directions of periodicity exist. Moreover, the structure of $d$-dimensional subshifts of finite type for $d\geq 3$ remains open; the existence of this counterexample suggests that a making use of the finite type hypothesis is necessary in higher dimension."

*(Recall from `icalp.tex:162–180, 594–605`: on $\Sigma^{\mathbb{Z}^d}$ equipped with uniform norm $\|v\|_\infty = \max_i |v_i|$, the shift action is $\sigma_v(x)_z = x_{z+v}$, and a subshift is a closed shift-invariant subset $X \subseteq \Sigma^{\mathbb{Z}^d}$. A vector $v \in \mathbb{Z}^d \setminus \{0\}$ is a period of $x$ if $\sigma_v(x) = x$; $x$ is aperiodic if its stabilizer $\mathrm{Stab}(x) := \{v \in \mathbb{Z}^d : \sigma_v(x) = x\}$ is $\{0\}$. A vector $\theta \in (\mathbb{Q} \cup \{\infty\})^{d-1}$ is a **slope of periodicity** of $X$ if there exist $x \in X$ and $v = (v_1, \dots, v_d) \in \mathbb{Z}^d \setminus \{0\}$ such that $\mathrm{Stab}(x) = \mathbb{Z} v$ and $\theta_i = v_1 / v_{i+1}$ for all $1 \le i \le d - 1$; note the minor index typo $i \in \{0, \dots, d-1\}$ at `icalp.tex:602`.)*

**Answer: YES.** For every dimension $d \ge 3$, there exists an explicit binary subshift $X_d \subseteq \{0, 1\}^{\mathbb{Z}^d}$ that:
1. contains **no aperiodic point** ($\mathrm{Stab}(y) \neq \{0\}$ for every $y \in X_d$);
2. admits **infinitely many distinct slopes of periodicity** — in the strongest possible sense, containing for every integer $n \ge 2$ a configuration $x^{(n,d)} \in X_d$ with exact rank-$1$ stabilizer $\mathrm{Stab}(x^{(n,d)}) = \mathbb{Z} u_n^{(d)}$, where $u_n^{(d)} = (n, n^2, n^3, 0, \dots, 0)$, so the primitive direction vectors $(1, n, n^2, 0, \dots, 0)$ are pairwise non-collinear and **no three are coplanar**;
3. consequently avoids every finite set of projective period directions (for every finite $D \subset \mathbb{P}^{d-1}(\mathbb{Q})$, some $x \in X_d$ has no nonzero period in $\bigcup_{\ell \in D} \ell$, and in particular avoids every finite set of periods $P \subset \mathbb{Z}^d \setminus \{0\}$);
4. has a **decidable language** (hence is effectively closed / $\Pi_1^0$) and polynomial ball-pattern complexity $|\mathcal{L}_{B_\infty(0,R)}(X_3)| \le 12(2R+1)^9$ for all $R \ge 1$ (hence **zero topological entropy** and entropy dimension $0$ for $d = 3$).

*(Scope notes — what is **not** claimed: Like the paper's §4 counterexample, $X_d$ is a non-SFT binary subshift; we do not claim $X_d$ is an SFT, sofic, minimal, or transitive. Because $X_3$ has zero topological entropy and entropy dimension $0$, it does not refute the higher-dimensional analog of Corollary~\ref{cor:entropy}, and we make no claim regarding Theorem~\ref{thm:conjugacy} in dimension $d \ge 3$. The aperiodic domino problem in higher dimensions is addressed separately in Callard–Hellouin de Menibus, `doi:10.4230/LIPIcs.STACS.2022.19`.)*

*(Distinction from a trivial weak construction: Taking the orbit closure of discrete planes $\{(i,j,k) : ni \le j < n(i+1)\}$ only yields configurations that share the fixed period $(0,0,1)$ alongside $(1,n,0)$, producing no new slopes of periodicity. Here every $x^{(n,d)}$ has rank-$1$ stabilizer $\mathbb{Z} u_n^{(d)}$.)*

---

## 2. Explicit Construction in $\mathbb{Z}^3$

Write $e_1 = (1,0,0)$, $e_2 = (0,1,0)$, $e_3 = (0,0,1)$ for the standard basis of $\mathbb{Z}^3$, and write $B_\infty(z, R) := \{w \in \mathbb{Z}^3 : \|w - z\|_\infty \le R\}$.

For each integer $n \ge 2$, define the translation vector
$$u_n := (n, n^2, n^3) \in \mathbb{Z}^3$$
and two families of axis-parallel lines in $\mathbb{Z}^3$:
$$L_{1,k}^{(n)} := \{(x, k n^2, k n^3) : x \in \mathbb{Z}\} \quad (k \in \mathbb{Z}), \qquad L_{2,\ell}^{(n)} := \{(\ell n, y, n + \ell n^3) : y \in \mathbb{Z}\} \quad (\ell \in \mathbb{Z}).$$
Set
$$A_n := \bigcup_{k \in \mathbb{Z}} L_{1,k}^{(n)}, \qquad B_n := \bigcup_{\ell \in \mathbb{Z}} L_{2,\ell}^{(n)},$$
and let $x^{(n)} \in \{0, 1\}^{\mathbb{Z}^3}$ be the indicator configuration of $A_n \cup B_n$:
$$x^{(n)}_p := \begin{cases} 1 & \text{if } p \in A_n \cup B_n, \\ 0 & \text{otherwise.} \end{cases}$$
Finally, define
$$X_3 := \overline{\bigcup_{n \ge 2} \mathrm{Orb}(x^{(n)})} \subseteq \{0, 1\}^{\mathbb{Z}^3},$$
where $\mathrm{Orb}(x) := \{\sigma_p(x) : p \in \mathbb{Z}^3\}$ and the closure is taken in the product topology on $\{0, 1\}^{\mathbb{Z}^3}$ (equivalently, the metric $d(x, y) = 2^{-\min\{\|v\|_\infty : x_v \neq y_v\}}$).

Because the union of orbits is shift-invariant and each $\sigma_v$ is a homeomorphism of $\{0, 1\}^{\mathbb{Z}^3}$, $X_3$ is a closed shift-invariant subset of $\{0, 1\}^{\mathbb{Z}^3}$, i.e., a binary $\mathbb{Z}^3$-subshift.

---

## 3. Main Proof

### Lemma 1 (Uniform $d_\infty$-separation)
*For every integer $n \ge 2$, any two distinct lines in $\mathcal{C}_n := \{L_{1,k}^{(n)} : k \in \mathbb{Z}\} \cup \{L_{2,\ell}^{(n)} : \ell \in \mathbb{Z}\}$ have uniform distance at least $n$. In particular, $A_n \cap B_n = \emptyset$, and every line in $\mathcal{C}_n$ is uniquely determined by any single point it contains.*

**Proof.** Compare the third coordinate $p_3$ of any two points $p, q$ lying on distinct lines of $\mathcal{C}_n$:
- **Intra-$A_n$:** if $p \in L_{1,k}^{(n)}$ and $q \in L_{1,k'}^{(n)}$ with $k \neq k'$, then
  $$\|p - q\|_\infty \ge |p_3 - q_3| = |k - k'| n^3 \ge n^3 \ge n.$$
- **Intra-$B_n$:** if $p \in L_{2,\ell}^{(n)}$ and $q \in L_{2,\ell'}^{(n)}$ with $\ell \neq \ell'$, then
  $$\|p - q\|_\infty \ge |p_3 - q_3| = |\ell - \ell'| n^3 \ge n^3 \ge n.$$
- **Inter-$A_n / B_n$:** if $p \in L_{1,k}^{(n)}$ and $q \in L_{2,\ell}^{(n)}$, then
  $$\|p - q\|_\infty \ge |p_3 - q_3| = |(k - \ell) n^3 - n| = n \cdot |(k - \ell) n^2 - 1|.$$
  If $k = \ell$, then $|(k - \ell)n^2 - 1| = 1$. If $k \neq \ell$, then $|k - \ell| \ge 1$, so since $n \ge 2$, $|(k - \ell)n^2 - 1| \ge n^2 - 1 \ge 3 > 1$. In both cases, $\|p - q\|_\infty \ge n$.

Since $n \ge 2 > 0$, all lines in $\mathcal{C}_n$ are pairwise disjoint; in particular $A_n \cap B_n = \emptyset$. $\square$

---

### Lemma 2 (Exact stabilizer and non-coplanar slopes)
*For every integer $n \ge 2$, $\mathrm{Stab}(x^{(n)}) = \mathbb{Z} u_n = \mathbb{Z}(n, n^2, n^3)$. Consequently, $\theta_n := (1/n, 1/n^2)$ is a slope of periodicity of $X_3$ (with primitive direction vector $p_{\theta_n} = (1, n, n^2)$ and period $u_n = n p_{\theta_n}$). Moreover, for any three distinct integers $n_1, n_2, n_3 \ge 2$, the direction vectors $u_{n_1}, u_{n_2}, u_{n_3}$ are linearly independent (no three directions are coplanar).*

**Proof.** Note that $\sigma_v(x^{(n)}) = x^{(n)}$ holds if and only if $x^{(n)}_{z+v} = x^{(n)}_z$ for all $z \in \mathbb{Z}^3$, i.e., if and only if $v + (A_n \cup B_n) = A_n \cup B_n$.

- **($\supseteq$):** For any $m \in \mathbb{Z}$, adding $m u_n = (m n, m n^2, m n^3)$ maps $(x, k n^2, k n^3) \mapsto (x + m n, (k+m)n^2, (k+m)n^3) \in A_n$ and $(\ell n, y, n + \ell n^3) \mapsto ((\ell+m)n, y + m n^2, n + (\ell+m)n^3) \in B_n$. Thus $m u_n + (A_n \cup B_n) \subseteq A_n \cup B_n$; applying the same statement to $-m u_n$ gives equality, so $\mathbb{Z} u_n \subseteq \mathrm{Stab}(x^{(n)})$.

- **($\subseteq$):** Suppose $v = (v_1, v_2, v_3) \in \mathrm{Stab}(x^{(n)})$, so $v + (A_n \cup B_n) = A_n \cup B_n$.
  1. Since $L_{1,0}^{(n)} = \{(x, 0, 0) : x \in \mathbb{Z}\} \subseteq A_n$, we have $(x + v_1, v_2, v_3) \in A_n \cup B_n$ for every $x \in \mathbb{Z}$. Choose $x := 1 - v_1$ so that $x + v_1 = 1 \not\equiv 0 \pmod{n}$ (as $n \ge 2$). Then $(1, v_2, v_3) \notin B_n$, so $(1, v_2, v_3) \in A_n$. Hence there exists $k \in \mathbb{Z}$ such that $v_2 = k n^2$ and $v_3 = k n^3$.
  2. Since $L_{2,0}^{(n)} = \{(0, y, n) : y \in \mathbb{Z}\} \subseteq B_n$, we have $(v_1, y + v_2, n + v_3) \in A_n \cup B_n$ for every $y \in \mathbb{Z}$. Choose $y := 1 - v_2$ so that $y + v_2 = 1 \not\equiv 0 \pmod{n^2}$ (as $n^2 \ge 4$). Then $(v_1, 1, n + v_3) \notin A_n$, so $(v_1, 1, n + v_3) \in B_n$. Hence there exists $\ell \in \mathbb{Z}$ such that $v_1 = \ell n$ and $n + v_3 = n + \ell n^3$, i.e., $v_3 = \ell n^3$.
  3. Equating the two expressions for $v_3$ yields $k n^3 = \ell n^3$, so $k = \ell$ (since $n \ge 2$). Therefore $v = (k n, k n^2, k n^3) = k u_n \in \mathbb{Z} u_n$.

Thus $\mathrm{Stab}(x^{(n)}) = \mathbb{Z} u_n$. Because $u_n = (n, n^2, n^3)$ has $\gcd(n, n^2, n^3) = n$, its primitive direction vector is $(1, n, n^2)$, and its slope is $\theta_n = (v_1/v_2, v_1/v_3) = (1/n, 1/n^2)$ (all pairwise distinct for $n \ge 2$). Finally, for distinct $n_1, n_2, n_3 \ge 2$, the Vandermonde determinant satisfies
$$\det\begin{pmatrix} 1 & n_1 & n_1^2 \\ 1 & n_2 & n_2^2 \\ 1 & n_3 & n_3^2 \end{pmatrix} = (n_2 - n_1)(n_3 - n_1)(n_3 - n_2) \neq 0,$$
and scaling row $i$ by $n_i > 0$ preserves non-vanishing, so $\det(u_{n_1}, u_{n_2}, u_{n_3}) = n_1 n_2 n_3 (n_2 - n_1)(n_3 - n_1)(n_3 - n_2) \neq 0$. $\square$

---

### Lemma 3 (Complete closure classification and absence of aperiodic points)
*Every configuration $y \in X_3$ is one of the following:*
1. *$y \in \overline{\mathrm{Orb}(x^{(n)})}$ for some integer $n \ge 2$ (hence $\sigma_{u_n}(y) = y$);*
2. *the all-zero configuration $0^{\mathbb{Z}^3}$ (invariant under every $v \in \mathbb{Z}^3$);*
3. *the indicator $\mathbf{1}_{z_0 + \mathbb{Z} e_1}$ of a single $e_1$-line (invariant under $e_1$);*
4. *the indicator $\mathbf{1}_{z_0 + \mathbb{Z} e_2}$ of a single $e_2$-line (invariant under $e_2$).*

*In particular, $X_3$ contains **no aperiodic point**.*

*(Note: $\overline{\mathrm{Orb}(x^{(n)})}$ strictly contains $\mathrm{Orb}(x^{(n)})$ — for example, taking $p_2 \to \infty$ with $p_3 = 0$ removes $A_n$ while keeping $B_n$ — yet every $y \in \overline{\mathrm{Orb}(x^{(n)})}$ still satisfies $\sigma_{u_n}(y) = y$ by continuity of $\sigma_{u_n}$.)*

**Proof.** Let $y \in X_3$. Since $\{0, 1\}^{\mathbb{Z}^3}$ is a metric space, there exist sequences $n_j \in \mathbb{Z}_{\ge 2}$ and $p^{(j)} \in \mathbb{Z}^3$ such that $\sigma_{p^{(j)}}(x^{(n_j)}) \to y$ as $j \to \infty$.

- **Case 1: $(n_j)$ has a bounded subsequence.** Passing to a further subsequence, $n_j = n$ is constant for some $n \ge 2$. Since $\mathbb{Z}^3$ is abelian, Lemma 2 gives
  $$\sigma_{u_n}\bigl(\sigma_{p^{(j)}}(x^{(n)})\bigr) = \sigma_{p^{(j)}}\bigl(\sigma_{u_n}(x^{(n)})\bigr) = \sigma_{p^{(j)}}(x^{(n)})$$
  for all $j$. By continuity of $\sigma_{u_n}$, taking $j \to \infty$ yields $\sigma_{u_n}(y) = y$, so $u_n \neq 0$ is a period of $y$.

- **Case 2: $n_j \to \infty$.** Let $S(y) := \{z \in \mathbb{Z}^3 : y_z = 1\}$. If $S(y) = \emptyset$, then $y = 0^{\mathbb{Z}^3}$, which is periodic for every $v \in \mathbb{Z}^3 \setminus \{0\}$.

  Otherwise, pick any $z_0 \in S(y)$ (so $y_{z_0} = 1$). Fix an arbitrary integer $R \ge 1$. Because $n_j \to \infty$ and $\sigma_{p^{(j)}}(x^{(n_j)}) \to y$ pointwise on the finite ball $B_\infty(z_0, R)$, there exists an index $j$ such that
  $$n_j > 2R \qquad\text{and}\qquad \forall z \in B_\infty(z_0, R),\; y_z = x^{(n_j)}_{z + p^{(j)}}.$$
  Set $q_0 := z_0 + p^{(j)}$. Then $x^{(n_j)}_{q_0} = y_{z_0} = 1$, so by Lemma 1, $q_0$ belongs to a unique line $L \in \mathcal{C}_{n_j}$. For every $z \in B_\infty(z_0, R)$, set $q := z + p^{(j)}$; then
  $$\|q - q_0\|_\infty = \|z - z_0\|_\infty \le R < 2R < n_j.$$
  (Note also that $\operatorname{diam}_\infty(B_\infty(z_0, R)) = 2R < n_j$, so $p^{(j)} + B_\infty(z_0, R)$ meets at most one line of $\mathcal{C}_{n_j}$, namely $L$.) By Lemma 1, every point of $(A_{n_j} \cup B_{n_j}) \setminus L$ lies at $d_\infty$-distance at least $n_j > R$ from $q_0$, so for all $z \in B_\infty(z_0, R)$:
  $$y_z = 1 \iff q \in A_{n_j} \cup B_{n_j} \iff q \in L.$$
  - If $L = L_{1,k}^{(n_j)}$, then $q \in L \iff q - q_0 \in \mathbb{Z} e_1 \iff z \in z_0 + \mathbb{Z} e_1$, so $S(y) \cap B_\infty(z_0, R) = (z_0 + \mathbb{Z} e_1) \cap B_\infty(z_0, R)$.
  - If $L = L_{2,\ell}^{(n_j)}$, then $q \in L \iff q - q_0 \in \mathbb{Z} e_2 \iff z \in z_0 + \mathbb{Z} e_2$, so $S(y) \cap B_\infty(z_0, R) = (z_0 + \mathbb{Z} e_2) \cap B_\infty(z_0, R)$.

  Since $z_0 + e_1, z_0 + e_2 \in B_\infty(z_0, 1)$, the pair $(y_{z_0 + e_1}, y_{z_0 + e_2})$ equals $(1, 0)$ in the first alternative and $(0, 1)$ in the second alternative. Thus the alternative is uniquely determined by $y$ itself and cannot vary with $R$. Taking the union over all $R \ge 1$ gives either $S(y) = z_0 + \mathbb{Z} e_1$ (hence $\sigma_{e_1}(y) = y$) or $S(y) = z_0 + \mathbb{Z} e_2$ (hence $\sigma_{e_2}(y) = y$).

Therefore every $y \in X_3$ admits a nonzero period vector. $\square$

*(Remark: Cases 2, 3, and 4 all occur in $X_3$: $\sigma_{(0,0,2n)}(x^{(n)}) \to 0^{\mathbb{Z}^3}$ [for $n > R$ and $n \ge 2$, $[2n-R, 2n+R] \subset (n, n^3)$ since $2n+R < 3n < 4n \le n^3$], $\sigma_{-z_0}(x^{(n)}) \to \mathbf{1}_{z_0 + \mathbb{Z} e_1}$ [since $0 \in L_{1,0}^{(n)}$], and $\sigma_{(0,0,n)-z_0}(x^{(n)}) \to \mathbf{1}_{z_0 + \mathbb{Z} e_2}$ [since $(0,0,n) \in L_{2,0}^{(n)}$].)*

---

### Lemma 4 (Extension to all dimensions $d \ge 3$ and finite-avoidance corollary)
*For every integer $d \ge 3$, define $X_d \subseteq \{0, 1\}^{\mathbb{Z}^d}$ (with $X_3$ as above, and for $d \ge 4$ using the exact one-nonzero-slice padding of `icalp.tex:664`):*
$$X_d := \Bigl\{y \in \{0, 1\}^{\mathbb{Z}^d} : \forall j \in \mathbb{Z}^{d-3},\; (y_{i,j})_{i \in \mathbb{Z}^3} \in X_3,\;\text{ and }\;\forall j_1 \neq j_2,\; \bigl((y_{i,j_1})_{i \in \mathbb{Z}^3} = 0^{\mathbb{Z}^3} \lor (y_{i,j_2})_{i \in \mathbb{Z}^3} = 0^{\mathbb{Z}^3}\bigr)\Bigr\}.$$
*Then:*
1. *$X_d$ is a binary $\mathbb{Z}^d$-subshift containing no aperiodic point.*
2. *For every integer $n \ge 2$, the configuration $x^{(n,d)} \in \{0, 1\}^{\mathbb{Z}^d}$ equal to $x^{(n)}$ on slice $j = 0$ and $0$ on all slices $j \neq 0$ belongs to $X_d$ and has exact stabilizer $\mathrm{Stab}(x^{(n,d)}) = \mathbb{Z} u_n^{(d)}$, where $u_n^{(d)} := (n, n^2, n^3, 0, \dots, 0)$.*
3. *Hence $X_d$ admits infinitely many distinct slopes of periodicity $\theta_n^{(d)} = (1/n, 1/n^2, \infty, \dots, \infty) \in (\mathbb{Q} \cup \{\infty\})^{d-1}$ ($n \ge 2$), with no three direction vectors $u_{n_1}^{(d)}, u_{n_2}^{(d)}, u_{n_3}^{(d)}$ coplanar. In particular, for every finite set of projective directions $D \subset \mathbb{P}^{d-1}(\mathbb{Q})$ (and thus every finite set of periods $P \subset \mathbb{Z}^d \setminus \{0\}$), there exists $x \in X_d$ with no nonzero period in $\bigcup_{\ell \in D} \ell$.*

**Proof.** For $d = 3$ this is immediate from Lemmas 2 and 3. Assume $d \ge 4$.
1. **Closedness:** If $y^{(m)} \in X_d$ converges to $y \in \{0, 1\}^{\mathbb{Z}^d}$, then for each fixed $j \in \mathbb{Z}^{d-3}$ the slice $(y^{(m)}_{i,j})_{i \in \mathbb{Z}^3}$ converges to $(y_{i,j})_{i \in \mathbb{Z}^3}$, which lies in $X_3$ since $X_3$ is closed. For any distinct $j_1 \neq j_2$ and any $i_1, i_2 \in \mathbb{Z}^3$, for sufficiently large $m$ we have $y_{i_1, j_1} = y^{(m)}_{i_1, j_1}$ and $y_{i_2, j_2} = y^{(m)}_{i_2, j_2}$, so they cannot both equal $1$. Hence $y \in X_d$. **Shift-invariance:** shifting by $(v, w) \in \mathbb{Z}^3 \times \mathbb{Z}^{d-3}$ maps slice $j$ to $\sigma_v(y_{\cdot, j+w})$, preserving membership in $X_3$ and the at-most-one-nonzero-slice condition. **No aperiodic point:** if all slices of $y \in X_d$ are $0^{\mathbb{Z}^3}$, then $y = 0^{\mathbb{Z}^d}$ has every nonzero period; otherwise let $j_0$ be the unique nonzero slice, let $v \in \mathbb{Z}^3 \setminus \{0\}$ be a period of $(y_{i,j_0})_{i \in \mathbb{Z}^3} \in X_3$ (Lemma 3), and then $(v, 0) \in \mathbb{Z}^d \setminus \{0\}$ is a period of $y$.
2. Since $0^{\mathbb{Z}^3} \in X_3$ and $x^{(n)} \in X_3$, we have $x^{(n,d)} \in X_d$. Any $(v, w) \in \mathrm{Stab}(x^{(n,d)})$ must satisfy $x^{(n,d)}_{i+v, w} = x^{(n,d)}_{i, 0}$ for all $i \in \mathbb{Z}^3$. Since slice $0$ is nonzero ($x^{(n)}_0 = 1$) and is the unique nonzero slice, $w = 0$. Then $\sigma_v(x^{(n)}) = x^{(n)}$, so $v \in \mathbb{Z} u_n$ by Lemma 2. Conversely, $(k u_n, 0)$ clearly preserves $x^{(n,d)}$ for all $k \in \mathbb{Z}$.
3. Immediate from item 2 and Lemma 2: the projective rays $[u_n^{(d)}] = [1 : n : n^2 : 0 : \dots : 0]$ are pairwise distinct, so for any finite $D \subset \mathbb{P}^{d-1}(\mathbb{Q})$ some $n \ge 2$ satisfies $[u_n^{(d)}] \notin D$, whence $\mathrm{Stab}(x^{(n,d)}) \cap \bigcup_{\ell \in D} \ell = \{0\}$. $\square$

---

### Proposition 5 (Effectiveness and zero topological entropy of $X_3$)
*The language $\mathcal{L}(X_3)$ is decidable (so $X_3$ is effectively closed / $\Pi_1^0$), and for every $R \ge 1$ the number of $B_\infty(0, R)$-shaped patterns in $\mathcal{L}(X_3)$ satisfies $|\mathcal{L}_{B_\infty(0,R)}(X_3)| \le 12(2R+1)^9$. In particular, $X_3$ has topological entropy $0$ and entropy dimension $0$.*

**Proof.** Let $R \ge 1$ and $\gamma : B_\infty(0, R) \to \{0, 1\}$. Since the cylinder $[\gamma]$ is open and $X_3 = \overline{\bigcup_{n \ge 2} \mathrm{Orb}(x^{(n)})}$, we have $\gamma \in \mathcal{L}_{B_\infty(0,R)}(X_3)$ iff there exist $n \ge 2$ and $p \in \mathbb{Z}^3$ such that $\sigma_p(x^{(n)})|_{B_\infty(0,R)} = \gamma$.
- If $n > 2R$, then $\operatorname{diam}_\infty(p + B_\infty(0, R)) = 2R < n$, so by Lemma 1 the box $p + B_\infty(0, R)$ intersects at most one line of $\mathcal{C}_n$. Thus $\gamma$ is either $0$, a single $e_1$-line slice $\mathbf{1}_{z_0 + \mathbb{Z} e_1}|_{B_\infty(0,R)}$, or a single $e_2$-line slice $\mathbf{1}_{z_0 + \mathbb{Z} e_2}|_{B_\infty(0,R)}$ ($z_0 \in B_\infty(0, R)$). All three types indeed lie in $\mathcal{L}(X_3)$ by the remark after Lemma 3, contributing at most $1 + 2(2R+1)^2$ patterns.
- If $2 \le n \le 2R$, shifting $p$ by an integer multiple of $u_n$ leaves $\sigma_p(x^{(n)})$ unchanged, so we may assume $0 \le p_3 < n^3$. Set $M_1 := (R+1)n + R + 1$ and $M_2 := (R+1)n^2 + R + 1$.
  - If $|p_1| > (R+1)n + R$ and some $(\ell n, y, n + \ell n^3) \in B_n$ lay in $p + B_\infty(0, R)$, then $|\ell n^3 + n - p_3| \le R$. Since $0 \le p_3 < n^3$ and $2 \le n < n^3$, we have $|p_3 - n| < n^3$, so $|\ell| n^3 < n^3 + R$, giving $|\ell| \le 1 + R/n^3 \le R + 1$, whence $|p_1| \le |\ell n| + R \le (R+1)n + R$, contradiction. Thus whenever $|p_1| > (R+1)n + R$, the box $p + B_\infty(0, R)$ is disjoint from $B_n$; replacing $p_1$ by $M_1$ keeps it disjoint from $B_n$ and does not change membership in $A_n$ (which depends only on the second and third coordinates), leaving $\sigma_p(x^{(n)})|_{B_\infty(0,R)}$ identical.
  - Symmetrically, if $|p_2| > (R+1)n^2 + R$ and some $(x, k n^2, k n^3) \in A_n$ lay in $p + B_\infty(0, R)$, then $|k n^3 - p_3| \le R$, giving $|k| n^3 < n^3 + R$, $|k| \le R + 1$, and $|p_2| \le (R+1)n^2 + R$, contradiction. Replacing $p_2$ by $M_2$ leaves $\sigma_p(x^{(n)})|_{B_\infty(0,R)}$ identical.

  Therefore every pattern arising from $2 \le n \le 2R$ appears for some $p \in [-M_1, M_1] \times [-M_2, M_2] \times [0, n^3 - 1]$.

This yields a terminating decision procedure for $\gamma \in \mathcal{L}(X_3)$ (any finite pattern of shape $\Gamma$ extends to a $B_\infty(0, R)$ pattern with $\Gamma \subseteq B_\infty(0, R)$). For $R \ge 1$ and $n \ge 2$, we have $R + 1 \le R n$, hence $M_1 \le (2R+1)n$ and $2M_1 + 1 \le 3(2R+1)n$; similarly $M_2 \le (2R+1)n^2$ and $2M_2 + 1 \le 3(2R+1)n^2$. Thus
$$|\mathcal{L}_{B_\infty(0,R)}(X_3)| \le 1 + 2(2R+1)^2 + \sum_{n=2}^{2R} 9(2R+1)^2 n^6 \le 3(2R+1)^9 + 9(2R+1)^2 (2R)(2R)^6 \le 12(2R+1)^9.$$
Consequently, the topological entropy satisfies $h(X_3) = \lim_{R \to \infty} \frac{\log |\mathcal{L}_{B_\infty(0,R)}(X_3)|}{(2R+1)^3} = 0$, and the entropy dimension $\limsup_{m \to \infty} \frac{\log \log |\mathcal{L}_{[0,m-1]^3}(X_3)|}{\log m} = 0$ (since $[0, m-1]^3 \subseteq B_\infty(0, m)$). $\square$

*(Remark: The same explicit finite-box check decides membership of any finite pattern in $\mathcal{L}(X_d)$ for every $d \ge 4$: a pattern is legal iff at most one $\mathbb{Z}^3$-slice contains a $1$, and that slice belongs to $\mathcal{L}(X_3)$.)*

---

## 4. Exact Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/grandjean-icalp2018.128-subshift-inf-dirs/verify.py
```
Pure Python stdlib, AST-verified zero floating-point literals/calls and zero `/` divisions, deterministic across `PYTHONHASHSEED`. Independently checks:
1. Lemma 1 exact $d_\infty$-separation and disjointness across $n = 2..12$ and $k, \ell \in [-5, 5]$.
2. Lemma 2 periodicity under $m u_n$ ($m \in \{-2,-1,0,1,2\}$) for $n = 2..8$, exact stabilizer intersection with $[-2n,2n] \times [-n^2,n^2] \times [-n^3,n^3]$ for $n = 3, 4$ and $[-2n,2n] \times [-2n^2,2n^2] \times [-2n^3,2n^3]$ for $n = 2$ (capturing all 5 multiples $m \in \{-2,\dots,2\}$), primitive direction $\gcd$, slope distinctness, and exact Vandermonde determinant $\det(u_{n_1}, u_{n_2}, u_{n_3}) = n_1 n_2 n_3 (n_2-n_1)(n_3-n_1)(n_3-n_2) \neq 0$ for all triples $2 \le n_1 < n_2 < n_3 \le 12$.
3. Lemma 3 ball-pattern classification on $B_\infty(0, R)$ with $n > 2R$ ($R = 1, 2, 3$, $n = 2R+1, 2R+2$) and explicit convergence witnesses for $0^{\mathbb{Z}^3}$, $\mathbf{1}_{z_0 + \mathbb{Z} e_1}$, and $\mathbf{1}_{z_0 + \mathbb{Z} e_2}$.
4. Lemma 4 padding for $d = 4$ (exact stabilizer check for $u_n^{(4)} = (n, n^2, n^3, 0)$, slice uniqueness, and nonzero period for limit points).
5. Proposition 5 finite-box reduction bounds $M_1, M_2$ and exact count inequality $\le 12(2R+1)^9$ for $R = 1..20$.
