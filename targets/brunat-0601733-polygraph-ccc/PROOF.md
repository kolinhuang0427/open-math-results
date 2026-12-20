# Disproof of Brunat–Montes `Conjecture 1` (`\label{ccc}`) and `Conjecture 14` (`\label{cd}`)

**Result:** **FALSE** (unconditional explicit counterexample of partial degree $d = 3$ and component order $|V(H)| = 8$, with coefficients in $\mathbb{Z}[i, \sqrt{3}]$ and verified purely in exact integer arithmetic over $\mathbb{Z}[i, \sqrt{3}]$).

- Refutes **Conjecture 1** (`\label{ccc}`) of Brunat–Montes, `arXiv:math/0601733v1` (`p025-brunatA.tex` L342–347; *Proc. ISSAC-2004*, pp. 50–57, `doi:10.1145/1005285.1005295`).
- Simultaneously refutes **Conjecture 14** (`\label{cd}`) of Brunat–Montes, `arXiv:math/0601731v2` (`opdrevisedA.tex` L890–895; *Discrete Math.* **306**(4):401–412, 2006, `doi:10.1016/j.disc.2006.01.001`).

---

## 1. Explicit Counterexample

Define the symmetric polynomials $\Phi_1, \Phi_2, \Phi \in \mathbb{Z}[i, \sqrt{3}][x, y] \subset \mathbb{C}[x, y]$ by
$$\Phi_1(x, y) = x + y,$$
$$\Phi_2(x, y) = 19 x^2 y^2 + (7\sqrt{3} - 9i)(x^2 y + x y^2 - x - y) - (4 + i\sqrt{3})(x^2 + y^2) + (18 + 14i\sqrt{3})xy + 19,$$
$$\Phi(x, y) = \Phi_1(x, y)\,\Phi_2(x, y).$$

Write $\Phi_2(x, y) = A_2(x) y^2 + B_2(x) y + C_2(x)$, where
$$\begin{aligned}
A_2(x) &= 19 x^2 + (7\sqrt{3} - 9i) x - (4 + i\sqrt{3}),\\
B_2(x) &= (7\sqrt{3} - 9i) x^2 + (18 + 14i\sqrt{3}) x - (7\sqrt{3} - 9i),\\
C_2(x) &= -(4 + i\sqrt{3}) x^2 - (7\sqrt{3} - 9i) x + 19.
\end{aligned}$$

Define the $8$-element subset $V = \{v_0, v_1, \dots, v_7\} \subset \mathbb{Z}[i, \sqrt{3}] \subset \mathbb{C}$ by
$$\begin{aligned}
v_0 &= 1, & v_1 &= -1, & v_2 &= i, & v_3 &= -i,\\
v_4 &= 2 + \sqrt{3}, & v_5 &= -2 - \sqrt{3}, & v_6 &= 2 - \sqrt{3}, & v_7 &= -2 + \sqrt{3}.
\end{aligned}$$
Let $H$ be the simple $3$-regular graph on $V$ given by the union of the perfect matching
$$M = \bigl\{\{v_0, v_1\},\ \{v_2, v_3\},\ \{v_4, v_5\},\ \{v_6, v_7\}\bigr\}$$
and the Hamiltonian $8$-cycle
$$C_8 = (v_0,\, v_3,\, v_1,\, v_4,\, v_6,\, v_2,\, v_5,\, v_7,\, v_0).$$
Explicitly, $E(H)$ consists of the $12$ edges
$$\begin{array}{c}
\{v_0, v_1\},\ \{v_2, v_3\},\ \{v_4, v_5\},\ \{v_6, v_7\},\\
\{v_0, v_3\},\ \{v_3, v_1\},\ \{v_1, v_4\},\ \{v_4, v_6\},\ \{v_6, v_2\},\ \{v_2, v_5\},\ \{v_5, v_7\},\ \{v_7, v_0\}.
\end{array}$$
Its corresponding symmetric digraph $H^{\leftrightarrow}$ has the same vertex set $V$ and the $24$ arcs $\{(u, v), (v, u) : \{u, v\} \in E(H)\}$.

*(Note: $M$ and $C_8$ are edge-disjoint, $H$ is simple, connected via the spanning cycle $C_8$, and $3$-regular. Moreover, $H$ is **not vertex-transitive**: $v_0$ has neighborhood $\{v_1, v_3, v_7\}$ containing the edge $\{v_1, v_3\}$, so $v_0$ lies in the triangle $\{v_0, v_1, v_3\}$; whereas $v_4$ has neighborhood $\{v_5, v_1, v_6\}$ containing **no** edges of $H$, so $v_4$ lies in zero triangles.)*

---

## 2. Proof That $\Phi$ Is a Standard Symmetric Polynomial of Partial Degree $3$

We check every condition in `opdrevisedA.tex` L239–243 (`math/0601731v2`):

1. **Symmetry and partial degree $d = 3$.** Both $\Phi_1(x, y)$ and $\Phi_2(x, y)$ are symmetric in $(x, y)$, so $\Phi(x, y) = \Phi(y, x)$. Writing $\Phi(x, y) = \sum_{j=0}^3 a_j(x) y^j$, the leading coefficient is $a_3(x) = A_2(x)$, which is nonzero (coefficient of $x^2$ is $19$). Hence $\deg_y \Phi = \deg_x \Phi = 3$, and in particular $\Phi$ is non-constant.

2. **$A(x) B(y)$ is constant (no universal vertices).** By Gauss's lemma, since $\Phi_1(x, y) = y + x$ is monic (hence primitive) in $y$, we have $A(x) = \gcd(a_0, a_1, a_2, a_3) = \gcd(A_2, B_2, C_2)$ in $\mathbb{C}[x]$. Define $U_1, V_1 \in \mathbb{Z}[i, \sqrt{3}][x]$ by
   $$\begin{aligned}
   U_1(x) &= (-438 + 138 i\sqrt{3}) + (246 i + 90\sqrt{3}) x,\\
   V_1(x) &= (-213 i - 153\sqrt{3}) + (27 - 211 i\sqrt{3}) x.
   \end{aligned}$$
   Direct polynomial expansion (verified exactly in `verify.py` Suite 1) gives
   $$U_1(x) A_2(x) + V_1(x) B_2(x) = 7296 \in \mathbb{C}^\times.$$
   Hence $\gcd(A_2, B_2) = 1$ in $\mathbb{C}[x]$, so $A(x)$ is constant. By symmetry, $B(y) = A(y)$ is constant.

3. **$D(x) \neq 0$ and $E(y) \neq 0$ ($\Phi$ is radical).** By `opdrevisedA.tex` L199–209, $D(x) = \mathrm{Resultant}_y(\Phi, \Phi'_y, y) \neq 0$ iff $\Phi$ has no multiple factor of positive degree in $y$, and by symmetry $E(y) = D(y)$.
   Consider the $y$-discriminant of $\Phi_2$:
   $$\Delta_2(x) = B_2(x)^2 - 4 A_2(x) C_2(x) = 2(37 - 5i\sqrt{3})\bigl(5 x^4 + 16\sqrt{3}\, x^3 - 22 x^2 - 16\sqrt{3}\, x + 5\bigr).$$
   Define $U_2, V_2 \in \mathbb{Z}[i, \sqrt{3}][x]$ by
   $$\begin{aligned}
   U_2(x) &= (58608 + 7920 i\sqrt{3}) + (-34140 i - 84212\sqrt{3}) x + (-34780 - 4700 i\sqrt{3}) x^2,\\
   V_2(x) &= (-7605 i - 18759\sqrt{3}) + (-33337 - 4505 i\sqrt{3}) x + (11355 i + 28009\sqrt{3}) x^2 + (8695 + 1175 i\sqrt{3}) x^3.
   \end{aligned}$$
   Direct polynomial expansion (verified exactly in `verify.py` Suite 1) gives
   $$U_2(x) \Delta_2(x) + V_2(x) \Delta_2'(x) = 93{,}155{,}328 \in \mathbb{C}^\times.$$
   Thus $\gcd(\Delta_2, \Delta_2') = 1$ in $\mathbb{C}[x]$, so $\Delta_2(x)$ is a nonzero degree-$4$ squarefree polynomial in $\mathbb{C}[x]$; in particular, $\Delta_2(x)$ is not a square in $\mathbb{C}[x]$.

   We claim $\Phi_2(x, y)$ is irreducible in $\mathbb{C}[x, y]$. Since $\gcd(A_2, B_2, C_2) = 1$, $\Phi_2$ has no non-constant factor in $\mathbb{C}[x]$. If $\Phi_2$ factored as $(p_1(x) y + p_0(x))(q_1(x) y + q_0(x))$ in $\mathbb{C}[x, y]$, then expanding gives $A_2 = p_1 q_1$, $B_2 = p_1 q_0 + p_0 q_1$, $C_2 = p_0 q_0$, and hence $\Delta_2(x) = (p_1(x) q_0(x) - p_0(x) q_1(x))^2$, contradicting that $\Delta_2(x)$ is not a square in $\mathbb{C}[x]$. Thus $\Phi_2$ is irreducible in $\mathbb{C}[x, y]$.

   Meanwhile, $\Phi_1(x, y) = x + y$ is irreducible in $\mathbb{C}[x, y]$, and $\Phi_1 \nmid \Phi_2$ since $\Phi_2(0, 0) = 19 \neq 0$ (indeed, $\Phi_2(x, -x) = 19 x^4 - (26 + 16 i\sqrt{3}) x^2 + 19$). By unique factorization in $\mathbb{C}[x, y]$, $\Phi = \Phi_1 \Phi_2$ is squarefree, so $D(x) \neq 0$ and $E(y) = D(y) \neq 0$.

4. **$L(x) = \Phi(x, x) \neq 0$.** Direct evaluation gives $\Phi(1, 1) = 96 + 24 i\sqrt{3} \neq 0$, so $L(x)$ is not the zero polynomial.

Hence $\Phi(x, y)$ is a **standard symmetric polynomial** of partial degree $3$, and $(H, \Phi)$ is a **standard $3$-pairing**.

---

## 3. Proof That $H$ (resp. $H^{\leftrightarrow}$) Is a Component of $G(\Phi)^*$

For each $k \in \{0, 1, \dots, 7\}$, let $m_k$ be the unique partner of $v_k$ in $M$, and let $p_k, q_k$ be the two neighbors of $v_k$ on $C_8$. Exact arithmetic in $\mathbb{Z}[i, \sqrt{3}]$ (verified in `verify.py` Suite 2) establishes all of the following for every $k \in \{0, \dots, 7\}$:

1. The $8$ elements $v_0, \dots, v_7$ are pairwise distinct.
2. $a_3(v_k) = A_2(v_k) \neq 0$, so $\deg_y \Phi(v_k, y) = 3$.
3. As polynomials in $y$ over $\mathbb{Z}[i, \sqrt{3}]$,
   $$\Phi_1(v_k, y) = y - m_k \qquad\text{and}\qquad \Phi_2(v_k, y) = A_2(v_k)(y - p_k)(y - q_k),$$
   and hence
   $$\Phi(v_k, y) = A_2(v_k)(y - m_k)(y - p_k)(y - q_k).$$
4. The $4$ elements $v_k, m_k, p_k, q_k$ are pairwise distinct (equivalently, $v_k$ is not a root of $\Phi(v_k, y)$, and the three roots $m_k, p_k, q_k$ are simple and distinct).

By (2)–(4) and the characterization of singular vertices (`opdrevisedA.tex` L211–251):
- $L(v_k) = \Phi(v_k, v_k) \neq 0$ (no loop at $v_k$).
- $a_3(v_k) = A_2(v_k) \neq 0$ and $\Phi(v_k, y)$ has $3$ distinct simple roots in $\mathbb{C}$, so $v_k$ is neither out-defective nor the origin of a multiple arc, i.e., $D(v_k) \neq 0$. By symmetry, $E(v_k) = D(v_k) \neq 0$.
- Thus $S_{\mathrm{sing}}(v_k) = L(v_k) D(v_k) E(v_k) \neq 0$: **no vertex of $V$ is singular**.
- Moreover, the exact set of roots of $\Phi(v_k, y)$ in $\mathbb{C}$ is $\{m_k, p_k, q_k\} = N_H(v_k) \subseteq V$ (by the fundamental theorem of algebra, a degree-$3$ polynomial over $\mathbb{C}$ has at most $3$ roots).

Therefore $V$ is closed under adjacency in $G(\Phi)$, and the induced subgraph $G(\Phi)[V]$ equals $H$ (and as a digraph equals $H^{\leftrightarrow}$). Since $H$ is connected and $V$ contains no singular vertices, $H$ is a connected component of $G(\Phi)^*$ (and $H^{\leftrightarrow}$ is a connected component of the digraph $G(\Phi)^*$).

---

## 4. Proof That Not All Components of $G(\Phi)^*$ Are Isomorphic to $H$ (or $H^{\leftrightarrow}$)

We give a self-contained proof (also recoverable from `math/0601733v1` Theorem `\ref{vt}`, without relying on the informal proof given there):

Suppose for contradiction that **every** connected component of $G(\Phi)^*$ is isomorphic to $H$ (equivalently, in the digraph case, to $H^{\leftrightarrow}$).

1. **Uncountably many components.** Because $S_{\mathrm{sing}}(x) = L(x) D(x) E(x)$ is a nonzero polynomial in $\mathbb{C}[x]$, the set of singular vertices $S = \{u \in \mathbb{C} : S_{\mathrm{sing}}(u) = 0\}$ is finite. Every vertex of $G(\Phi)$ has degree at most $3$ (in-degree and out-degree at most $3$), so each connected component of $G(\Phi)$ is at most countable. Thus the union of all singular components (the components meeting the finite set $S$) is at most countable. Consequently $V(G(\Phi)^*)$ is uncountable. Since every component of $G(\Phi)^*$ is assumed to have size $|V(H)| = 8$, $G(\Phi)^*$ has **uncountably many** distinct (pairwise disjoint) connected components.

2. **Constructible projections.** Identify $V(H)$ with $\{0, 1, \dots, 7\}$ and consider the Zariski locally closed (hence constructible) subset of $\mathbb{C}^8$:
   $$U = \Bigl\{(u_0, \dots, u_7) \in \mathbb{C}^8 : \Phi(u_i, u_j) = 0 \ \forall\, \{i, j\} \in E(H),\ \ u_i \neq u_j \ \forall\, i < j,\ \ S_{\mathrm{sing}}(u_i) \neq 0 \ \forall\, i\Bigr\}.$$
   Let $\pi_0, \pi_4 : \mathbb{C}^8 \to \mathbb{C}$ be the coordinate projections onto $u_0$ and $u_4$. By Chevalley's theorem on images of constructible sets under regular morphisms, $\pi_0(U)$ and $\pi_4(U)$ are constructible subsets of $\mathbb{C}$. Every constructible subset of $\mathbb{C} = \mathbb{A}^1_{\mathbb{C}}$ is either **finite** or **cofinite**.

3. **Both $\pi_0(U)$ and $\pi_4(U)$ are cofinite.** For each connected component $C$ of $G(\Phi)^*$, by assumption there is an isomorphism $f_C : H \xrightarrow{\sim} C$. Because $C \subseteq G(\Phi)^*$, the vertices $u_i = f_C(i)$ are pairwise distinct, non-singular ($S_{\mathrm{sing}}(u_i) \neq 0$), and satisfy $\Phi(u_i, u_j) = 0$ for all $\{i, j\} \in E(H)$. Thus $(u_0, \dots, u_7) \in U$, with $f_C(0) \in \pi_0(U) \cap C$ and $f_C(4) \in \pi_4(U) \cap C$. As distinct components $C$ are pairwise disjoint and there are uncountably many of them, both $\pi_0(U)$ and $\pi_4(U)$ are uncountable, and hence **both are cofinite in $\mathbb{C}$**.

4. **Contradiction from non-vertex-transitivity.** Since $\pi_0(U)$ and $\pi_4(U)$ are both cofinite in $\mathbb{C}$, their intersection is nonempty; choose $w \in \pi_0(U) \cap \pi_4(U)$.
   - For any tuple $(u_0, \dots, u_7) \in U$, every $u_i$ is non-singular and therefore has exact degree $3$ in $G(\Phi)$ (no loops, no multiple edges, not defective). Since $H$ is $3$-regular and $u_0, \dots, u_7$ are distinct with $\Phi(u_i, u_j) = 0$ for every $\{i, j\} \in E(H)$, all $3$ neighbors of each $u_i$ in $G(\Phi)$ lie in $\{u_0, \dots, u_7\}$ and correspond precisely to $N_H(i)$. Since $H$ is connected and no $u_i$ is singular, $\{u_0, \dots, u_7\}$ is the entire connected component $G(\Phi, u_i)$ of $u_i$ in $G(\Phi)^*$, and $i \mapsto u_i$ is a graph (and symmetric-digraph) isomorphism $H \xrightarrow{\sim} G(\Phi, u_i)$.
   - Applying this to a tuple in $U$ with $u_0 = w$ shows that $w$ lies in a triangle (resp. symmetric triangle, i.e. $3$ mutually bidirected vertices) of $G(\Phi, w)$, since $\{0, 1, 3\}$ is a triangle of $H$.
   - Applying this to a tuple in $U$ with $u_4 = w$ shows that $w$ lies in **no** triangle (resp. symmetric triangle) of $G(\Phi, w)$, since vertex $4$'s neighborhood $\{5, 1, 6\}$ in $H$ is an independent set.

   Contradiction!

Therefore $G(\Phi)^*$ has a component isomorphic to $H$ (resp. $H^{\leftrightarrow}$), yet NOT all components of $G(\Phi)^*$ are isomorphic to $H$ (resp. $H^{\leftrightarrow}$). Both **Conjecture 1** (`\label{ccc}`) of `arXiv:math/0601733v1` and **Conjecture 14** (`\label{cd}`) of `arXiv:math/0601731v2` are **FALSE**. $\square$

---

## 5. Honest Non-Claims

- We do **not** claim a counterexample where $\Phi(x, y)$ is *irreducible* over $\mathbb{C}[x, y]$ (the verbatim definition of *standard* in `opdrevisedA.tex` L239–243 and `p025-brunatA.tex` L149–152 explicitly permits reducible standard polynomials, e.g., `opdrevisedA.tex` L117).
- We do **not** claim a counterexample of partial degree $d = 2$, nor do we explicitly determine the isomorphism type of generic components of $G(\Phi)^*$ outside $V$ (Section 4 rules out all components being isomorphic to $H$ unconditionally via Chevalley's theorem and non-vertex-transitivity).
- We do **not** settle whether the Petersen graph is polynomial (`math/0601733v1` L389–392).
