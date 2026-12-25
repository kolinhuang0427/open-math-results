# Proof: $\mathbf{OMLatGal}$ Has No Shmuely Tensor and No Closed Monoidal Structure

We answer Bart Jacobs's open question in *LMCS* 6(2:1)2010, §5 (p. 25, `omlatgal.tex:3601–3606`, `arXiv:0912.0931`) in the **negative** for both Shmuely's bimorphism-representing tensor product (`[Shmuely79]`) and every monoidal left- or right-closed structure (without assuming symmetry, dagger compatibility, poset enrichment, or a prescribed monoidal unit).

## Main Theorems

**Theorem 1 (No Shmuely bimorphism tensor).** Let $\mathrm{MO}_2$ be the $6$-element modular ortholattice ($0, 1$, and two orthogonal pairs of atoms $\{a, a^\perp\}, \{b, b^\perp\}$), and let $\mathbf{2} = \{0 < 1\}$ be the $2$-element Boolean algebra. There is **no** orthomodular lattice $W$ equipped with a finite-join-preserving bimorphism $\beta : \mathrm{MO}_2 \times \mathrm{MO}_2 \to W$ such that the map
$$\Phi : \mathbf{OMLatGal}(W, \mathbf{2}) \longrightarrow \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2}), \qquad \Phi(h)(x, y) := \tilde{h}(\beta(x, y)),$$
is a bijection (where $\tilde{h}(w) := h_*(w)^\perp$ is the join-preserving map associated to $h$; see Lemma 1). In particular, no tensor product representing join-preserving bimorphisms (as in Shmuely 1979) exists in $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$ (complete OMLs), or $\mathbf{OMLatGal}_{\mathrm{fin}}$ (finite OMLs).

**Theorem 2 (No closed monoidal structure).** None of the categories $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$, or $\mathbf{OMLatGal}_{\mathrm{fin}}$ admits a right-closed monoidal structure $(\otimes, I, [-, -])$ (i.e., a monoidal structure such that $- \otimes Y$ has a right adjoint $[Y, -]$ for every object $Y$). By passing to the opposite tensor product $X \otimes^{\mathrm{op}} Y := Y \otimes X$, none admits a left-closed monoidal structure either, and in particular none admits a symmetric monoidal closed structure. No symmetry, dagger compatibility, poset enrichment, or choice of unit $I$ is assumed.

*(Scope remark: A non-closed symmetric monoidal structure on $\mathbf{OMLatGal}$ with unit $\mathbf{2}$—distinct from the biproduct $\oplus$, whose unit is $\mathbf{0}$—is not ruled out by Theorems 1–2.)*

---

## Section 1. Join-Preserving Representation and Basic Lemmas

Recall (`omlatgal.tex:780–821`) that an object of $\mathbf{OMLatGal}$ is an orthomodular lattice $(X, \wedge, 1, (-)^\perp)$ (not assumed complete), and a morphism $f = (f_*, f^*) : X \to Y$ is a pair of antitone maps $f_* : X^{\mathrm{op}} \to Y$ and $f^* : Y \to X^{\mathrm{op}}$ satisfying $x \le f^*(y) \iff y \le f_*(x)$. Composition is $(g \circ f)_* = g_* \circ (-)^\perp \circ f_*$, identity is $(-)^\perp$, and dagger is $(f_*, f^*)^\dagger = (f^*, f_*)$.

**Lemma 1 (Join-preserving representation).** For any morphism $f = (f_*, f^*) : X \to Y$ in $\mathbf{OMLatGal}$, define $\tilde{f} : X \to Y$ by $\tilde{f}(x) := f_*(x)^\perp$. Then:
1. $\tilde{f}$ is monotone and preserves all joins that exist in $X$; in particular $\tilde{f}(0) = 0$ and $\tilde{f}(x_1 \vee x_2) = \tilde{f}(x_1) \vee \tilde{f}(x_2)$.
2. $x \le f^*(y) \iff \tilde{f}(x) \le y^\perp$ for all $x \in X, y \in Y$.
3. $\widetilde{g \circ f} = \tilde{g} \circ \tilde{f}$, $\widetilde{\mathrm{id}_X} = \mathrm{id}_X$, and $\widetilde{0_{X,Y}}(x) = 0$.
4. The assignment $f \mapsto \tilde{f}$ is faithful: $f = g \iff \tilde{f} = \tilde{g}$ (by `MapEqLem`, `omlatgal.tex:860`).
5. If $X$ is finite (or complete), then every function $\phi : X \to Y$ preserving finite (resp. arbitrary) joins arises as $\tilde{f}$ for a unique morphism $f \in \mathbf{OMLatGal}(X, Y)$.
6. Any isomorphism $\theta : X \xrightarrow{\sim} Y$ in $\mathbf{OMLatGal}$ induces an order isomorphism $\tilde{\theta} : X \xrightarrow{\sim} Y$ (with inverse $\widetilde{\theta^{-1}}$), which preserves all existing joins, meets, $0$, $1$, atoms, and coatoms.

*Proof.*
(1) Since $f_* : X^{\mathrm{op}} \to Y$ is a right adjoint, it sends meets in $X^{\mathrm{op}}$ (i.e., joins in $X$) to meets in $Y$. Because $(-)^\perp : Y \to Y$ is an order anti-automorphism, it turns meets into joins, so $\tilde{f}(\bigvee S) = f_*(\bigvee S)^\perp = (\bigwedge f_*(S))^\perp = \bigvee \tilde{f}(S)$ whenever $\bigvee S$ exists in $X$ (including $S = \emptyset$, giving $\tilde{f}(0) = 1^\perp = 0$).
(2) $x \le f^*(y) \iff y \le f_*(x) \iff f_*(x)^\perp \le y^\perp \iff \tilde{f}(x) \le y^\perp$.
(3) $\widetilde{g \circ f}(x) = (g \circ f)_*(x)^\perp = g_*(f_*(x)^\perp)^\perp = \tilde{g}(\tilde{f}(x))$; $\widetilde{\mathrm{id}_X}(x) = x^{\perp\perp} = x$; $\widetilde{0_{X,Y}}(x) = 1^\perp = 0$.
(4) Since $(-)^\perp$ is bijective, $\tilde{f} = \tilde{g} \iff f_* = g_* \iff f = g$ by `MapEqLem`.
(5) Set $f_*(x) := \phi(x)^\perp$ and $f^*(y) := \bigvee \{ x \in X : \phi(x) \le y^\perp \}$ (exists since $X$ is finite or complete). Because $\phi$ preserves arbitrary joins, $x \le f^*(y) \iff \phi(x) \le y^\perp \iff y \le f_*(x)$, and both maps are antitone; uniqueness follows from (4).
(6) Follows from (1), (3), and functoriality of $\tilde{(-)}$: $\tilde{\theta}$ and $\widetilde{\theta^{-1}}$ are mutually inverse monotone maps. $\square$

**Lemma 2 (Points and copoints).** For every orthomodular lattice $X$:
1. (`PointLem`, `omlatgal.tex:1604–1655`) $a \mapsto \bar{a}$ is a bijection $X \xrightarrow{\sim} \mathbf{OMLatGal}(\mathbf{2}, X)$, with $\widetilde{\bar{a}}(0) = 0$ and $\widetilde{\bar{a}}(1) = a$.
2. $w \mapsto h_w := \overline{w^\perp}^\dagger$ is a bijection $X \xrightarrow{\sim} \mathbf{OMLatGal}(X, \mathbf{2})$, satisfying
   $$\tilde{h}_w(x) = 0 \iff x \le w \qquad (\text{and } \tilde{h}_w(x) = 1 \text{ otherwise}).$$
3. For every $f \in \mathbf{OMLatGal}(X, \mathbf{2})$ and every $c \in X$, $f \circ \bar{c} = 0_{\mathbf{2},\mathbf{2}} \iff \tilde{f}(c) = 0$.

*Proof.*
(1) Direct from `PointLem` since $\bar{a}_*(0) = 1$ and $\bar{a}_*(1) = a^\perp$.
(2) Since $\dagger$ is a bijection $\mathbf{OMLatGal}(\mathbf{2}, X) \xrightarrow{\sim} \mathbf{OMLatGal}(X, \mathbf{2})$ and $w \mapsto w^\perp$ is a bijection on $X$, $w \mapsto h_w$ is bijective. Moreover, $(h_w)_*(x) = (\overline{w^\perp})^*(x) = 1$ iff $x \le (w^\perp)^\perp = w$, else $0$; taking $(-)^\perp$ in $\mathbf{2}$ gives $\tilde{h}_w(x) = 0 \iff x \le w$.
(3) By Lemma 1(3)–(4), $f \circ \bar{c} = 0_{\mathbf{2},\mathbf{2}} \iff \widetilde{f \circ \bar{c}} = 0$, which holds iff $\tilde{f}(0) = 0$ (automatic) and $\tilde{f}(c) = 0$. $\square$

---

## Section 2. The Asymmetry Obstruction on $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)$

Let $\mathrm{Bim}(X, Y; \mathbf{2})$ denote the set of maps $b : X \times Y \to \mathbf{2}$ preserving finite joins in each variable separately ($b(0, y) = b(x, 0) = 0$, $b(x_1 \vee x_2, y) = b(x_1, y) \vee b(x_2, y)$, $b(x, y_1 \vee y_2) = b(x, y_1) \vee b(x, y_2)$), ordered pointwise ($b_1 \le_{\mathrm{pt}} b_2 \iff \forall x, y,\, b_1(x, y) \le b_2(x, y)$).

Order $\mathbf{OMLatGal}(X, Y)$ pointwise on $\tilde{f}$: $f \le_{\mathrm{pt}} g \iff \forall x \in X,\, \tilde{f}(x) \le \tilde{g}(x)$ (equivalently $g_* \le_{\mathrm{pt}} f_*$, equivalently $g^* \le_{\mathrm{pt}} f^*$).

**Lemma 3 (Hom-bimorphism poset isomorphism).** For finite orthomodular lattices $X, Y$, the map $\Psi : \mathbf{OMLatGal}(X, Y) \to \mathrm{Bim}(X, Y; \mathbf{2})$ defined by
$$\Psi(f)(x, y) := 0 \iff \tilde{f}(x) \le y^\perp \qquad (\text{else } 1)$$
is an order isomorphism.

*Proof.*
- *Well-defined:* $\tilde{f}(0) = 0 \le y^\perp$ and $\tilde{f}(x) \le 1 = 0^\perp$. For joins, $\tilde{f}(x_1 \vee x_2) = \tilde{f}(x_1) \vee \tilde{f}(x_2) \le y^\perp \iff (\tilde{f}(x_1) \le y^\perp \text{ and } \tilde{f}(x_2) \le y^\perp)$, and $\tilde{f}(x) \le (y_1 \vee y_2)^\perp = y_1^\perp \wedge y_2^\perp \iff (\tilde{f}(x) \le y_1^\perp \text{ and } \tilde{f}(x) \le y_2^\perp)$.
- *Bijection:* Given $b \in \mathrm{Bim}(X, Y; \mathbf{2})$, for each $x \in X$ set $u_b(x) := \bigvee \{ y \in Y : b(x, y) = 0 \}$ (finite join) and $\phi_b(x) := u_b(x)^\perp$. Because $y \mapsto b(x, y)$ preserves finite joins, $b(x, y) = 0 \iff y \le u_b(x) \iff \phi_b(x) \le y^\perp$. Because $x \mapsto b(x, y)$ preserves finite joins, $u_b(0) = 1$ and $u_b(x_1 \vee x_2) = u_b(x_1) \wedge u_b(x_2)$, so $\phi_b(0) = 0$ and $\phi_b(x_1 \vee x_2) = \phi_b(x_1) \vee \phi_b(x_2)$. By Lemma 1(5), $\phi_b = \tilde{f}_b$ for a unique $f_b \in \mathbf{OMLatGal}(X, Y)$, and $b \mapsto f_b$ is two-sided inverse to $\Psi$.
- *Order isomorphism:* $\Psi(f) \le_{\mathrm{pt}} \Psi(g) \iff \forall x, y,\, (\tilde{g}(x) \le y^\perp \implies \tilde{f}(x) \le y^\perp) \iff \forall x,\, \tilde{f}(x) \le \tilde{g}(x)$ (taking $y = \tilde{g}(x)^\perp$ for the forward implication). $\square$

**Lemma 4 (Non-self-duality of $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)$).** The poset $(\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2), \le_{\mathrm{pt}}) \cong (\mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2}), \le_{\mathrm{pt}})$ has cardinality `234`, exactly `40` atoms, and exactly `16` coatoms (`136` join-irreducibles, `16` meet-irreducibles). Hence it is not self-dual, and cannot be order-isomorphic or order anti-isomorphic to any orthomodular lattice.

*Proof.* We give a self-contained hand proof of the atom and coatom counts (independently verified by exhaustive enumeration of Galois connections, join-preserving maps, and bimorphisms in `verify.py`). Identify $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2)$ via Lemma 1(4)–(5) with the set $\mathcal{J}$ of join-preserving maps $\phi : \mathrm{MO}_2 \to \mathrm{MO}_2$ ordered pointwise. Let $A = \{a, a^\perp, b, b^\perp\}$ be the $4$ atoms of $\mathrm{MO}_2$. A map $\phi$ with $\phi(0) = 0$ lies in $\mathcal{J}$ iff there is a value $t = \phi(1) \in \mathrm{MO}_2$ such that $\phi(u) \vee \phi(v) = t$ for all distinct $u, v \in A$.

- *Cardinality `234`:*
  - $t = 0$: $1$ map (the bottom $\bot$).
  - $t \in A$ ($4$ choices): $\phi(u) \in \{0, t\}$ for all $u \in A$, with at most one $u$ having $\phi(u) = 0$; this gives $1 + 4 = 5$ maps per $t$, total $4 \cdot 5 = 20$.
  - $t = 1$: no two distinct $u, v \in A$ can both map to $0$ or to the same atom in $A$, and if some $\phi(u) = 0$ then all other $v \in A$ must map to $1$.
    - Case $\exists u,\, \phi(u) = 0$: $4$ choices for $u$, other three map to $1$ ($4$ maps).
    - Case $\phi(u) \in A \cup \{1\}$ for all $u \in A$: let $m \in \{0, 1, 2, 3, 4\}$ be the number of $u$ with $\phi(u) \in A$ (distinct atoms). Count is $\sum_{m=0}^{4} \binom{4}{m} \frac{4!}{(4-m)!} = 1 + 16 + 72 + 96 + 24 = 209$.
  - Total: $1 + 20 + 4 + 209 = 234$.
- *Coatoms (`16`):* The top element $\top \in \mathcal{J}$ satisfies $\top(0) = 0$ and $\top(u) = 1$ for all $u \in A \cup \{1\}$. For each $(u_0, c) \in A \times A$, the map $\kappa_{u_0, c}$ sending $u_0 \mapsto c$, $0 \mapsto 0$, and all other elements to $1$ lies in $\mathcal{J}$ and is covered by $\top$ (since $c$ is covered by $1$ in $\mathrm{MO}_2$). Conversely, if $\phi < \top$ in $\mathcal{J}$, then either (i) $\phi(u_0) \le c$ for some $u_0, c \in A$ (so $\phi \le \kappa_{u_0, c}$), or (ii) $\phi(1) < 1$ (so $\phi(u_0) \le \phi(1) \le c$ for some $c \in A$, again $\phi \le \kappa_{u_0, c}$). The $4 \cdot 4 = 16$ maps $\kappa_{u_0, c}$ are pairwise incomparable, so there are **exactly `16` coatoms**.
- *Atoms (`40`):* Every non-bottom $\phi \in \mathcal{J}$ falls into one of three classes:
  - $t \in A$: the minimal maps have $\phi(u_0) = 0$ for one $u_0 \in A$ and $\phi(v) = t$ for all $v \in A \setminus \{u_0\}$. These are pairwise incomparable, lie above only $\bot$ (lowering any $t$ to $0$ yields two atoms mapped to $0$, forcing $t = 0$), giving $4 \cdot 4 = 16$ atoms. (The remaining $4$ maps with $t \in A$ send all $4$ atoms to $t$ and strictly dominate these.)
  - $t = 1$ and $\phi|_A : A \to A$ is a bijection ($4! = 24$ maps): lowering any $\phi(u_0)$ from an atom to $0$ forces the remaining three values to be $1$ (not smaller), so these $24$ maps are minimal non-bottom elements, i.e. atoms.
  - All other maps with $t = 1$ strictly dominate one of the above: if $\phi(u_0) = 0$ and the other three map to $1$, then $\phi$ strictly dominates the $t \in A$ atom with $\phi(u_0) = 0$; if $\phi(A) \subseteq A \cup \{1\}$ with some $\phi(v) = 1$, then since the values in $A$ are pairwise distinct we can replace the values $1$ by distinct unused atoms of $A$ to obtain a strictly smaller bijection atom in $\mathcal{J}$.
  - Total: $16 + 24 = 40$ atoms.

Because every orthomodular lattice is self-dual via the order anti-automorphism $(-)^\perp$, its numbers of atoms and coatoms are equal. Since $40 \neq 16$, $(\mathcal{J}, \le_{\mathrm{pt}})$ is neither order-isomorphic nor order anti-isomorphic to any orthomodular lattice. $\square$

---

## Section 3. Proof of Theorem 1 (No Shmuely Bimorphism Tensor)

Suppose $W$ is an orthomodular lattice with a finite-join-preserving bimorphism $\beta : \mathrm{MO}_2 \times \mathrm{MO}_2 \to W$ such that $\Phi : \mathbf{OMLatGal}(W, \mathbf{2}) \to \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$, $\Phi(h)(x, y) = \tilde{h}(\beta(x, y))$, is a bijection.

1. By Lemma 2(2) and Lemma 3–4, $|W| = |\mathbf{OMLatGal}(W, \mathbf{2})| = |\mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})| = 234$. In particular, **$W$ is finite** (so all joins exist in $W$).
2. Consider the bijection $\Theta : W \xrightarrow{\sim} \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$ given by $\Theta(w) := \Phi(h_w)$. By Lemma 2(2), for every $w \in W$ and $(x, y) \in \mathrm{MO}_2 \times \mathrm{MO}_2$,
   $$\Theta(w)(x, y) = 0 \iff \beta(x, y) \le w.$$
3. For each $w \in W$, set $w_0 := \bigvee \{ \beta(x, y) : (x, y) \in \mathrm{MO}_2 \times \mathrm{MO}_2,\; \beta(x, y) \le w \}$, which exists because $W$ is finite. Then $w_0 \le w$, and for all $(x, y) \in \mathrm{MO}_2 \times \mathrm{MO}_2$, $\beta(x, y) \le w_0 \iff \beta(x, y) \le w$. Thus $\Theta(w_0) = \Theta(w)$; by injectivity of $\Theta$, $w_0 = w$.
4. Consequently, for all $w_1, w_2 \in W$,
   $$w_1 \le w_2 \iff \forall (x, y),\; (\beta(x, y) \le w_1 \implies \beta(x, y) \le w_2) \iff \forall (x, y),\; (\Theta(w_2)(x, y) \le \Theta(w_1)(x, y)) \iff \Theta(w_2) \le_{\mathrm{pt}} \Theta(w_1).$$
5. Hence $\Theta$ is an order anti-isomorphism $(W, \le) \cong (\mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2}), \le_{\mathrm{pt}})^{\mathrm{op}}$, contradicting Lemma 4. $\square$

---

## Section 4. Proof of Theorem 2 (No Closed Monoidal Structure)

Let $\mathcal{C}$ be any of $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$, or $\mathbf{OMLatGal}_{\mathrm{fin}}$. Note that $\mathbf{0}, \mathbf{2}, \mathrm{MO}_2 \in \mathcal{C}$, Lemma 1–4 apply to all objects of $\mathcal{C}$, and $\mathbf{0}$ is initial in $\mathcal{C}$. Suppose for contradiction that $(\mathcal{C}, \otimes, I, [-, -])$ is a right-closed monoidal category, with left/right unitors $\lambda_X : I \otimes X \xrightarrow{\sim} X$ and $\rho_X : X \otimes I \xrightarrow{\sim} X$, and natural adjunction bijections
$$\Phi_{X, Y, Z} : \mathcal{C}(X \otimes Y, Z) \xrightarrow{\sim} \mathcal{C}(X, [Y, Z]).$$

**Step 1: $I \cong \mathbf{2}$.**
- *Rule out $|I| = 1$:* If $|I| = 1$, then $I = \mathbf{0}$ is initial in $\mathcal{C}$. Since $- \otimes \mathbf{2}$ is a left adjoint, it preserves initial objects, so $\mathbf{2} \cong \mathbf{0} \otimes \mathbf{2} \cong \mathbf{0}$, impossible.
- *Rule out $|I| > 2$:* If $|I| > 2$, pick $a \in I \setminus \{0, 1\}$ (then $a^\perp \neq 0$, $a^\perp \neq 1$, and $a \not\le a^\perp$ since $a \wedge a^\perp = 0$ and $a \neq 0$). Define $s_a := \bar{a} \circ \bar{1}^\dagger$ and $t_a := \bar{1} \circ \bar{a}^\dagger$ in $\mathcal{C}(I, I)$. By Lemma 1(3) and Lemma 2(1)–(2):
  $$\tilde{s}_a(x) = \begin{cases} 0 & \text{if } x = 0, \\ a & \text{if } x \neq 0, \end{cases} \qquad \tilde{t}_a(x) = \begin{cases} 0 & \text{if } x \le a^\perp, \\ 1 & \text{if } x \not\le a^\perp. \end{cases}$$
  At $x = a^\perp$, $\tilde{s}_a(\tilde{t}_a(a^\perp)) = \tilde{s}_a(0) = 0$, whereas $\tilde{t}_a(\tilde{s}_a(a^\perp)) = \tilde{t}_a(a) = 1 \neq 0$. Hence $s_a \circ t_a \neq t_a \circ s_a$, contradicting the commutativity of $\mathcal{C}(I, I)$ in any monoidal category (by the Eckmann–Hilton argument using $\lambda_I = \rho_I$: $f \circ g = \rho_I \circ (f \otimes g) \circ \lambda_I^{-1} = \lambda_I \circ (\mathrm{id}_I \otimes g) \circ (f \otimes \mathrm{id}_I) \circ \rho_I^{-1} = g \circ f$).
- Therefore $|I| = 2$, so $I \cong \mathbf{2}$ as orthomodular lattices (and hence in $\mathcal{C}$). Transporting the unitors along a fixed isomorphism $\alpha : \mathbf{2} \xrightarrow{\sim} I$, we assume without loss of generality that $I = \mathbf{2}$ (retaining $\lambda_{\mathbf{2}} = \rho_{\mathbf{2}}$).

**Step 2: $[\mathrm{MO}_2, \mathbf{2}] \cong \mathrm{MO}_2$.**
By Lemma 2(1)–(2), the left unitor, and the closed adjunction,
$$|[\mathrm{MO}_2, \mathbf{2}]| = |\mathcal{C}(\mathbf{2}, [\mathrm{MO}_2, \mathbf{2}])| = |\mathcal{C}(\mathbf{2} \otimes \mathrm{MO}_2, \mathbf{2})| = |\mathcal{C}(\mathrm{MO}_2, \mathbf{2})| = |\mathrm{MO}_2| = 6.$$
We claim $\mathrm{MO}_2$ is the unique orthomodular lattice of size $6$ up to isomorphism. Indeed, any $6$-element OML consists of $0, 1$, and $4$ other elements partitioned by the fixed-point-free involution $(-)^\perp$ into two pairs $\{a, a^\perp\}$ and $\{b, b^\perp\}$ (if $x = x^\perp$ then $x = x \wedge x^\perp = 0$). If any two distinct elements $u, v \in \{a, a^\perp, b, b^\perp\}$ satisfied $u < v$, then $v \neq u^\perp$ (else $u = u \wedge u^\perp = 0$), so $\{u, v\}$ contains one element from each pair; by orthomodularity $v = u \vee (u^\perp \wedge v)$ with $u^\perp \wedge v \neq 0$, yet $u^\perp \wedge v$ must lie in $\{0, u^\perp, v, v^\perp\}$:
- $u^\perp \wedge v = u^\perp \implies u^\perp \le v \implies 1 = u \vee u^\perp \le v$, impossible;
- $u^\perp \wedge v = v \implies v \le u^\perp \implies u \le u^\perp \implies u = 0$, impossible;
- $u^\perp \wedge v = v^\perp \implies v^\perp \le v \implies v^\perp = 0$, impossible.
(Also exhaustively confirmed in `verify.py`.) Hence $\{a, a^\perp, b, b^\perp\}$ is an antichain, so $[\mathrm{MO}_2, \mathbf{2}] \cong \mathrm{MO}_2$. Fix an isomorphism $\theta : [\mathrm{MO}_2, \mathbf{2}] \xrightarrow{\sim} \mathrm{MO}_2$ in $\mathcal{C}$.

**Step 3: Pure-tensor maps preserve finite joins in each variable.**
For any $X, Y \in \mathcal{C}$ and $(x, y) \in X \times Y$, let $s_{X,Y}(x, y) \in X \otimes Y$ be the unique element (by Lemma 2(1)) such that
$$\overline{s_{X,Y}(x, y)} = (\bar{x} \otimes \bar{y}) \circ \rho_{\mathbf{2}}^{-1} : \mathbf{2} \longrightarrow X \otimes Y.$$
For any $h \in \mathcal{C}(X \otimes Y, \mathbf{2})$ and fixed $y \in Y$, define $f := h \circ (\mathrm{id}_X \otimes \bar{y}) \circ \rho_X^{-1} : X \to \mathbf{2}$. By naturality of $\rho^{-1}$ and bifunctoriality of $\otimes$,
$$f \circ \bar{x} = h \circ (\mathrm{id}_X \otimes \bar{y}) \circ (\bar{x} \otimes \mathrm{id}_{\mathbf{2}}) \circ \rho_{\mathbf{2}}^{-1} = h \circ (\bar{x} \otimes \bar{y}) \circ \rho_{\mathbf{2}}^{-1} = h \circ \overline{s_{X,Y}(x, y)}.$$
By Lemma 2(3) and Lemma 1(1) applied to $f : X \to \mathbf{2}$:
- $\tilde{h}(s_{X,Y}(0, y)) = \tilde{f}(0) = 0$;
- $\tilde{h}(s_{X,Y}(x_1 \vee x_2, y)) = \tilde{f}(x_1 \vee x_2) = \tilde{f}(x_1) \vee \tilde{f}(x_2) = \tilde{h}(s_{X,Y}(x_1, y)) \vee \tilde{h}(s_{X,Y}(x_2, y))$.
Taking $h = h_w$ (Lemma 2(2)) gives, for every $w \in X \otimes Y$,
$$s_{X,Y}(0, y) \le w \quad\text{and}\quad \bigl(s_{X,Y}(x_1 \vee x_2, y) \le w \iff s_{X,Y}(x_1, y) \le w \text{ and } s_{X,Y}(x_2, y) \le w\bigr).$$
Thus $s_{X,Y}(0, y) = 0$ and $s_{X,Y}(x_1 \vee x_2, y) = s_{X,Y}(x_1, y) \vee s_{X,Y}(x_2, y)$. Using $\lambda_Y^{-1}$ and $\lambda_{\mathbf{2}} = \rho_{\mathbf{2}}$, the exact same argument with $g := h \circ (\bar{x} \otimes \mathrm{id}_Y) \circ \lambda_Y^{-1} : Y \to \mathbf{2}$ shows that $s_{X,Y}(x, -)$ also preserves finite joins.

**Step 4: The evaluation pairing is non-degenerate.**
Let $Y = \mathrm{MO}_2$, and let $\mathrm{ev} := \Phi_{[Y,\mathbf{2}], Y, \mathbf{2}}^{-1}(\mathrm{id}_{[Y,\mathbf{2}]}) : [Y, \mathbf{2}] \otimes Y \to \mathbf{2}$ be the counit. Define $p : Y \times Y \to \mathbf{2}$ by
$$p(y, b) := \widetilde{\mathrm{ev}}\bigl(s_{[Y,\mathbf{2}], Y}(\widetilde{\theta^{-1}}(y), b)\bigr).$$
By Lemma 1(1),(6) and Step 3, $p$ belongs to $\mathrm{Bim}(Y, Y; \mathbf{2})$. By Lemma 3, there exists a unique morphism $\pi \in \mathcal{C}(Y, Y)$ such that
$$p(y, b) = 0 \iff \tilde{\pi}(b) \le y^\perp \qquad \text{for all } y, b \in Y.$$
We show that $\tilde{\pi} : Y \to Y$ is surjective. First, suppose $y_1, y_2 \in Y$ satisfy $p(y_1, b) = p(y_2, b)$ for all $b \in Y$. Set $u_i := \Phi_{\mathbf{2}, Y, \mathbf{2}}^{-1}(\theta^{-1} \circ \overline{y_i}) \circ \lambda_Y^{-1} : Y \to \mathbf{2}$ ($i = 1, 2$). By naturality of $\Phi^{-1}$ and $\lambda^{-1}$ and $\lambda_{\mathbf{2}} = \rho_{\mathbf{2}}$,
$$u_i \circ \bar{b} = \mathrm{ev} \circ ((\theta^{-1} \circ \overline{y_i}) \otimes \mathrm{id}_Y) \circ (\mathrm{id}_{\mathbf{2}} \otimes \bar{b}) \circ \lambda_{\mathbf{2}}^{-1} = \mathrm{ev} \circ \bigl((\theta^{-1} \circ \overline{y_i}) \otimes \bar{b}\bigr) \circ \rho_{\mathbf{2}}^{-1} = \mathrm{ev} \circ \overline{s_{[Y,\mathbf{2}], Y}(\widetilde{\theta^{-1}}(y_i), b)}.$$
Hence $\tilde{u}_1(b) = p(y_1, b) = p(y_2, b) = \tilde{u}_2(b)$ for all $b \in Y$, so $u_1 = u_2$ by Lemma 1(4). Since $\lambda_Y^{-1}$, $\Phi_{\mathbf{2}, Y, \mathbf{2}}^{-1}$, $\theta^{-1} \circ -$, and $y \mapsto \bar{y}$ are all bijections, $y_1 = y_2$.

Thus $y \mapsto \{ b \in Y : \tilde{\pi}(b) \le y^\perp \}$ is injective on $Y = \mathrm{MO}_2$. For each atom $a$ of $\mathrm{MO}_2$, comparing $y = a^\perp$ and $y = 1$ yields some $b_a \in \mathrm{MO}_2$ such that $\tilde{\pi}(b_a) \le a$ while $\tilde{\pi}(b_a) \not\le 0$; hence $\tilde{\pi}(b_a) = a$. So all $4$ atoms lie in $\mathrm{im}(\tilde{\pi})$. Since $\tilde{\pi}(0) = 0$ and $\tilde{\pi}(1) \ge \bigvee_{a \in A} a = 1$, we have $\mathrm{im}(\tilde{\pi}) = \mathrm{MO}_2$. (Hence $\tilde{\pi}$ is a bijection permuting the $4$ atoms, and $b \mapsto \tilde{\pi}(b)^\perp$ is also surjective onto $\mathrm{MO}_2$.)

**Step 5: Contradiction at $X = Y = \mathrm{MO}_2$.**
Set $X = Y = \mathrm{MO}_2$ and $W := X \otimes Y \in \mathcal{C}$. For each $h \in \mathcal{C}(W, \mathbf{2})$, write $\hat{h} := \theta \circ \Phi_{X,Y,\mathbf{2}}(h) \in \mathcal{C}(X, Y)$. Then $h \mapsto \hat{h}$ is a bijection $\mathcal{C}(W, \mathbf{2}) \xrightarrow{\sim} \mathcal{C}(X, Y)$, so by Lemma 2(2) and Lemma 4,
$$|W| = |\mathcal{C}(W, \mathbf{2})| = |\mathcal{C}(\mathrm{MO}_2, \mathrm{MO}_2)| = 234.$$
In particular, $W$ is **finite**. Moreover, by naturality of $\Phi^{-1}$ and $\rho^{-1}$,
$$h \circ \overline{s_{X,Y}(x, y)} = \mathrm{ev} \circ \bigl((\Phi_{X,Y,\mathbf{2}}(h) \circ \bar{x}) \otimes \bar{y}\bigr) \circ \rho_{\mathbf{2}}^{-1} = \mathrm{ev} \circ \bigl((\theta^{-1} \circ \overline{\tilde{\hat{h}}(x)}) \otimes \bar{y}\bigr) \circ \rho_{\mathbf{2}}^{-1} = \mathrm{ev} \circ \overline{s_{[Y,\mathbf{2}], Y}(\widetilde{\theta^{-1}}(\tilde{\hat{h}}(x)), y)}.$$
Therefore, for all $h \in \mathcal{C}(W, \mathbf{2})$ and $(x, y) \in X \times Y$:
$$\tilde{h}(s_{X,Y}(x, y)) = p(\tilde{\hat{h}}(x), y) = 0 \iff \tilde{\pi}(y) \le \tilde{\hat{h}}(x)^\perp \iff \tilde{\hat{h}}(x) \le \tilde{\pi}(y)^\perp.$$
Applying this to $h = h_w$ (Lemma 2(2)) and writing $\Xi(w) := \widehat{h_w}$ (a bijection $W \xrightarrow{\sim} \mathcal{C}(\mathrm{MO}_2, \mathrm{MO}_2)$), we obtain:
$$s_{X,Y}(x, y) \le w \iff \widetilde{\Xi(w)}(x) \le \tilde{\pi}(y)^\perp \qquad \text{for all } w \in W,\; (x, y) \in X \times Y.$$
Now, for any $w \in W$, define $w_0 := \bigvee \{ s_{X,Y}(x, y) : (x, y) \in X \times Y,\; s_{X,Y}(x, y) \le w \} \le w$ (exists since $W$ is finite). For all $(x, y)$, $s_{X,Y}(x, y) \le w_0 \iff s_{X,Y}(x, y) \le w$, so $\widetilde{\Xi(w_0)}(x) \le \tilde{\pi}(y)^\perp \iff \widetilde{\Xi(w)}(x) \le \tilde{\pi}(y)^\perp$. Because $\tilde{\pi}(y)^\perp$ ranges over all of $\mathrm{MO}_2$ (Step 4), this implies $\widetilde{\Xi(w_0)}(x) = \widetilde{\Xi(w)}(x)$ for all $x \in \mathrm{MO}_2$, hence $\Xi(w_0) = \Xi(w)$ (Lemma 1(4)), hence $w_0 = w$.

Finally, for all $w_1, w_2 \in W$,
$$\begin{aligned}
w_1 \le w_2
&\iff \forall (x, y) \in X \times Y,\; \bigl(s_{X,Y}(x, y) \le w_1 \implies s_{X,Y}(x, y) \le w_2\bigr) \\
&\iff \forall (x, y) \in X \times Y,\; \bigl(\widetilde{\Xi(w_1)}(x) \le \tilde{\pi}(y)^\perp \implies \widetilde{\Xi(w_2)}(x) \le \tilde{\pi}(y)^\perp\bigr) \\
&\iff \forall x \in \mathrm{MO}_2,\; \widetilde{\Xi(w_2)}(x) \le \widetilde{\Xi(w_1)}(x) \qquad (\text{since } \tilde{\pi}(y)^\perp \text{ covers all of } \mathrm{MO}_2) \\
&\iff \Xi(w_2) \le_{\mathrm{pt}} \Xi(w_1).
\end{aligned}$$
Thus $\Xi$ is an order anti-isomorphism $(W, \le) \cong (\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2), \le_{\mathrm{pt}})^{\mathrm{op}}$, contradicting Lemma 4. $\square$

---

## Secondary Remark (Context on `[RandallF79]`)

Independently of Theorems 1–2, `verify.py` also checks the classical orthogonality-space obstruction on $\mathrm{MO}_2$: equipping the $16$ pairs of atoms of $\mathrm{MO}_2$ with $(x, y) \perp (x', y') \iff (x \perp x' \text{ or } y \perp y')$, its Dedekind–MacNeille closure lattice $\mathcal{C}(\mathrm{MO}_2 \times \mathrm{MO}_2, \perp)$ has `114` elements and fails orthomodularity `128` times (explicit witness: $X = \{(a, b^\perp), (b, a)\} < Y = \{(a, b^\perp), (a^\perp, b^\perp), (b, a), (b, a^\perp), (b, b), (b, b^\perp), (b^\perp, b^\perp)\}$ with $X^\perp \cap Y = \emptyset$, so $X \vee (X^\perp \wedge Y) = X \neq Y$).

## Verification Summary

Run `.venv/bin/python -B -W error -u targets/jacobs-0912.0931-omlatgal-tensor/verify.py`:
- Verifies all OML axioms on $\mathbf{0}, \mathbf{2}, \mathbf{2}^2, \mathbf{2}^3, \mathrm{MO}_2, \mathrm{MO}_3$.
- Exhaustively verifies uniqueness of $\mathrm{MO}_2$ among $6$-element OMLs.
- Independently enumerates Galois connections $(f_*, f^*)$, join-preserving maps $\tilde{f}$, and bimorphisms $b \in \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$; verifies exact count `234`, bijections, order isomorphisms, dagger covariance, `40` atoms, `16` coatoms, `136` join-irreducibles, `16` meet-irreducibles.
- Verifies Step 4 surjectivity over all `234` maps $\tilde{\pi}$ (`24` separating maps, all bijective permutations of the $4$ atoms).
- Verifies Lemma 2(2)–(3) on $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathbf{2})$ and non-commutativity of $\mathrm{End}(I)$ ($s_a \circ t_a \neq t_a \circ s_a$) on $\mathbf{2}^2, \mathbf{2}^3, \mathrm{MO}_2, \mathrm{MO}_3$.
- Verifies the orthoset product remark (`114` elements, `128` orthomodularity failures, explicit witness).
- Self-audits AST for zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`).
