# Resolution of Question 2.7 (L476–481) and Remark L367 of Landsberg–Ressayre (`arXiv:1508.05788v2`)

**Primary Source:** J. M. Landsberg and Nicolas Ressayre, *"Permanent v. determinant: an exponential lower bound assuming symmetry and a potential path towards Valiant's conjecture"*, `arXiv:1508.05788v2` (`LRpermdet8-4.tex`, 25 Aug 2015; ITCS 2016 `DOI:10.1145/2840728.2840735`; *Diff. Geom. Appl.* 55 (2017) `DOI:10.1016/j.difgeo.2017.03.017`).

**Label:** Written proof, internally audited (verified on small cases and structural lemmas by exact pure-stdlib arithmetic in `verify.py` and independent `notes/check-63-verify.py`; blind Pro audit PASS; Gate 3 novelty check PASS; not externally peer-reviewed).

---

## 1. Exact Verbatim Statement Settled & Summary of Results

In Section 1 (Definition 1.5, `LRpermdet8-4.tex` L358–368; note that `\newcommand{\sdc}{\operatorname{edc}}` on L43 prints $\operatorname{edc}(P)$ and `\srdc` prints $\operatorname{erdc}(P)$) and Section 2.1 (Question 2.7, `LRpermdet8-4.tex` L476–481), Landsberg and Ressayre pose:

> **Remark (Section 1, L366–367):** *"Of course $\operatorname{edc}(P) \ge \operatorname{dc}(P)$. We do not know if $\operatorname{edc}(P)$ is finite in general."*
>
> **Question 2.7 (Section 2.1, L476–481):** *"Does every $P$ that is determined by its symmetry group admit a determinantal representation that respects its symmetries? For those $P$ that do, how much larger must such a determinantal representation be from the size of a minimal one?"*

We completely and unconditionally settle **both** parts of Question 2.7 (and Remark L367) over $\mathbb{C}$:

1. **Theorem 1 (Universal Existence & Tight Single-Exponential Upper Bound — Part 1 of Question 2.7 & Remark L367):**
   *Every* nonzero concise homogeneous polynomial $P \in S^m V^*$ ($m \ge 1$, $\dim_{\mathbb{C}} V = M$) over $\mathbb{C}$ — without requiring $P$ to be determined by its symmetry group, and without requiring its projective symmetry group $\mathbb{G}_P$ to be reductive — admits an explicit **regular** equivariant determinantal representation respecting all of $\mathbb{G}_P$ (in fact with an algebraic group section $\Phi : \mathbb{G}_P \hookrightarrow \mathbb{G}_A \cap \mathbb{G}_{\det_n}^\circ$ not using transpose), constructed canonically from the Macaulay apolar algebra $A_P = S^\bullet V / \mathrm{Ann}(P)$. Its size satisfies
   $$\operatorname{edc}(P) \le \operatorname{erdc}(P) \le \sum_{k=0}^{m-1} \dim_{\mathbb{C}} (A_P)_k = \sum_{k=0}^{m-1} \dim_{\mathbb{C}} \mathrm{Diff}^k(P) \le \sum_{k=0}^{m-1} \min\!\left(\binom{s}{k}^2,\ \binom{s}{m-k}^2\right) \le \binom{2s}{s} - 1 < 4^s,$$
   where $s := \operatorname{dc}(P)$ and $\mathrm{Diff}^k(P) \subseteq S^{m-k} V^*$ is the space of $k$-th order directional derivatives of $P$. In particular, $\operatorname{edc}(P) < \infty$ for every concise homogeneous polynomial $P \in S^m V^*$, and the apolar upper bound is exact for nondegenerate quadrics ($\operatorname{erdc}(Q_M) = M + 1$ for all $M \ge 1$, and $\operatorname{edc}(Q_M) = M + 1$ for $M \ge 5$ or $M = 1$), the permanent ($\operatorname{edc}(\mathrm{perm}_m) = \binom{2m}{m} - 1$ for $m \ge 3$), regular representations of the determinant ($\operatorname{erdc}(\det_m) = \binom{2m}{m} - 1$), and the sum-product polynomials of Theorem 2. (For fixed degree $m$, the bound is polynomial $O_m(s^{2\lfloor m/2 \rfloor})$ in $s = \operatorname{dc}(P)$; for arbitrary degree $m \le s$, it is at most $\binom{2s}{s} - 1 < 4^s$.)

2. **Theorem 2 (Exact Unconditional Single-Exponential Blowup for Polynomials Determined by Their Symmetry Groups — Part 2 of Question 2.7):**
   For every pair of integers $r \ge 3$ and $m \ge 3$, consider the sum-product polynomial
   $$P_{r, m}(x) := \sum_{a=1}^r \prod_{i=1}^m x_{a, i} \in S^m(\mathbb{C}^{r m})^*.$$
   Then:
   - **(a) Conciseness, irreducibility, and characterization by symmetry:** $P_{r, m}$ is concise in all $rm$ variables, irreducible over $\mathbb{C}$, has exact symmetry groups
     $$G_{P_{r, m}} = \Big(\prod_{a=1}^r (T_a \rtimes \mathfrak{S}_m^{(a)})\Big) \rtimes \mathfrak{S}_r, \qquad \mathbb{G}_{P_{r, m}} = T \rtimes \big((\mathfrak{S}_m)^r \rtimes \mathfrak{S}_r\big),$$
     and is **determined by its symmetry group**: $(S^m V^*)^{G_{P_{r, m}}} = \mathbb{C} \cdot P_{r, m}$ (hence characterized by $(\mathbb{G}_{P_{r, m}}, \chi_{P_{r, m}})$ among all polynomials on $V$).
   - **(b) Linear determinantal complexity:** $\operatorname{dc}(P_{r, m}) \le \operatorname{rdc}(P_{r, m}) \le r(m - 1) + 1$.
   - **(c) Exact exponential equivariant determinantal complexity:**
     $$\operatorname{edc}(P_{r, m}) = \operatorname{erdc}(P_{r, m}) = 1 + r(2^m - 2),$$
     and the exact same lower bound $1 + r(2^m - 2)$ holds even for determinantal representations that respect only $G_{P_{r, m}}$ (without global scaling) or its index-$2^{r+1}$ subgroup $T' \rtimes ((\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r)$.
   - **(d) Tightness of single-exponential blowup:** Taking $r = 3$ yields an explicit family $\{P_{3, m}\}_{m \ge 3}$ of irreducible, concise polynomials determined by their symmetry groups (and having $\operatorname{codim}(\{P_{3, m} = 0\}_{\mathrm{sing}}) = 6 \ge 5$) satisfying
     $$\operatorname{dc}(P_{3, m}) \le 3m - 2 \qquad \text{and} \qquad \operatorname{edc}(P_{3, m}) = 3 \cdot 2^m - 5 \ge 3 \cdot 2^{(\operatorname{dc}(P_{3, m}) + 2)/3} - 5 = 2^{\Omega(\operatorname{dc}(P_{3, m}))}.$$

Together, Theorems 1 and 2 determine the exact worst-case growth of $\operatorname{edc}(P)$ as a function of $s = \operatorname{dc}(P)$ across polynomials determined by their symmetry groups: it is always finite, at most $\binom{2s}{s} - 1 < 4^s$, and genuinely single-exponential $2^{\Omega(s)}$ in the worst case.

**What is not established:** Question 2.2 (`symq`, `LRpermdet8-4.tex` L391–393) — whether $\operatorname{edc}(\mathrm{perm}_m) \le e(\operatorname{dc}(\mathrm{perm}_m))$ for a polynomial $e(d)$ for the *specific* family $\mathrm{perm}_m$ — remains open. Theorem 2 does show unconditionally that no general polynomial symmetrization theorem $\operatorname{edc}(P) \le \operatorname{poly}(\operatorname{dc}(P))$ holds even on the class of concise, irreducible homogeneous polynomials determined by their symmetry groups and satisfying $\operatorname{codim}(\{P = 0\}_{\mathrm{sing}}) \ge 5$; hence any affirmative resolution of `symq` would have to rely on finer properties specific to $\mathrm{perm}_m$.

---

## 2. Preliminaries and Exact Conventions

We follow `LRpermdet8-4.tex` Sections 1 and 3 verbatim over $\mathbb{C}$.

Let $V$ be a finite-dimensional complex vector space of dimension $M \ge 1$, and let $P \in S^m V^*$ ($m \ge 1$) be a nonzero homogeneous polynomial of degree $m$ on $V$. We say $P$ is *concise* (cannot be expressed using fewer than $M$ variables, `LRpermdet8-4.tex` L259–260) if $P \notin S^m V'$ for every hyperplane $V' \subset V^*$.

The *symmetry group* and *projective symmetry group* of $P$ are (`LRpermdet8-4.tex` L193–200):
$$G_P := \{ g \in \mathrm{GL}(V) \mid P(g^{-1} v) = P(v) \ \forall v \in V \}, \qquad \mathbb{G}_P := \{ g \in \mathrm{GL}(V) \mid P(g^{-1} v) \in \mathbb{C}^* P(v) \ \forall v \in V \},$$
with character $\chi_P : \mathbb{G}_P \to \mathbb{C}^*$ given by $P(g^{-1} v) = \chi_P(g) P(v)$. A homogeneous polynomial $P \in S^m V^*$ is *determined (characterized) by its symmetry group* if every $Q \in S^m V^*$ with $G_Q \supseteq G_P$ (i.e., $Q \in (S^m V^*)^{G_P}$) is a scalar multiple of $P$ (`LRpermdet8-4.tex` L207–212).

A *determinantal representation* of $P$ of size $n$ is an affine linear map $\tilde A = \Lambda + A : V \to \mathcal{M}_n(\mathbb{C})$ ($\Lambda \in \mathcal{M}_n(\mathbb{C})$ constant, $A : V \to \mathcal{M}_n(\mathbb{C})$ linear) such that $P(v) = \det_n(\tilde A(v))$ for all $v \in V$. It is *regular* if $\operatorname{rank}(\Lambda) = n - 1$ (Definition 2.12, L670–675). The group $\mathbb{G}_{\det_n} \simeq (\mathrm{GL}_n(\mathbb{C}) \times \mathrm{GL}_n(\mathbb{C})) / \mathbb{C}^* \rtimes \langle \mathrm{transp} \rangle$ acts linearly on $\mathcal{M}_n(\mathbb{C})$ via $\tau(L, R) \cdot X := L X R^{-1}$ and $\mathrm{transp}(X) := X^T$. Note that for $g = \tau(L, R)$, $g^{-1} \cdot X = L^{-1} X R$, so $\det_n(g^{-1} \cdot X) = \det(L)^{-1}\det(R)\det_n(X)$.

By Definition 1.2 (L245–252), the symmetry group of $\tilde A$ is
$$\mathbb{G}_A := \{ g \in \mathbb{G}_{\det_n} \mid g \cdot \Lambda = \Lambda \text{ and } g \cdot A(V) = A(V) \},$$
with restricted action $\rho_A : \mathbb{G}_A \to \mathrm{GL}(A(V))$. When $P$ is concise, $A : V \to A(V)$ is bijective (if $A(v) = 0$, then $P(y + tv) = \det_n(\Lambda + A(y) + t A(v)) = P(y)$ for all $y \in V, t \in \mathbb{C}$, so $\partial_v P \equiv 0$, forcing $v = 0$). This yields the algebraic group homomorphism
$$\bar\rho_A : \mathbb{G}_A \to \mathrm{GL}(V), \qquad \bar\rho_A(g) := A^{-1} \circ \rho_A(g) \circ A,$$
so that $g \cdot A(v) = A(\bar\rho_A(g) v)$ and $g^{-1} \cdot \tilde A(v) = \tilde A(\bar\rho_A(g)^{-1} v)$ for all $g \in \mathbb{G}_A, v \in V$. (Note: `LRpermdet8-4.tex` L266 has a typographical reversal $A \circ \rho_A(g) \circ A^{-1}$, whereas L921 in the proof of Lemma 3.1 / `containlem` uses the exact formula $A(A^{-1} g^{-1} A(v)) = g^{-1} A(v)$.) By Lemma `containlem` (L903–906), $\bar\rho_A(\mathbb{G}_A) \subseteq \mathbb{G}_P$. By Definition 1.3 (L277–283), $\tilde A$ *respects the symmetries* of $P$ (is *equivariant*) if $\bar\rho_A(\mathbb{G}_A) = \mathbb{G}_P$, and *respects a subgroup* $G \subseteq \mathbb{G}_P$ if $G \subseteq \bar\rho_A(\mathbb{G}_A)$. The minimal sizes of general, regular, equivariant, and regular equivariant determinantal representations of $P$ are denoted $\operatorname{dc}(P)$, $\operatorname{rdc}(P)$, $\operatorname{edc}(P)$, and $\operatorname{erdc}(P)$ respectively.

---

## 3. Proof of Theorem 1: Universal Apolar Construction and Minor-Derivative Upper Bound

### 3.1. Polarization and the Macaulay Apolar Algebra

Let $P \in S^m V^*$ ($m \ge 1$) be a nonzero concise homogeneous polynomial on $V$ ($\dim_{\mathbb{C}} V = M$). Define its complete symmetric polarization $\tilde P : S^m V \to \mathbb{C}$ by
$$\tilde P(v_1 \cdots v_m) := \frac{1}{m!} \left.\frac{\partial^m}{\partial t_1 \cdots \partial t_m}\right|_{t_1 = \dots = t_m = 0} P(t_1 v_1 + \dots + t_m v_m) \qquad (v_1, \dots, v_m \in V).$$
Clearly $\tilde P$ is symmetric and $m$-linear in $(v_1, \dots, v_m)$, hence defines a linear functional $\tilde P \in (S^m V)^*$, and satisfies $\tilde P(v^m) = P(v)$ for all $v \in V$ (setting $v_1 = \dots = v_m = v$, $P((t_1 + \dots + t_m)v) = (t_1 + \dots + t_m)^m P(v)$ has $t_1 \cdots t_m$-coefficient $m! P(v)$).

For each $k \in \{0, 1, \dots, m\}$, let $\rho_k : \mathrm{GL}(V) \to \mathrm{GL}(S^k V)$ be the natural $k$-th symmetric power representation $\rho_k(g)(v_1 \cdots v_k) = (g v_1) \cdots (g v_k)$, which satisfies $\rho_{k+\ell}(g)(u \cdot w) = \rho_k(g)(u) \cdot \rho_\ell(g)(w)$.

**Lemma 3.1 (Polarization Equivariance).** *For every $g \in \mathbb{G}_P$ and every $z \in S^m V$,*
$$\tilde P(\rho_m(g)^{-1}(z)) = \chi_P(g) \tilde P(z) \qquad \text{and} \qquad \tilde P(\rho_m(g)(z)) = \chi_P(g)^{-1} \tilde P(z).$$

*Proof.* For any $v_1, \dots, v_m \in V$,
$$\tilde P(\rho_m(g)^{-1}(v_1 \cdots v_m)) = \tilde P((g^{-1} v_1) \cdots (g^{-1} v_m)) = \frac{1}{m!}\left.\frac{\partial^m}{\partial t_1 \cdots \partial t_m}\right|_{0} P\!\left(g^{-1}\sum_{j=1}^m t_j v_j\right) = \chi_P(g) \tilde P(v_1 \cdots v_m).$$
By linearity, this holds for all $z \in S^m V$. Replacing $g$ by $g^{-1}$ gives the second identity since $\chi_P(g^{-1}) = \chi_P(g)^{-1}$. $\square$

For each $k \in \{0, 1, \dots, m\}$, define the degree-$k$ apolar annihilator and apolar quotient
$$\mathrm{Ann}(P)_k := \{ u \in S^k V \mid \tilde P(u \cdot w) = 0 \ \forall w \in S^{m-k} V \} \subseteq S^k V, \qquad (A_P)_k := S^k V / \mathrm{Ann}(P)_k.$$

**Lemma 3.2 (Apolar Algebra and Directional Derivatives).** *Let $P \in S^m V^*$ ($m \ge 1$) be nonzero and concise.*
1. *$\dim_{\mathbb{C}} (A_P)_0 = 1$, and for $m \ge 2$, $\mathrm{Ann}(P)_1 = \{0\}$ so $(A_P)_1 = V$ canonically.*
2. *For every $k \in \{0, 1, \dots, m\}$, $\dim_{\mathbb{C}} (A_P)_k = \dim_{\mathbb{C}} \mathrm{Diff}^k(P) = \dim_{\mathbb{C}} \mathrm{Diff}^{m-k}(P)$, where $\mathrm{Diff}^k(P) := \operatorname{span}_{\mathbb{C}}\{\partial_{v_1} \cdots \partial_{v_k} P : v_1, \dots, v_k \in V\} \subseteq S^{m-k} V^*$.*
3. *For every $k \in \{0, 1, \dots, m - 1\}$ and $v \in V$, multiplication by $v$ maps $\mathrm{Ann}(P)_k$ into $\mathrm{Ann}(P)_{k+1}$.*
4. *For every $g \in \mathbb{G}_P$ and $k \in \{0, 1, \dots, m\}$, $\rho_k(g)(\mathrm{Ann}(P)_k) = \mathrm{Ann}(P)_k$, so $\rho_k(g)$ descends to an invertible linear map $\bar\rho_k(g) \in \mathrm{GL}((A_P)_k)$ satisfying $\bar\rho_k(g)^{-1} = \bar\rho_k(g^{-1})$.*

*Proof.*
(1)–(2) Consider the bilinear pairing $\beta_k : S^k V \times S^{m-k} V \to \mathbb{C}$, $\beta_k(u, w) := \tilde P(u \cdot w)$, and the induced linear map $\beta_k^\sharp : S^k V \to S^{m-k} V^*$ given by $(\beta_k^\sharp(u))(x) := \tilde P(u \cdot x^{m-k})$ for $x \in V$. Since $\mathrm{char}(\mathbb{C}) = 0$, $S^{m-k} V$ is spanned by $\{x^{m-k} : x \in V\}$ (by polarization), so $\ker(\beta_k^\sharp) = \mathrm{Ann}(P)_k$ and $\dim_{\mathbb{C}} (A_P)_k = \operatorname{rank}(\beta_k) = \dim_{\mathbb{C}} \operatorname{im}(\beta_k^\sharp)$. Expanding
$$P(x + t_1 v_1 + \dots + t_k v_k) = \tilde P\!\left((x + t_1 v_1 + \dots + t_k v_k)^m\right)$$
and comparing the coefficient of $t_1 \cdots t_k$ on both sides yields
$$(\partial_{v_1} \cdots \partial_{v_k} P)(x) = \frac{m!}{(m-k)!} \tilde P(v_1 \cdots v_k \cdot x^{m-k}) = \frac{m!}{(m-k)!} \big(\beta_k^\sharp(v_1 \cdots v_k)\big)(x).$$
Because $\frac{m!}{(m-k)!} \neq 0$, we obtain $\operatorname{im}(\beta_k^\sharp) = \mathrm{Diff}^k(P)$, hence $\dim_{\mathbb{C}} (A_P)_k = \dim_{\mathbb{C}} \mathrm{Diff}^k(P)$. Since $\beta_k(u, w) = \beta_{m-k}(w, u)$, $\operatorname{rank}(\beta_k) = \operatorname{rank}(\beta_{m-k})$, so $\dim_{\mathbb{C}} \mathrm{Diff}^k(P) = \dim_{\mathbb{C}} \mathrm{Diff}^{m-k}(P)$. For $k = 0$, $P \neq 0 \implies \dim_{\mathbb{C}} \mathrm{Diff}^0(P) = 1$. For $k = 1$ ($m \ge 2$), $v \in \mathrm{Ann}(P)_1 \iff \partial_v P \equiv 0$, which forces $v = 0$ by conciseness of $P$.

(3) If $u \in \mathrm{Ann}(P)_k$, then for every $w' \in S^{m-k-1} V$, $\tilde P((v \cdot u) \cdot w') = \tilde P(u \cdot (v \cdot w')) = 0$, so $v \cdot u \in \mathrm{Ann}(P)_{k+1}$.

(4) If $u \in \mathrm{Ann}(P)_k$ and $w \in S^{m-k} V$, then by Lemma 3.1,
$$\tilde P(\rho_k(g)(u) \cdot w) = \tilde P\!\left(\rho_m(g)\big(u \cdot \rho_{m-k}(g)^{-1}(w)\big)\right) = \chi_P(g)^{-1} \tilde P\!\left(u \cdot \rho_{m-k}(g)^{-1}(w)\right) = 0,$$
so $\rho_k(g)(u) \in \mathrm{Ann}(P)_k$. Applying the same to $g^{-1}$ yields $\rho_k(g)(\mathrm{Ann}(P)_k) = \mathrm{Ann}(P)_k$. $\square$

### 3.2. Construction of the Universal Equivariant Determinantal Representation

**Theorem 1A (Universal Regular Equivariant Representation).** *Let $P \in S^m V^*$ ($m \ge 1$) be any nonzero concise homogeneous polynomial over $\mathbb{C}$. Then $P$ admits a regular equivariant determinantal representation $\tilde A = \Lambda + A : V \to \mathcal{M}_n(\mathbb{C})$ respecting all of $\mathbb{G}_P$ of size*
$$n = \sum_{k=0}^{m-1} \dim_{\mathbb{C}} (A_P)_k = \sum_{k=0}^{m-1} \dim_{\mathbb{C}} \mathrm{Diff}^k(P) \le \binom{M + m - 1}{m - 1}.$$
*In particular, $\operatorname{edc}(P) \le \operatorname{erdc}(P) \le \sum_{k=0}^{m-1} \dim_{\mathbb{C}} \mathrm{Diff}^k(P) < \infty$.*

*Proof.*
If $m = 1$, conciseness forces $\dim_{\mathbb{C}} V = 1$; then $n = 1 = \dim_{\mathbb{C}} (A_P)_0$, $\Lambda = (0)$ (rank $0 = n - 1$, regular), and $\tilde A(v) = A(v) = (P(v))$ satisfies $\det_1(\tilde A(v)) = P(v)$. Every $g \in \mathbb{G}_P = \mathrm{GL}_1(\mathbb{C})$ lifts to $\Phi(g) = \tau((\chi_P(g)^{-1}), (1)) \in \mathbb{G}_A^\circ$, since $\chi_P(g)^{-1} P(v) = P(g v) = A(g v)$ by $P(g^{-1} v) = \chi_P(g) P(v)$.

Now assume $m \ge 2$. Set
$$W := \bigoplus_{k=0}^{m-1} (A_P)_k, \qquad n := \dim_{\mathbb{C}} W = \sum_{k=0}^{m-1} \dim_{\mathbb{C}} (A_P)_k.$$
Note that $\dim_{\mathbb{C}} (A_P)_k \le \dim_{\mathbb{C}} S^k V = \binom{M+k-1}{k}$, so $n \le \sum_{k=0}^{m-1} \binom{M+k-1}{k} = \binom{M+m-1}{m-1}$ by the hockey-stick identity. Fix a basis of each summand $(A_P)_k$ (with $\{1\}$ for $(A_P)_0 = \mathbb{C}$), identifying $\mathrm{End}(W) \cong \mathcal{M}_n(\mathbb{C})$ in block form indexed by $k \in \{0, 1, \dots, m - 1\}$.

Define the constant part $\Lambda \in \mathrm{End}(W)$ by $\Lambda|_{(A_P)_0} := 0$ and $\Lambda|_{(A_P)_k} := \mathrm{Id}_{(A_P)_k}$ for $1 \le k \le m - 1$; clearly $\operatorname{rank}(\Lambda) = n - 1$, so $\tilde A$ will be regular. By Lemma 3.2(3), for each $v \in V$ we have well-defined linear maps:
- $\bar A_0(v) : (A_P)_0 \to (A_P)_1 = V$, $1 \mapsto v$;
- $\bar A_k(v) : (A_P)_k \to (A_P)_{k+1}$, $[u] \mapsto [v \cdot u]$ for $1 \le k \le m - 2$;
- $\bar A_{m-1}(v) : (A_P)_{m-1} \to (A_P)_0 = \mathbb{C}$, $[u] \mapsto (-1)^{m-1} \tilde P(v \cdot u)$ (well-defined because $u \in \mathrm{Ann}(P)_{m-1} \implies \tilde P(v \cdot u) = 0$).

Assemble $A(v) \in \mathrm{End}(W)$ as the linear block matrix with $\bar A_k(v)$ in block $(k+1, k)$ for $0 \le k \le m - 2$, $\bar A_{m-1}(v)$ in block $(0, m-1)$, and $0$ in all other blocks, and set $\tilde A(v) := \Lambda + A(v)$:
$$\tilde A(v) = \begin{pmatrix}
0 & 0 & \cdots & 0 & \bar A_{m-1}(v) \\
\bar A_0(v) & \mathrm{Id}_{(A_P)_1} & 0 & \cdots & 0 \\
0 & \bar A_1(v) & \mathrm{Id}_{(A_P)_2} & \cdots & 0 \\
\vdots & & \ddots & \ddots & \vdots \\
0 & \cdots & 0 & \bar A_{m-2}(v) & \mathrm{Id}_{(A_P)_{m-1}}
\end{pmatrix}.$$

**Step 1 (Determinant identity $\det_n(\tilde A(v)) = P(v)$).**
Write $\tilde A(v) = \begin{pmatrix} 0 & U(v) \\ W_0(v) & I + N(v) \end{pmatrix}$ with respect to $(A_P)_0 \oplus \bigoplus_{k=1}^{m-1} (A_P)_k$. Since $N(v)$ is strictly lower block-triangular across the $m - 1$ blocks $(A_P)_1, \dots, (A_P)_{m-1}$, we have $N(v)^{m-1} = 0$, $\det(I + N(v)) = 1$, and $(I + N(v))^{-1} = \sum_{j=0}^{m-2} (-1)^j N(v)^j$. By the Schur complement identity
$$\begin{pmatrix} 0 & U(v) \\ W_0(v) & I + N(v) \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -(I + N(v))^{-1} W_0(v) & I \end{pmatrix} = \begin{pmatrix} -U(v)(I + N(v))^{-1} W_0(v) & U(v) \\ 0 & I + N(v) \end{pmatrix},$$
taking determinants yields $\det_n(\tilde A(v)) = -U(v)(I + N(v))^{-1} W_0(v)$. Now $W_0(v)(1)$ lies in block $(A_P)_1$ with value $[v]$, and by induction on $j \in \{0, \dots, m - 2\}$, $N(v)^j W_0(v)(1)$ lies strictly in block $(A_P)_{j+1}$ with value $[v^{j+1}]$. Since $U(v)$ acts only on block $(A_P)_{m-1}$ via $\bar A_{m-1}(v)$,
$$U(v)(I + N(v))^{-1} W_0(v) = (-1)^{m-2} \bar A_{m-1}(v)([v^{m-1}]) = (-1)^{m-2} (-1)^{m-1} \tilde P(v \cdot v^{m-1}) = -\tilde P(v^m) = -P(v),$$
whence $\det_n(\tilde A(v)) = P(v)$ identically on $V$.

**Step 2 (Full $\mathbb{G}_P$-equivariance).**
Let $g \in \mathbb{G}_P$ be arbitrary. By Lemma 3.2(4), define block-diagonal invertible matrices $L(g), R(g) \in \mathrm{GL}(W) \cong \mathrm{GL}_n(\mathbb{C})$ by
$$L(g) := \operatorname{diag}\!\big(\chi_P(g)^{-1},\ \bar\rho_1(g),\ \bar\rho_2(g),\ \dots,\ \bar\rho_{m-1}(g)\big),$$
$$R(g) := \operatorname{diag}\!\big(1,\ \bar\rho_1(g),\ \bar\rho_2(g),\ \dots,\ \bar\rho_{m-1}(g)\big),$$
and set $\Phi(g) := \tau(L(g), R(g)) \in \mathbb{G}_{\det_n}^\circ$. First,
$$\Phi(g) \cdot \Lambda = L(g) \Lambda R(g)^{-1} = \operatorname{diag}\!\big(\chi_P(g)^{-1} \cdot 0 \cdot 1,\ \bar\rho_1(g)\mathrm{Id}\bar\rho_1(g)^{-1},\ \dots,\ \bar\rho_{m-1}(g)\mathrm{Id}\bar\rho_{m-1}(g)^{-1}\big) = \Lambda.$$
Second, we verify $\Phi(g) \cdot A(v) = L(g) A(v) R(g)^{-1} = A(gv)$ for every $v \in V$ on each nonzero block:
- Block $(1, 0)$: $\bar\rho_1(g)(\bar A_0(v)(1)) \cdot 1^{-1} = \bar\rho_1(g)([v]) = [gv] = \bar A_0(gv)(1)$.
- Block $(k+1, k)$ ($1 \le k \le m - 2$): for any $[u] \in (A_P)_k$,
  $$\bar\rho_{k+1}(g)\!\left(\bar A_k(v)\big(\bar\rho_k(g)^{-1}[u]\big)\right) = \bar\rho_{k+1}(g)\!\left([v \cdot \rho_k(g)^{-1}(u)]\right) = [(gv) \cdot u] = \bar A_k(gv)([u]).$$
- Block $(0, m-1)$: for any $[u] \in (A_P)_{m-1}$, using Lemma 3.1,
  $$\begin{aligned}
  \chi_P(g)^{-1} \bar A_{m-1}(v)\big(\bar\rho_{m-1}(g)^{-1}[u]\big)
  &= \chi_P(g)^{-1} (-1)^{m-1} \tilde P\!\left(v \cdot \rho_{m-1}(g)^{-1}(u)\right) \\
  &= \chi_P(g)^{-1} (-1)^{m-1} \tilde P\!\left(\rho_m(g)^{-1}((gv) \cdot u)\right) \\
  &= \chi_P(g)^{-1} (-1)^{m-1} \chi_P(g) \tilde P((gv) \cdot u) = \bar A_{m-1}(gv)([u]).
  \end{aligned}$$
All zero blocks remain zero under block-diagonal $L(g), R(g)$. Therefore $\Phi(g) \cdot A(v) = A(gv)$ for all $v \in V$, so $\Phi(g) \in \mathbb{G}_A$ and $\bar\rho_A(\Phi(g))(v) = A^{-1}(\Phi(g) \cdot A(v)) = gv$, i.e., $\bar\rho_A(\Phi(g)) = g$. Thus $\bar\rho_A : \mathbb{G}_A \to \mathbb{G}_P$ is surjective (in fact $\Phi : \mathbb{G}_P \to \mathbb{G}_A \cap \mathbb{G}_{\det_n}^\circ$ is an algebraic group section), completing the proof. $\square$

### 3.3. The Minor-Derivative Lemma and Universal Bound in Terms of $\operatorname{dc}(P)$

**Lemma 3.3 (Minor-Derivative Bound).** *Let $P \in S^m V^*$ ($m \ge 1$) be a nonzero homogeneous polynomial with $s := \operatorname{dc}(P)$. Then $m \le s$, and for every $k \in \{0, 1, \dots, m\}$,*
$$\dim_{\mathbb{C}} \mathrm{Diff}^k(P) \le \binom{s}{k}^2.$$

*Proof.* Choose an $s \times s$ determinantal representation $P(x) = \det_s(M(x))$ where $M(x) = \Lambda + \sum_{j=1}^M x_j B_j$ has affine linear entries in coordinates $x_1, \dots, x_M$ on $V$. Clearly $m = \deg(P) \le s$. For subsets $I, J \subseteq [s]$ with $|I| = |J| = k$, let $\Delta_{I, J}(x) := \det_{s-k}(M_{\hat I, \hat J}(x)) \in \mathbb{C}[x_1, \dots, x_M]$ be the minor obtained by deleting rows $I$ and columns $J$ (with $\Delta_{[s], [s]} := 1$).

We claim by induction on $k \in \{0, 1, \dots, s\}$ that every $k$-th order partial derivative $\frac{\partial^k P}{\partial x_{j_1} \cdots \partial x_{j_k}}$ lies in $\mathcal{S}_k := \operatorname{span}_{\mathbb{C}}\{\Delta_{I, J}(x) : I, J \subseteq [s],\ |I| = |J| = k\}$. For $k = 0$, $P = \Delta_{\emptyset, \emptyset} \in \mathcal{S}_0$. Assume the claim for $k < s$. For any $I, J \subseteq [s]$ of size $k$ and any $j \in [M]$, differentiating the Leibniz expansion of $\Delta_{I, J}(x)$ via the product rule (since $\frac{\partial M(x)_{p, q}}{\partial x_j} = (B_j)_{p, q} \in \mathbb{C}$ is constant) yields
$$\frac{\partial \Delta_{I, J}(x)}{\partial x_j} = \sum_{p \in [s]\setminus I} \sum_{q \in [s]\setminus J} \epsilon(I, J, p, q)\, (B_j)_{p, q}\, \Delta_{I \cup \{p\}, J \cup \{q\}}(x) \in \mathcal{S}_{k+1},$$
where $\epsilon(I, J, p, q) \in \{+1, -1\}$ is the cofactor sign of position $(p, q)$ in $M_{\hat I, \hat J}$. By linearity of $\frac{\partial}{\partial x_{j_{k+1}}}$, this proves the inductive step. Consequently, $\mathrm{Diff}^k(P) \subseteq \mathcal{S}_k$, so $\dim_{\mathbb{C}} \mathrm{Diff}^k(P) \le \dim_{\mathbb{C}} \mathcal{S}_k \le \binom{s}{k}^2$. $\square$

**Theorem 1B (Universal Single-Exponential Upper Bound).** *For every nonzero concise homogeneous polynomial $P \in S^m V^*$ ($m \ge 1$) with $s = \operatorname{dc}(P)$,*
$$\operatorname{edc}(P) \le \operatorname{erdc}(P) \le \sum_{k=0}^{m-1} \min\!\left(\binom{s}{k}^2,\ \binom{s}{m-k}^2\right) \le \binom{2s}{s} - 1 < 4^s.$$

*Proof.* By Theorem 1A and Lemma 3.2(2), $\operatorname{edc}(P) \le \operatorname{erdc}(P) \le \sum_{k=0}^{m-1} \dim_{\mathbb{C}} (A_P)_k$ with $\dim_{\mathbb{C}} (A_P)_k = \dim_{\mathbb{C}} \mathrm{Diff}^k(P) = \dim_{\mathbb{C}} \mathrm{Diff}^{m-k}(P)$. Applying Lemma 3.3 to both $k$ and $m - k$ gives $\dim_{\mathbb{C}} (A_P)_k \le \min\big(\binom{s}{k}^2, \binom{s}{m-k}^2\big) \le \binom{s}{k}^2$. Since $m \le s$, Vandermonde's identity yields
$$\sum_{k=0}^{m-1} \binom{s}{k}^2 \le \sum_{k=0}^{s-1} \binom{s}{k}^2 = \left(\sum_{k=0}^{s} \binom{s}{k}^2\right) - \binom{s}{s}^2 = \binom{2s}{s} - 1 < 4^s,$$
where the strict inequality holds because $\binom{2s}{s} < \sum_{j=0}^{2s} \binom{2s}{j} = 4^s$ for all $s \ge 1$. $\square$

*Remark (Exactness on known benchmarks).* Theorem 1A recovers $\operatorname{erdc}(Q_M) \le 1 + M = \operatorname{erdc}(Q_M)$ for all nondegenerate quadrics $Q_M \in S^2 \mathbb{C}^{M*}$ (`LRpermdet8-4.tex` Prop. 2.11; and $\operatorname{edc}(Q_M) = M + 1$ for $M \ge 5$ or $M = 1$, while at $M = 4, s = 2$, $\operatorname{erdc}(Q_4) = 5 = \binom{4}{2} - 1$ attains Theorem 1B), $\operatorname{edc}(\mathrm{perm}_m) \le \sum_{k=0}^{m-1} \binom{m}{k}^2 = \binom{2m}{m} - 1 = \operatorname{edc}(\mathrm{perm}_m)$ for $m \ge 3$ (Theorem 2.1), and $\operatorname{erdc}(\det_m) \le \binom{2m}{m} - 1 = \operatorname{erdc}(\det_m)$ (Theorem 2.13, attaining Theorem 1B with $s = m$ for all $m \ge 1$).

---

## 4. Proof of Theorem 2: Exact Exponential Blowup for the Sum-Product Family $P_{r, m}$

Fix integers $r \ge 3$ and $m \ge 3$. Let $V = \mathbb{C}^{r m}$ with standard basis $\{e_{a, i} : a \in [r],\ i \in [m]\}$ and dual coordinate basis $\{x_{a, i}\}$ of $V^*$. Define the sum-product polynomial
$$P_{r, m}(x) := \sum_{a=1}^r \prod_{i=1}^m x_{a, i} \in S^m V^*.$$

### 4.1. Conciseness, Irreducibility, Symmetry Group, and Determination by Symmetries

Define the tori $T_a := \{ (t_{a, 1}, \dots, t_{a, m}) \in (\mathbb{C}^*)^m : \prod_{i=1}^m t_{a, i} = 1 \}$ for $a \in [r]$, acting diagonally on $V_a := \operatorname{span}\{e_{a, 1}, \dots, e_{a, m}\}$, and set
$$T' := \prod_{a=1}^r T_a \subset \mathrm{GL}(V), \qquad T := \mathbb{C}^* \mathrm{Id}_V \cdot T' = \left\{ \operatorname{diag}(t_{a, i}) \in (\mathbb{C}^*)^{rm} \;\middle|\; \prod_{i=1}^m t_{1, i} = \dots = \prod_{i=1}^m t_{r, i} \right\}.$$
Let $\mathfrak{S}_m^{(a)}$ permute $\{e_{a, 1}, \dots, e_{a, m}\}$ within block $a$, and let $\mathfrak{S}_r$ permute the $r$ blocks via $\sigma(e_{a, i}) = e_{\sigma(a), i}$. Set
$$H := T' \rtimes \big((\mathfrak{S}_m)^r \rtimes \mathfrak{S}_r\big), \qquad K := T \rtimes \big((\mathfrak{S}_m)^r \rtimes \mathfrak{S}_r\big).$$

**Proposition 4.1.** *For all $r \ge 3$ and $m \ge 3$:*
1. *$P_{r, m}$ is concise and irreducible over $\mathbb{C}$.*
2. *$G_{P_{r, m}} = H$ and $\mathbb{G}_{P_{r, m}} = K$.*
3. *$P_{r, m}$ is determined by its symmetry group: $(S^m V^*)^{G_{P_{r, m}}} = \mathbb{C} \cdot P_{r, m}$ (and hence $P_{r, m}$ is characterized by $(\mathbb{G}_{P_{r, m}}, \chi_{P_{r, m}})$ among all polynomials on $V$).*

*Proof.*
(1) **Conciseness:** The $rm$ first-order partial derivatives $\frac{\partial P_{r, m}}{\partial x_{a, i}} = \prod_{k \in [m]\setminus\{i\}} x_{a, k}$ are pairwise distinct monomials (since $m \ge 2$), hence linearly independent in $S^{m-1} V^*$. Thus $\partial_v P_{r, m} = 0 \implies v = 0$, so $P_{r, m} \notin S^m V'$ for any hyperplane $V' \subset V^*$.

**Irreducibility:** Write $P_{r, m} = x_{1, 1} Q_1 + Q_0$, where $Q_1 = \prod_{i=2}^m x_{1, i}$ and $Q_0 = \sum_{a=2}^r \prod_{i=1}^m x_{a, i}$ do not depend on $x_{1, 1}$. Since $P_{r, m}$ has degree $1$ in $x_{1, 1}$, in any factorization $P_{r, m} = F \cdot G$ in the UFD $\mathbb{C}[x]$, one factor (say $F$) is independent of $x_{1, 1}$ and must divide both $Q_1$ and $Q_0$. If $\deg F \ge 1$, then $F \mid Q_1 = \prod_{i=2}^m x_{1, i}$ forces $x_{1, i_0} \mid F$ for some $i_0 \in \{2, \dots, m\}$, contradicting $x_{1, i_0} \nmid Q_0$ (as $Q_0 \neq 0$ does not involve any variable of block $1$). Thus $P_{r, m}$ is irreducible.

(2) Clearly $H \subseteq G_{P_{r, m}}$ and $K \subseteq \mathbb{G}_{P_{r, m}}$, and $T$ is connected (the image of the connected torus $\mathbb{C}^* \times T'$ under multiplication). To determine the identity component $\mathbb{G}_{P_{r, m}}^\circ$, compute its Lie algebra $\operatorname{Lie}(\mathbb{G}_{P_{r, m}}) = \{ X \in \mathfrak{gl}(V) \mid \exists \lambda \in \mathbb{C},\ X \cdot P_{r, m} = \lambda P_{r, m} \}$. Since $(g \cdot x_{a, i})(v) = x_{a, i}(g^{-1} v)$, the infinitesimal action satisfies $X \cdot x_{a, i} = \sum_{b, j} Y_{(a, i), (b, j)} x_{b, j}$ where $Y = -X$, so the equation $X \cdot P_{r, m} = \lambda P_{r, m}$ reads
$$\sum_{a=1}^r \sum_{i=1}^m \sum_{b=1}^r \sum_{j=1}^m Y_{(a, i), (b, j)} \, x_{b, j} \prod_{k \in [m] \setminus \{i\}} x_{a, k} = \lambda \sum_{a=1}^r \prod_{k=1}^m x_{a, k}.$$
Compare coefficients of distinct monomials using $m \ge 3$:
- For $b \neq a$ and any $i, j \in [m]$: the monomial $x_{b, j} \prod_{k \neq i} x_{a, k}$ has total degree $m - 1 \ge 2$ in block $a$, degree $1$ in block $b$, and degree $0$ in all other blocks. Because $m - 1 > 1$, the ordered pair $(a, b)$ is uniquely determined, $j$ is the unique variable present in block $b$, and $i$ is the unique variable absent from block $a$. Since this monomial does not occur on the RHS, $Y_{(a, i), (b, j)} = 0$.
- For $b = a$ and $j \neq i$: the monomial $x_{a, j}^2 \prod_{k \neq i, j} x_{a, k}$ is supported in block $a$ with exponent $2$ at $(a, j)$, exponent $0$ at $(a, i)$, and exponent $1$ at the remaining $m - 2 \ge 1$ positions of block $a$. This uniquely determines $(a, i, j)$ and does not occur on the RHS, so $Y_{(a, i), (a, j)} = 0$.
- For $b = a$ and $j = i$: the coefficient of $\prod_{k=1}^m x_{a, k}$ gives $\sum_{i=1}^m Y_{(a, i), (a, i)} = \lambda$ for each $a \in [r]$.

Hence $\operatorname{Lie}(\mathbb{G}_{P_{r, m}}) = \operatorname{Lie}(T)$ (and $\operatorname{Lie}(G_{P_{r, m}}) = \operatorname{Lie}(T')$ for $\lambda = 0$). Since $T \subseteq \mathbb{G}_{P_{r, m}}^\circ$ is a closed connected subgroup of the same dimension as the irreducible variety $\mathbb{G}_{P_{r, m}}^\circ$, we have $\mathbb{G}_{P_{r, m}}^\circ = T$.

Now let $g \in \mathbb{G}_{P_{r, m}}$ be arbitrary. Then $g$ normalizes $\mathbb{G}_{P_{r, m}}^\circ = T$. The torus $T$ acts diagonally on $V = \bigoplus_{a, i} \mathbb{C} e_{a, i}$ with weights $\varepsilon_{a, i} \in X(T)$. We claim these $rm$ characters are pairwise distinct: indeed, the defining equations of $T \subset (\mathbb{C}^*)^{rm}$ give $X(T) \cong \mathbb{Z}^{rm} / \mathcal{R}$ where $\mathcal{R} = \{ \sum_{c=1}^r \alpha_c \Sigma_c : \alpha_c \in \mathbb{Z},\ \sum_{c=1}^r \alpha_c = 0 \}$ and $\Sigma_c := \sum_{k=1}^m e_{c, k}$. Every nonzero element of $\mathcal{R}$ has at least two blocks with nonzero coordinates and all $m \ge 3$ entries equal in each block, hence support size at least $2m \ge 6$. Thus $e_{a, i} - e_{b, j} \notin \mathcal{R}$ whenever $(a, i) \neq (b, j)$. Consequently, conjugation by $g$ must permute the $rm$ one-dimensional $T$-weight spaces $\mathbb{C} e_{a, i}$, so $g$ is a monomial matrix: $g e_{a, i} = d_{a, i} e_{\pi(a, i)}$ for a bijection $\pi$ on $[r] \times [m]$ and scalars $d_{a, i} \in \mathbb{C}^*$. Then for $v = \sum_{b, j} v_{b, j} e_{b, j}$, the $(a, i)$-coordinate of $g^{-1} v$ is $d_{a, i}^{-1} v_{\pi(a, i)}$, so
$$P_{r, m}(g^{-1} v) = \sum_{a=1}^r \Big(\prod_{i=1}^m d_{a, i}\Big)^{-1} \prod_{i=1}^m v_{\pi(a, i)}.$$
This equals $\chi_P(g) P_{r, m}(v) = \chi_P(g) \sum_{b=1}^r \prod_{j=1}^m v_{b, j}$ identically in $v$ if and only if $\pi$ preserves the partition of $[r] \times [m]$ into the $r$ blocks $\{b\} \times [m]$ (so $\pi \in (\mathfrak{S}_m)^r \rtimes \mathfrak{S}_r$) and $\prod_{i=1}^m d_{a, i} = \chi_P(g)^{-1}$ for every $a \in [r]$ (so $D := \operatorname{diag}(d_{a, i}) \in T$). Since $(\mathfrak{S}_m)^r \rtimes \mathfrak{S}_r$ normalizes $T$, $g = \pi D = (\pi D \pi^{-1})\pi \in K$. Thus $\mathbb{G}_{P_{r, m}} = K$, and imposing $\chi_P(g) = 1$ gives $G_{P_{r, m}} = H$.

(3) Let $Q = \sum_\alpha c_\alpha x^\alpha \in (S^m V^*)^{G_{P_{r, m}}} = (S^m V^*)^H$, summed over $\alpha = (\alpha_{a, i}) \in \mathbb{Z}_{\ge 0}^{rm}$ with $\sum_{a, i} \alpha_{a, i} = m$. For each block $a \in [r]$ and pair $1 \le i < j \le m$, invariance of $Q$ under the diagonal element of $T_a$ with $t_{a, i} = \lambda$, $t_{a, j} = \lambda^{-1}$ ($\lambda \in \mathbb{C}^*$) and all other entries $1$ forces $\lambda^{\alpha_{a, j} - \alpha_{a, i}} = 1$ for all $\lambda \in \mathbb{C}^*$ whenever $c_\alpha \neq 0$, hence $\alpha_{a, 1} = \dots = \alpha_{a, m} =: k_a \in \mathbb{Z}_{\ge 0}$. Then $m = \sum_{a=1}^r m k_a$, so $\sum_{a=1}^r k_a = 1$. Thus exactly one $k_{a_0} = 1$ and all other $k_a = 0$, showing $Q = \sum_{a=1}^r c_a \prod_{i=1}^m x_{a, i}$. Finally, invariance under $\mathfrak{S}_r$ permuting the $r$ blocks forces $c_1 = \dots = c_r$, so $Q \in \mathbb{C} \cdot P_{r, m}$. $\square$

### 4.2. Linear Determinantal Complexity Upper Bound

**Proposition 4.2.** *For all $r \ge 1$ and $m \ge 2$, $\operatorname{dc}(P_{r, m}) \le \operatorname{rdc}(P_{r, m}) \le r(m - 1) + 1$.*

*Proof.* Set $n_0 := r(m - 1) + 1$ and decompose $\mathbb{C}^{n_0} = \mathbb{C} \oplus \bigoplus_{a=1}^r \mathbb{C}^{m-1}$, where block $a \in [r]$ has basis $u_{a, 1}, \dots, u_{a, m-1}$. Define the affine linear $n_0 \times n_0$ matrix $B_{r, m}(x)$ in block form with respect to $\mathbb{C} \oplus \bigoplus_{a=1}^r \mathbb{C}^{m-1}$ by:
- entry $(0, 0)$ equal to $0$;
- column $0$ in block $a$ equal to $w_a(x) := (x_{a, 1}, 0, \dots, 0)^T \in \mathbb{C}^{m-1}$;
- row $0$ in block $a$ equal to $u_a(x) := (0, \dots, 0, (-1)^{m-1} x_{a, m}) \in (\mathbb{C}^{m-1})^*$;
- diagonal $(m-1) \times (m-1)$ block $a$ equal to $I_{m-1} + N_a(x)$, where $(N_a(x))_{j+1, j} = x_{a, j+1}$ for $1 \le j \le m - 2$ and all other entries are $0$;
- all off-diagonal blocks between distinct blocks $a \neq b$ equal to $0$.

Clearly $\operatorname{rank}(B_{r, m}(0)) = r(m - 1) = n_0 - 1$, so $B_{r, m}$ is regular. Since each $N_a(x)$ is strictly lower triangular, $\det(I_{m-1} + N_a(x)) = 1$ and $(I_{m-1} + N_a(x))^{-1} = \sum_{j=0}^{m-2} (-1)^j N_a(x)^j$. In block $a$, $(N_a(x)^j w_a(x))_{j+1} = \prod_{i=1}^{j+1} x_{a, i}$ (and all other entries are $0$), so the $(m-1)$-st coordinate of $(I_{m-1} + N_a(x))^{-1} w_a(x)$ is $(-1)^{m-2} \prod_{i=1}^{m-1} x_{a, i}$. By the Schur complement identity,
$$\det_{n_0}(B_{r, m}(x)) = -\sum_{a=1}^r u_a(x)\,(I_{m-1} + N_a(x))^{-1} w_a(x) = -\sum_{a=1}^r (-1)^{m-1} x_{a, m} \cdot (-1)^{m-2} \prod_{i=1}^{m-1} x_{a, i} = \sum_{a=1}^r \prod_{i=1}^m x_{a, i} = P_{r, m}(x). \quad \square$$

### 4.3. Regularity via the Singular Locus Codimension

**Lemma 4.3.** *For all $r \ge 3$ and $m \ge 3$, $\operatorname{codim}(\{P_{r, m} = 0\}_{\mathrm{sing}}, V) = 2r \ge 6$. Consequently, every determinantal representation of $P_{r, m}$ is regular.*

*Proof.* A point $x \in V = \mathbb{C}^{rm}$ lies in $\{P_{r, m} = 0\}_{\mathrm{sing}}$ if and only if $P_{r, m}(x) = 0$ and $\frac{\partial P_{r, m}}{\partial x_{a, i}}(x) = \prod_{k \neq i} x_{a, k} = 0$ for all $a \in [r]$ and $i \in [m]$. For a fixed block $a$, $\prod_{k \neq i} x_{a, k} = 0$ for all $i \in [m]$ holds if and only if at least two coordinates of $(x_{a, 1}, \dots, x_{a, m})$ are zero (which also forces $\prod_{k=1}^m x_{a, k} = 0$). Therefore
$$\{P_{r, m} = 0\}_{\mathrm{sing}} = \bigcup_{(I_1, \dots, I_r)} \{ x \in \mathbb{C}^{rm} \mid x_{a, i} = 0 \ \forall a \in [r],\ \forall i \in I_a \},$$
where the union runs over all $r$-tuples of $2$-element subsets $I_a \subset [m]$. This is a finite union of linear subspaces, each of codimension $\sum_{a=1}^r |I_a| = 2r$, so $\operatorname{codim}(\{P_{r, m} = 0\}_{\mathrm{sing}}, V) = 2r \ge 6 \ge 5$. By von zur Gathen's lemma (`LRpermdet8-4.tex` Lemma `lem:vzg`, L934–954), every determinantal representation of $P_{r, m}$ is regular. $\square$

### 4.4. Weight-Spread Invariant and Exact Equivariant Lower Bound

We now prove the lower bound $\operatorname{edc}(P_{r, m}) \ge 1 + r(2^m - 2)$ for every determinantal representation respecting the subgroup
$$G_0' := T' \rtimes W \subseteq G_{P_{r, m}} \subseteq \mathbb{G}_{P_{r, m}}, \qquad \text{where } W := (\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r.$$
(Thus the lower bound holds both for $\mathbb{G}_{P_{r, m}}$-equivariance as in `LRpermdet8-4.tex` Definition 1.3 and for $G_{P_{r, m}}$-equivariance without global scaling.)

First, we establish the purely combinatorial weight-spread lemma on the character lattice $X(T')$. Since $T' = \prod_{a=1}^r T_a$ and $T_a = \{ (t_1, \dots, t_m) \in (\mathbb{C}^*)^m : \prod_{i=1}^m t_i = 1 \}$, we have canonically
$$X(T') \cong \prod_{a=1}^r \big(\mathbb{Z}^m / \mathbb{Z}\mathbf{1}\big), \qquad \mathbf{1} := (1, \dots, 1) \in \mathbb{Z}^m.$$
Let $\pi_a : X(T') \to \mathbb{Z}^m / \mathbb{Z}\mathbf{1}$ denote projection onto block $a \in [r]$, and let $\varepsilon_{a, i} \in X(T')$ denote the character $(t_{b, j}) \mapsto t_{a, i}$ (so $\pi_a(\varepsilon_{a, i}) = \overline{e_i} \in \mathbb{Z}^m / \mathbb{Z}\mathbf{1}$ and $\pi_b(\varepsilon_{a, i}) = 0$ for $b \neq a$).

For $v \in \mathbb{Z}^m / \mathbb{Z}\mathbf{1}$ represented by $u = (u_1, \dots, u_m) \in \mathbb{Z}^m$, let $m_0(u) := \min_{1 \le i \le m} u_i$, and define
$$S(v) := \{ i \in [m] \mid u_i > m_0(u) \}, \qquad \mu(v) := |S(v)| \in \{0, 1, \dots, m - 1\}.$$
Replacing $u$ by $u + c\mathbf{1}$ shifts every coordinate and the minimum by $c$, so $S(v)$ and $\mu(v)$ are well-defined on $\mathbb{Z}^m / \mathbb{Z}\mathbf{1}$. For $\chi \in X(T')$, define
$$M(\chi) := \max_{a \in [r]} \mu(\pi_a(\chi)) \in \{0, 1, \dots, m - 1\}.$$

**Lemma 4.4 (Weight-Spread & $W$-Orbit Lower Bound).** *Assume $r \ge 3$ and $m \ge 3$.*
1. *For every $v \in \mathbb{Z}^m / \mathbb{Z}\mathbf{1}$, every $k_0 \in \mathbb{Z}_{\ge 1}$, and every $i_0 \in [m]$,*
   $$\mu(v + k_0 \overline{e_{i_0}}) \le \mu(v) + 1.$$
2. *For every $\chi \in X(T')$, every $k_0 \in \mathbb{Z}_{\ge 1}$, and every $(b, i_0) \in [r] \times [m]$,*
   $$M(\chi + k_0 \varepsilon_{b, i_0}) \le M(\chi) + 1.$$
3. *$M$ is $W$-invariant on $X(T')$. Moreover, for every $\chi \in X(T')$ with $s := M(\chi) \in \{1, \dots, m - 1\}$,*
   $$|W \cdot \chi| \ge r \binom{m}{s}.$$

*Proof.*
(1) Let $u \in \mathbb{Z}^m$ represent $v$, with $m_0 = \min_i u_i$, and let $u' := u + k_0 e_{i_0}$, with $m_0' = \min_i u'_i$. Since $k_0 > 0$, we have $u'_i = u_i$ for all $i \neq i_0$ and $u'_{i_0} = u_{i_0} + k_0 > u_{i_0} \ge m_0$, whence $m_0' \ge m_0$. Therefore, for every $i \neq i_0$, $u'_i > m_0' \implies u_i > m_0$, i.e., $S(v + k_0 \overline{e_{i_0}}) \subseteq S(v) \cup \{i_0\}$. Taking cardinalities gives $\mu(v + k_0 \overline{e_{i_0}}) \le \mu(v) + 1$.

(2) Adding $k_0 \varepsilon_{b, i_0}$ leaves $\pi_a(\chi)$ unchanged for $a \neq b$ and adds $k_0 \overline{e_{i_0}}$ to $\pi_b(\chi)$. By (1), $\mu(\pi_b(\chi + k_0 \varepsilon_{b, i_0})) \le \mu(\pi_b(\chi)) + 1 \le M(\chi) + 1$, while for $a \neq b$, $\mu(\pi_a(\chi + k_0 \varepsilon_{b, i_0})) = \mu(\pi_a(\chi)) \le M(\chi)$. Taking the maximum over $a \in [r]$ yields $M(\chi + k_0 \varepsilon_{b, i_0}) \le M(\chi) + 1$.

(3) First, for any $v \in \mathbb{Z}^m / \mathbb{Z}\mathbf{1}$ and any $\tau \in \mathfrak{A}_m$, $S(\tau \cdot v) = \tau(S(v))$, so $\mu(\tau \cdot v) = \mu(v)$ and the map $\eta \mapsto S(\eta)$ sends $\mathfrak{A}_m \cdot v$ onto $\mathfrak{A}_m \cdot S(v)$. Since $m \ge 3$, $\mathfrak{A}_m$ acts transitively on $\binom{[m]}{s}$ for every $0 \le s \le m$ (given any bijection $\pi \in \mathfrak{S}_m$ sending $S_1$ to $S_2$, if $\pi$ is odd then either $|S_2| \ge 2$ or $|[m]\setminus S_2| \ge 2$, so composing $\pi$ with a transposition inside $S_2$ or $[m]\setminus S_2$ produces an even permutation sending $S_1$ to $S_2$). Hence $|\mathfrak{A}_m \cdot v| \ge \binom{m}{\mu(v)}$.

Next, $W = (\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r$ permutes the $r$ blocks via $\mathfrak{A}_r$ and acts by $\mathfrak{A}_m$ inside each block, preserving the multiset $\{\mu(\pi_a(\chi)) : a \in [r]\}$ and hence preserving $M(\chi)$. Let $\mathcal{O} := W \cdot \chi$, and for any $\eta \in \mathcal{O}$ let $B(\eta) := \{a \in [r] : \mu(\pi_a(\eta)) = s\}$; its cardinality $t := |B(\eta)| \in \{1, \dots, r\}$ is constant on $\mathcal{O}$. Since $r \ge 3$, $\mathfrak{A}_r \subseteq W$ acts transitively on $\binom{[r]}{t}$, so the map $B : \mathcal{O} \to \binom{[r]}{t}$ is surjective. For each fixed $B' \in \binom{[r]}{t}$, choose any $\eta \in B^{-1}(B')$; the normal subgroup $(\mathfrak{A}_m)^r \trianglelefteq W$ stabilizes $B(\eta) = B'$ and acts independently on the $r$ blocks, so
$$|B^{-1}(B')| \ge \big|(\mathfrak{A}_m)^r \cdot \eta\big| = \prod_{a=1}^r |\mathfrak{A}_m \cdot \pi_a(\eta)| \ge \prod_{a \in B'} \binom{m}{s} = \binom{m}{s}^t.$$
Summing over all $\binom{r}{t}$ subsets $B' \in \binom{[r]}{t}$ yields $|\mathcal{O}| \ge \binom{r}{t} \binom{m}{s}^t$. Finally, we check $\binom{r}{t} \binom{m}{s}^t \ge r \binom{m}{s}$ for all $r \ge 3$, $m \ge 3$, $1 \le s \le m - 1$, $1 \le t \le r$:
- if $t = 1$: $\binom{r}{1}\binom{m}{s}^1 = r \binom{m}{s}$;
- if $2 \le t \le r - 1$: $\binom{r}{t} \ge r$ and $\binom{m}{s}^t \ge \binom{m}{s}$;
- if $t = r$: since $1 \le s \le m - 1$ and $m \ge 3$, $\binom{m}{s} \ge m \ge 3$, and $3^{r-1} \ge r$ for all $r \ge 1$, so $\binom{r}{r}\binom{m}{s}^r = \binom{m}{s}^{r-1}\binom{m}{s} \ge 3^{r-1}\binom{m}{s} \ge r\binom{m}{s}$. $\square$

**Theorem 2 (Exact Equivariant Complexity of $P_{r, m}$).** *Let $r \ge 3$ and $m \ge 3$, and let $\tilde A : V \to \mathcal{M}_n(\mathbb{C})$ be any determinantal representation of $P_{r, m}$ that respects $G_0' = T' \rtimes ((\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r)$ (in particular, any $\mathbb{G}_{P_{r, m}}$-equivariant or $G_{P_{r, m}}$-equivariant determinantal representation). Then*
$$n \ge 1 + r(2^m - 2).$$
*Moreover, $\operatorname{edc}(P_{r, m}) = \operatorname{erdc}(P_{r, m}) = 1 + r(2^m - 2)$.*

*Proof.*
**Upper bound:** For each $k \in \{1, \dots, m - 1\}$, the $k$-th order partial derivatives of $P_{r, m}$ are spanned by the monomials $\prod_{i \in S} x_{a, i}$ with $a \in [r]$ and $S \subset [m]$ of cardinality $m - k$. These $r \binom{m}{m-k} = r \binom{m}{k}$ monomials are pairwise distinct, hence linearly independent, so $\dim_{\mathbb{C}} \mathrm{Diff}^k(P_{r, m}) = r \binom{m}{k}$. By Theorem 1A,
$$\operatorname{edc}(P_{r, m}) \le \operatorname{erdc}(P_{r, m}) \le 1 + \sum_{k=1}^{m-1} r \binom{m}{k} = 1 + r(2^m - 2).$$

**Lower bound:** Let $\tilde A = \Lambda + A : V \to \mathcal{M}_n(\mathbb{C})$ be any determinantal representation of $P_{r, m}$ respecting $G_0'$.

*Step 1 (Normalization and Levi reduction).* By Lemma 4.3, $\operatorname{rank}(\Lambda) = n - 1$. Multiplying $\tilde A$ on the left and right by constant invertible matrices (and adjusting row $0$ by a nonzero scalar if needed), we may assume $\Lambda = \Lambda_{n-1} = \operatorname{diag}(0, \mathrm{Id}_{\mathbb{H}})$ acting on $\mathbb{C}^n = \ell_1 \oplus \mathbb{H} \to \ell_2 \oplus \mathbb{H}$ ($\dim \ell_1 = \dim \ell_2 = 1$, $\dim \mathbb{H} = n - 1$), without changing $\bar\rho_A(\mathbb{G}_A) \supseteq G_0'$. By `LRpermdet8-4.tex` Lemma `lem:Gdl` (L990–1005),
$$\mathbb{G}_{\det_n, \Lambda_{n-1}} = \big[(\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})) \ltimes (\mathbb{H} \oplus (\mathbb{H}^* \otimes \ell_2))\big] \rtimes \langle \mathrm{transp} \rangle,$$
with unipotent radical $R^u(\mathbb{G}_{\det_n, \Lambda_{n-1}}) = \mathbb{H} \oplus (\mathbb{H}^* \otimes \ell_2)$ and Levi subgroup $(\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})) \rtimes \langle \mathrm{transp} \rangle$.

Set $H_0 := \bar\rho_A^{-1}(G_0') \subseteq \mathbb{G}_A \subseteq \mathbb{G}_{\det_n, \Lambda_{n-1}}$. Since $\mathbb{G}_A$ is the stabilizer of the linear subspace $A(V)$ inside $\mathbb{G}_{\det_n, \Lambda_{n-1}}$ and $G_0'$ is Zariski-closed in $\mathrm{GL}(V)$, $H_0$ is a complex affine algebraic group surjecting onto $G_0'$ via $\bar\rho_A$. Take a Levi decomposition $H_0 = R^u(H_0) \rtimes L$ (Mostow 1956; Onishchik–Vinberg, Ch. 6 Thm. 4). Since $G_0'^\circ = T'$ is a torus and $G_0'/T' = W$ is finite, $G_0'$ is linearly reductive ($R^u(G_0') = \{1\}$), so the connected normal unipotent subgroup $\bar\rho_A(R^u(H_0)) \trianglelefteq G_0'$ is trivial. Hence $\bar\rho_A(L) = G_0'$. By Malcev–Mostow conjugacy (Onishchik–Vinberg, Ch. 6 Thm. 5), there exists $u \in R^u(\mathbb{G}_{\det_n, \Lambda_{n-1}})$ such that $u L u^{-1} \subseteq (\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})) \rtimes \langle \mathrm{transp} \rangle$. Replacing $\tilde A$ by $u \cdot \tilde A$ (which fixes $\Lambda_{n-1}$ and preserves $P_{r, m} = \det_n \circ \tilde A$ since $\chi_{\det_n}(u) = 1$ for unipotent $u$), we may assume $L \subseteq (\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})) \rtimes \langle \mathrm{transp} \rangle$.

*Step 2 (Eliminating $\mathrm{transp}$).* Set $L' := L \cap (\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H}))$. Then $L'$ is a closed reductive subgroup of $\mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})$ of index at most $2$ in $L$, so $\bar\rho_A(L')$ has index at most $2$ in $G_0' = T' \rtimes ((\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r)$. We claim $G_0'$ has no subgroup of index $2$: for any homomorphism $\psi : G_0' \to \mathbb{Z}_2$, every element of the complex torus $T'$ is a square so $\psi(T') = \{1\}$, and for $r, m \ge 3$ each alternating group $\mathfrak{A}_m^{(a)}$ and $\mathfrak{A}_r$ is generated by $3$-cycles (every even permutation is a product of pairs of transpositions, and $(xy)(yz) = (xyz)$, $(xy)(zw) = (xyz)(yzw)$), each of order $3$, so $\psi$ is trivial on $W$ as well. Therefore $\bar\rho_A(L') = G_0'$.

*Step 3 (Central subtorus lift $\tilde T'$).* This follows `LRpermdet8-4.tex` Section 5 (L1676–1720). Since $(L')^\circ$ is connected reductive and maps onto $G_0'^\circ = T'$, writing $(L')^\circ = [(L')^\circ, (L')^\circ] \cdot Z^\circ$ (where $Z^\circ$ is the connected center of $(L')^\circ$) and noting that $\bar\rho_A([(L')^\circ, (L')^\circ]) = \{1\}$ (as $T'$ is abelian), we get $\bar\rho_A(Z^\circ) = T'$. Conjugation in $L'$ induces an action of the finite group $F := L'/(L')^\circ$ on $Z^\circ$ and on $X(Z^\circ)$ compatible with the surjection $\pi_A : F \twoheadrightarrow G_0'/T' = W$, making the pullback embedding $\bar\rho_A^* : X(T') \hookrightarrow X(Z^\circ)$ $F$-equivariant. By Maschke's theorem over $\mathbb{Q}$, choose an $F$-stable complement $\Gamma_{\mathbb{Q}}$ of $\bar\rho_A^*(X(T')) \otimes_{\mathbb{Z}} \mathbb{Q}$ in $X(Z^\circ) \otimes_{\mathbb{Z}} \mathbb{Q}$, set $\Gamma := \Gamma_{\mathbb{Q}} \cap X(Z^\circ)$, and define $\tilde T' := \bigcap_{\chi \in \Gamma} \ker(\chi) \subseteq Z^\circ$. Because $\Gamma$ is saturated in $X(Z^\circ)$, $X(\tilde T') = X(Z^\circ)/\Gamma$ is torsion-free, so $\tilde T'$ is a connected central subtorus of $(L')^\circ$, stable under $L'$-conjugation, and $\bar\rho_A|_{\tilde T'} : \tilde T' \to T'$ is finite and surjective. Identifying $X(T')$ with its finite-index image $\bar\rho_A^*(X(T')) \subseteq X(\tilde T')$ and setting $k_0 := [X(\tilde T') : X(T')] \in \mathbb{Z}_{\ge 1}$, we have $k_0 X(\tilde T') \subseteq X(T') \subseteq X(\tilde T')$.

For any irreducible $L'$-module $U$, since $\tilde T'$ is central in $(L')^\circ$ and normalized by $L'$, each $(L')^\circ$-action preserves every $\tilde T'$-weight space $U^\eta$ and $g \in L'$ maps $U^\eta$ to $U^{\bar g \cdot \eta}$. For any fixed $\eta_0 \in \mathrm{Wt}(\tilde T', U)$, the subspace $\bigoplus_{\eta \in F \cdot \eta_0} U^\eta$ is a nonzero $L'$-submodule of $U$, hence equals $U$ by irreducibility. Thus $\mathrm{Wt}(\tilde T', U) = F \cdot \eta_0$, and multiplying by $k_0$ (which is injective on the torsion-free lattice $X(\tilde T')$) yields that $k_0 \mathrm{Wt}(\tilde T', U) = W \cdot (k_0 \eta_0) \subseteq X(T')$ is a single $W$-orbit, with
$$\dim_{\mathbb{C}} U \ge |\mathrm{Wt}(\tilde T', U)| = |k_0 \mathrm{Wt}(\tilde T', U)| = |W \cdot (k_0 \eta_0)|.$$
Consequently, the $W$-invariant $M$ of Lemma 4.4 is constant on $k_0 \mathrm{Wt}(\tilde T', U)$ and defines an isomorphism invariant $M(U) \in \{0, 1, \dots, m - 1\}$ of every irreducible $L'$-module $U$.

*Step 4 (Modules $V$ and $\ell_2$).* Under $T'$, the $rm$ basis vectors $e_{a, i}$ of $V$ have weights $\varepsilon_{a, i} \in X(T') = (\mathbb{Z}^m / \mathbb{Z}\mathbf{1})^r$, which are pairwise distinct for $m \ge 3$ (in block $a$, $\overline{e_i} \neq 0$ and $\overline{e_i} \neq \overline{e_j}$ for $i \neq j$ mod $\mathbb{Z}\mathbf{1}$). Since $W = (\mathfrak{A}_m)^r \rtimes \mathfrak{A}_r$ acts transitively on $[r] \times [m]$ (for $r, m \ge 3$), $V$ is an **irreducible** $L'$-module of dimension $rm \ge 9 > 1$, with $k_0 \mathrm{Wt}(\tilde T', V) = \{ k_0 \varepsilon_{a, i} : a \in [r],\ i \in [m] \}$ and $M(V) = M(k_0 \varepsilon_{1, 1}) = 1$.

For every $g = (\lambda_2(g), h(g)) \in \tilde T' \subseteq \mathrm{GL}(\ell_2) \times \mathrm{GL}(\mathbb{H})$, we have $\bar\rho_A(g) \in T' \subseteq G_{P_{r, m}}$, so $P_{r, m}(\bar\rho_A(g)^{-1} v) = P_{r, m}(v)$, while
$$P_{r, m}(\bar\rho_A(g)^{-1} v) = \det_n(\tilde A(\bar\rho_A(g)^{-1} v)) = \det_n(g^{-1} \cdot \tilde A(v)) = \lambda_2(g)^{-1} \det_n(\tilde A(v)) = \lambda_2(g)^{-1} P_{r, m}(v).$$
Since $P_{r, m} \not\equiv 0$, $\lambda_2(g) = 1$ for all $g \in \tilde T'$; i.e., $\tilde T'$ acts trivially on $\ell_2$ (and on $\ell_1$). Therefore $k_0 \mathrm{Wt}(\tilde T', V^* \otimes \ell_2) = \{ -k_0 \varepsilon_{a, i} : a \in [r],\ i \in [m] \}$, and since $-k_0 e_1 = (-k_0, 0, \dots, 0)$ has unique minimum $-k_0$ and $m - 1$ strictly larger entries, we have
$$M(V^* \otimes \ell_2) = M(-k_0 \varepsilon_{1, 1}) = m - 1.$$

*Step 5 (Reachability path in the $L'$-isotypic block graph).* Since $L'$ is linearly reductive, decompose $\mathbb{H} = \bigoplus_{\alpha \in I} U_\alpha$ into irreducible $L'$-submodules. The map $A : V \to \mathcal{M}_n(\mathbb{C}) = (\ell_1 \oplus \mathbb{H})^* \otimes (\ell_2 \oplus \mathbb{H})$ is $L'$-equivariant (as $g \cdot A(v) = A(\bar\rho_A(g) v)$ for $g \in L'$), with components
$$A_{0, 0} : V \to \ell_1^* \otimes \ell_2, \quad A_{\alpha, 0} : V \to \ell_1^* \otimes U_\alpha, \quad A_{\beta, \alpha} : V \to U_\alpha^* \otimes U_\beta, \quad A_{0, \alpha} : V \to U_\alpha^* \otimes \ell_2.$$
Because $V$ is irreducible of dimension $rm > 1 = \dim(\ell_1^* \otimes \ell_2)$, Schur's lemma forces $A_{0, 0} = 0$.

Define a directed graph $\mathcal{G}$ on vertex set $\{s, t\} \sqcup I$ by placing directed edges:
- $s \to \alpha$ iff $A_{\alpha, 0} \neq 0$;
- $\alpha \to \beta$ iff $A_{\beta, \alpha} \neq 0$;
- $\alpha \to t$ iff $A_{0, \alpha} \neq 0$.

We claim $\mathcal{G}$ contains a directed path from $s$ to $t$. Suppose not, let $R \subseteq I$ be the set of vertices reachable from $s$ in $\mathcal{G}$, and set $\mathbb{H}_R := \bigoplus_{\alpha \in R} U_\alpha$. By definition of $R$ and $t \notin R$: $A_{\beta, 0} = 0$ for all $\beta \notin R$; $A_{\beta, \alpha} = 0$ for all $\alpha \in R, \beta \notin R$; $A_{0, \alpha} = 0$ for all $\alpha \in R$; and $A_{0, 0} = 0$. Since $\Lambda_{n-1}(\ell_1) = 0$ and $\Lambda_{n-1}|_{\mathbb{H}_R} = \mathrm{Id}_{\mathbb{H}_R}$, it follows that $\tilde A(v)(\ell_1 \oplus \mathbb{H}_R) \subseteq \mathbb{H}_R$ for every $v \in V$. As $\dim(\ell_1 \oplus \mathbb{H}_R) = 1 + \dim(\mathbb{H}_R) > \dim(\mathbb{H}_R)$, $\tilde A(v)$ is singular for all $v \in V$, contradicting $\det_n(\tilde A(v)) = P_{r, m}(v) \not\equiv 0$.

Choose a directed path $s \to \alpha_1 \to \alpha_2 \to \dots \to \alpha_k \to t$ in $\mathcal{G}$ ($k \ge 1$) and write $\mathbb{H}_j := U_{\alpha_j}$ for $1 \le j \le k$. By Schur's lemma and irreducibility of $V$, $\ell_1^* \otimes \mathbb{H}_1$, and $\mathbb{H}_k^* \otimes \ell_2$ (noting $L'$ acts trivially on $\ell_1$, so $\ell_1^* \otimes \mathbb{H}_1 \simeq \mathbb{H}_1$):
1. $A_{\alpha_1, 0} \neq 0 \implies \mathbb{H}_1 \simeq \ell_1^* \otimes \mathbb{H}_1 \simeq V$, so $M(\mathbb{H}_1) = M(V) = 1$;
2. $A_{0, \alpha_k} \neq 0 \implies \mathbb{H}_k^* \otimes \ell_2 \simeq V \implies \mathbb{H}_k \simeq V^* \otimes \ell_2$, so $M(\mathbb{H}_k) = M(V^* \otimes \ell_2) = m - 1$;
3. for each $1 \le j \le k - 1$, $A_{\alpha_{j+1}, \alpha_j} \neq 0 \implies V$ embeds as an $L'$-submodule of $\mathbb{H}_j^* \otimes \mathbb{H}_{j+1}$, so $k_0 \mathrm{Wt}(\tilde T', V) \subseteq -k_0 \mathrm{Wt}(\tilde T', \mathbb{H}_j) + k_0 \mathrm{Wt}(\tilde T', \mathbb{H}_{j+1})$. Hence there exist $\chi_j \in k_0 \mathrm{Wt}(\tilde T', \mathbb{H}_j)$, $\chi_{j+1} \in k_0 \mathrm{Wt}(\tilde T', \mathbb{H}_{j+1})$, and $(b, i_0) \in [r] \times [m]$ such that $\chi_{j+1} = \chi_j + k_0 \varepsilon_{b, i_0}$ in $X(T')$. By Lemma 4.4(2),
   $$M(\mathbb{H}_{j+1}) = M(\chi_{j+1}) \le M(\chi_j) + 1 = M(\mathbb{H}_j) + 1.$$

*Step 6 (Summing dimensions).* Since $M(\mathbb{H}_1) = 1$, $M(\mathbb{H}_k) = m - 1$, and $M(\mathbb{H}_{j+1}) \le M(\mathbb{H}_j) + 1$ for every $1 \le j \le k - 1$, by the discrete intermediate value property there exist indices $j_1, j_2, \dots, j_{m-1} \in \{1, \dots, k\}$ such that $M(\mathbb{H}_{j_s}) = s$ for every $s \in \{1, \dots, m - 1\}$. Because $M$ is an isomorphism invariant of irreducible $L'$-modules, the $m - 1$ summands $\mathbb{H}_{j_1}, \dots, \mathbb{H}_{j_{m-1}}$ are pairwise non-isomorphic, hence correspond to pairwise distinct indices $\alpha_{j_1}, \dots, \alpha_{j_{m-1}} \in I$, so $\bigoplus_{s=1}^{m-1} \mathbb{H}_{j_s} \subseteq \mathbb{H}$. By Step 3 and Lemma 4.4(3), $\dim_{\mathbb{C}} \mathbb{H}_{j_s} \ge r \binom{m}{s}$ for each $s \in \{1, \dots, m - 1\}$. Therefore
$$n = 1 + \dim_{\mathbb{C}} \mathbb{H} \ge 1 + \sum_{s=1}^{m-1} \dim_{\mathbb{C}} \mathbb{H}_{j_s} \ge 1 + \sum_{s=1}^{m-1} r \binom{m}{s} = 1 + r(2^m - 2). \quad \square$$

**Corollary 4.5 (Tight Single-Exponential Gap).** *For the explicit family $\{P_{3, m}\}_{m \ge 3}$ of irreducible concise polynomials determined by their symmetry groups:*
$$\operatorname{dc}(P_{3, m}) \le 3m - 2, \qquad \operatorname{edc}(P_{3, m}) = 3 \cdot 2^m - 5 \ge 3 \cdot 2^{(\operatorname{dc}(P_{3, m}) + 2)/3} - 5 = 2^{\Omega(\operatorname{dc}(P_{3, m}))}.$$
*Combined with Theorem 1B ($\operatorname{edc}(P) < 4^{\operatorname{dc}(P)}$ for every nonzero concise homogeneous $P$), the worst-case blowup of $\operatorname{edc}(P)$ over $\operatorname{dc}(P)$ among polynomials determined by their symmetry groups is finite and strictly single-exponential $2^{\Theta(\operatorname{dc}(P))}$.*

*Proof.* Set $r = 3$ in Proposition 4.2 and Theorem 2: $s := \operatorname{dc}(P_{3, m}) \le 3m - 2 \implies m \ge (s + 2)/3 \implies \operatorname{edc}(P_{3, m}) = 3 \cdot 2^m - 5 \ge 3 \cdot 2^{(s+2)/3} - 5$. $\square$

*(Remark: By Mignon–Ressayre's Hessian lower bound evaluated at $x_1 = (1,\dots,1)$, $x_2 = (\omega, 1, \dots, 1)$, $x_3 = (\omega^2, 1, \dots, 1)$ where $\omega = e^{2\pi i/3}$ satisfies $1 + \omega + \omega^2 = 0$, $P_{3, m}(x) = 0$ and $\operatorname{rank}(\mathrm{Hess}(P_{3, m})(x)) = 3m$, so $\frac{3m}{2} \le \operatorname{dc}(P_{3, m}) \le 3m - 2$, i.e., $\operatorname{dc}(P_{3, m}) = \Theta(m)$.)*

---

## 5. Exact Computational Verification (`verify.py`)

The standalone pure-stdlib script [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/landsberg-1508.05788-equivariant-det-perm/verify.py) (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, using only exact `int` and `fractions.Fraction`) passes `.venv/bin/python -B -W error -u targets/landsberg-1508.05788-equivariant-det-perm/verify.py` (`PASS`, `AST_CLEAN`) and verifies:

1. **Suite 1 (Theorem 1A universal apolar construction):** Exact symbolic polynomial identity $\det_n(\tilde A(x)) = P(x)$, unstructured exact $n \times n$ determinant at dense integer points, and exact symbolic equivariance $L(g)\Lambda R(g)^{-1} = \Lambda$ and $L(g) A(e_j) R(g)^{-1} = A(g e_j)$ for all $j$ (plus character match $\det(L)^{-1}\det(R) = \chi_P(g)$) on:
   - quadrics $Q_M = \sum_{j=1}^M z_j^2$ ($M = 2, 3, 4$, sizes $3, 4, 5$, with rational orthogonal + scaling maps);
   - the non-reductive cubic $P(x, y, z) = x^2 z + x y^2$ (with a unipotent symmetry $g_t(x,y,z) = (x, y+tx, z-2ty-t^2 x)$ and diagonal scaling);
   - a dense generic cubic in $3$ variables (full $7 \times 7$ symbolic determinant);
   - $\det_3$ ($19 \times 19$, with $\mathrm{GL}_3 \times \mathrm{GL}_3$ and transpose lifted inside $\mathbb{G}_A \cap \mathbb{G}_{\det_{19}}^\circ$);
   - $\mathrm{perm}_3$ ($19 \times 19$, with diagonal + row/col permutations + transpose);
   - $P_{r, m}$ for $(r, m) \in \{(3, 3), (3, 4), (4, 3)\}$ (sizes $19, 43, 25$, matching $1 + r(2^m - 2)$).
2. **Suite 2 (Proposition 4.2 linear representations):** Exact symbolic and unstructured rational determinant verification of the $(r(m-1) + 1) \times (r(m-1) + 1)$ regular matrices $B_{r, m}(x)$ for $(r, m) \in \{(3, 3), (3, 4), (3, 5), (3, 6), (4, 3), (4, 4)\}$.
3. **Suite 3 (Proposition 4.1 & Lemma 4.3):** Exhaustive degree-$m$ monomial check confirming $(S^m V^*)^H = \mathbb{C} \cdot P_{r, m}$, exact linear-system nullity confirming $\dim \operatorname{Lie}(G_{P_{r, m}}) = r(m - 1)$ and $\dim \operatorname{Lie}(\mathbb{G}_{P_{r, m}}) = r(m - 1) + 1$, and exact zero-support singular-locus codimension check confirming $\operatorname{codim} = 2r \ge 6$ for $(r, m) \in \{(3, 3), (3, 4), (4, 3)\}$.
4. **Suite 4 (Lemma 4.4 & Theorem 1B bounds):** Exhaustive lattice verification of $\mu(v + k_0 \overline{e_{i_0}}) \le \mu(v) + 1$ and $|\mathfrak{A}_m \cdot v| \ge \binom{m}{\mu(v)}$ ($m = 3, 4, 5$), exact verification of $\binom{r}{t}\binom{m}{s}^t \ge r\binom{m}{s}$ ($3 \le r, m \le 12$), exact Minor-Derivative inequalities, and exact separation checkpoints for $P_{3, m}$ ($m = 3$: $7$ vs $19$; $m = 4$: $10$ vs $43$; $m = 5$: $13$ vs $91$; $m = 10$: $28$ vs $3{,}067$; $m = 20$: $58$ vs $3{,}145{,}723$).
