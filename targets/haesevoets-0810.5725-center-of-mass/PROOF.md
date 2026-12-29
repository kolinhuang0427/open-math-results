# Proof of Conjecture 1 (`conj-centerom`): Center of Mass of Convex Polygons Is Not Expressible in $\mathrm{FO}(+, \times, <, 0, 1)$

**Target:** Sofie Haesevoets and Bart Kuijpers, *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*, `arXiv:0810.5725v2` (`2008-11-01`, `triangle-logic.tex` `ll. 1587–1591`; see also *Constraint Databases*, LNCS, 2004, `doi:10.1007/978-3-540-25954-1_4`, and *GeoInformatica* **24**:849–879, 2020, `doi:10.1007/s10707-020-00402-1`).

**Verdict:** **YES — Conjecture 1 is TRUE** (under the standard meaning that no *single* $\mathrm{FO}(+, \times, <, 0, 1)$-formula defines the center of mass uniformly for all convex $k$-gons with $k > 3$). Moreover, the proof establishes this simultaneously for **both** standard notions of center of mass of a convex polygon:
1. the **area-weighted center of mass** (lamina centroid of the filled convex polygon $\mathrm{conv}(P)$), and
2. the **vertex centroid** $\frac{1}{|P|}\sum_{\vec a \in P} \vec a$.

*(Remark: for any **fixed** $k \ge 3$, the center of mass of a convex $k$-gon is trivially definable in $\mathrm{FO}(+, \times, <, 0, 1)$ by quantifying $\exists \vec a_1, \dots, \vec a_k$ covering $P$ in convex order and summing the $k - 2$ triangle areas and centroids; see `verify.py` for $k = 4$. Thus the conjecture unambiguously quantifies $\neg\exists\varphi\,\forall k > 3$, matching `l. 1593`: "Remark that the center of mass of an arbitrary set of points is not expressible in $\mathrm{FO}(+, \times, <, 0, 1)$.")*

---

## 1. Overview of the Proof

The proof proceeds in three completely self-contained steps:

1. **Parabolic coding of subsets as strictly convex polygons (Lemma 1):** For each integer $r \ge 2$ and each subset $A \subseteq \{1, \dots, 2r\}$, encode $A$ as the finite real set
   $$S_A := \{0\} \;\cup\; \{3i - 1 \mid i \in A\} \;\cup\; \{3i \mid 1 \le i \le 2r\} \subset \{0, 1, \dots, 6r\},$$
   and form the two strictly convex polygons $P(S_A) := \{(t, t^2) \mid t \in S_A\}$ ($5 \le |P(S_A)| \le 4r + 1$) and $Q(S_A) := P(S_A) \cup \{(12r, 144r^2)\}$ ($|Q(S_A)| = |P(S_A)| + 1 \ge 6$). Both $P(S_A)$ and $Q(S_A)$ are definable from the single unary relation $S_A$ in $\mathrm{FO}(+, \times, <, 0, 1, S)$.
2. **Exact reduction of $\mathrm{MAJ}_{2r}$ to center of mass (Lemma 2):** Using the cubic telescoping identity $3t_j t_{j+1}(t_{j+1}-t_j) = (t_{j+1}^3 - t_j^3) - (t_{j+1}-t_j)^3$, we show $\mathrm{Area}(P(S_A)) = 36r^3 - 9r + 3|A|$. Adjoining $(12r, 144r^2)$ adds a single triangle $\Delta$ of area $216r^3$ and centroid $x$-coordinate $6r > c_x(P(S_A))$. Thus any $\mathrm{FO}(+, \times, <, 0, 1, P)$-formula defining $c_x(P)$ yields a single $\mathrm{FO}(+, \times, <, 0, 1, S)$-sentence $\Psi(S)$ deciding the majority predicate $\mathrm{MAJ}_{2r}(A) \iff |A| \ge r$ via the polynomial inequality $6z^3(z - x_2) \ge (z^3 - 6z)(x_2 - x_1)$ (for $z = 6r$). The exact same construction works for the vertex centroid via $2(2z - x_2) \ge (z + 2)(x_2 - x_1)$.
3. **CAD-to-$\mathrm{AC}^0$ collapse (Lemma 3):** By Collins's Cylindrical Algebraic Decomposition theorem (1975), any fixed $\mathrm{FO}(\mathbb{R}, +, \times, <, 0, 1, S)$-sentence $\Psi(S)$ evaluated on subsets $S \subseteq \{0, 1, \dots, M\}$ is computed by an unbounded-fan-in Boolean circuit of constant depth $d(\Psi)$ and size $\mathrm{poly}(M)$ — i.e., lies in $\mathrm{AC}^0$. Since $\mathrm{MAJ}_{2r} \notin \mathrm{AC}^0$ (Ajtai 1983; Furst–Saxe–Sipser 1984; Håstad 1986), no such $\Psi$ — and hence no such $\varphi$ — exists.

---

## 2. Parabolic Coding and Reduction of $\mathrm{MAJ}_{2r}$

**Lemma 1 (Strict Convexity and Definability).** *Let $r \ge 2$ and $A \subseteq \{1, \dots, 2r\}$, and define $S_A, P(S_A), Q(S_A)$ as above.*
1. *Both $P(S_A)$ and $Q(S_A)$ are the exact corner sets of strictly convex polygons with $|P(S_A)| = 2r + 1 + |A| \ge 5 > 3$ and $|Q(S_A)| = 2r + 2 + |A| \ge 6 > 3$ corners, listed in counterclockwise (CCW) order when sorted by increasing $x$-coordinate.*
2. *Given $S := S_A$ as a unary predicate on $\mathbb{R}$, the sets $P(S_A)$, $Q(S_A)$, and the singleton $\{6r\}$ are definable in $\mathrm{FO}(+, \times, <, 0, 1, S)$ by:*
   $$\mu(z) := S(z) \land \forall t\,(S(t) \to t \le z),$$
   $$\pi_P(u, v) := S(u) \land v = u \times u,$$
   $$\pi_Q(u, v) := \pi_P(u, v) \lor \exists z\,\bigl(\mu(z) \land u = z + z \land v = u \times u\bigr).$$

*Proof.* For any three reals $t_1 < t_2 < t_3$, the orientation determinant of the points $(t_i, t_i^2)$ is
$$\det\begin{pmatrix} t_2 - t_1 & t_3 - t_1 \\ t_2^2 - t_1^2 & t_3^2 - t_1^2 \end{pmatrix} = (t_2 - t_1)(t_3 - t_1)(t_3 - t_2) > 0.$$
Thus every consecutive triple in increasing $x$-order makes a strict left turn (and no three points are collinear). In particular, all points of $P(S_A)$ (resp. $Q(S_A)$) are extreme points of their convex hull, forming the CCW boundary of a strictly convex polygon with $|S_A| = 2r + 1 + |A| \ge 5$ (resp. $|S_A| + 1 \ge 6$) vertices. Part (2) is immediate since $\max(S_A) = 6r$ and $2(6r) = 12r$. $\square$

**Lemma 2 (Exact Area and Majority Equivalence).** *For every $r \ge 2$ and $A \subseteq \{1, \dots, 2r\}$, write $(c_x(P), c_y(P))$ for the area-weighted center of mass of $\mathrm{conv}(P)$, and $(c_x^{\mathrm{v}}(P), c_y^{\mathrm{v}}(P))$ for the vertex centroid $\frac{1}{|P|}\sum_{\vec a \in P} \vec a$. Set $z := 6r$. Then:*
1. $\mathrm{Area}(\mathrm{conv}(P(S_A))) = 36r^3 - 9r + 3|A| > 0$.
2. $c_x(P(S_A)) < c_x(Q(S_A)) < 6r$, and
   $$|A| \ge r \iff 6z^3\bigl(z - c_x(Q(S_A))\bigr) \ge (z^3 - 6z)\bigl(c_x(Q(S_A)) - c_x(P(S_A))\bigr).$$
3. $c_x^{\mathrm{v}}(P(S_A)) < c_x^{\mathrm{v}}(Q(S_A)) < 12r$, and
   $$|A| \ge r \iff 2\bigl(2z - c_x^{\mathrm{v}}(Q(S_A))\bigr) \ge (z + 2)\bigl(c_x^{\mathrm{v}}(Q(S_A)) - c_x^{\mathrm{v}}(P(S_A))\bigr).$$

*Proof.*
1. Sort $S_A$ as $0 = t_0 < t_1 < \dots < t_N = 6r$ ($N = 2r + |A|$). By the shoelace formula on the CCW-ordered vertices $(t_j, t_j^2)$, since $t_0 = 0$:
   $$2\,\mathrm{Area}(\mathrm{conv}(P(S_A))) = \sum_{j=0}^{N-1} (t_j t_{j+1}^2 - t_{j+1} t_j^2) + (t_N t_0^2 - t_0 t_N^2) = \sum_{j=0}^{N-1} t_j t_{j+1}(t_{j+1} - t_j).$$
   Applying the polynomial identity $3 t_j t_{j+1}(t_{j+1} - t_j) = (t_{j+1}^3 - t_j^3) - (t_{j+1} - t_j)^3$ and telescoping gives
   $$6\,\mathrm{Area}(\mathrm{conv}(P(S_A))) = (6r)^3 - \sum_{j=0}^{N-1} (t_{j+1} - t_j)^3 = 216r^3 - \sum_{j=0}^{N-1} (t_{j+1} - t_j)^3.$$
   Partition $[0, 6r]$ into the $2r$ blocks $[3i - 3, 3i]$ ($1 \le i \le 2r$). Since $0, 3i \in S_A$ for all $i$:
   - if $i \in A$, then $S_A \cap [3i-3, 3i] = \{3i-3, 3i-1, 3i\}$, contributing gap cubes $2^3 + 1^3 = 9$;
   - if $i \notin A$, then $S_A \cap [3i-3, 3i] = \{3i-3, 3i\}$, contributing gap cube $3^3 = 27$.
   Hence $\sum_{j=0}^{N-1} (t_{j+1} - t_j)^3 = 9|A| + 27(2r - |A|) = 54r - 18|A|$, so
   $$\mathrm{Area}(\mathrm{conv}(P(S_A))) = \frac{216r^3 - 54r + 18|A|}{6} = 36r^3 - 9r + 3|A|.$$
   For $r \ge 2$, $36r^3 - 9r = 9r(4r^2 - 1) > 0$.

2. Let $v_0 = (0, 0)$, $v_N = (6r, 36r^2)$, $q = (12r, 144r^2)$, and $\Delta := \triangle(v_0, v_N, q)$. The diagonal $v_0 v_N$ lies on the line $y = 6rx$; every $(t, t^2)$ with $t \in (0, 6r)$ satisfies $t^2 < 6rt$ (strictly below), while $q$ satisfies $144r^2 > 72r^2$ (strictly above). Thus the diagonal $v_0 v_N$ partitions the convex polygon $\mathrm{conv}(Q(S_A))$ into $\mathrm{conv}(P(S_A))$ and $\Delta$, meeting only along the segment $v_0 v_N$ of area $0$. We have
   $$\mathrm{Area}(\Delta) = \frac{1}{2}\det\begin{pmatrix} 6r & 12r \\ 36r^2 & 144r^2 \end{pmatrix} = \frac{1}{2}(864r^3 - 432r^3) = 216r^3,$$
   and $c_x(\Delta) = \frac{0 + 6r + 12r}{3} = 6r$. Since $\mathrm{conv}(P(S_A))$ has positive area, lies in $\{x \le 6r\}$, and meets $\{x = 6r\}$ only at the single vertex $v_N$ (area $0$), we have $c_x(P(S_A)) < 6r = c_x(\Delta)$. By additivity of the area-weighted centroid over $\mathrm{conv}(Q(S_A)) = \mathrm{conv}(P(S_A)) \cup \Delta$:
   $$\bigl(\mathrm{Area}(\mathrm{conv}(P(S_A))) + 216r^3\bigr)\, c_x(Q(S_A)) = \mathrm{Area}(\mathrm{conv}(P(S_A)))\, c_x(P(S_A)) + 216r^3 \cdot 6r.$$
   Since $c_x(Q(S_A))$ is a strict convex combination of $c_x(P(S_A))$ and $6r$, we have $c_x(P(S_A)) < c_x(Q(S_A)) < 6r$, and rearranging yields
   $$\mathrm{Area}(\mathrm{conv}(P(S_A)))\bigl(c_x(Q(S_A)) - c_x(P(S_A))\bigr) = 216r^3\bigl(6r - c_x(Q(S_A))\bigr).$$
   By (1), $|A| \ge r \iff \mathrm{Area}(\mathrm{conv}(P(S_A))) \ge 36r^3 - 6r$. Multiplying both sides by $6(c_x(Q(S_A)) - c_x(P(S_A))) > 0$ and substituting $z = 6r$ (so $6 \cdot 216r^3 = 6z^3$ and $6(36r^3 - 6r) = z^3 - 6z$) gives the exact equivalence in (2).

3. Let $k := |P(S_A)| = 2r + 1 + |A|$. Then $(k + 1) c_x^{\mathrm{v}}(Q(S_A)) = k c_x^{\mathrm{v}}(P(S_A)) + 12r$, and since every vertex of $P(S_A)$ has $x \le 6r < 12r$, we have $c_x^{\mathrm{v}}(P(S_A)) < c_x^{\mathrm{v}}(Q(S_A)) < 12r$ and $k(c_x^{\mathrm{v}}(Q(S_A)) - c_x^{\mathrm{v}}(P(S_A))) = 12r - c_x^{\mathrm{v}}(Q(S_A))$. Thus $|A| \ge r \iff k \ge 3r + 1 \iff 2(12r - c_x^{\mathrm{v}}(Q(S_A))) \ge (6r + 2)(c_x^{\mathrm{v}}(Q(S_A)) - c_x^{\mathrm{v}}(P(S_A)))$, which with $z = 6r$ is (3). $\square$

---

## 3. Uniform $\mathrm{AC}^0$ Upper Bound via CAD

**Lemma 3 (CAD-to-$\mathrm{AC}^0$ Collapse).** *Let $\Psi(S)$ be any sentence of $\mathrm{FO}(+, \times, <, 0, 1, S)$ (over $\mathbb{R}$, with unary predicate $S$). There exist constants $d = d(\Psi), c = c(\Psi) \in \mathbb{N}$ such that for every integer $r \ge 2$, the Boolean function $f_r : \{0, 1\}^{2r} \to \{0, 1\}$ defined by*
$$f_r(X_1, \dots, X_{2r}) = 1 \iff (\mathbb{R}, +, \times, <, 0, 1, S_{A(X)}) \models \Psi, \qquad A(X) := \{i \in \{1, \dots, 2r\} \mid X_i = 1\},$$
*is computed by an unbounded-fan-in Boolean circuit (with `AND`, `OR`, `NOT` gates) of depth at most $d$ and size at most $c \cdot r^c$.*

*Proof.* First replace every atomic subformula $S(t(\bar x))$ (for a polynomial term $t$) by $\exists w\,(w = t(\bar x) \land S(w))$, eliminate $\le, \neq$ using $<, =$, and convert $\Psi$ to prenex normal form
$$\Psi \equiv Q_1 x_1\, Q_2 x_2 \cdots Q_q x_q\, \theta(x_1, \dots, x_q),$$
where $Q_j \in \{\exists, \forall\}$ and $\theta$ is a Boolean combination of atoms of the form $p(x_1, \dots, x_q) = 0$, $p(x_1, \dots, x_q) > 0$ (for a finite set $\mathcal{P} \subset \mathbb{Z}[x_1, \dots, x_q]$), and $S(x_i)$ ($1 \le i \le q$). Let $D := \max(\{1\} \cup \{\deg(p) \mid p \in \mathcal{P}\})$ and let $d_\theta$ be the Boolean circuit depth of $\theta$ (viewing each atom as an input). Both $q, D, |\mathcal{P}|, d_\theta$ depend only on $\Psi$, not on $r$.

Fix $r \ge 2$ and set $M := 6r$. Define the enlarged polynomial family
$$\mathcal{P}_M := \mathcal{P} \cup \{x_i - u \mid 1 \le i \le q,\; 0 \le u \le M\} \subset \mathbb{Z}[x_1, \dots, x_q].$$
Then $|\mathcal{P}_M| \le |\mathcal{P}| + q(M + 1) = O(r)$, and every polynomial in $\mathcal{P}_M$ has total degree at most $D$.

By Collins's Cylindrical Algebraic Decomposition (CAD) theorem (Collins 1975; see e.g. Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*, Ch. 5), there exists a CAD of $\mathbb{R}^q$ sign-invariant for $\mathcal{P}_M$, structured as a tree of nonempty semialgebraic cells $C_j \subseteq \mathbb{R}^j$ for levels $j = 0, 1, \dots, q$ (with root $C_0 = \mathbb{R}^0 = \{()\}$), satisfying:
1. **Polynomial cell count:** Writing $s := |\mathcal{P}_M|$, successive Collins projections map a family of $s_j$ polynomials of degree $\le D_j$ in $j$ variables to at most $O(D_j^3 s_j^2)$ polynomials of degree $\le 2D_j^2$ in $j - 1$ variables. Since $q$ and $D$ are constants independent of $r$, the degree $D_j$ at every level is bounded by a constant $D_j(\Psi)$, the polynomial count satisfies $s_j = O_\Psi(M^{2^{q-j}})$, and hence the total number of cells $N_{\mathrm{cells}}$ across all levels $0 \le j \le q$ satisfies $N_{\mathrm{cells}} \le \prod_{j=1}^q (2 D_j s_j + 1) = O_\Psi(r^{K(\Psi)})$ for a constant $K(\Psi)$ depending only on $\Psi$.
2. **Fiber partition and surjectivity:** For each $1 \le j \le q$ and each cell $C_{j-1} \subseteq \mathbb{R}^{j-1}$, the child cells $C^{(1)}, \dots, C^{(L)}$ of $C_{j-1}$ partition $C_{j-1} \times \mathbb{R}$, and each child cell $C^{(\ell)}$ projects surjectively onto $C_{j-1}$ (for every $\bar a \in C_{j-1}$ and every $\ell$, there exists $y \in \mathbb{R}$ with $(\bar a, y) \in C^{(\ell)}$).
3. **Sign invariance:** At level $q$, every polynomial $f \in \mathcal{P}_M$ has constant sign ($< 0$, $= 0$, or $> 0$) on each cell $C_q$.

Fix one sample point $\bar s_C \in C$ in each cell $C$ (with $\bar s_{C_0} = ()$). Write $\Phi_j(x_1, \dots, x_j) := Q_{j+1} x_{j+1} \dots Q_q x_q\, \theta(x_1, \dots, x_q)$ (so $\Phi_q = \theta$ and $\Phi_0 = \Psi$).

**Claim.** *For every $j \in \{0, \dots, q\}$, every cell $C_j$ at level $j$, every $\bar a, \bar b \in C_j$, and every $X \in \{0, 1\}^{2r}$:*
$$(\mathbb{R}, S_{A(X)}) \models \Phi_j(\bar a) \iff (\mathbb{R}, S_{A(X)}) \models \Phi_j(\bar b).$$

*Proof of Claim.* By downward induction on $j$.
- *Base $j = q$:* For every $p \in \mathcal{P}$, since $p \in \mathcal{P}_M$ has constant sign on $C_q$, $p(\bar a) \mathrel{\mathrm{op}} 0 \iff p(\bar b) \mathrel{\mathrm{op}} 0$. For every $i \in \{1, \dots, q\}$ and every $u \in \{0, \dots, 6r\}$, since $x_i - u \in \mathcal{P}_M$ has constant sign on $C_q$, we have $a_i = u \iff b_i = u$. Because $S_{A(X)} \subseteq \{0, \dots, 6r\}$ for *every* $X \in \{0, 1\}^{2r}$, this implies $a_i \in S_{A(X)} \iff b_i \in S_{A(X)}$ for all $i$. Hence $\theta(\bar a) \iff \theta(\bar b)$ under $(\mathbb{R}, S_{A(X)})$.
- *Step $j \to j - 1$:* Let $\bar a, \bar b \in C_{j-1}$ and let $C^{(1)}, \dots, C^{(L)}$ be the child cells above $C_{j-1}$. By property (2) and the induction hypothesis on each $C^{(\ell)}$, for every $X \in \{0, 1\}^{2r}$:
  - if $Q_j = \exists$, then $(\mathbb{R}, S_{A(X)}) \models \exists y\,\Phi_j(\bar a, y) \iff \exists \ell \in \{1, \dots, L\}: (\mathbb{R}, S_{A(X)}) \models \Phi_j(\bar s_{C^{(\ell)}})$;
  - if $Q_j = \forall$, then $(\mathbb{R}, S_{A(X)}) \models \forall y\,\Phi_j(\bar a, y) \iff \forall \ell \in \{1, \dots, L\}: (\mathbb{R}, S_{A(X)}) \models \Phi_j(\bar s_{C^{(\ell)}})$.
  The right-hand side is independent of $\bar a \in C_{j-1}$, proving the Claim.

Now construct a Boolean circuit on input variables $(X_1, \dots, X_{2r})$ following the CAD cell tree:
- At each leaf cell $C_q$ with sample point $\bar s = (s_1, \dots, s_q)$: evaluate each polynomial atom $p(\bar s) \mathrel{\mathrm{op}} 0$ to a constant (`0` or `1`), and evaluate each predicate atom $S(s_i)$ to:
  - constant `1` if $s_i \in \{0\} \cup \{3, 6, \dots, 6r\}$,
  - input variable $X_i'$ (where $s_i = 3i' - 1$) if $s_i \in \{2, 5, \dots, 6r - 1\}$,
  - constant `0` otherwise.
  Combine these using the fixed Boolean formula $\theta$ (depth $d_\theta$, size $\le |\theta|$).
- At each internal cell $C_{j-1}$ ($1 \le j \le q$): place a single unbounded-fan-in `OR` gate (if $Q_j = \exists$) or `AND` gate (if $Q_j = \forall$) wired to the gates of its child cells $C^{(1)}, \dots, C^{(L)}$.

By the Claim, the root gate $C_0$ computes $f_r(X_1, \dots, X_{2r})$ identically for all $X \in \{0, 1\}^{2r}$. The circuit depth is at most $q + d_\theta$ (a constant depending only on $\Psi$), and its size is at most $N_{\mathrm{cells}} \cdot (|\theta| + 1) = O_\Psi(r^{K(\Psi)})$. $\square$

---

## 4. Main Theorem

**Theorem 1 (Settlement of `0810.5725` Conjecture 1).** *There is no $\mathrm{FO}(+, \times, <, 0, 1)$-formula $\varphi(x, y)$ (over the schema $\{P\}$ of a finite set of points $P \subset \mathbb{R}^2$) that outputs the center of mass (either area-weighted or vertex centroid) of the convex polygon represented by $P$ for all convex $k$-gons with $k > 3$.*

*Proof.* Suppose for contradiction that such a formula $\varphi(P, x, y)$ exists. Using the definable relations $\pi_P, \pi_Q, \mu$ from Lemma 1(2), define $\tilde\varphi_P(x, y)$ by replacing every atomic subformula $P(s, t)$ in $\varphi$ with $\exists u, v\,(u = s \land v = t \land \pi_P(u, v))$, and define $\tilde\varphi_Q(x, y)$ analogously using $\pi_Q$. Consider the single $\mathrm{FO}(+, \times, <, 0, 1, S)$-sentence
$$\Psi_{\mathrm{area}}(S) := \exists x_1, y_1, x_2, y_2, z\,\Bigl(\tilde\varphi_P(x_1, y_1) \land \tilde\varphi_Q(x_2, y_2) \land \mu(z) \land 6z^3(z - x_2) \ge (z^3 - 6z)(x_2 - x_1)\Bigr)$$
(or, in the vertex-centroid case, replace the final inequality with $2(2z - x_2) \ge (z + 2)(x_2 - x_1)$).

For every $r \ge 2$ and every $X \in \{0, 1\}^{2r}$ with $A(X) = \{i : X_i = 1\}$, Lemma 1 ensures that $\pi_P$ and $\pi_Q$ define strictly convex polygons $P(S_{A(X)})$ and $Q(S_{A(X)})$ with $\ge 5 > 3$ corners and $\mu$ defines the unique value $z = 6r$. Hence $\tilde\varphi_P$ and $\tilde\varphi_Q$ output the unique centers of mass of $P(S_{A(X)})$ and $Q(S_{A(X)})$ respectively. By Lemma 2,
$$(\mathbb{R}, +, \times, <, 0, 1, S_{A(X)}) \models \Psi \iff |A(X)| \ge r \iff \mathrm{MAJ}_{2r}(X_1, \dots, X_{2r}) = 1.$$
By Lemma 3, there exist constants $d, c$ such that $\mathrm{MAJ}_{2r}$ is computed by an unbounded-fan-in Boolean circuit of depth $\le d$ and size $\le c \cdot r^c$ for all $r \ge 2$. This contradicts the theorem that $\mathrm{MAJ}_{2r} \notin \mathrm{AC}^0$ (Ajtai 1983; Furst–Saxe–Sipser 1984; Håstad 1986: any depth-$d$ circuit computing $\mathrm{MAJ}_{2r}$ requires size $2^{\Omega(r^{1/(d-1)})}$). $\square$

---

## 5. Non-Claims and Remarks

- **Fixed $k$:** As noted at the outset, for any *fixed* $k \ge 3$ the center of mass of a convex $k$-gon *is* expressible in $\mathrm{FO}(+, \times, <, 0, 1)$ (verified for $k = 4$ in `verify.py`). Our theorem proves the intended uniform statement ($\neg\exists\varphi\,\forall k > 3$).
- **Other mass distributions:** We prove the conjecture for both the area-weighted lamina centroid and the vertex centroid; we do not address perimeter-weighted centroids.
- **Connection to constraint-database theory:** Lemma 3 is also in the spirit of natural-active collapse / $\mathrm{AC}^0$ bounds for real-ordered constraint queries (e.g., Benedikt–Dong–Libkin–Wong, *JACM* 45(2), 1998; Benedikt–Libkin, *SICOMP* 29(5), 2000), but requires no order-genericity hypothesis because we prove the CAD-to-$\mathrm{AC}^0$ reduction directly for $\Psi(S)$ on $S_A \subseteq \{0, \dots, 6r\}$.

## 6. References

- S. Haesevoets and B. Kuijpers, *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*, `arXiv:0810.5725v2` (2008); *Constraint Databases* (LNCS, 2004), `doi:10.1007/978-3-540-25954-1_4`; with P. Z. Revesz, *GeoInformatica* **24**:849–879 (2020), `doi:10.1007/s10707-020-00402-1`.
- G. E. Collins, *Quantifier elimination for real closed fields by cylindrical algebraic decomposition*, *Automata Theory and Formal Languages*, LNCS **33**:134–183 (1975).
- S. Basu, R. Pollack, and M.-F. Roy, *Algorithms in Real Algebraic Geometry*, Springer (2006), Ch. 5.
- M. Ajtai, *$\Sigma^1_1$-formulae on finite structures*, *Ann. Pure Appl. Logic* **24**:1–48 (1983).
- M. Furst, J. B. Saxe, and M. Sipser, *Parity, circuits, and the polynomial-time hierarchy*, *Math. Syst. Theory* **17**:13–27 (1984).
- J. Håstad, *Almost optimal lower bounds for small depth circuits*, *STOC 1986*, pp. 6–20.
