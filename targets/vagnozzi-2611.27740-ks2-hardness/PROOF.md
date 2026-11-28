# Proof: Real Distinct-Outer-Product $\mathrm{NP}$-Hardness of $\mathsf{KS}_2(1-\delta)$

## Result Summary

We settle the Section 4 distinct-vectors open problem of Vagnozzi (`arXiv:2611.27740v1`, `weaver2.tex` L542–545) in the strongest form over $\mathbb{R}^d$ (and even over $\mathbb{Q}^d$ for $r = 4k^2 - 2$), simultaneously resolving the real-vector distinctness gap left open by `rainwangphy/aftd-platform` (`OP-2182` / `Ks2DistinctPhaseTwist.lean`) and proving $\mathrm{NP}$-hardness for the stronger distinct-outer-product restriction (`Ks2DistinctOuterLanguage.lean`, no two vectors proportional):

> **Theorem 1 (Main Result).** For every even integer $r \ge 4$, let $\alpha_r = \frac{1}{r+2}$, $c = \sqrt{\alpha_r}$, and $\beta_r = \frac{1}{r+2}\sqrt{r - \frac{4r}{(r-1)^2}}$. There is a deterministic polynomial-time reduction mapping any $r$-uniform hypergraph $\mathbf{H}$ from $\mathrm{PCSP}(\mathbf{B}^{(r)}, \mathbf{H}_3^{(r)})$ (`Theorem 2.1`, Guruswami–Lee) to a finite set of vectors $\mathcal{V}'_{\mathbf{H}} \subset \mathbb{R}^{d'}$ (with every coordinate in $\mathbb{Q}\sqrt{\alpha_r}$, and purely in $\mathbb{Q}^{d'}$ whenever $r = 4k^2 - 2$, $k \ge 2$) satisfying:
> 1. *(Pairwise distinct rank-one outer products)* For all distinct $u, w \in \mathcal{V}'_{\mathbf{H}}$, $u u^\top \neq w w^\top$ (equivalently $u \neq \pm w$; in particular no vector is repeated).
> 2. *(Equal norm & resolution of identity)* $\|u\|_2^2 = \alpha_r$ for every $u \in \mathcal{V}'_{\mathbf{H}}$, and $\sum_{u \in \mathcal{V}'_{\mathbf{H}}} u u^\top = I_{d'}$.
> 3. *(Perfect completeness)* If $\mathbf{H} \to \mathbf{B}^{(r)}$, then $W(\mathcal{V}'_{\mathbf{H}}) = 0$.
> 4. *(Unchanged soundness)* If $\mathbf{H} \not\to \mathbf{H}_3^{(r)}$, then $W(\mathcal{V}'_{\mathbf{H}}) \ge \beta_r$.
>
> Consequently, for every $\epsilon \in (0, 1)$ there exists $\delta \in (0, 1)$ with $1 - \delta > \epsilon$ such that $\mathsf{KS}_2(1-\delta)$ is $\mathrm{NP}$-hard even when restricted to equal-norm real (or rational) vectors with pairwise distinct outer products $u u^\top$.

Note that Section 4's second question (`weaver2.tex` L546, whether $\mathsf{KS}_2(1)$ is $\mathrm{NP}$-hard / $c_K \ge 1$) remains **open**; in Section 4 we record a universal single-column barrier proving why no fixed-direction lower bound $\|Z u\|_2$ can reach $c = 1$ for any $\alpha < 1$.

---

## 1. Rational Orthogonal Gadgets and Elementary Lemmas

We define two explicit families of rational orthogonal matrices and one $4$-vector Hadamard quadruple.

### 1.1 Explicit $2 \times 2$ Rational Rotations
For each integer $t \ge 2$, define
$$R^{(2)}(t) := \frac{1}{t^2 + 1} \begin{pmatrix} t^2 - 1 & -2t \\ 2t & t^2 - 1 \end{pmatrix} \in \mathbb{Q}^{2 \times 2}.$$

**Lemma 1.1.**
1. For every integer $t \ge 2$, $R^{(2)}(t)^\top R^{(2)}(t) = R^{(2)}(t) R^{(2)}(t)^\top = I_2$.
2. Let $r_{t,a}^{(2)} := R^{(2)}(t) e_a$ for $a \in \{1, 2\}$. The rank-one matrices $\{ r_{t,a}^{(2)} (r_{t,a}^{(2)})^\top : t \in \mathbb{Z}_{\ge 2},\; a \in \{1, 2\} \}$ are pairwise distinct, and every entry of every $r_{t,a}^{(2)}$ is nonzero.

*Proof.*
(1) $(t^2 - 1)^2 + (2t)^2 = t^4 - 2t^2 + 1 + 4t^2 = (t^2+1)^2$, and the columns are orthogonal: $(t^2-1)(-2t) + (2t)(t^2-1) = 0$.
(2) For $t \ge 2$, $t^2 - 1 \ge 3 > 0$ and $2t \ge 4 > 0$, so both entries of $r_{t,1}^{(2)}$ are strictly positive, while $r_{t,2}^{(2)}$ has negative first entry and positive second entry. Hence for $M = r_{t,a}^{(2)} (r_{t,a}^{(2)})^\top$, the off-diagonal entry $M_{12}$ satisfies $M_{12} > 0$ for $a = 1$ and $M_{12} < 0$ for $a = 2$, so $a=1$ and $a=2$ never share an outer product. For fixed $a = 1$ and $t \ge 2$, the ratio of positive entries $r_{t,1,2}^{(2)} / r_{t,1,1}^{(2)} = \frac{2t}{t^2 - 1} = \frac{2}{t - 1/t}$ equals $M_{12} / M_{11}$ and is strictly decreasing in $t \ge 2$, uniquely identifying $t$. For fixed $a = 2$, $M_{12}/M_{22} = -\frac{2t}{t^2-1}$ likewise recovers $t$ uniquely. $\square$

### 1.2 Explicit $3 \times 3$ Rational Householder Reflections
For each integer $t \ge 2$, let $w_t := (1, t, t^2)^\top \in \mathbb{Z}^3$, so $\|w_t\|_2^2 = 1 + t^2 + t^4$, and define
$$H^{(3)}(t) := I_3 - \frac{2}{1 + t^2 + t^4} w_t w_t^\top \in \mathbb{Q}^{3 \times 3}.$$

**Lemma 1.2.**
1. For every integer $t \ge 2$, $H^{(3)}(t)$ is symmetric and orthogonal: $H^{(3)}(t)^2 = H^{(3)}(t) H^{(3)}(t)^\top = I_3$.
2. Let $r_{t,a}^{(3)} := H^{(3)}(t) e_a$ for $a \in \{1, 2, 3\}$. All entries of every $r_{t,a}^{(3)}$ are nonzero, and the rank-one matrices $\{ r_{t,a}^{(3)} (r_{t,a}^{(3)})^\top : t \in \mathbb{Z}_{\ge 2},\; a \in \{1, 2, 3\} \}$ are pairwise distinct.

*Proof.*
(1) Standard Householder reflection: $(I - \frac{2}{\|w\|^2} w w^\top)^2 = I - \frac{4}{\|w\|^2} w w^\top + \frac{4 \|w\|^2}{\|w\|^4} w w^\top = I$.
(2) Multiplying out the three columns for $t \ge 2$ and letting $D_t = 1 + t^2 + t^4 > 0$:
- $r_{t,1}^{(3)} = \frac{1}{D_t}(t^4 + t^2 - 1,\; -2t,\; -2t^2)^\top$. Since $t^4 + t^2 - 1 \ge 19 > 0$, the coordinate sign pattern is $(+, -, -)$.
- $r_{t,2}^{(3)} = \frac{1}{D_t}(-2t,\; t^4 - t^2 + 1,\; -2t^3)^\top$. Since $t^4 - t^2 + 1 \ge 13 > 0$, the coordinate sign pattern is $(-, +, -)$.
- $r_{t,3}^{(3)} = \frac{1}{D_t}(-2t^2,\; -2t^3,\; 1 + t^2 - t^4)^\top$. Since $1 + t^2 - t^4 \le -11 < 0$, the coordinate sign pattern is $(-, -, -)$.

In particular, every entry is nonzero, and for $M = r_{t,a}^{(3)} (r_{t,a}^{(3)})^\top$, the off-diagonal sign triple $(\operatorname{sgn}(M_{12}), \operatorname{sgn}(M_{13}), \operatorname{sgn}(M_{23}))$ is:
- $(-, -, +)$ for $a = 1$,
- $(-, +, -)$ for $a = 2$,
- $(+, +, +)$ for $a = 3$.
These three sign triples are pairwise distinct, so $a \neq b$ never yields the same outer product. Within each $a \in \{1, 2, 3\}$, the ratio of off-diagonal entries of $M$ recovers $t \ge 2$ uniquely:
- For $a = 1$: $M_{13} / M_{12} = (r_{t,1}^{(3)})_3 / (r_{t,1}^{(3)})_2 = t$.
- For $a = 2$: $M_{23} / M_{12} = (r_{t,2}^{(3)})_3 / (r_{t,2}^{(3)})_1 = t^2$ (injective on $t \ge 2$).
- For $a = 3$: $M_{23} / M_{13} = (r_{t,3}^{(3)})_2 / (r_{t,3}^{(3)})_1 = t$. $\square$

### 1.3 Multilinear Extreme-Point Lemma for Hadamard Quadruples
Let $\mathcal{S}_4 := \{(+1,+1,+1),\; (+1,-1,-1),\; (-1,+1,-1),\; (-1,-1,+1)\} \subset \{\pm 1\}^3$, and enumerate its elements as $s^{(1)}, s^{(2)}, s^{(3)}, s^{(4)}$. On a $4$-dimensional coordinate block $\{e_0, e_1, e_2, e_3\}$, define for $t \in \{1, 2, 3, 4\}$:
$$\hat{u}^{(t)} := \frac{1}{2}\Bigl(e_0 + s^{(t)}_1 e_1 + s^{(t)}_2 e_2 + s^{(t)}_3 e_3\Bigr).$$

**Lemma 1.3.**
1. $\|\hat{u}^{(t)}\|_2^2 = 1$ for all $t \in [4]$, and the four outer products $\hat{u}^{(t)} (\hat{u}^{(t)})^\top$ are pairwise distinct.
2. $\sum_{t=1}^4 \hat{u}^{(t)} (\hat{u}^{(t)})^\top = e_0 e_0^\top + e_1 e_1^\top + e_2 e_2^\top + e_3 e_3^\top$.
3. For any signing $\sigma : [4] \to \{\pm 1\}$, let $\bar{\sigma} := \frac{1}{4}\sum_{t=1}^4 \sigma(t) \in [-1, 1]$ and $z := \sum_{t=1}^4 \sigma(t) \hat{u}^{(t)} (\hat{u}^{(t)})^\top e_0$. Then:
   $$z_0 = \bar{\sigma}, \qquad \sum_{k=1}^3 z_k^2 = 1 - \bar{\sigma}^2.$$
4. *(Multilinear Minimization)* For every $S \in \mathbb{R}$ and every $(x, y) \in [-1, 1]^2$,
   $$(S + x + y)^2 + (1 - x^2) + (1 - y^2) \ge \min_{\tau \in \{0, \pm 2\}} (S + \tau)^2.$$

*Proof.*
(1) Each $\hat{u}^{(t)}$ has four entries in $\{\pm 1/2\}$, so $\|\hat{u}^{(t)}\|_2^2 = 1$. The $(0, 1), (0, 2), (0, 3)$ entries of $\hat{u}^{(t)} (\hat{u}^{(t)})^\top$ equal $\frac{1}{4}(s^{(t)}_1, s^{(t)}_2, s^{(t)}_3)$, which are pairwise distinct over $t \in [4]$.
(2)–(3) Let $H_4$ be the $4 \times 4$ matrix whose $t$-th row is $(1, s^{(t)}_1, s^{(t)}_2, s^{(t)}_3)$. Since $\frac{1}{2} H_4$ has orthonormal columns (each pair of columns agrees in two coordinates and disagrees in two), $\sum_{t=1}^4 \hat{u}^{(t)} (\hat{u}^{(t)})^\top = (\frac{1}{2} H_4)^\top (\frac{1}{2} H_4) = I_4$, proving (2). Moreover, $z = (\frac{1}{2} H_4)^\top \operatorname{diag}(\sigma) (\frac{1}{2} H_4) e_0 = \frac{1}{4} H_4^\top \sigma$, so $z_0 = \frac{1}{4} \sum_{t=1}^4 \sigma(t) = \bar{\sigma}$, and since $\frac{1}{2} H_4$ is orthogonal, $\|z\|_2^2 = \|\frac{1}{2} H_4^\top (\frac{1}{2} \sigma)\|_2^2 = \frac{1}{4} \|\sigma\|_2^2 = 1$, hence $\sum_{k=1}^3 z_k^2 = 1 - \bar{\sigma}^2$.
(4) Expanding the quadratic terms gives an exact cancellation of $x^2$ and $y^2$:
$$(S + x + y)^2 + (1 - x^2) + (1 - y^2) = S^2 + 2S(x + y) + 2xy + 2.$$
As a function of $(x, y) \in [-1, 1]^2$, the right-hand side is affine in $x$ for fixed $y$ and affine in $y$ for fixed $x$. Hence its minimum on the compact square $[-1, 1]^2$ is attained at a vertex $(x, y) \in \{\pm 1\}^2$. Evaluating at $(+1,+1)$, $(-1,-1)$, and $(+1,-1)/(-1,+1)$ yields $(S+2)^2$, $(S-2)^2$, and $S^2$, whose minimum is $\min_{\tau \in \{0, \pm 2\}} (S + \tau)^2$. $\square$

---

## 2. Construction of the Real Distinct-Outer-Product Instance $\mathcal{V}'_{\mathbf{H}}$

Fix an even integer $r \ge 4$, and set $\alpha_r = \frac{1}{r+2}$, $c = \sqrt{\alpha_r}$, and $\beta_r = \frac{1}{r+2}\sqrt{r - \frac{4r}{(r-1)^2}}$.
By Kun's Theorem (`Theorem 3.2`, `weaver2.tex` L154–161) with $k = 3$ and $g = 3$, $\mathrm{PCSP}(\mathbf{B}^{(r)}, \mathbf{H}_3^{(r)})$ (`Theorem 2.1`, `weaver2.tex` L116–118) reduces in deterministic polynomial time to the same promise problem on $r$-uniform linear hypergraphs $\mathbf{H} = (V, E)$ with girth $\ge 3$ (so each hyperedge $h \in E$ has $r$ distinct vertices, and distinct hyperedges share at most one vertex). If $E = \emptyset$, then $\mathbf{H} \to \mathbf{B}^{(r)}$ holds vacuously and we output a fixed trivial YES instance in $\mathbb{R}^2$ of $2(r+2)$ vectors $\{ c \, r_{t,a}^{(2)} : t \in \{2,\dots,r+3\}, a \in \{1,2\} \}$ (whose signing with $r/2+1$ copies of $+1$ and $r/2+1$ copies of $-1$ across $t$ gives $Z=0$ and pairwise distinct outer products by Lemma 1.1). Thus assume $E \neq \emptyset$.

### 2.1 Coordinate System $L'_{\mathbf{H}}$
1. For each vertex $v \in V$, let $q_v := 4^{t_v}$ be the smallest **even** power of $2$ (i.e., power of $4$) such that $q_v \ge \deg(v) + 4$, and let $j_v := q_v - \deg(v) \ge 4$. Note that $q_v < 4(\deg(v) + 4) \le 4(|E| + 4)$.
2. Introduce:
   - a hyperedge coordinate $x_h$ for each $h \in E$;
   - private vertex coordinates $x_{v,j}$ for each $v \in V$ and $j \in [j_v]$;
   - two $3$-coordinate hyperedge blocks $B_{h,1} = \{ (h, 1, 1), (h, 1, 2), (h, 1, 3) \}$ and $B_{h,2} = \{ (h, 2, 1), (h, 2, 2), (h, 2, 3) \}$ for each $h \in E$.
   Let $L'_{\mathbf{H}}$ be the disjoint union of all these coordinate labels, and let $d' := |L'_{\mathbf{H}}| = O(r|E| + |V|)$.

### 2.2 Vector Family $\mathcal{V}'_{\mathbf{H}}$
Define $T_v := \{h \in E \mid v \in h\} \dot\cup \{(v, j) \mid j \in [j_v]\}$ (so $|T_v| = q_v = 4^{t_v}$), and let $Q_v \in \mathbb{R}^{T_v \times T_v}$ be the normalized Sylvester–Hadamard matrix of order $q_v$ (entries $\pm 2^{-t_v} \in \mathbb{Q}$, $Q_v Q_v^\top = I_{T_v}$). Let $\iota_S : \mathbb{R}^S \to \mathbb{R}^{L'_{\mathbf{H}}}$ denote zero-padded coordinate inclusion for any $S \subseteq L'_{\mathbf{H}}$.

1. **Vertex vectors $S_v$ ($v \in V$):** Identical to Vagnozzi (`weaver2.tex` L217–220):
   $$w_{v, t} := c \, \iota_{T_v}(Q_v e_t) \quad (t \in T_v).$$
   Notice that when $r = 4k^2 - 2$, $c = \frac{1}{2k} \in \mathbb{Q}$ and $Q_v \in \mathbb{Q}^{T_v \times T_v}$, so $w_{v,t} \in \mathbb{Q}^{d'}$.

2. **Private vertex auxiliary vectors $A'_v$ ($v \in V$):** Since $j_v \ge 4$, partition $T_v \setminus E = \{(v, 1), \dots, (v, j_v)\}$ into pairwise disjoint blocks $P_{v,1}, \dots, P_{v, m_v}$ of size $2$ or $3$ (specifically, if $j_v = 2k$, $k$ pairs; if $j_v = 2k + 3$, $k$ pairs and one triple). For each block $P_{v,p}$ of size $s \in \{2, 3\}$, each index $i \in \{2, 3, \dots, r + 2\}$, and each $a \in [s]$, include the vector
   $$u_{v, p, i, a} := c \, \iota_{P_{v,p}}\bigl(r_{i,a}^{(s)}\bigr).$$

3. **Hyperedge Hadamard quadruples $U_{h,1}, U_{h,2}$ ($h \in E$):** For each $\ell \in \{1, 2\}$, let $S_{h,\ell} := \{h\} \cup B_{h,\ell}$ (ordered as $(h, (h,\ell,1), (h,\ell,2), (h,\ell,3))$). For each $t \in [4]$, include
   $$u_{h, \ell}^{(t)} := c \, \iota_{S_{h,\ell}}(\hat{u}^{(t)}) = \frac{c}{2}\Bigl(e_h + s^{(t)}_1 e_{(h,\ell,1)} + s^{(t)}_2 e_{(h,\ell,2)} + s^{(t)}_3 e_{(h,\ell,3)}\Bigr).$$

4. **Hyperedge auxiliary balancing vectors $C_{h,1}, C_{h,2}$ ($h \in E$):** For each $\ell \in \{1, 2\}$, each $i \in \{2, 3, \dots, r + 2\}$, and each $a \in \{1, 2, 3\}$, include
   $$c_{h, \ell, i, a} := c \, \iota_{B_{h,\ell}}\bigl(r_{i,a}^{(3)}\bigr).$$

Let $\mathcal{V}'_{\mathbf{H}}$ be the collection of all vectors in (1)–(4). All coefficients lie in $\mathbb{Q} \cdot c$ with bit-length $O(\log |L'_{\mathbf{H}}| + \log r)$ (purely in $\mathbb{Q}^{d'}$ when $r = 4k^2 - 2$), and $|\mathcal{V}'_{\mathbf{H}}| = O(r|V| + r^2|E|)$, so $\mathcal{V}'_{\mathbf{H}}$ is constructed in deterministic polynomial time.

---

## 3. Proof of Theorem 1

### 3.1 Validity and Pairwise Distinct Outer Products

**Lemma 3.1 (Pairwise Distinct Outer Products).** For all distinct indices $p \neq q$ in $\mathcal{V}'_{\mathbf{H}}$, $v_p v_p^\top \neq v_q v_q^\top$ (equivalently $v_p \neq \pm v_q$).

*Proof.* Every vector $v \in \mathcal{V}'_{\mathbf{H}}$ is nonzero, and $v v^\top = w w^\top$ implies $\operatorname{supp}(v) = \operatorname{supp}(w)$ (since $(v v^\top)_{xx} = v_x^2$). Compare the supports of the four vector types:
- Any $w_{v,t} \in S_v$ has $\operatorname{supp}(w_{v,t}) = T_v$ (every entry of $Q_v$ is $\pm 2^{-t_v} \neq 0$), which has size $q_v \ge \deg(v) + 4 \ge 4$ and includes all $j_v \ge 4$ private coordinates $\{(v, 1), \dots, (v, j_v)\}$. For $v \neq v'$, $T_v \setminus E$ and $T_{v'} \setminus E$ are nonempty and disjoint, so $T_v \neq T_{v'}$. Moreover, within a fixed $S_v$, for $t \neq t'$, $w_{v,t} \perp w_{v,t'}$ because $Q_v$ is orthogonal, so $\operatorname{tr}(w_{v,t} w_{v,t}^\top w_{v,t'} w_{v,t'}^\top) = 0 \neq \alpha_r^2$, giving distinct outer products.
- Any $u_{v,p,i,a} \in A'_v$ has $\operatorname{supp}(u_{v,p,i,a}) = P_{v,p}$ (Lemmas 1.1 and 1.2 ensure all $s \in \{2, 3\}$ entries are nonzero). Because $|P_{v,p}| \le 3 < 4 \le |T_{v'}|$ and $P_{v,p} \subseteq T_v \setminus E$, its support differs from every $S_{v'}$, every $U_{h,\ell}$ (size $4$), every $C_{h,\ell}$ (supported in $B_{h,\ell}$), and every other block $P_{v',p'}$. Within a fixed block $P_{v,p}$, Lemmas 1.1 and 1.2 guarantee all $s(r+1)$ outer products are pairwise distinct.
- Any $u_{h,\ell}^{(t)} \in U_{h,\ell}$ has $\operatorname{supp}(u_{h,\ell}^{(t)}) = S_{h,\ell} = \{h\} \cup B_{h,\ell}$ (size $4$, disjoint across $(h, \ell)$ since $B_{h,\ell} \cap B_{h',\ell'} = \emptyset$ for $(h, \ell) \neq (h', \ell')$). It cannot match any $S_v$ because every $T_v$ contains private vertex coordinates $(v, j) \notin S_{h,\ell}$. Within fixed $(h, \ell)$, Lemma 1.3(1) guarantees the $4$ outer products are pairwise distinct.
- Any $c_{h,\ell,i,a} \in C_{h,\ell}$ has $\operatorname{supp}(c_{h,\ell,i,a}) = B_{h,\ell}$ (size $3$, disjoint across $(h, \ell)$ and disjoint from all $T_v$). Within fixed $(h, \ell)$, Lemma 1.2 guarantees all $3(r+1)$ outer products are pairwise distinct. $\square$

**Lemma 3.2 (Validity, corresponding to `Lemma 3.1` of `weaver2.tex`).** Every $u \in \mathcal{V}'_{\mathbf{H}}$ satisfies $\|u\|_2^2 = \alpha_r$, and $\sum_{u \in \mathcal{V}'_{\mathbf{H}}} u u^\top = I_{L'_{\mathbf{H}}}$.

*Proof.* Since $Q_v$, $R^{(2)}(i)$, $H^{(3)}(i)$, and $\hat{u}^{(t)}$ have unit-norm columns, every vector in $\mathcal{V}'_{\mathbf{H}}$ has squared norm $c^2 = \alpha_r$. Summing outer products:
- From $\bigcup_v S_v$: $\sum_{t \in T_v} w_{v,t} w_{v,t}^\top = \alpha_r \iota_{T_v} Q_v Q_v^\top \iota_{T_v}^\top = \alpha_r I_{T_v}$. Since $T_v \cap T_{v'} \subseteq E$ for $v \neq v'$ and linearity gives $|\{v \in V : v \in h\}| = r$,
  $$\sum_{v \in V} \sum_{w \in S_v} w w^\top = r \alpha_r I_E + \alpha_r \sum_{v \in V} I_{T_v \setminus E}.$$
- From $A'_v$: for each block $P_{v,p}$ of size $s \in \{2, 3\}$ and each $i \in \{2, \dots, r+2\}$, orthogonality (Lemmas 1.1(1), 1.2(1)) gives $\sum_{a=1}^s u_{v,p,i,a} u_{v,p,i,a}^\top = \alpha_r I_{P_{v,p}}$. Summing over $r+1$ values of $i$ and all blocks $p$ gives $(r+1)\alpha_r I_{T_v \setminus E}$.
- From $U_{h,\ell}$ ($\ell \in \{1, 2\}$): by Lemma 1.3(2), $\sum_{t=1}^4 u_{h,\ell}^{(t)} (u_{h,\ell}^{(t)})^\top = \alpha_r (e_h e_h^\top + I_{B_{h,\ell}})$.
- From $C_{h,\ell}$ ($\ell \in \{1, 2\}$): by Lemma 1.2(1) summed over $i \in \{2, \dots, r+2\}$, $\sum_{i,a} c_{h,\ell,i,a} c_{h,\ell,i,a}^\top = (r+1)\alpha_r I_{B_{h,\ell}}$.

Summing all four contributions yields $(r+2)\alpha_r (I_E + \sum_v I_{T_v \setminus E} + \sum_{h,\ell} I_{B_{h,\ell}}) = I_{L'_{\mathbf{H}}}$. $\square$

### 3.2 Completeness

**Lemma 3.3 (Completeness, strengthening `Lemma 3.2` of `weaver2.tex`).** If $\mathbf{H} \to \mathbf{B}^{(r)}$, then $W(\mathcal{V}'_{\mathbf{H}}) = 0$.

*Proof.* Let $f : V \to \{\pm 1\}$ be a homomorphism $\mathbf{H} \to \mathbf{B}^{(r)}$. Since $r$ is even, for every $h \in E$ we have $b_h := \sum_{v \in h} f(v) \in \{0, \pm 2\}$. Define $\sigma : \mathcal{V}'_{\mathbf{H}} \to \{\pm 1\}$ as follows:
1. For each $v \in V$ and all $w \in S_v$, set $\sigma(w) = f(v)$. Then $\sum_{w \in S_v} \sigma(w) w w^\top = f(v)\alpha_r I_{T_v}$.
2. For each $v \in V$ and each block $P_{v,p}$, partition the $r+1$ indices $\{2, \dots, r+2\}$ into $r/2 + 1$ indices given sign $-f(v)$ (for all $a \in [s]$ simultaneously) and $r/2$ indices given sign $+f(v)$ (for all $a \in [s]$ simultaneously). Since $\sum_{a=1}^s u_{v,p,i,a} u_{v,p,i,a}^\top = \alpha_r I_{P_{v,p}}$ for every $i$, summing over $i$ yields $-f(v)\alpha_r I_{P_{v,p}}$, hence $\sum_{u \in A'_v} \sigma(u) u u^\top = -f(v)\alpha_r I_{T_v \setminus E}$.
3. For each $h \in E$, pick $(\tau_{h,1}, \tau_{h,2}) \in \{\pm 1\}^2$ such that $\tau_{h,1} + \tau_{h,2} = -b_h$ (possible since $b_h \in \{0, \pm 2\}$). Set $\sigma(u_{h,\ell}^{(t)}) = \tau_{h,\ell}$ for all $t \in [4]$. By Lemma 1.3(2),
   $$\sum_{t=1}^4 \sigma(u_{h,\ell}^{(t)}) u_{h,\ell}^{(t)} (u_{h,\ell}^{(t)})^\top = \tau_{h,\ell} \alpha_r (e_h e_h^\top + I_{B_{h,\ell}}).$$
4. For each $h \in E$ and $\ell \in \{1, 2\}$, assign $-\tau_{h,\ell}$ to all three vectors of $r/2 + 1$ indices $i \in \{2, \dots, r+2\}$ in $C_{h,\ell}$ and $+\tau_{h,\ell}$ to the remaining $r/2$ indices. Then $\sum_{w \in C_{h,\ell}} \sigma(w) w w^\top = -\tau_{h,\ell}\alpha_r I_{B_{h,\ell}}$.

Adding (1)–(4), every $T_v \setminus E$ cancels to $0$, every $B_{h,\ell}$ cancels to $0$, and every $e_h$ coefficient equals $\alpha_r(b_h + \tau_{h,1} + \tau_{h,2}) = 0$. Hence $Z_\sigma = \sum_{u \in \mathcal{V}'_{\mathbf{H}}} \sigma(u) u u^\top = 0$, so $W(\mathcal{V}'_{\mathbf{H}}) = 0$. $\square$

### 3.3 Soundness

**Lemma 3.4 (Soundness, strengthening `Lemma 3.3`–`Lemma 3.5` of `weaver2.tex`).** If $\mathbf{H} \not\to \mathbf{H}_3^{(r)}$, then $W(\mathcal{V}'_{\mathbf{H}}) \ge \beta_r$.

*Proof.* Fix an arbitrary signing $\sigma : \mathcal{V}'_{\mathbf{H}} \to \{\pm 1\}$ and write $Z := \sum_{u \in \mathcal{V}'_{\mathbf{H}}} \sigma(u) u u^\top$.
For each $v \in V$, set $a_v := \frac{1}{q_v} \sum_{w \in S_v} \sigma(w) \in [-1, 1]$ and $M_v := Q_v D_{v,\sigma} Q_v^\top$, where $D_{v,\sigma}$ is the diagonal matrix of signs $\sigma(w_{v,t})$ ($t \in T_v$). Exactly as in `weaver2.tex` (`L366–380`), $M_v$ is symmetric and orthogonal with diagonal entries $(M_v)_{jj} = a_v$, so the non-diagonal entries of column $h \in T_v$ of $M_v$ have squared norm $1 - a_v^2$.

Fix any hyperedge $h \in E$, and inspect the column $Z e_h$. The ONLY vectors $u \in \mathcal{V}'_{\mathbf{H}}$ with $\langle u, e_h \rangle \neq 0$ are:
- $w \in S_v$ for $v \in h$ (whose supports are $T_v$),
- $u \in U_{h,1}$ (supported on $\{h\} \cup B_{h,1}$), and
- $u \in U_{h,2}$ (supported on $\{h\} \cup B_{h,2}$);
all vectors in $\bigcup_v A'_v$, $\bigcup_{h',\ell} C_{h',\ell}$, and $U_{h',\ell}$ ($h' \neq h$) are orthogonal to $e_h$.

Moreover, by linearity of $\mathbf{H}$, the sets $\{h\}$, $\{T_v \setminus \{h\} : v \in h\}$, $B_{h,1}$, and $B_{h,2}$ are pairwise disjoint! Setting $\bar{\sigma}_{h,\ell} := \frac{1}{4}\sum_{t=1}^4 \sigma(u_{h,\ell}^{(t)}) \in [-1, 1]$ for $\ell \in \{1, 2\}$, Lemma 1.3(3) gives the $e_h$-entry $\alpha_r \bar{\sigma}_{h,\ell}$ and $B_{h,\ell}$-squared norm $\alpha_r^2 (1 - \bar{\sigma}_{h,\ell}^2)$ from $U_{h,\ell}$. Combining these disjoint coordinate contributions with `Lemma 3.4` (`lem:column`) of `weaver2.tex` yields the exact identity:
$$\|Z e_h\|_2^2 = \alpha_r^2 \left[ \left(\sum_{v \in h} a_v + \bar{\sigma}_{h,1} + \bar{\sigma}_{h,2}\right)^2 + (1 - \bar{\sigma}_{h,1}^2) + (1 - \bar{\sigma}_{h,2}^2) + r - \sum_{v \in h} a_v^2 \right].$$
Applying Lemma 1.3(4) with $S = \sum_{v \in h} a_v$ and $(x, y) = (\bar{\sigma}_{h,1}, \bar{\sigma}_{h,2}) \in [-1, 1]^2$, there exists $\tau_h \in \{0, \pm 2\}$ such that
$$\|Z e_h\|_2^2 \ge \alpha_r^2 \left[ \left(\sum_{v \in h} a_v + \tau_h\right)^2 + r - \sum_{v \in h} a_v^2 \right] = \alpha_r^2 F_r\bigl((a_v)_{v \in h}, \tau_h\bigr).$$
Define the same $3$-colouring $f_\sigma : V \to \{0, 1, 2\}$ as `weaver2.tex` (`L507–514`, with $\kappa = \frac{2}{r-1}$): $f_\sigma(v) = 0$ if $a_v < -\kappa$, $1$ if $|a_v| \le \kappa$, and $2$ if $a_v > \kappa$. Since $\mathbf{H} \not\to \mathbf{H}_3^{(r)}$, some hyperedge $h \in E$ is monochromatic under $f_\sigma$. By `Lemma 3.5` (`lem:scalar`, `weaver2.tex` L448–496), $F_r((a_v)_{v \in h}, \tau_h) \ge C_r = r - \frac{4r}{(r-1)^2}$, so
$$\|Z\|_2^2 \ge \|Z e_h\|_2^2 \ge \alpha_r^2 C_r = \beta_r^2.$$
Since $\sigma$ was arbitrary, $W(\mathcal{V}'_{\mathbf{H}}) \ge \beta_r$. $\square$

### 3.4 Proof of Theorem 1 and Corollary
*Proof of Theorem 1.* Lemmas 3.1, 3.2, 3.3, and 3.4 combine with `Theorem 2.1` (Guruswami–Lee) and `Theorem 3.2` (Kun). For any $\epsilon \in (0, 1)$, choosing $r = 4k^2 - 2$ sufficiently large gives $\frac{\beta_r}{\sqrt{\alpha_r}} = \sqrt{\frac{r}{r+2}\left(1 - \frac{4}{(r-1)^2}\right)} > \epsilon$, while $\sqrt{\alpha_r} = \frac{1}{2k} \in \mathbb{Q}$ makes every vector coordinate in $\mathcal{V}'_{\mathbf{H}}$ strictly rational over $\mathbb{Q}$. Setting $1 - \delta = \frac{1}{2}(\epsilon + \frac{\beta_r}{\sqrt{\alpha_r}})$ (so $\epsilon < 1 - \delta < \frac{\beta_r}{\sqrt{\alpha_r}} < 1$) yields $\mathrm{NP}$-hardness of $\mathsf{KS}_2(1 - \delta)$ on real (indeed rational) equal-norm instances with pairwise distinct outer products (`ks2_distinct_outer_language(1-\delta)`). $\square$

---

## 4. Universal Single-Column Barrier for $c_K = 1$ (Context on Open Problem `L546`)

Although `KS_2(1)` (`weaver2.tex` L546) remains open, the following structural proposition explains why **no** proof of the fixed-column form $\|Z u\|_2 \ge c\sqrt{\alpha}$ (used in `SpielmanZhang2022`, `JourdanMacgregorSun2023`, `weaver2.tex` `lem:column`, and Theorem 1 above) can ever establish hardness even at $c = 1$:

> **Proposition 4.1 (Single-Column $c < 1$ Barrier).** Let $\mathcal{V} = (v_1, \dots, v_m) \subset \mathbb{C}^d$ satisfy $\sum_{i=1}^m v_i v_i^\dagger = I_d$ and $\|v_i\|_2^2 \le \alpha$ for all $i \in [m]$, with $\alpha < 1$. Then for every fixed unit vector $u \in \mathbb{C}^d$ ($\|u\|_2 = 1$), there exists a signing $\sigma \in \{\pm 1\}^m$ such that $\|Z_\sigma u\|_2 < \sqrt{\alpha}$ strictly, where $Z_\sigma = \sum_{i=1}^m \sigma_i v_i v_i^\dagger$.

*Proof.* Under a uniform random signing $\sigma \sim \{\pm 1\}^m$, $\mathbb{E}_\sigma[\sigma_i \sigma_j] = \delta_{ij}$, so
$$\mathbb{E}_\sigma\bigl[\|Z_\sigma u\|_2^2\bigr] = \sum_{i=1}^m |\langle v_i, u \rangle|^2 \|v_i\|_2^2 \le \alpha \sum_{i=1}^m |\langle v_i, u \rangle|^2 = \alpha \, u^\dagger I_d u = \alpha.$$
If $\|Z_\sigma u\|_2^2 \ge \alpha$ for every $\sigma \in \{\pm 1\}^m$, then necessarily $\|Z_\sigma u\|_2^2 = \alpha$ identically for all $\sigma \in \{\pm 1\}^m$. Expanding as a multilinear polynomial in $\sigma \in \{\pm 1\}^m$,
$$\|Z_\sigma u\|_2^2 = \sum_{i=1}^m |\langle v_i, u \rangle|^2 \|v_i\|_2^2 + \sum_{1 \le i < j \le m} 2 \sigma_i \sigma_j \operatorname{Re}\bigl(\langle u, v_i \rangle \langle v_i, v_j \rangle \langle v_j, u \rangle\bigr),$$
identically constant value $\alpha$ implies that:
1. every $i$ with $\langle v_i, u \rangle \neq 0$ satisfies $\|v_i\|_2^2 = \alpha$; and
2. for all $i \neq j$ with $\langle v_i, u \rangle \neq 0$ and $\langle v_j, u \rangle \neq 0$, $\operatorname{Re}(\langle u, v_i \rangle \langle v_i, v_j \rangle \langle v_j, u \rangle) = 0$.
In particular, taking $S = \{i \in [m] : \langle v_i, u \rangle \neq 0\}$, the identity $\operatorname{Re}(\langle u, v_i \rangle \langle v_i, v_j \rangle \langle v_j, u \rangle) = 0$ says precisely that the vectors $w_i := \langle u, v_i \rangle v_i$ ($i \in S$) are **pairwise real-orthogonal** ($\operatorname{Re}\langle w_i, w_j \rangle = 0$ for all $i \neq j$ in $S$).
Therefore, by Pythagoras over the real inner product $\operatorname{Re}\langle \cdot, \cdot \rangle$:
$$\left\| \sum_{i \in S} w_i \right\|_2^2 = \sum_{i \in S} \|w_i\|_2^2 = \sum_{i \in S} |\langle u, v_i \rangle|^2 \|v_i\|_2^2 = \alpha \sum_{i \in S} |\langle u, v_i \rangle|^2 = \alpha.$$
On the other hand, $\sum_{i \in S} w_i = \left(\sum_{i=1}^m v_i v_i^\dagger\right) u = I_d u = u$, whose squared norm is $\|u\|_2^2 = 1 \neq \alpha$ (since $\alpha < 1$), contradiction! $\square$
