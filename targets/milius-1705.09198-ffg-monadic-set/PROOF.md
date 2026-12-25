# Proof: ffg-Bloom Algebras and ffg-Elgot Algebras Are Monadic over $\mathbf{Set}$

## Theorem

Let $\mathcal{C}$ be an algebraic category — i.e., equivalent over $\mathbf{Set}$ to the Eilenberg–Moore category $\mathbf{Set}^T$ of a finitary monad $T$ on $\mathbf{Set}$ — and let $F : \mathcal{C} \to \mathcal{C}$ be an endofunctor preserving sifted colimits (hence finitary, and preserving reflexive coequalizers and surjective $T$-algebra morphisms). Then:

1. The composite forgetful functor $U \circ V_F : \mathsf{Alg}(F) \to \mathcal{C} \to \mathbf{Set}$ is monadic.
2. The forgetful functor $\mathsf{Bloom}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ is monadic.
3. The forgetful functor $U \circ U_F : \mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathcal{C} \to \mathbf{Set}$ is monadic.

This answers affirmatively both open questions in Milius (`arXiv:1705.09198v4`, *LMCS* `14(3:22):1–32`, 2018, Section 7, p. 28) and Milius–Adámek–Urbat (`arXiv:1911.06346v2`, Section 5, p. 52).

---

## Setup and Notation

Since monadicity (existence of a left adjoint, reflection of isomorphisms, and existence and preservation of coequalizers of split pairs) is invariant under equivalence of categories over $\mathbf{Set}$, we may transport $F$ along the equivalence $\mathcal{C} \simeq \mathbf{Set}^T$ and assume without loss of generality that $\mathcal{C} = \mathbf{Set}^T$, with strict forgetful functor $U : \mathcal{C} \to \mathbf{Set}$.

Write $L : \mathbf{Set} \to \mathcal{C}$ for the left adjoint of $U$ (sending a set $X$ to the free $T$-algebra $LX = (TX, \mu_X)$), with unit $\eta : \mathrm{Id}_{\mathbf{Set}} \to UL$ and counit $\varepsilon : LU \to \mathrm{Id}_{\mathcal{C}}$. (Thus $T = UL$ and $\mu = U\varepsilon L$.) An **ffg object** of $\mathcal{C}$ is an object isomorphic to $LX_0$ for a finite (possibly empty) set $X_0$.

Recall two standard facts about $\mathcal{C} = \mathbf{Set}^T$ for a finitary monad $T$:
- **(F1) Counit as reflexive coequalizer.** For every $T$-algebra $R = (UR, \rho)$, the counit $\varepsilon_R : L(UR) \to R$ is the coequalizer in $\mathcal{C}$ of the parallel pair $(\varepsilon_{LUR}, L(U\varepsilon_R)) : LULUR \rightrightarrows LUR$, which is reflexive via the common section $L\eta_{UR} : LUR \to LULUR$ (since $\varepsilon_{LUR} \cdot L\eta_{UR} = \mathrm{id}_{LUR}$ by a triangle identity and $L(U\varepsilon_R) \cdot L\eta_{UR} = L(U\varepsilon_R \cdot \eta_{UR}) = \mathrm{id}_{LUR}$). Moreover, $U\varepsilon_R$ is surjective (split epi via $\eta_{UR}$).
- **(F2) Regular epis = surjective $T$-algebra morphisms.** Every coequalizer in $\mathcal{C}$ is a reflexive coequalizer when presented via its kernel pair: if $c : B \to C$ is a coequalizer in $\mathcal{C}$ and $p_1, p_2 : R \rightrightarrows B$ is its kernel pair (pullback of $c$ along $c$, with $UR = \{(x, y) \in UB \times UB \mid Uc(x) = Uc(y)\}$ and pointwise $T$-algebra structure), then $(p_1, p_2)$ is reflexive via the diagonal $\Delta_B = \langle \mathrm{id}_B, \mathrm{id}_B \rangle : B \to R$, and $c$ is the coequalizer of $(p_1, p_2)$ in $\mathcal{C}$ (indeed, $c$ is a regular epimorphism in a category with kernel pairs, hence the coequalizer of its kernel pair). Also, $U$ preserves reflexive coequalizers (since $U$ preserves all sifted colimits), so every reflexive coequalizer in $\mathcal{C}$ is mapped by $U$ to a coequalizer, hence a surjection, in $\mathbf{Set}$. Conversely, every surjective $T$-algebra morphism $q : B \twoheadrightarrow C$ is the coequalizer of its reflexive kernel pair $(p_1, p_2)$ in $\mathcal{C}$ (if $h : B \to D$ in $\mathcal{C}$ satisfies $h \cdot p_1 = h \cdot p_2$, then $Uh$ factors uniquely in $\mathbf{Set}$ as $\bar{h} \cdot Uq$, and $\bar{h}$ is a $T$-algebra morphism because $Uq$ and hence $TUq$ are surjective).

We also recall Beck's Monadicity Theorem (Borceux Vol. 2, Theorem 4.4.4): a functor $G : \mathcal{D} \to \mathbf{Set}$ is strictly monadic if it has a left adjoint and strictly creates coequalizers of $G$-split pairs — that is, for every parallel pair $f, g : X \rightrightarrows Y$ in $\mathcal{D}$ and every split coequalizer $(C, c, s, t)$ of $(Gf, Gg)$ in $\mathbf{Set}$, meaning maps $c : GY \to C$, $s : C \to GY$, $t : GY \to GX$ with
$$c \cdot Gf = c \cdot Gg, \qquad c \cdot s = \mathrm{id}_C, \qquad Gg \cdot t = \mathrm{id}_{GY}, \qquad Gf \cdot t = s \cdot c,$$
there exist a unique object $\bar{C} \in \mathcal{D}$ with $G\bar{C} = C$ and a unique morphism $\bar{c} : Y \to \bar{C}$ in $\mathcal{D}$ with $G\bar{c} = c$, and moreover $\bar{c}$ is a coequalizer of $(f, g)$ in $\mathcal{D}$.

---

## Part 1: $\mathsf{Alg}(F) \to \mathbf{Set}$ Is Monadic

**Left adjoint.** Since $T$ is finitary, $\mathcal{C} = \mathbf{Set}^T$ is locally finitely presentable (in particular cocomplete). Since $F$ preserves sifted colimits, it preserves filtered colimits (every filtered category is sifted), so $F$ is finitary. By Barr's theorem (1970), the forgetful functor $V_F : \mathsf{Alg}(F) \to \mathcal{C}$ has a left adjoint $L_F$ (given on $Y \in \mathcal{C}$ by the $\omega$-chain $Y_0 = Y$, $Y_{n+1} = Y + FY_n$). Therefore $U \circ V_F$ has left adjoint $L_F \circ L$.

**Strict creation of $(U \circ V_F)$-split coequalizers.** Let $f, g : (A, a) \rightrightarrows (B, b)$ be morphisms in $\mathsf{Alg}(F)$ (so $f \cdot a = b \cdot Ff$ and $g \cdot a = b \cdot Fg$), and let
$$UA \underset{Ug}{\overset{Uf}{\rightrightarrows}} UB \xrightarrow{c_0} C$$
be a split coequalizer in $\mathbf{Set}$, with maps $s : C \to UB$ and $t : UB \to UA$ satisfying
$$c_0 \cdot Uf = c_0 \cdot Ug, \qquad c_0 \cdot s = \mathrm{id}_C, \qquad Ug \cdot t = \mathrm{id}_{UB}, \qquad Uf \cdot t = s \cdot c_0.$$

1. **Unique $T$-algebra structure on $C$.** Since $U : \mathbf{Set}^T \to \mathbf{Set}$ is strictly monadic, it strictly creates split coequalizers: there is a unique $T$-algebra structure $\xi : TC \to C$ making $c_0$ a morphism $c : B \to C$ in $\mathcal{C}$ (with $C$ now denoting $(C, \xi)$), and $c$ is a coequalizer of $(f, g)$ in $\mathcal{C}$. (Note: if $C = \emptyset$, then $c_0 : UB \to \emptyset$ forces $UB = \emptyset$; since $B$ is a $T$-algebra with empty carrier, $T\emptyset = \emptyset$ and $\xi = \mathrm{id}_\emptyset$ is unique.)

2. **Extending the set splittings to free $T$-algebras.** Let $\tilde{t} : L(UB) \to A$ and $\tilde{s} : LC \to B$ be the unique morphisms in $\mathcal{C}$ extending $t : UB \to UA$ and $s : C \to UB$, i.e., $U\tilde{t} \cdot \eta_{UB} = t$ and $U\tilde{s} \cdot \eta_C = s$. We verify two identities in $\mathcal{C}$ by precomposing their underlying maps with $\eta_{UB}$:
   - $g \cdot \tilde{t} = \varepsilon_B : L(UB) \to B$, because
     $$U(g \cdot \tilde{t}) \cdot \eta_{UB} = Ug \cdot t = \mathrm{id}_{UB} = U\varepsilon_B \cdot \eta_{UB}$$
     (by the triangle identity for $L \dashv U$).
   - $f \cdot \tilde{t} = \tilde{s} \cdot Lc_0 : L(UB) \to B$, because
     $$U(f \cdot \tilde{t}) \cdot \eta_{UB} = Uf \cdot t = s \cdot c_0 = U\tilde{s} \cdot \eta_C \cdot c_0 = U\tilde{s} \cdot ULc_0 \cdot \eta_{UB} = U(\tilde{s} \cdot Lc_0) \cdot \eta_{UB}$$
     (by naturality of $\eta$).

3. **Factoring $c \cdot b \cdot F\varepsilon_B$ through $F(Lc_0)$.** Using $b \cdot Fg = g \cdot a$, $c \cdot g = c \cdot f$, and $f \cdot a = b \cdot Ff$:
   $$c \cdot b \cdot F\varepsilon_B
   = c \cdot b \cdot Fg \cdot F\tilde{t}
   = c \cdot g \cdot a \cdot F\tilde{t}
   = c \cdot f \cdot a \cdot F\tilde{t}
   = c \cdot b \cdot Ff \cdot F\tilde{t}
   = c \cdot b \cdot F\tilde{s} \cdot F(Lc_0).$$

4. **Descending to the kernel pair of $c$.** Let $p_1, p_2 : R \rightrightarrows B$ be the kernel pair of $c : B \to C$ in $\mathcal{C}$. Since $c_0 \cdot Up_1 = c_0 \cdot Up_2$ in $\mathbf{Set}$, we have $Lc_0 \cdot L(Up_1) = Lc_0 \cdot L(Up_2)$ in $\mathcal{C}$. By naturality of $\varepsilon : LU \to \mathrm{Id}_{\mathcal{C}}$, we have $p_i \cdot \varepsilon_R = \varepsilon_B \cdot L(Up_i)$ for $i = 1, 2$. Therefore:
   \begin{align*}
     c \cdot b \cdot Fp_1 \cdot F\varepsilon_R
     &= c \cdot b \cdot F\varepsilon_B \cdot F(LUp_1)
      = c \cdot b \cdot F\tilde{s} \cdot F(Lc_0 \cdot LUp_1) \\
     &= c \cdot b \cdot F\tilde{s} \cdot F(Lc_0 \cdot LUp_2)
      = c \cdot b \cdot F\varepsilon_B \cdot F(LUp_2)
      = c \cdot b \cdot Fp_2 \cdot F\varepsilon_R.
   \end{align*}
   By (F1), $\varepsilon_R$ is a reflexive coequalizer in $\mathcal{C}$. Since $F$ preserves sifted colimits, it preserves reflexive coequalizers, so $F\varepsilon_R$ is a coequalizer and hence an epimorphism in $\mathcal{C}$. Canceling $F\varepsilon_R$ yields
   $$c \cdot b \cdot Fp_1 = c \cdot b \cdot Fp_2.$$

5. **Unique $F$-algebra structure on $C$.** By (F2), $c : B \to C$ is the coequalizer of the reflexive pair $(p_1, p_2)$ in $\mathcal{C}$. Since $F$ preserves reflexive coequalizers, $Fc : FB \to FC$ is the coequalizer of $(Fp_1, Fp_2)$ in $\mathcal{C}$. Since $c \cdot b \cdot Fp_1 = c \cdot b \cdot Fp_2$, there exists a unique morphism $\gamma : FC \to C$ in $\mathcal{C}$ such that
   $$\gamma \cdot Fc = c \cdot b.$$
   Thus $((C, \xi), \gamma)$ is the unique object of $\mathsf{Alg}(F)$ with underlying set $C$ such that $c_0$ lifts to a morphism $c : (B, b) \to (C, \gamma)$ in $\mathsf{Alg}(F)$ (the lift is unique since $U \circ V_F$ is faithful).

6. **Coequalizer universal property in $\mathsf{Alg}(F)$.** Let $m : (B, b) \to (D, d)$ in $\mathsf{Alg}(F)$ satisfy $m \cdot f = m \cdot g$. Since $c$ is a coequalizer of $(f, g)$ in $\mathcal{C}$, there is a unique morphism $h : C \to D$ in $\mathcal{C}$ with $h \cdot c = m$. Then
   $$h \cdot \gamma \cdot Fc = h \cdot c \cdot b = m \cdot b = d \cdot Fm = d \cdot F(h \cdot c) = d \cdot Fh \cdot Fc.$$
   Since $Fc$ is a coequalizer and thus epimorphic, $h \cdot \gamma = d \cdot Fh$. Hence $h$ is the unique morphism $(C, \gamma) \to (D, d)$ in $\mathsf{Alg}(F)$ with $h \cdot c = m$.

By Beck's Monadicity Theorem, $U \circ V_F : \mathsf{Alg}(F) \to \mathbf{Set}$ is strictly monadic. $\square$

*(Remark: This does not require `F` to be a lifting of a set functor; it holds for arbitrary sifted-colimit-preserving endofunctors such as $F(A) = A \otimes A$ on $\mathbf{Ab}$ or $F(M) = M \sqcup M$ on $\mathbf{Mon}$.)*

---

## Part 2: $\mathsf{Bloom}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ Is Monadic

Under the standing assumptions of `arXiv:1705.09198v4` / *LMCS* 2018 Section 4 (Assumption 4.1, p. 18: $\mathcal{C} \simeq \mathbf{Set}^T$ and $F$ preserves sifted colimits), the initial ffg-Bloom algebra $(\phi F, \zeta^{-1})$ exists as an object of $\mathsf{Alg}(F)$, and Proposition 4.5 (VoR pp. 19–20) gives an isomorphism of categories over $\mathbf{Set}$:
$$\mathsf{Bloom}^{\mathrm{ffg}}(F) \cong (\phi F, \zeta^{-1}) / \mathsf{Alg}(F),$$
under which the forgetful functor to $\mathbf{Set}$ is the composite $G := U \circ V_F \circ \Pi$, where $\Pi : (\phi F, \zeta^{-1}) / \mathsf{Alg}(F) \to \mathsf{Alg}(F)$ is the coslice projection.

1. **Left adjoint.** By Part 1, $U \circ V_F : \mathsf{Alg}(F) \to \mathbf{Set}$ is monadic with a finitary monad (since $V_F$ creates filtered colimits and $U$ preserves filtered colimits), so $\mathsf{Alg}(F)$ is locally finitely presentable and in particular has binary coproducts. Let $L_1 = L_F \circ L : \mathbf{Set} \to \mathsf{Alg}(F)$ be the left adjoint of $U \circ V_F$. For each set $X$, the object
   $$\mathrm{inl} : (\phi F, \zeta^{-1}) \longrightarrow (\phi F, \zeta^{-1}) + L_1 X$$
   in $(\phi F, \zeta^{-1}) / \mathsf{Alg}(F)$ is free on $X$: for any object $h : (\phi F, \zeta^{-1}) \to (A, a)$, coslice morphisms $\mathrm{inl} \to h$ are $F$-algebra morphisms $k : (\phi F, \zeta^{-1}) + L_1 X \to (A, a)$ with $k \cdot \mathrm{inl} = h$, which correspond naturally and bijectively (via precomposition with $\mathrm{inr}$) to $F$-algebra morphisms $L_1 X \to (A, a)$, hence to set maps $X \to (U \circ V_F)(A, a) = G(A, a, h)$.

2. **Strict creation of $G$-split coequalizers.** Let $f, g : ((A, a), h_A) \rightrightarrows ((B, b), h_B)$ be parallel morphisms in $(\phi F, \zeta^{-1}) / \mathsf{Alg}(F)$ (so $f \cdot h_A = h_B = g \cdot h_A$), and let $UA \rightrightarrows UB \xrightarrow{c_0} C$ be a split coequalizer in $\mathbf{Set}$. By Part 1, there exist a unique object $((C, \xi), \gamma) \in \mathsf{Alg}(F)$ over $C$ and a unique morphism $c : (B, b) \to (C, \gamma)$ in $\mathsf{Alg}(F)$ over $c_0$, and $c$ is the coequalizer of $(f, g)$ in $\mathsf{Alg}(F)$. For $c$ to be a morphism in the coslice category from $((B, b), h_B)$ to $((C, \gamma), h_C)$, the structure map must uniquely be $h_C := c \cdot h_B$. With this unique choice, $c$ is a morphism in the coslice category with $c \cdot f = c \cdot g$. If $m : ((B, b), h_B) \to ((D, d), h_D)$ is any coslice morphism with $m \cdot f = m \cdot g$, Part 1 yields a unique $F$-algebra morphism $k : (C, \gamma) \to (D, d)$ with $k \cdot c = m$, and
   $$k \cdot h_C = k \cdot c \cdot h_B = m \cdot h_B = h_D,$$
   so $k$ is the unique coslice morphism with $k \cdot c = m$.

By Beck's Monadicity Theorem, $G$ (and hence $\mathsf{Bloom}^{\mathrm{ffg}}(F) \to \mathbf{Set}$) is strictly monadic. $\square$

---

## Part 3: $\mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ Is Monadic

Recall from `arXiv:1911.06346v2` (Section 2.4 Eq. (2.1), Notation 3.1, Definition 3.2, and Definition 4.3, pp. 8, 15–16, 21) that an **ffg-Elgot algebra** for $F$ is a triple $(A, a, \dagger)$ where $(A, a)$ is an $F$-algebra and $\dagger$ assigns to every **ffg-equation** $e : X \to FX + A$ ($X$ an ffg object of $\mathcal{C}$, $A$ arbitrary) a morphism $e^\dagger : X \to A$ satisfying:
- **Solution:** $e^\dagger = [a, \mathrm{id}_A] \cdot (Fe^\dagger + \mathrm{id}_A) \cdot e$;
- **Weak Functoriality:** for ffg objects $X, Y, Z$, equations $e : X \to FX + Z$ and $f : Y \to FY + Z$, a morphism $m : X \to Y$ in $\mathcal{C}$ with $(Fm + \mathrm{id}_Z) \cdot e = f \cdot m$, and any morphism $h : Z \to A$ in $\mathcal{C}$, one has $(h \bullet f)^\dagger \cdot m = (h \bullet e)^\dagger$;
- **Compositionality:** for ffg objects $X, Y$ and equations $e : X \to FX + Y$ and $f : Y \to FY + A$, one has $(f^\dagger \bullet e)^\dagger = (e \sq f)^\dagger \cdot \mathrm{inl}$.

Here, for $e : X \to FX + A$ and $h : A \to B$, $h \bullet e := (FX + h) \cdot e : X \to FX + B$; and for $e : X \to FX + Y$ and $f : Y \to FY + Z$,
$$e \sq f := (\mathrm{can} + \mathrm{id}_Z) \cdot (FX + f) \cdot [e, \mathrm{inr}] : X + Y \to F(X + Y) + Z,$$
where $\mathrm{can} = [F\mathrm{inl}, F\mathrm{inr}] : FX + FY \to F(X + Y)$. Immediately from functoriality of $+$:
- **(P1)** $s \bullet (r \bullet e) = (s \cdot r) \bullet e$ for $e : X \to FX + A$, $r : A \to B$, $s : B \to C$;
- **(P2)** $s \bullet (e \sq f) = e \sq (s \bullet f)$ for $e : X \to FX + Y$, $f : Y \to FY + A$, $s : A \to B$.

A morphism $m : (A, a, \dagger) \to (B, b, \ddagger)$ in $\mathsf{Elg}^{\mathrm{ffg}}(F)$ is an $F$-algebra morphism preserving solutions: $m \cdot e^\dagger = (m \bullet e)^\ddagger$ for all ffg-equations $e : X \to FX + A$.

### Key Lemma (Finite-Chain Congruence for Coproduct Quotients)

Let $c : B \to C$ be a reflexive coequalizer (equivalently, surjective morphism) in $\mathcal{C} = \mathbf{Set}^T$ with kernel pair $p_1, p_2 : R \rightrightarrows B$, and let $W \in \mathcal{C}$ be any object. Set
$$u := \mathrm{id}_W + p_1, \qquad v := \mathrm{id}_W + p_2 : W + R \rightrightarrows W + B.$$
Let $S := \{(Uu(z), Uv(z)) \mid z \in U(W + R)\} \subseteq U(W + B)^2$, and let $S^+ := \bigcup_{k \ge 1} S^k$ be its transitive closure (where $S^1 = S$ and $S^{k+1} = \{(x, z) \mid \exists y,\, (x, y) \in S^k \land (y, z) \in S\}$). Then:

1. $\mathrm{id}_W + c : W + B \to W + C$ is the coequalizer of $(u, v)$ in $\mathcal{C}$ (and is a reflexive coequalizer, hence $U(\mathrm{id}_W + c)$ is surjective).
2. $S^+ = \ker(U(\mathrm{id}_W + c)) := \{(x, y) \in U(W + B)^2 \mid U(\mathrm{id}_W + c)(x) = U(\mathrm{id}_W + c)(y)\}$.

*Proof of Key Lemma.*
(1) Clearly $(\mathrm{id}_W + c) \cdot u = \mathrm{id}_W + c p_1 = \mathrm{id}_W + c p_2 = (\mathrm{id}_W + c) \cdot v$. Given any $h : W + B \to D$ in $\mathcal{C}$ with $h \cdot u = h \cdot v$, precomposing with $\mathrm{inr}_R : R \to W + R$ yields $(h \cdot \mathrm{inr}_B) \cdot p_1 = (h \cdot \mathrm{inr}_B) \cdot p_2$. By (F2), $c = \mathrm{coeq}(p_1, p_2)$, so there is a unique $h_2 : C \to D$ with $h_2 \cdot c = h \cdot \mathrm{inr}_B$. Then $\bar{h} := [h \cdot \mathrm{inl}_W, h_2] : W + C \to D$ is the unique morphism in $\mathcal{C}$ satisfying $\bar{h} \cdot (\mathrm{id}_W + c) = h$. Moreover, $(u, v)$ is reflexive via $\mathrm{id}_W + \Delta_B : W + B \to W + R$, so $\mathrm{id}_W + c$ is a reflexive coequalizer, and by (F2) $U(\mathrm{id}_W + c)$ is surjective.

(2) Write $E := \ker(U(\mathrm{id}_W + c))$. Since $(\mathrm{id}_W + c) \cdot u = (\mathrm{id}_W + c) \cdot v$, we have $S \subseteq E$. Since $E$ is an equivalence relation, $S^+ \subseteq E$.

For the reverse inclusion, we show $S^+$ is a congruence on $W + B = (U(W+B), \alpha)$:
- **Reflexive:** for $x \in U(W+B)$, $z = U(\mathrm{id}_W + \Delta_B)(x)$ gives $(Uu(z), Uv(z)) = (x, x) \in S$. Thus $S^1 \subseteq S^2 \subseteq S^3 \subseteq \cdots$.
- **Symmetric:** $\mathrm{swap}_B := \langle p_2, p_1 \rangle : R \to R$ satisfies $u \cdot (\mathrm{id}_W + \mathrm{swap}_B) = v$ and $v \cdot (\mathrm{id}_W + \mathrm{swap}_B) = u$, so $S$ (and hence every $S^k$, and $S^+$) is symmetric.
- **Transitive:** by definition of $S^+$.
- **$T$-subalgebra of $(W+B) \times (W+B)$:** if $U(W+B) = \emptyset$, then $S = S^+ = E = \emptyset$ and (2) is trivial. Otherwise, let $\mathrm{pr}_1, \mathrm{pr}_2 : S^+ \to U(W+B)$ be the projections, and take any $w \in T(S^+)$. Since $S^+ = \bigcup_{k \ge 1} S^k$ is a directed union and $T$ is finitary (preserves filtered colimits), there exists $k \ge 1$ such that $w \in T(S^k)$ (identifying $T(S^k)$ with its image under the inclusion $S^k \hookrightarrow S^+$, which is a split monomorphism whenever $S^k$ is non-empty — and $S^k$ is non-empty because $U(W+B)$ is non-empty and $S$ is reflexive!). Let
  $$P_k := \{(z_0, \dots, z_{k-1}) \in U(W+R)^k \mid Uv(z_j) = Uu(z_{j+1}) \text{ for all } 0 \le j < k - 1\},$$
  with projections $\pi_j : P_k \to U(W+R)$ and endpoint map $q_k : P_k \to S^k$, $(z_0, \dots, z_{k-1}) \mapsto (Uu(z_0), Uv(z_{k-1}))$. By definition of $S^k$, $q_k$ is surjective in $\mathbf{Set}$, so it has a section, hence $Tq_k : T(P_k) \twoheadrightarrow T(S^k)$ is surjective. Choose $\tilde{w} \in T(P_k)$ with $Tq_k(\tilde{w}) = w$. Writing $\rho : T(U(W+R)) \to U(W+R)$ for the $T$-algebra structure on $W + R$, set $a_j := \rho(T\pi_j(\tilde{w})) \in U(W+R)$ for $0 \le j < k$. Since $u$ and $v$ are $T$-algebra morphisms:
  - For $0 \le j < k - 1$: $Uv(a_j) = \alpha(T(Uv \cdot \pi_j)(\tilde{w})) = \alpha(T(Uu \cdot \pi_{j+1})(\tilde{w})) = Uu(a_{j+1})$.
  - $Uu(a_0) = \alpha(T(Uu \cdot \pi_0)(\tilde{w})) = \alpha(T(\mathrm{pr}_1 \cdot q_k)(\tilde{w})) = \alpha(T\mathrm{pr}_1(w))$.
  - $Uv(a_{k-1}) = \alpha(T(Uv \cdot \pi_{k-1})(\tilde{w})) = \alpha(T(\mathrm{pr}_2 \cdot q_k)(\tilde{w})) = \alpha(T\mathrm{pr}_2(w))$.

  Hence $(\alpha(T\mathrm{pr}_1(w)), \alpha(T\mathrm{pr}_2(w))) = (Uu(a_0), Uv(a_{k-1})) \in S^k \subseteq S^+$.

Therefore the quotient set $Q := U(W+B) / S^+$ (with quotient map $q_0 : U(W+B) \twoheadrightarrow Q$) carries a unique $T$-algebra structure $\alpha_Q : TQ \to Q$ making $q_0$ a $T$-algebra morphism $q : W + B \to Q$: pick a section $\sigma : Q \to U(W+B)$ of $q_0$ and set $\alpha_Q(x) := q_0(\alpha(T\sigma(x)))$. This is independent of $\sigma$ (for any $\sigma_1, \sigma_2 : Y \to U(W+B)$ with $q_0 \cdot \sigma_1 = q_0 \cdot \sigma_2$, the pairing $\langle \sigma_1, \sigma_2 \rangle$ factors through $S^+$, so $q_0 \cdot \alpha \cdot T\sigma_1 = q_0 \cdot \alpha \cdot T\sigma_2$), which simultaneously shows $q_0 \cdot \alpha = \alpha_Q \cdot Tq_0$ (take $\sigma_1 = \sigma \cdot q_0$, $\sigma_2 = \mathrm{id}_{U(W+B)}$); the monad unit and associativity laws for $\alpha_Q$ then follow from those for $\alpha$ via the surjectivity of $q_0$ and $T^2 q_0$ (or via the section $\sigma$). Since $S \subseteq S^+$, we have $q \cdot u = q \cdot v$. By (1), there is a unique morphism $r : W + C \to Q$ in $\mathcal{C}$ with $r \cdot (\mathrm{id}_W + c) = q$. Thus, if $(x, y) \in E$, then $q_0(x) = Ur(U(\mathrm{id}_W + c)(x)) = Ur(U(\mathrm{id}_W + c)(y)) = q_0(y)$, so $(x, y) \in S^+$. Hence $S^+ = E$. $\square$

*(Remark: Even when $W = FX$ is a monoid and $B = \mathbb{Z}/2$, $S$ itself can fail to be transitive — we must take $S^+$. For instance, for $FX = \langle x, y \mid x^2 = y^2 \rangle$, $B = \mathbb{Z}/2 = \{1, b\}$, $C = \{1\}$, the pair $(xbx, yby)$ lies in $S^2 \setminus S$; see `verify.py`.)*

### Proof of Part 3

**Left adjoint.** By Milius–Adámek–Urbat (`arXiv:1911.06346v2`, Theorem 4.26(1), pp. 48–49), $U_F : \mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathcal{C}$ has a left adjoint (in fact, for every free $T$-algebra $LX$, the free ffg-Elgot algebra on $LX$ — and hence on the set $X$ — is $\phi(F(-) + LX)$ by Theorem 4.24, p. 45). Composing with $L : \mathbf{Set} \to \mathcal{C}$ gives a left adjoint to $U \circ U_F$.

**Strict creation of $(U \circ U_F)$-split coequalizers.** Let $f, g : (A, a, \dagger) \rightrightarrows (B, b, \ddagger)$ be morphisms in $\mathsf{Elg}^{\mathrm{ffg}}(F)$, and let
$$UA \underset{Ug}{\overset{Uf}{\rightrightarrows}} UB \xrightarrow{c_0} C$$
be a split coequalizer in $\mathbf{Set}$, with $s : C \to UB$ and $t : UB \to UA$ satisfying
$$c_0 \cdot Uf = c_0 \cdot Ug, \qquad c_0 \cdot s = \mathrm{id}_C, \qquad Ug \cdot t = \mathrm{id}_{UB}, \qquad Uf \cdot t = s \cdot c_0.$$

By Part 1, there is a unique object $((C, \xi), \gamma) \in \mathsf{Alg}(F)$ with underlying set $C$ such that $c_0$ lifts to an $F$-algebra morphism $c : (B, b) \to (C, \gamma)$, and $c$ is the coequalizer of $(f, g)$ in $\mathcal{C}$ and in $\mathsf{Alg}(F)$. Let $p_1, p_2 : R \rightrightarrows B$ be the kernel pair of $c$ in $\mathcal{C}$, with $UR = \{(x, y) \in UB \times UB \mid c_0(x) = c_0(y)\}$.

**Step 1: Definition of the solution operator $\ast$ on $(C, \gamma)$.** Given any ffg-equation $e : X \to FX + C$, we have an isomorphism $X \cong LX_0$ for a finite set $X_0$; replacing $X$ via this isomorphism (or working directly with the free algebra $LX_0$), we may treat $X = LX_0$ as projective with respect to surjective $T$-algebra morphisms. By Key Lemma (1) with $W = FX$, the map $U(\mathrm{id}_{FX} + c) : U(FX + B) \twoheadrightarrow U(FX + C)$ is surjective. Hence we can lift $Ue \cdot \eta_{X_0} : X_0 \to U(FX + C)$ along $U(\mathrm{id}_{FX} + c)$ to a map $X_0 \to U(FX + B)$, whose unique extension to $\mathcal{C}$ is an ffg-equation $\hat{e} : X \to FX + B$ satisfying $c \bullet \hat{e} = e$. We define
$$e^\ast := c \cdot \hat{e}^\ddagger : X \to C.$$

**Step 2: Independence of the choice of lift $\hat{e}$.** Define two morphisms $\tilde{\alpha}, \tilde{\beta} : L(UR) \rightrightarrows A$ in $\mathcal{C}$ as the unique extensions of the set maps $\alpha_0, \beta_0 : UR \to UA$ given by
$$\alpha_0(x, y) := t(x), \qquad \beta_0(x, y) := t(y) \qquad ((x, y) \in UR).$$
We verify three identities in $\mathcal{C}$ on the generators $\eta_{UR}(x, y)$ ($(x, y) \in UR$):
- $g \cdot \tilde{\alpha} = p_1 \cdot \varepsilon_R$, since $Ug(t(x)) = x = Up_1(x, y) = U(p_1 \cdot \varepsilon_R)(\eta_{UR}(x, y))$;
- $g \cdot \tilde{\beta} = p_2 \cdot \varepsilon_R$, since $Ug(t(y)) = y = Up_2(x, y) = U(p_2 \cdot \varepsilon_R)(\eta_{UR}(x, y))$;
- $f \cdot \tilde{\alpha} = f \cdot \tilde{\beta}$, since $Uf(t(x)) = s(c_0(x)) = s(c_0(y)) = Uf(t(y))$ (as $(x, y) \in UR \iff c_0(x) = c_0(y)$).

Now let $\hat{e}_1, \hat{e}_2 : X \to FX + B$ (with $X = LX_0$, $X_0$ finite) be any two lifts of $e$, so $c \bullet \hat{e}_1 = e = c \bullet \hat{e}_2$. If $X_0 = \emptyset$, then $X = L\emptyset$ is initial in $\mathcal{C}$, so $\hat{e}_1 = \hat{e}_2$ immediately. Otherwise $X_0$ is finite and non-empty. Write $u := \mathrm{id}_{FX} + p_1$ and $v := \mathrm{id}_{FX} + p_2 : FX + R \rightrightarrows FX + B$, and let $S, S^+$ be as in the Key Lemma (with $W = FX$). For each $x \in X_0$, we have
$$U(\mathrm{id}_{FX} + c)(U\hat{e}_1(\eta_{X_0}(x))) = Ue(\eta_{X_0}(x)) = U(\mathrm{id}_{FX} + c)(U\hat{e}_2(\eta_{X_0}(x))),$$
so by Key Lemma (2), $(U\hat{e}_1(\eta_{X_0}(x)), U\hat{e}_2(\eta_{X_0}(x))) \in S^{k_x}$ for some integer $k_x \ge 1$. Since $X_0$ is finite, let $K := \max_{x \in X_0} k_x \ge 1$. Because $S$ is reflexive, $S^{k_x} \subseteq S^K$ for every $x \in X_0$. Thus, for each $x \in X_0$, there exist elements
$$U\hat{e}_1(\eta_{X_0}(x)) = w_0(x), w_1(x), \dots, w_K(x) = U\hat{e}_2(\eta_{X_0}(x)) \in U(FX + B)$$
and elements $z_0(x), \dots, z_{K-1}(x) \in U(FX + R)$ such that $Uu(z_i(x)) = w_i(x)$ and $Uv(z_i(x)) = w_{i+1}(x)$ for all $0 \le i < K$. Let $e^{(i)} : X \to FX + B$ ($0 \le i \le K$) and $\hat{z}_i : X \to FX + R$ ($0 \le i < K$) be the unique morphisms in $\mathcal{C}$ extending $w_i$ and $z_i$. Checked on generators $\eta_{X_0}(x)$, we have $e^{(0)} = \hat{e}_1$, $e^{(K)} = \hat{e}_2$, and for each $0 \le i < K$:
$$p_1 \bullet \hat{z}_i = u \cdot \hat{z}_i = e^{(i)}, \qquad p_2 \bullet \hat{z}_i = v \cdot \hat{z}_i = e^{(i+1)}.$$

By (F1), $\varepsilon_R : L(UR) \to R$ is a reflexive coequalizer in $\mathcal{C}$. As in Key Lemma (1), the functor $FX + (-)$ preserves reflexive coequalizers, so $\mathrm{id}_{FX} + \varepsilon_R : FX + L(UR) \to FX + R$ is a reflexive coequalizer in $\mathcal{C}$, and hence $U(\mathrm{id}_{FX} + \varepsilon_R)$ is surjective by (F2). Since $X = LX_0$ is free, each $\hat{z}_i$ lifts to an ffg-equation $\tilde{w}_i : X \to FX + L(UR)$ with $\varepsilon_R \bullet \tilde{w}_i = \hat{z}_i$. Note that $\tilde{\alpha} \bullet \tilde{w}_i, \tilde{\beta} \bullet \tilde{w}_i : X \to FX + A$ are ffg-equations in $(A, a, \dagger)$. Using (P1), the three identities for $(\tilde{\alpha}, \tilde{\beta})$, the fact that $f$ and $g$ are solution-preserving, and $c \cdot f = c \cdot g$, we compute for every $0 \le i < K$:
\begin{align*}
  c \cdot (e^{(i)})^\ddagger
  &= c \cdot (p_1 \bullet (\varepsilon_R \bullet \tilde{w}_i))^\ddagger
   = c \cdot ((p_1 \cdot \varepsilon_R) \bullet \tilde{w}_i)^\ddagger \\
  &= c \cdot ((g \cdot \tilde{\alpha}) \bullet \tilde{w}_i)^\ddagger
   = c \cdot (g \bullet (\tilde{\alpha} \bullet \tilde{w}_i))^\ddagger
   = c \cdot g \cdot (\tilde{\alpha} \bullet \tilde{w}_i)^\dagger \\
  &= c \cdot f \cdot (\tilde{\alpha} \bullet \tilde{w}_i)^\dagger
   = c \cdot (f \bullet (\tilde{\alpha} \bullet \tilde{w}_i))^\ddagger
   = c \cdot ((f \cdot \tilde{\alpha}) \bullet \tilde{w}_i)^\ddagger \\
  &= c \cdot ((f \cdot \tilde{\beta}) \bullet \tilde{w}_i)^\ddagger
   = c \cdot (f \bullet (\tilde{\beta} \bullet \tilde{w}_i))^\ddagger
   = c \cdot f \cdot (\tilde{\beta} \bullet \tilde{w}_i)^\dagger \\
  &= c \cdot g \cdot (\tilde{\beta} \bullet \tilde{w}_i)^\dagger
   = c \cdot (g \bullet (\tilde{\beta} \bullet \tilde{w}_i))^\ddagger
   = c \cdot ((g \cdot \tilde{\beta}) \bullet \tilde{w}_i)^\ddagger \\
  &= c \cdot ((p_2 \cdot \varepsilon_R) \bullet \tilde{w}_i)^\ddagger
   = c \cdot (p_2 \bullet (\varepsilon_R \bullet \tilde{w}_i))^\ddagger
   = c \cdot (e^{(i+1)})^\ddagger.
\end{align*}
By induction on $i$, $c \cdot \hat{e}_1^\ddagger = c \cdot (e^{(0)})^\ddagger = c \cdot (e^{(K)})^\ddagger = c \cdot \hat{e}_2^\ddagger$. Thus $e^\ast$ is well-defined.

*(Note: if $X$ is only isomorphic to $LX_0$ via $\varphi : LX_0 \xrightarrow{\sim} X$, then lifting along surjective $T$-algebra morphisms works via $\varphi$, and the finite-chain argument applies identically using the finite generating set $\varphi(\eta_{X_0}(X_0))$.)*

**Step 3: $c$ is solution-preserving.** For any ffg-equation $e : X \to FX + B$, $e$ itself is a lift of $c \bullet e : X \to FX + C$, so by well-definedness of $\ast$, $(c \bullet e)^\ast = c \cdot e^\ddagger$.

**Step 4: Verification of the ffg-Elgot axioms for $(C, \gamma, \ast)$.**
- **Solution:** Given an ffg-equation $e : X \to FX + C$, pick a lift $\hat{e} : X \to FX + B$ with $(FX + c) \cdot \hat{e} = e$. Then $e^\ast = c \cdot \hat{e}^\ddagger$, and using $\gamma \cdot Fc = c \cdot b$ (so $[\gamma, \mathrm{id}_C] \cdot (Fc + c) = c \cdot [b, \mathrm{id}_B]$) and the solution axiom for $\hat{e}^\ddagger$:
  \begin{align*}
    [\gamma, \mathrm{id}_C] \cdot (Fe^\ast + \mathrm{id}_C) \cdot e
    &= [\gamma, \mathrm{id}_C] \cdot (F(c \cdot \hat{e}^\ddagger) + \mathrm{id}_C) \cdot (FX + c) \cdot \hat{e} \\
    &= [\gamma, \mathrm{id}_C] \cdot (Fc + c) \cdot (F\hat{e}^\ddagger + \mathrm{id}_B) \cdot \hat{e} \\
    &= c \cdot [b, \mathrm{id}_B] \cdot (F\hat{e}^\ddagger + \mathrm{id}_B) \cdot \hat{e}
     = c \cdot \hat{e}^\ddagger
     = e^\ast.
  \end{align*}
- **Weak Functoriality:** Given ffg objects $X, Y, Z$, equations $e : X \to FX + Z$ and $f : Y \to FY + Z$, a morphism $m : X \to Y$ with $(Fm + \mathrm{id}_Z) \cdot e = f \cdot m$, and a morphism $h : Z \to C$ in $\mathcal{C}$. Since $Z$ is ffg (hence free, so projective with respect to surjective $T$-algebra morphisms) and $c_0 : UB \twoheadrightarrow C$ is surjective, there exists $\hat{h} : Z \to B$ in $\mathcal{C}$ with $c \cdot \hat{h} = h$. By (P1), $c \bullet (\hat{h} \bullet e) = h \bullet e$ and $c \bullet (\hat{h} \bullet f) = h \bullet f$. Hence by Step 3 and Weak Functoriality of $\ddagger$:
  $$(h \bullet f)^\ast \cdot m = c \cdot (\hat{h} \bullet f)^\ddagger \cdot m = c \cdot (\hat{h} \bullet e)^\ddagger = (h \bullet e)^\ast.$$
- **Compositionality:** Given ffg objects $X, Y$ and ffg-equations $e : X \to FX + Y$ and $f : Y \to FY + C$, lift $f$ to an ffg-equation $\hat{f} : Y \to FY + B$ with $c \bullet \hat{f} = f$. Then $f^\ast = c \cdot \hat{f}^\ddagger$, so by (P1), $c \bullet (\hat{f}^\ddagger \bullet e) = f^\ast \bullet e$; and by (P2), $c \bullet (e \sq \hat{f}) = e \sq (c \bullet \hat{f}) = e \sq f$. (Note that $X + Y \cong L(X_0 + Y_0)$ is ffg since $X_0 + Y_0$ is finite.) Thus by Step 3 and Compositionality of $\ddagger$:
  $$(f^\ast \bullet e)^\ast = c \cdot (\hat{f}^\ddagger \bullet e)^\ddagger = c \cdot (e \sq \hat{f})^\ddagger \cdot \mathrm{inl} = (e \sq f)^\ast \cdot \mathrm{inl}.$$

**Step 5: Uniqueness of $\ast$.** If $\star$ is any ffg-Elgot algebra structure on $(C, \gamma)$ such that $c : (B, b, \ddagger) \to (C, \gamma, \star)$ is solution-preserving, then for every ffg-equation $e : X \to FX + C$ and lift $\hat{e} : X \to FX + B$ with $c \bullet \hat{e} = e$,
$$e^\star = (c \bullet \hat{e})^\star = c \cdot \hat{e}^\ddagger = e^\ast.$$

**Step 6: Coequalizer universal property in $\mathsf{Elg}^{\mathrm{ffg}}(F)$.** Let $m : (B, b, \ddagger) \to (D, d, \star)$ be a morphism of ffg-Elgot algebras with $m \cdot f = m \cdot g$. By Part 1, there exists a unique $F$-algebra morphism $h : (C, \gamma) \to (D, d)$ with $h \cdot c = m$. For every ffg-equation $e : X \to FX + C$ and lift $\hat{e} : X \to FX + B$ with $c \bullet \hat{e} = e$, using (P1) and that $m$ is solution-preserving:
$$h \cdot e^\ast = h \cdot c \cdot \hat{e}^\ddagger = m \cdot \hat{e}^\ddagger = (m \bullet \hat{e})^\star = ((h \cdot c) \bullet \hat{e})^\star = (h \bullet (c \bullet \hat{e}))^\star = (h \bullet e)^\star.$$
Thus $h$ is solution-preserving, hence the unique morphism $(C, \gamma, \ast) \to (D, d, \star)$ in $\mathsf{Elg}^{\mathrm{ffg}}(F)$ satisfying $h \cdot c = m$.

By Beck's Monadicity Theorem, $U \circ U_F : \mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ is strictly monadic. $\square$

---

## Remarks

1. **Many-sorted varieties.** If $\mathcal{C} \simeq (\mathbf{Set}^S)^T$ is a finitary many-sorted variety for any set of sorts $S$, the exact same proof (applying (F1), (F2), the Key Lemma, and the choice of lifts sort-by-sort) shows that both $\mathsf{Alg}(F) \to \mathbf{Set}^S$ and $\mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}^S$ are monadic.
2. **Necessity of preserving reflexive coequalizers / surjective homomorphisms.** Consider $\mathcal{C} = \mathbf{Ab}$ and the finitary functor $F(A) = \mathrm{Ann}_2(A) = \{x \in A \mid 2x = 0\}$, which fails to preserve the surjection $\mathbb{Z}/4 \twoheadrightarrow \mathbb{Z}/2$. Set $A = (\mathbb{Z}/4 \times \mathbb{Z}/2) \times \mathbb{Z}/4$, $B = \mathbb{Z}/4 \times \mathbb{Z}/2$, $C = \mathbb{Z}/2 \times \mathbb{Z}/2$, with homomorphisms $f((x, y), z) = (x + 2z, y)$, $g((x, y), z) = (x, y)$, and $c(x, y) = (x \bmod 2, y)$. This is a $\mathbf{Set}$-split coequalizer via non-homomorphic maps $s(u, v) = (u, v)$ (lifting $u \in \{0, 1\}$ to $\mathbb{Z}/4$) and $t(x, y) = ((x, y), q_2(x))$ where $q_2(0) = q_2(1) = 0$ and $q_2(2) = q_2(3) = 1$. Equip $A, B$ with $F$-algebra structures $b(u, w) = (u, h(u))$ and $a((u, w), v) = ((u, h(u)), 0)$, where $h : \{0, 2\} \to \mathbb{Z}/2$ sends $0 \mapsto 0, 2 \mapsto 1$. Then $f, g$ are $F$-algebra morphisms (since $2v \equiv 0 \pmod 4$ for $v \in \mathrm{Ann}_2(\mathbb{Z}/4)$). However, for any $F$-algebra morphism $m : (B, b) \to (D, d)$ with $m \cdot f = m \cdot g$, we have $m(2, 0) = m(f((0, 0), 1)) = m(g((0, 0), 1)) = 0$, hence $m(2, 1) = m(b(2, 0)) = d(Fm(2, 0)) = 0$, hence $m(0, 1) = m(2, 1) - m(2, 0) = 0$. Thus the coequalizer of $(f, g)$ in $\mathsf{Alg}(F)$ is $\mathbb{Z}/2$ (of size $2$, via $(x, y) \mapsto x \bmod 2$ with zero $F$-algebra structure), not $C$ (of size $4$). Therefore $U \circ V_F$ fails to preserve the coequalizer of a $(U \circ V_F)$-split pair, so $\mathsf{Alg}(\mathrm{Ann}_2) \to \mathbf{Set}$ is not monadic (even under the weak form of Beck's Theorem).
3. **Free ffg-Bloom algebras.** As an immediate byproduct of Part 2, the free ffg-Bloom algebra on a set $X$ is $(\phi F, \zeta^{-1}) + L_F(LX)$ (and on an object $Y \in \mathcal{C}$ is $(\phi F, \zeta^{-1}) + L_F(Y)$).
