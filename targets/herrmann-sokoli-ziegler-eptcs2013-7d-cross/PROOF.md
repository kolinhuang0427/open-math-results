# Proof: Computational Complexity of Satisfiability for 7-Dimensional Cross Product Equations

- **Target:** Christian Herrmann, Johanna Sokoli, and Martin Ziegler, *Satisfiability of cross product terms is complete for real nondeterministic polytime Blum-Shub-Smale machines*, *MCU 2013*, *EPTCS* **128**:85–92 (2013), `doi:10.4204/EPTCS.128.16`, `arXiv:1309.1270` (Section 4, Conclusion: *"We wonder about the computational complexity of equations over the 7-dimensional cross product."*).
- **Result:** The 7-dimensional cross-product problems have the **exact same** computational complexity classification as the 3-dimensional ones:
  1. For every subfield $\mathbb{F} \subseteq \mathbb{R}$, $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-complete.
  2. $\mathrm{XSAT}^0_{\mathbb{R}^7}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{R}})$-complete (and more generally, $\mathrm{XSAT}^0_{\mathbb{F}^7}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-complete for every subfield $\mathbb{F} \subseteq \mathbb{R}$ closed under real cube roots).
  3. $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ and $\mathrm{XSAT}_{\mathbb{R}^7}$ (with constants) are $\mathrm{NP}_{\mathbb{R}}$-complete.
  4. $\mathrm{NONTRIV}^0_{\mathbb{R}^7}$, $\mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})}$, $\mathrm{UNITVEC}^0_{\mathbb{R}^7}$, and $\mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})}$ lie between ring-term $\mathrm{PIT}$ and arithmetic-circuit $\mathrm{PIT}$ (hence belong to $\mathrm{RP}$, and are polynomial-time equivalent to circuit-$\mathrm{PIT}$ in the circuit/DAG representation).
- **Status:** Standalone proof (not formally verified in Lean 4; not externally peer-reviewed).

---

## 1. Context, Definitions, and Algebraic Preliminaries

In the source paper (*EPTCS* **128**, pp. 85–92), the 3D frame construction (Observation 9, Section 3.1, Eq. (4), pp. 90–91) fails directly in $\mathbb{R}^7$ because the orthogonal complement $A^\perp$ of a line $A$ is $6$-dimensional rather than $2$-dimensional, so two lines orthogonal to $A$ need not cross to $A$. (Note that a commented-out remark in the arXiv v1 source, not printed in the compiled VoR PDF, also references a nonexistent `Fact c)`, leaving the 7D question explicitly open in Section 4, p. 91.) We overcome this by constructing a constant-free orthogonal $G_2$-frame and a constant-free $4$-step projection $\Pi_H$ onto an associative 3D cross-product subalgebra $H \cong (\mathbb{F}^3, \times)$, on which the 3D von Staudt arithmetic and frame construction run verbatim.

**7D cross product and octonions.** Up to orthogonal isomorphism, there is a unique 7-dimensional vector cross product on $\mathbb{R}^7$ (R. B. Brown and A. Gray, *Vector cross products*, *Comment. Math. Helv.* **42**:222–236, 1967): identifying $\mathbb{R}^7$ with the imaginary octonions $\mathrm{Im}(\mathbb{O}) = \mathrm{span}_{\mathbb{R}}\{e_1, \dots, e_7\}$ via the standard Fano-plane oriented cyclic triples
$$(1, 2, 3),\quad (1, 4, 5),\quad (1, 7, 6),\quad (2, 4, 6),\quad (2, 5, 7),\quad (3, 4, 7),\quad (3, 6, 5)$$
(so $e_i e_j = e_k$, $e_j e_k = e_i$, $e_k e_i = e_j$, and $e_j e_i = -e_i e_j$ for each triple, while $e_i^2 = -1$), the cross product is
$$u \times v := \mathrm{Im}(uv) = uv + \langle u, v \rangle,$$
where $\langle u, v \rangle$ is the standard Euclidean inner product. Notice that all structure constants lie in $\{0, \pm 1\} \subseteq \mathbb{F}$ for every subfield $\mathbb{F} \subseteq \mathbb{R}$, so $\times$ restricts to $\mathbb{F}^7 \times \mathbb{F}^7 \to \mathbb{F}^7$. Recall that $\mathbb{O}$ is a normed alternative division algebra: $\|xy\| = \|x\|\|y\|$, $x(xy) = x^2 y$, and $(xy)y = xy^2$. We use four elementary consequences:

1. **Double cross product (orthogonal projection):** For all $w, e \in \mathbb{R}^7$,
   $$(w \times e) \times e = \langle w, e \rangle e - \|e\|^2 w = -\|e\|^2 \bigl(w - \tfrac{\langle w, e \rangle}{\|e\|^2} e\bigr) \quad (e \neq 0).$$
   In particular, $(w \times e) \times e = 0$ iff $w \parallel e$; if $w \perp e$, then $(w \times e) \times e = -\|e\|^2 w$; and in general $(w \times e) \times e$ annihilates the $e$-component of $w$ and multiplies every component orthogonal to $e$ by $-\|e\|^2$.
   *(Proof: expand $w = \alpha e + w_\perp$ with $w_\perp \perp e$. Then $w \times e = w_\perp \times e = w_\perp e$ is imaginary and orthogonal to $e$, so $(w \times e) \times e = (w_\perp e)e = w_\perp e^2 = -\|e\|^2 w_\perp$ by alternativity.)*
2. **Normed composition and triple product:** Polarizing $\|xy\|^2 = \|x\|^2 \|y\|^2$ gives $\langle xz, yz \rangle = \|z\|^2 \langle x, y \rangle$ for all $x, y, z \in \mathbb{O}$. Also $\langle u \times v, w \rangle = \langle u, v \times w \rangle$ for all $u, v, w \in \mathrm{Im}(\mathbb{O})$ (since $\langle u \times v, w \rangle = \mathrm{Re}(\overline{uv}\,w)$ is totally antisymmetric by alternativity).
3. **3D associative subalgebras:** For any linearly independent $u, v \in \mathrm{Im}(\mathbb{O})$, the $3$-dimensional subspace $H = \mathrm{span}_{\mathbb{R}}\{u, v, u \times v\}$ is closed under $\times$ and isometric as a cross-product algebra to $(\mathbb{R}^3, \times)$. Indeed, choosing an orthonormal basis $\hat e_1, \hat e_2$ of $\mathrm{span}\{u, v\}$ and setting $\hat e_3 = \hat e_1 \times \hat e_2 = \hat e_1 \hat e_2$, we have $\|\hat e_3\| = 1$, $\hat e_3 \perp \hat e_1, \hat e_2$, and by alternativity:
   $$\hat e_2 \times \hat e_3 = \hat e_2(\hat e_1 \hat e_2) = -(\hat e_1 \hat e_2)\hat e_2 = -\hat e_1 \hat e_2^2 = \hat e_1, \qquad \hat e_3 \times \hat e_1 = (\hat e_1 \hat e_2)\hat e_1 = -\hat e_1(\hat e_1 \hat e_2) = -\hat e_1^2 \hat e_2 = \hat e_2.$$
   (Here anticommutativity of orthogonal imaginary octonions gives $\hat e_2(\hat e_1 \hat e_2) = -(\hat e_1 \hat e_2)\hat e_2$ because $\hat e_1 \hat e_2 = \hat e_3 \perp \hat e_2$.) Consequently, for any orthogonal nonzero $\vec e_1, \vec e_2 \in \mathbb{F}^7$ and $\vec e_3 := \vec e_1 \times \vec e_2$, we have the **positive cyclic** relations
   $$\vec e_1 \times \vec e_2 = \vec e_3, \qquad \vec e_2 \times \vec e_3 = \|\vec e_2\|^2 \vec e_1, \qquad \vec e_3 \times \vec e_1 = \|\vec e_1\|^2 \vec e_2,$$
   so $\mathrm{span}_{\mathbb{F}}\{\vec e_1, \vec e_2, \vec e_3\}$ is closed under $\times$ and carries the standard projective cross product of $\mathbb{P}^2(\mathbb{F})$.
4. **Transitivity of $G_2$:** The automorphism group $G_2 = \mathrm{Aut}(\mathbb{O}) \subset \mathrm{SO}(7)$ preserves $\times$ and acts transitively on the unit sphere $S^6 \subset \mathbb{R}^7$.

**Decision problems (mirroring Section 2, Definition 5, p. 87 of the source paper, where the 3D problems carry an `X` prefix: `XNONTRIV`, `XUVEC`, `XNONEQUIV`, `XSAT`).** For a subfield $\mathbb{F} \subseteq \mathbb{R}$, terms $t(V_1, \dots, V_n)$ are built solely from variables and the binary symbol $\times$. Over $\mathbb{P}^6(\mathbb{F}) = \{\mathbb{F}\vec v : \vec 0 \neq \vec v \in \mathbb{F}^7\}$, define $(\mathbb{F}\vec u) \times (\mathbb{F}\vec v) = \mathbb{F}(\vec u \times \vec v)$ when $\mathbb{F}\vec u \neq \mathbb{F}\vec v$, and undefined otherwise; a term is projectively defined if every subterm is defined.
- $\mathrm{XSAT}^0_{\mathbb{F}^7}$: given $\langle t(V_1, \dots, V_n) \rangle$, does there exist $\vec v_1, \dots, \vec v_n \in \mathbb{F}^7$ with $t(\vec v_1, \dots, \vec v_n) = \vec v_1 \neq \vec 0$?
- $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$: given $\langle t(V_1, \dots, V_n) \rangle$, does there exist $\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n \in \mathbb{P}^6(\mathbb{F})$ with $t(\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n) = \mathbb{F}\vec v_1$ (defined)?
- $\mathrm{NONTRIV}^0_{\mathbb{F}^7}$: $\exists \vec v_1, \dots, \vec v_n \in \mathbb{F}^7.\ t(\vec v_1, \dots, \vec v_n) \neq \vec 0$.
- $\mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{F})}$: $\exists \mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n \in \mathbb{P}^6(\mathbb{F}).\ t(\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n)$ defined.
- $\mathrm{UNITVEC}^0_{\mathbb{R}^7}$: $\exists \vec v_1, \dots, \vec v_n \in \mathbb{R}^7.\ t(\vec v_1, \dots, \vec v_n) = e_7$ (or any fixed unit vector).
- $\mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{F})}$: given $\langle s, t \rangle$, $\exists \mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n \in \mathbb{P}^6(\mathbb{F}).\ s \neq t$ with both sides defined.
- The real variants $\mathrm{XSAT}_{\mathbb{R}^7}$ and $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ allow pre-assigned constants $\vec w_1, \dots, \vec w_k \in \mathbb{R}^7$ (resp. $\mathbb{R}\vec w_1, \dots, \mathbb{R}\vec w_k \in \mathbb{P}^6(\mathbb{R})$), still requiring the **first variable** $V_1$ on the right-hand side.

Recall that $\mathrm{FEAS}^0_{\mathbb{F}}$ (satisfiability of a system of multivariate polynomials with coefficients in $\{0, \pm 1\}$ — or binary integers — over $\mathbb{F}$) is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-complete under polynomial-time Turing many-one reductions, and $\mathrm{FEAS}_{\mathbb{R}}$ (with real constants) is $\mathrm{NP}_{\mathbb{R}}$-complete under polynomial-time BSS many-one reductions with constants.

---

## 2. Membership

For $\mathrm{XSAT}^0_{\mathbb{F}^7}$, a constant-free nondeterministic BSS machine over $\mathbb{F}$ guesses $\vec v_1, \dots, \vec v_n \in \mathbb{F}^7$, evaluates $t$ in $O(|t|)$ arithmetic operations using the $\{0, \pm 1\}$ Fano-plane formula, and accepts iff $t(\vec v) = \vec v_1$ and $\vec v_1 \neq \vec 0$. For $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$, it guesses nonzero $\vec v_1, \dots, \vec v_n \in \mathbb{F}^7$, checks every intermediate subterm evaluates to a nonzero vector, and accepts iff $t(\vec v) \times \vec v_1 = \vec 0 \land t(\vec v) \neq \vec 0 \land \vec v_1 \neq \vec 0$ (which holds iff $\mathbb{F}t(\vec v) = \mathbb{F}\vec v_1$). Thus $\mathrm{XSAT}^0_{\mathbb{F}^7}, \mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})} \in \mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$. With real constants, the same machines show $\mathrm{XSAT}_{\mathbb{R}^7}, \mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})} \in \mathrm{NP}_{\mathbb{R}}$.

---

## 3. Constant-Free $G_2$-Frame and Projection onto a 3D Associative Subalgebra

Given three projective variables $A, B, C \in \mathbb{P}^6(\mathbb{F})$, define the constant-free cross-product terms:
\begin{align*}
E_1 &:= A, &
E_2 &:= (A \times B) \times A, &
E_3 &:= E_1 \times E_2, \\
T_1 &:= (C \times E_1) \times E_1, &
T_2 &:= (T_1 \times E_2) \times E_2, &
E_4 &:= (T_2 \times E_3) \times E_3, \\
E_5 &:= E_1 \times E_4, &
E_6 &:= E_2 \times E_4, &
E_7 &:= E_3 \times E_4.
\end{align*}

**Lemma 1 (Orthogonal $G_2$-frame).** The terms $E_1, \dots, E_7$ are simultaneously projectively defined precisely when $A$ and $B$ are linearly independent and $C \notin H := \mathrm{span}_{\mathbb{F}}\{E_1, E_2, E_3\}$. Whenever they are defined, $E_1, \dots, E_7$ are pairwise orthogonal in $\mathbb{R}^7$, $H$ is a 3D associative cross-product subalgebra satisfying $\mathbb{F}(\vec e_1 \times \vec e_2) = \mathbb{F}\vec e_3$, $\mathbb{F}(\vec e_2 \times \vec e_3) = \mathbb{F}\vec e_1$, $\mathbb{F}(\vec e_3 \times \vec e_1) = \mathbb{F}\vec e_2$ with positive cyclic signs for any $\vec e_k \in E_k \setminus \{0\}$ (oriented so $\vec e_3 = \vec e_1 \times \vec e_2$), and $E_4, E_5, E_6, E_7$ form an orthogonal basis of $H^\perp$.

*Proof.* Represent each $E_k$ by a nonzero vector $\vec e_k \in \mathbb{F}^7$ (and $A, B, C$ by $\vec a, \vec b, \vec c$).
- $E_2 = (\vec a \times \vec b) \times \vec a$ is defined iff $\vec a, \vec b$ are independent, in which case by Property (1) we have $\vec e_2 \perp \vec e_1 = \vec a$ and $\vec e_2 \neq \vec 0$.
- Then $E_3 = E_1 \times E_2$ is automatically defined and orthogonal to both $\vec e_1$ and $\vec e_2$. By Property (3), $H = \mathrm{span}_{\mathbb{F}}\{\vec e_1, \vec e_2, \vec e_3\}$ is closed under $\times$ with positive cyclic relations $\vec e_1 \times \vec e_2 = \vec e_3$, $\vec e_2 \times \vec e_3 = \|\vec e_2\|^2 \vec e_1$, and $\vec e_3 \times \vec e_1 = \|\vec e_1\|^2 \vec e_2$.
- By Property (1), applying $w \mapsto (w \times \vec e_k) \times \vec e_k$ successively for $k = 1, 2, 3$ kills the $\vec e_1, \vec e_2, \vec e_3$ components of $\vec c$ and scales its $H^\perp$-component by $(-\|\vec e_1\|^2)(-\|\vec e_2\|^2)(-\|\vec e_3\|^2) \neq 0$. Thus $E_4$ is defined (and $\vec e_4 \in H^\perp \setminus \{\vec 0\}$) iff $\vec c \notin H$. (Notice that if $T_1$ or $T_2$ vanished, then $\vec c \in \mathrm{span}\{\vec e_1\}$ or $\vec c \in \mathrm{span}\{\vec e_1, \vec e_2\} \subset H$, so $E_4$ is defined iff $\vec c \notin H$.)
- Since $\vec e_4 \in H^\perp \setminus \{\vec 0\}$, it is orthogonal to $\vec e_1, \vec e_2, \vec e_3$, so $E_5, E_6, E_7$ are all defined, with $\vec e_{4+i} = \vec e_i \times \vec e_4 = \vec e_i \vec e_4$ ($i = 1, 2, 3$). In $\mathbb{O}$, the four vectors $1, \vec e_1, \vec e_2, \vec e_3$ are pairwise orthogonal; by Property (2), right multiplication by $\vec e_4$ satisfies $\langle x \vec e_4, y \vec e_4 \rangle = \|\vec e_4\|^2 \langle x, y \rangle$, so $\vec e_4 = 1 \cdot \vec e_4, \vec e_5, \vec e_6, \vec e_7$ are pairwise orthogonal nonzero vectors. Moreover, for all $i, j \in \{1, 2, 3\}$, Property (2) gives $\langle \vec e_i \times \vec e_4, \vec e_j \rangle = \langle \vec e_4, \vec e_j \times \vec e_i \rangle = 0$ because $\vec e_j \times \vec e_i \in H$ and $\vec e_4 \in H^\perp$. Hence $E_4, E_5, E_6, E_7$ form an orthogonal basis of the $4$-dimensional space $H^\perp$. $\square$

For any projective term or variable $W$, define the **projection term onto $H$**:
$$p_k(W) := (W \times E_k) \times E_k \quad (k = 4, 5, 6, 7), \qquad \Pi_H(W) := p_7\bigl(p_6\bigl(p_5\bigl(p_4(W)\bigr)\bigr)\bigr).$$

**Lemma 2 (Projection onto $H$).** Assume $E_1, \dots, E_7$ are defined as in Lemma 1.
1. Whenever $\Pi_H(W)$ is projectively defined for $W = \mathbb{F}\vec w$, we have $\Pi_H(W) \in \mathbb{P}(H) := \{\mathbb{F}\vec h : \vec 0 \neq \vec h \in H\}$.
2. Conversely, for every nonzero $\vec h \in H$, $\Pi_H(\mathbb{F}\vec h)$ is projectively defined and equals $\mathbb{F}\vec h$.

*Proof.* Write $\vec w = \vec w_\parallel + \sum_{k=4}^7 \alpha_k \vec e_k$ with $\vec w_\parallel \in H$. By Property (1) and pairwise orthogonality of $\vec e_4, \vec e_5, \vec e_6, \vec e_7$, applying $p_4, p_5, p_6, p_7$ sequentially annihilates $\alpha_4, \alpha_5, \alpha_6, \alpha_7$ and multiplies $\vec w_\parallel$ by $(-1)^4 \prod_{k=4}^7 \|\vec e_k\|^2 > 0$. Thus the final vector is a positive scalar multiple of $\vec w_\parallel$, which lies in $H$ (and is nonzero iff $\vec w_\parallel \neq \vec 0$). If $\vec w = \vec h \in H \setminus \{\vec 0\}$, then $\alpha_4 = \alpha_5 = \alpha_6 = \alpha_7 = 0$, so every intermediate vector is a nonzero scalar multiple of $\vec h$, making all subterms defined and yielding $\Pi_H(\mathbb{F}\vec h) = \mathbb{F}\vec h$. $\square$

---

## 4. Hardness of $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$ and $\mathrm{XSAT}^0_{\mathbb{R}^7}$

### Remark on unequal-norm von Staudt arithmetic
In Section 3.1 of the source paper, Lemma 8(a)–(f) (p. 89) is stated for an orthogonal basis $\vec v_1, \vec v_2, \vec v_3$ of $\mathbb{F}^3$ satisfying $V_1 \times V_2 = V_3$, $V_2 \times V_3 = V_1$, $V_3 \times V_1 = V_2$ projectively, with $V_j = \mathbb{F}\vec v_j$ and $V_{ij} = \mathbb{F}(\vec v_i - \vec v_j)$. Notice that **no equal-norm or unit-norm condition is needed**: every identity in Lemma 8(a)–(f) follows purely from linear combinations, orthogonality, and projective intersection of $2$-planes (Fact 7, p. 88), so it holds over every subfield $\mathbb{F} \subseteq \mathbb{R}$ for any right-handed orthogonal basis $\vec v_1, \vec v_2, \vec v_3$ of $H$ with arbitrary nonzero lengths $\|\vec v_1\|, \|\vec v_2\|, \|\vec v_3\|$. Likewise, Observation 9(a)–(c) (Section 3.1, Eq. (4), pp. 90–91) holds verbatim inside any 3D cross-product algebra $\mathbb{P}(H) \cong \mathbb{P}^2(\mathbb{F})$: for any $A', B', C' \in \mathbb{P}(H)$, defining
$$V_{12} := B', \quad V_2 := (A' \times B') \times A', \quad V_{23} := C' \times A', \quad V_1 := V_2 \times V_{23}, \quad V_3 := \bigl(V_{23} \times (B' \times V_2)\bigr) \times B',$$
whenever all five terms are defined we have $V_1 = A'$ and there exists a right-handed orthogonal basis $\vec v_1, \vec v_2, \vec v_3$ of $H$ with $V_j = \mathbb{F}\vec v_j$, $V_{12} = \mathbb{F}(\vec v_1 - \vec v_2)$, and $V_{23} = \mathbb{F}(\vec v_2 - \vec v_3)$. (Note a minor cross-reference typo on p. 90 of *EPTCS* **128**, which cites `Lemma 8g)` for the projection $\imath(W)$ actually given in item `f)` on p. 89.)

### Theorem 1 ($\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-completeness of $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$)
For every subfield $\mathbb{F} \subseteq \mathbb{R}$, $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-complete.

*Proof.* Membership was shown in Section 2. For hardness, reduce from $\mathrm{FEAS}^0_{\mathbb{F}}$. Given a system of polynomial equations $f_1 = 0, \dots, f_s = 0$ over $\mathbb{F}$ (with integer coefficients in $\{0, \pm 1\}$, or in binary):
1. Using Tseitin-style auxiliary variables for intermediate subexpressions (and, if coefficients $c \in \mathbb{Z}$ are encoded in binary, double-and-add introducing $O(\log |c|)$ auxiliary variables per coefficient), replace the system in polynomial time by an equisatisfiable system of $m$ equations $p_1(X_1, \dots, X_n) = 0, \dots, p_m(X_1, \dots, X_n) = 0$, each of degree $\le 2$ with coefficients in $\{0, \pm 1\}$ and $O(1)$ monomials.
2. Since $\mathbb{F} \subseteq \mathbb{R}$, the system is satisfiable over $\mathbb{F}$ iff the single polynomial
   $$p(X_1, \dots, X_n) := \sum_{j=1}^m p_j(X_1, \dots, X_n)^2$$
   has a root in $\mathbb{F}^n$. Arrange the sum $\sum_{j=1}^m$ as a balanced binary addition tree of depth $\lceil \log_2 m \rceil$ (and each $p_j^2$ as a single multiplication).
3. Introduce five fresh variables $A, B, C, D, F$ (with $A$ placed first). Construct the constant-free terms $E_1, \dots, E_7$ from $(A, B, C)$ and $\Pi_H(\cdot)$ from Lemma 2, and apply Observation 9 (pp. 90–91) to $\bigl(E_1, \Pi_H(D), \Pi_H(F)\bigr)$ to obtain constant-free terms $\bar V = (V_1, V_2, V_3, V_{12}, V_{23})$.
4. Using the von Staudt ring-operation terms $\ominus(R, S; \bar V)$, $\otimes(R, S; \bar V)$ from Lemma 8(a)–(e) (p. 89; with $r + s = r - (0 - s)$, $0$ encoded as $V_1$, $1$ encoded as $V_{12}$, $-1$ as $0 - 1$), translate $p$ to $t_p(Y_1, \dots, Y_n; \bar V)$, and output the single constant-free equation
   $$t^{(7)}_p(A, B, C, D, F, X_1, \dots, X_n) := t_p\bigl(\imath(\Pi_H(X_1)), \dots, \imath(\Pi_H(X_n)); \bar V\bigr) = A,$$
   where $\imath(W) = (W \times V_3) \times \bigl(((W \times V_3) \times V_3) \times V_2\bigr)$ is from Lemma 8(f) (p. 89).

**Correctness.**
- *(Soundness)* Suppose $t^{(7)}_p = A$ holds for some assignment in $\mathbb{P}^6(\mathbb{F})$. Every subterm is defined: by Lemma 1, $E_1, \dots, E_7$ form an orthogonal $G_2$-frame and $H = \mathrm{span}_{\mathbb{F}}\{E_1, E_2, E_3\}$ is a 3D associative cross-product subalgebra; by Lemma 2(1), $E_1, \Pi_H(D), \Pi_H(F)$ and all $\Pi_H(X_j)$ lie in $\mathbb{P}(H)$; by Observation 9(c) (pp. 90–91) applied inside $H$, $V_1 = E_1 = A$ and $\bar V$ arises from a right-handed orthogonal basis $\vec v_1, \vec v_2, \vec v_3$ of $H$; by Lemma 8(f) (p. 89), each $\imath(\Pi_H(X_j))$ equals $\Theta_{\bar V}(r_j) = \mathbb{F}(\vec v_1 - r_j \vec v_2)$ for a unique $r_j \in \mathbb{F}$; and by Eq. (2) (p. 89) of the source paper,
  $$\Theta_{\bar V}\bigl(p(r_1, \dots, r_n)\bigr) = t_p\bigl(\Theta_{\bar V}(r_1), \dots, \Theta_{\bar V}(r_n); \bar V\bigr) = A = V_1 = \Theta_{\bar V}(0).$$
  Because $\Theta_{\bar V}$ is injective, $p(r_1, \dots, r_n) = 0$, hence $p_j(r_1, \dots, r_n) = 0$ for all $j = 1, \dots, m$.
- *(Completeness)* Conversely, if $p(r_1, \dots, r_n) = 0$ for some $(r_1, \dots, r_n) \in \mathbb{F}^n$, set
  $$A = \mathbb{F}e_1,\quad B = \mathbb{F}e_2,\quad C = \mathbb{F}e_4,\quad D = \mathbb{F}(e_2 - e_1),\quad F = \mathbb{F}(e_2 + e_3),\quad X_j = \mathbb{F}(e_1 - r_j e_2).$$
  Then $E_k = \mathbb{F}e_k$ for all $k = 1, \dots, 7$ and $H = \mathrm{span}_{\mathbb{F}}\{e_1, e_2, e_3\}$. By Lemma 2(2), $\Pi_H$ fixes $D, F, X_1, \dots, X_n$. By Observation 9(b) (p. 90), $\bar V = (\mathbb{F}e_1, \mathbb{F}e_2, \mathbb{F}e_3, \mathbb{F}(e_1 - e_2), \mathbb{F}(e_2 - e_3))$. By Lemma 8(f) (p. 89), $\imath(X_j) = X_j = \Theta_{\bar V}(r_j)$. Hence all subterms are defined and $t^{(7)}_p = \Theta_{\bar V}(p(r_1, \dots, r_n)) = \Theta_{\bar V}(0) = \mathbb{F}e_1 = A$.

**Polynomial size.** In Lemma 8(a) and (d) (p. 89), each of the two operands $R$ and $S$ appears exactly **once** (and $\bar V$ appears a constant number of times); in `add(R, S) = sub(R, sub(V_1, S))`, $R$ and $S$ again each appear exactly once. Substituting the constant-size terms $V_i(A, B, C, D, F)$ and $\Pi_H(X_j)$ into the tree for $p$ therefore multiplies tree size by only a constant factor: since each $p_j^2$ has constant size and the balanced binary sum tree has $m - 1$ internal $+$ nodes, the resulting cross-product term $t^{(7)}_p$ has tree size $O(m)$, strictly polynomial in the input bit-length. $\square$

### Theorem 2 (Affine case: $\mathrm{XSAT}^0_{\mathbb{R}^7}$ and cube-root-closed subfields)
For every subfield $\mathbb{F} \subseteq \mathbb{R}$ closed under real cube roots (in particular, $\mathbb{F} = \mathbb{R}$), $\mathrm{XSAT}^0_{\mathbb{F}^7}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{F}})$-complete.

*Proof.* Membership was shown in Section 2. Reduce $\mathrm{XSAT}^0_{\mathbb{P}^6(\mathbb{F})}$ to $\mathrm{XSAT}^0_{\mathbb{F}^7}$ by introducing one fresh variable $W$ and wrapping the root term $s(V_1, \dots, V_n)$ as
$$s'(V_1, \dots, V_n, W) := \Bigl(\bigl(W \times (s \times W)\bigr) \times s\Bigr) \times \bigl(s \times (s \times W)\bigr) = V_1.$$
This multiplies the term tree size by $4$ (since $s$ appears four times at the root). Let $\vec s, \vec W \in \mathbb{F}^7$ be arbitrary. If $\vec s = \vec 0$ or $\vec s \parallel \vec W$, then $\vec s \times \vec W = \vec 0$ and $\vec s' = \vec 0$. Otherwise, by Property (3), $\vec s$ and $\vec W$ lie in a 3D associative subalgebra $H' \cong \mathbb{R}^3$. Write $\vec s = \sigma \hat e_1$ ($\sigma > 0$) and $\vec W = \alpha \hat e_1 + \beta \hat e_2$ ($\beta > 0$) in an orthonormal basis $\hat e_1, \hat e_2, \hat e_3 = \hat e_1 \times \hat e_2$ of $H'$. Then:
- $\vec s \times \vec W = \sigma \beta \hat e_3$ (so $\|\vec s \times \vec W\|^2 = \sigma^2 \beta^2$);
- $\vec W \times (\vec s \times \vec W) = \sigma \beta (\beta \hat e_1 - \alpha \hat e_2)$;
- $\bigl(\vec W \times (\vec s \times \vec W)\bigr) \times \vec s = \sigma^2 \alpha \beta \hat e_3$;
- $\vec s \times (\vec s \times \vec W) = -\sigma^2 \beta \hat e_2$;
- $\vec s' = (\sigma^2 \alpha \beta \hat e_3) \times (-\sigma^2 \beta \hat e_2) = \sigma^4 \alpha \beta^2 \hat e_1 = (\sigma \alpha)(\sigma^2 \beta^2)\,\vec s = (\vec s \cdot \vec W)\,\|\vec s \times \vec W\|^2\,\vec s$.

*(Soundness)* If $s'(\vec v, \vec W) = \vec v_1 \neq \vec 0$ over $\mathbb{F}^7$, then $\vec s' \neq \vec 0$, so no subterm of $s$ vanishes (making $s(\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n)$ projectively defined) and $\vec s$ is a nonzero scalar multiple of $\vec v_1$, i.e., $s(\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n) = \mathbb{F}\vec v_1$.

*(Completeness)* If $s(\mathbb{F}\vec v_1, \dots, \mathbb{F}\vec v_n) = \mathbb{F}\vec v_1$, then $\vec s = s(\vec v_1, \dots, \vec v_n) = \mu \vec v_1$ for some $\mu \in \mathbb{F} \setminus \{0\}$. Pick any nonzero $\vec u \in \mathbb{F}^7$ orthogonal to $\vec v_1$ (for instance, from $\vec v_1 = (a_1, \dots, a_7)$ with $a_i \neq 0$ and any $j \neq i$, take $a_j e_i - a_i e_j \in \mathbb{F}^7 \setminus \{\vec 0\}$). Set $\vec W := \omega (\vec v_1 + \vec u) \in \mathbb{F}^7$. Then $\vec s \cdot \vec W = \mu \omega \|\vec v_1\|^2$ and $\|\vec s \times \vec W\|^2 = \mu^2 \omega^2 \|\vec v_1\|^2 \|\vec u\|^2$, so
$$\vec s' = \bigl(\mu \omega \|\vec v_1\|^2\bigr)\bigl(\mu^2 \omega^2 \|\vec v_1\|^2 \|\vec u\|^2\bigr)(\mu \vec v_1) = \omega^3 \mu^4 \|\vec v_1\|^4 \|\vec u\|^2\,\vec v_1.$$
Choosing the unique real cube root $\omega := \bigl(\mu^4 \|\vec v_1\|^4 \|\vec u\|^2\bigr)^{-1/3} \in \mathbb{F}$ (requiring no $\sqrt{2}$!) yields $s'(\vec v, \vec W) = \vec v_1 \neq \vec 0$. $\square$

---

## 5. Real Variants with Constants ($\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ and $\mathrm{XSAT}_{\mathbb{R}^7}$)

### Theorem 3 ($\mathrm{NP}_{\mathbb{R}}$-completeness of $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ and $\mathrm{XSAT}_{\mathbb{R}^7}$)
Both $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$ and $\mathrm{XSAT}_{\mathbb{R}^7}$ are $\mathrm{NP}_{\mathbb{R}}$-complete (under polynomial-time BSS many-one reductions with real constants).

*Proof.* Membership was shown in Section 2. For hardness, reduce from $\mathrm{FEAS}_{\mathbb{R}}$. Given a system of polynomials over $\mathbb{R}$ with real constants $c_1, \dots, c_k \in \mathbb{R}$, apply Tseitin reduction as in Theorem 1 to obtain $p(X_2, \dots, X_n) = \sum_{j=1}^m p_j(X_2, \dots, X_n)^2$ (using fresh indices $X_2, \dots, X_n$ so $X_1$ is free), arranged as a balanced binary addition tree.

Fix the standard orthogonal basis $\bar V_0 = (\mathbb{R}e_1, \mathbb{R}e_2, \mathbb{R}e_3, \mathbb{R}(e_1 - e_2), \mathbb{R}(e_2 - e_3))$ of $H_0 = \mathrm{span}_{\mathbb{R}}\{e_1, e_2, e_3\}$, the orthogonal basis $(\mathbb{R}e_4, \mathbb{R}e_5, \mathbb{R}e_6, \mathbb{R}e_7)$ of $H_0^\perp$ (defining $\Pi_{H_0}$ as in Section 3), and the projective constants $\Theta_{\bar V_0}(c_\ell) = \mathbb{R}(e_1 - c_\ell e_2)$ ($\ell = 1, \dots, k$). Define
$$p_{\mathrm{new}}(X_1, X_2, \dots, X_n) := p(X_2, \dots, X_n)^2 + X_1^2 + X_1$$
and output the projective equation (with variable $X_1$ on the right-hand side, matching Definition 5(f), p. 87):
$$t_{p_{\mathrm{new}}}\bigl(\imath(\Pi_{H_0}(X_1)), \dots, \imath(\Pi_{H_0}(X_n)); \bar V_0, \Theta_{\bar V_0}(c_1), \dots, \Theta_{\bar V_0}(c_k)\bigr) = X_1.$$
- *(Soundness)* Whenever the equation holds over $\mathbb{P}^6(\mathbb{R})$, all subterms are defined, so by Lemma 2(1) and Lemma 8(f) (p. 89) each $\imath(\Pi_{H_0}(X_j)) = \Theta_{\bar V_0}(r_j)$ for a unique $r_j \in \mathbb{R}$. By Eq. (2) (p. 89), the left-hand side equals $\Theta_{\bar V_0}\bigl(p_{\mathrm{new}}(r_1, \dots, r_n)\bigr)$, so equality with $X_1$ forces $X_1 = \Theta_{\bar V_0}\bigl(p_{\mathrm{new}}(r_1, \dots, r_n)\bigr)$. Because $\Theta_{\bar V_0}(s) \in \mathbb{P}(\mathrm{span}\{e_1, e_2\})$, Lemma 2(2) and Lemma 8(f) (p. 89) give $\imath(\Pi_{H_0}(X_1)) = X_1$, hence $\Theta_{\bar V_0}(r_1) = \Theta_{\bar V_0}\bigl(p_{\mathrm{new}}(r_1, \dots, r_n)\bigr)$. By injectivity of $\Theta_{\bar V_0}$, $p(r_2, \dots, r_n)^2 + r_1^2 + r_1 = r_1$, i.e., $p(r_2, \dots, r_n)^2 + r_1^2 = 0$, forcing $p(r_2, \dots, r_n) = 0$ and $r_1 = 0$ (with $X_1 = \mathbb{R}e_1$).
- *(Completeness)* Given a real root $(r_2, \dots, r_n)$ of $p$, set $X_1 := \mathbb{R}e_1$ ($r_1 = 0$) and $X_j := \Theta_{\bar V_0}(r_j)$ ($j \ge 2$). Then every subterm is defined and the left-hand side evaluates to $\Theta_{\bar V_0}(0^2 + 0^2 + 0) = \mathbb{R}e_1 = X_1$.

For affine $\mathrm{XSAT}_{\mathbb{R}^7}$, wrap the same left-hand side with the cubic-scaling term $s'(t_{p_{\mathrm{new}}}, W) = X_1$ using one fresh variable $W \in \mathbb{R}^7$. Because $s'(\vec s, \vec W) = (\vec s \cdot \vec W)\,\|\vec s \times \vec W\|^2\,\vec s$ is a nonzero scalar multiple of $\vec s$ whenever nonzero, the equality $s' = \vec x_1 \neq \vec 0$ implies $\vec x_1 \in \mathrm{span}\{e_1, e_2\} \setminus \{\vec 0\}$ with $\mathbb{R}\vec x_1 = \Theta_{\bar V_0}(p_{\mathrm{new}}(r))$, yielding the exact same equation $p(r_2, \dots, r_n)^2 + r_1^2 = 0$; conversely, given a root of $p$, setting $\vec x_1 = e_1$ and choosing $\vec W$ as in Theorem 2 yields $s' = e_1 = \vec x_1 \neq \vec 0$. Both reductions run in polynomial time on a BSS machine with real constants (using the fixed constants $\bar V_0, e_4, \dots, e_7$ and computing $\Theta_{\bar V_0}(c_\ell) = e_1 - c_\ell e_2$ in $O(1)$ steps per constant). $\square$

---

## 6. Circuit-$\mathrm{PIT}$-Equivalent Problems in 7D

### Theorem 4
The discrete decision problems $\mathrm{NONTRIV}^0_{\mathbb{R}^7}$, $\mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})}$, $\mathrm{UNITVEC}^0_{\mathbb{R}^7}$, and $\mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})}$ lie between ring-term Polynomial Identity Testing and arithmetic-circuit Polynomial Identity Testing (both with constants $0, \pm 1$) under polynomial-time many-one reductions:
$$\text{ring-term-}\mathrm{PIT} \le_m^p \mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})} = \mathrm{NONTRIV}^0_{\mathbb{R}^7} = \mathrm{UNITVEC}^0_{\mathbb{R}^7} \equiv_m^p \mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})} \le_m^p \text{circuit-}\mathrm{PIT} \in \mathrm{RP}.$$
In particular, all four belong to $\mathrm{RP}$, and for cross-product circuits (DAGs sharing subexpressions) all four are polynomial-time equivalent to circuit-$\mathrm{PIT}$.

*Proof.*
- $\mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})} = \mathrm{NONTRIV}^0_{\mathbb{R}^7}$ as sets, because a term is projectively defined at $(\mathbb{R}\vec v_1, \dots, \mathbb{R}\vec v_n)$ iff it evaluates to a nonzero vector at $(\vec v_1, \dots, \vec v_n)$.
- $\mathrm{UNITVEC}^0_{\mathbb{R}^7} = \mathrm{NONTRIV}^0_{\mathbb{R}^7}$: if $t(\vec v_1, \dots, \vec v_n) = \vec w \neq \vec 0$, then $t$ cannot be a constant (every term has variables) and is multihomogeneous in each variable $V_j$ of some degree $d_j \ge 1$ (if $V_j$ occurs in $t$). Picking any occurring $V_j$ and rescaling $\vec v_j \mapsto \|\vec w\|^{-1/d_j} \vec v_j$ yields a vector $\vec w'$ of unit norm $\|\vec w'\| = 1$. By Property (4), there exists $g \in G_2$ with $g(\vec w') = e_7$, and since $g$ preserves $\times$, $t(g\vec v_1, \dots, g\vec v_n) = e_7$. The converse is immediate.
- $\mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})} \equiv_m^p \mathrm{NONTRIV}^0_{\mathbb{R}^7}$: for nonzero $\vec v_1, \dots, \vec v_n \in \mathbb{R}^7$, two defined values $s(\vec v), t(\vec v)$ satisfy $\mathbb{R}s(\vec v) \neq \mathbb{R}t(\vec v)$ iff $(s \times t)(\vec v) \neq \vec 0$, reducing $\mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})}$ to $\mathrm{NONTRIV}^0_{\mathbb{R}^7}$ via $(s, t) \mapsto s \times t$. Conversely, an instance $u$ of $\mathrm{NONTRIV}^0_{\mathbb{R}^7}$ is either a single variable (always nontrivial) or of the form $s \times t$, which is nontrivial iff $(s, t) \in \mathrm{NONEQUIV}^0_{\mathbb{P}^6(\mathbb{R})}$.
- $\mathrm{NONTRIV}^0_{\mathbb{R}^7} \le_m^p \text{circuit-}\mathrm{PIT}$: represent the $7$ coordinates of $t(V_1, \dots, V_n)$ as a $7$-output arithmetic circuit (sharing subexpressions of $r$ and $s$ at each node $r \times s$ so size stays $O(|t|)$ rather than blowing up as $6^{\mathrm{depth}(t)}$) in $7n$ scalar variables with constants $\{0, \pm 1\}$. Output the circuit $P := p_1^2 + \cdots + p_7^2$ (size $O(|t|)$, formal degree $\le 2^{|t|}$). Over $\mathbb{R}$, $t(\vec v) \neq \vec 0$ iff $P(\vec v) > 0$, so $t$ is nontrivial iff $P \not\equiv 0$. Circuit-$\mathrm{PIT}$ lies in $\mathrm{RP}$ via the Schwartz–Zippel lemma evaluated modulo a random $O(|t|)$-bit prime. (Note the same reduction applies when $t$ is already a cross-product circuit.)
- $\text{ring-term-}\mathrm{PIT} \le_m^p \mathrm{NONTRIV}^0_{\mathbb{P}^6(\mathbb{R})}$: given any ring term $p(X_1, \dots, X_n)$ with constants $\{0, \pm 1\}$ (as in Remark 1, p. 86 of the source paper), construct $t^{(7)}_p$ as in Theorem 1 (without Tseitin squaring) and output $t^{(7)}_p \times A$. Because each operand $R, S$ appears exactly once in Lemma 8(a) and (d) (p. 89), $t^{(7)}_p \times A$ has tree size $O(|p|)$. By Lemmas 1–2, Observation 9(b)–(c) (pp. 90–91), and Lemma 8(f) (p. 89), $t^{(7)}_p \times A$ is projectively defined at some assignment iff there exists $\vec r \in \mathbb{R}^n$ with $\Theta_{\bar V}(p(\vec r)) \neq \Theta_{\bar V}(0) = A$, i.e., iff $p(\vec r) \neq 0$, iff $p \not\equiv 0$. (For an arbitrary arithmetic circuit $C$, sharing subexpressions of $\bar V, \Pi_H$, and internal gate subcircuits in $t^{(7)}_C \times A$ yields a cross-product circuit of size $O(|C|)$ that is defined iff $C \not\equiv 0$.) $\square$

---

## 7. What Is Not Established

- For $\mathbb{F} = \mathbb{Q}$, Theorem 1 shows that $\mathrm{XSAT}^0_{\mathbb{Q}\mathrm{P}^6}$ is $\mathrm{BP}(\mathrm{NP}^0_{\mathbb{Q}})$-complete, so its decidability is open (extending Poonen's rational-projective-plane remark in Section 4, p. 91, citing `[Poon09]` on p. 92, for $\mathbb{P}^2(\mathbb{Q})$).
- Affine $\mathrm{XSAT}^0_{\mathbb{Q}^7}$ is not covered by Theorem 2, because $\mathbb{Q}$ is not closed under real cube roots.
- One forward-citing paper on an unrelated PDE topic (Koswara–Pogudin–Selivanova–Ziegler, *J. Complexity* 2023, `doi:10.1016/j.jco.2022.101727`) was not consulted in full due to paywall restrictions.
- This proof has not been formalized in Lean 4 or externally peer-reviewed. A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `b3d2550a`, `551` lines, `19703` B, `4913` AST nodes, `2` exact `//` ops at line `125`, `RC=0`) independently checks finite 7D cross-product and octonionic algebra assertions.
