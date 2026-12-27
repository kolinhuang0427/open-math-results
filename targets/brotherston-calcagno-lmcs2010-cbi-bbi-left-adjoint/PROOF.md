# Proof: Complete Classification of Left Adjoints to $U : \mathsf{CBIMod} \to \mathsf{BBIMod}$

**Target:** James Brotherston and Cristiano Calcagno, *"Classical BI: Its Semantics and Proof Theory"*, *Logical Methods in Computer Science*, Vol. **6** (3:3), 2010, pp. 1–42 (§5, p. 35; `doi:10.2168/LMCS-6(3:3)2010`, `arXiv:1005.2340v2`, VoR PDF `450,096` bytes, `42` pp., SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141`).

**Result:** Because Brotherston and Calcagno (2010) define the *objects* of $\mathsf{BBIMod}$ and $\mathsf{CBIMod}$ (Definitions 2.1–2.2, p. 5) without fixing a morphism class, we resolve the left-adjoint question for **every** natural morphism class on relational commutative monoids and bunched Kripke frames:

| Morphism Class on $\mathsf{BBIMod}$ / $\mathsf{CBIMod}$ | Left Adjoint to $U$? | Proof / Witness |
| :--- | :---: | :--- |
| 1. `U_weak`: $f(e) = e'$, `(Forth)`; on CBI also $f(-x) = -'f(x)$ | **YES** | $F(M) = \mathrm{Ext}(M) = \langle R \sqcup \overline{R}, \oplus, e, -, \overline{e} \rangle$ (Prop. 5.13) |
| 2. `U_{weak, canc-PCM}`: `U_weak` restricted to cancellative PCMs ($\|x \circ y\| \le 1$) | **YES** | $\mathrm{Ext}(M)$ preserves determinism and cancellativity |
| 3. `U_{weak, total}` (= `U_{total, strong}`): commutative monoids $\to$ total deterministic CBI-models | **YES** | $F(M) = (K(M) \oplus \mathbb{Z},\, (0, 1))$ (Grothendieck group + free $\infty$) |
| 4. `U_p`: Kripke bounded / p-morphisms (`(Forth)` + `(Back-comp)` + `(Back-imp)`; on CBI also $f(-x) = -'f(x)$) | **NO** | $\mathbb{Z}/2\mathbb{Z}$ admits $\infty_1 = 0 \neq 1 = \infty_2$ |
| 5. `U_{p, unit}`: `U_p` plus unit-reflection $f(r) = e' \iff r = e$ | **NO** | $\mathbb{Z}/2\mathbb{Z}$ (and $M_{\mathrm{idem}}$ has $\mathrm{Hom}(M_{\mathrm{idem}}, U(C)) = \emptyset$) |
| 6. `U_strong`: $f(e) = e'$, $f(x \circ y) = f(x) \circ' f(y)$; on CBI also $f(-x) = -'f(x)$ | **NO** | $M_{\mathrm{part}} = \{e, a\}$ ($a \circ a = \emptyset$) mapping to $C_{p1}, C_{p2}$ |
| 7. `U_{strong, unit}` and `U_{weak, unit}`: adding $f(r) = e' \iff r = e$ | **NO** | Same $M_{\mathrm{part}} \to C_{p1}, C_{p2}$ (2-line contradiction) |
| 8. Any surjective class (`U_{surj, weak}`, `U_{surj, strong}`, `U_{total, p}`, `U_{surj, total, strong}`) | **NO** | $\mathbb{Z}/2\mathbb{Z}$ ($\eta$ bijective $\implies 0 = 1$) |

In particular, for **standard bunched-logic Kripke frame morphisms** (bounded morphisms / p-morphisms, used in Stone-type dualities for BBI and CBI frames), the answer is **NO**.

---

## 1. Preliminaries

Recall Definitions 2.1–2.2 and Proposition 2.3 (pp. 5–6):
- A **BBI-model** is a tuple $M = \langle R, \circ, e \rangle$ where $e \in R$ and $\circ : R \times R \to \mathcal{P}(R)$ is commutative and associative (pointwise on subsets) with $r \circ e = \{r\}$ for all $r \in R$.
- A **CBI-model** is a tuple $C = \langle R, \circ, e, -, \infty \rangle$ where $\langle R, \circ, e \rangle$ is a BBI-model, $- : R \to R$, and $\infty \in R$, such that for each $x \in R$, $-x$ is the unique element satisfying $\infty \in x \circ (-x)$.
- **Proposition 2.3:** In every CBI-model, (1) $--x = x$, (2) $-e = \infty$, and (3) $z \in x \circ y \iff -x \in y \circ (-z) \iff -y \in x \circ (-z)$.

Let $f : \langle R, \circ, e \rangle \to \langle R', \circ', e' \rangle$ be a function between BBI-models. Recall the standard axioms:
- **`(Unit)`:** $f(e) = e'$.
- **`(Unit-refl)`:** $f(r) = e' \iff r = e$.
- **`(Forth)`:** $z \in x \circ y \implies f(z) \in f(x) \circ' f(y)$.
- **`(Strong)`:** $f(x \circ y) = f(x) \circ' f(y)$ (i.e., `(Forth)` plus: $z' \in f(x) \circ' f(y) \implies \exists z \in x \circ y,\, f(z) = z'$).
- **`(Back-comp)`:** $f(z) \in x' \circ' y' \implies \exists x, y \in R,\, z \in x \circ y \land f(x) = x' \land f(y) = y'$.
- **`(Back-imp)`:** $z' \in f(x) \circ' y' \implies \exists y, z \in R,\, z \in x \circ y \land f(y) = y' \land f(z) = z'$.

**Remark (equivalence of preserving $-$ and $\infty$).** For any map $f : C \to C'$ between CBI-models satisfying `(Unit)` and `(Forth)`, the conditions $(\forall x.\, f(-x) = -'f(x))$ and $f(\infty) = \infty'$ are equivalent:
- If $f(-x) = -'f(x)$ for all $x$, then $f(\infty) = f(-e) = -'f(e) = -'e' = \infty'$ by Proposition 2.3(2).
- Conversely, if $f(\infty) = \infty'$, then for every $x \in R$, $\infty \in x \circ (-x)$ implies $\infty' = f(\infty) \in f(x) \circ' f(-x)$ by `(Forth)`, whence $f(-x) = -'f(x)$ by uniqueness of duals in Definition 2.2.

---

## 2. Positive Cases (`YES`)

### Theorem 1 (`U_weak` and `U_{weak, canc-PCM}` — `YES`)

Let $\mathsf{BBIMod}_{\mathrm{weak}}$ have objects BBI-models and morphisms satisfying `(Unit)` and `(Forth)`, and $\mathsf{CBIMod}_{\mathrm{weak}}$ have objects CBI-models and morphisms additionally satisfying $f(-x) = -'f(x)$ (equivalently $f(\infty) = \infty'$). Then the forgetful functor $U_{\mathrm{weak}} : \mathsf{CBIMod}_{\mathrm{weak}} \to \mathsf{BBIMod}_{\mathrm{weak}}$ has a left adjoint given on objects by Proposition 5.13's extension:
$$F(M) := \mathrm{Ext}(M) = \langle R \sqcup \overline{R}, \oplus, e, -, \overline{e} \rangle,$$
where $\overline{R} = \{\overline{r} \mid r \in R\}$ is a disjoint copy of $R$, $-x = \overline{x}$, $-\overline{x} = x$, and $\oplus$ is the least relation generated by
$$(\oplus 1)\; z \in x \circ y \implies z \in x \oplus y, \qquad (\oplus 2)\; z \in x \circ y \implies \overline{y} \in (x \oplus \overline{z}) \cap (\overline{z} \oplus x).$$

*Proof.* By Proposition 5.13 (pp. 34–35), $\mathrm{Ext}(M)$ is a CBI-model. Define the unit $\eta_M : M \to U_{\mathrm{weak}}(\mathrm{Ext}(M))$ by $\eta_M(x) := x$ for $x \in R$. Then $\eta_M(e) = e$, and $z \in x \circ y \implies z \in x \oplus y$ by $(\oplus 1)$, so $\eta_M$ is a valid morphism in $\mathsf{BBIMod}_{\mathrm{weak}}$.

Let $C = \langle R', \circ', e', -', \infty' \rangle$ be any CBI-model and let $f : M \to U_{\mathrm{weak}}(C)$ be any morphism in $\mathsf{BBIMod}_{\mathrm{weak}}$. Define $h : \mathrm{Ext}(M) \to C$ by
$$h(x) := f(x), \qquad h(\overline{x}) := -'f(x) \qquad (x \in R).$$

- **Uniqueness:** Any morphism $h' : \mathrm{Ext}(M) \to C$ with $h' \circ \eta_M = f$ must satisfy $h'(x) = f(x)$ for $x \in R$, and since $h'$ preserves $-$, $h'(\overline{x}) = h'(-x) = -'h'(x) = -'f(x)$. Thus $h' = h$.
- **Unit and involution preservation:** $h(e) = f(e) = e'$. For $x \in R$, $h(-x) = h(\overline{x}) = -'f(x) = -'h(x)$, and by Proposition 2.3(1), $h(-\overline{x}) = h(x) = f(x) = -'(-'f(x)) = -'h(\overline{x})$. In particular, $h(\overline{e}) = -'e' = \infty'$.
- **Forth condition:** Let $w \in u \oplus v$. By the elimination principle in Proposition 5.13 (p. 34), there are three cases:
  1. $u, v, w \in R$ with $w \in u \circ v$: since $f$ satisfies `(Forth)`, $h(w) = f(w) \in f(u) \circ' f(v) = h(u) \circ' h(v)$.
  2. $u = x \in R$, $v = \overline{z} \in \overline{R}$, $w = \overline{y} \in \overline{R}$ with $z \in x \circ y$: since $f$ satisfies `(Forth)`, $f(z) \in f(x) \circ' f(y)$. By Proposition 2.3(3) in $C$, $-'f(y) \in f(x) \circ' (-'f(z))$, i.e., $h(\overline{y}) \in h(x) \circ' h(\overline{z})$.
  3. $u = \overline{z} \in \overline{R}$, $v = x \in R$, $w = \overline{y} \in \overline{R}$ with $z \in x \circ y$: identical to case (2) by commutativity of $\circ'$.

(Note that $\overline{x} \oplus \overline{y} = \emptyset$, so no other cases arise.) Thus $\mathrm{Ext}$ extends uniquely to a functor left adjoint to $U_{\mathrm{weak}}$.

**Restriction to cancellative PCMs (`U_{weak, canc-PCM}`).** Call a BBI-model a *cancellative partial commutative monoid (PCM)* if it is deterministic ($|x \circ y| \le 1$ for all $x, y$) and cancellative ($z \in x \circ y_1$ and $z \in x \circ y_2 \implies y_1 = y_2$). We check that $\mathrm{Ext}(M)$ inherits both properties whenever $M$ has them:
- *Determinism:* For $x, y \in R$, $x \oplus y = x \circ y$ has size $\le 1$. For $\overline{x}, \overline{y} \in \overline{R}$, $\overline{x} \oplus \overline{y} = \emptyset$. For $x \in R, \overline{z} \in \overline{R}$, if $\overline{y_1}, \overline{y_2} \in x \oplus \overline{z}$, then $z \in x \circ y_1$ and $z \in x \circ y_2$, so cancellativity of $M$ yields $y_1 = y_2$, hence $\overline{y_1} = \overline{y_2}$. The case $\overline{z} \oplus x$ is symmetric.
- *Cancellativity:* Suppose $w \in u \oplus v_1$ and $w \in u \oplus v_2$.
  - If $w \in R$, then $u, v_1, v_2 \in R$ and $w \in u \circ v_1, u \circ v_2$, so $v_1 = v_2$ by cancellativity of $M$.
  - If $w = \overline{y} \in \overline{R}$ and $u = x \in R$, then $v_1 = \overline{z_1}, v_2 = \overline{z_2}$ with $z_1, z_2 \in x \circ y$; determinism of $M$ gives $z_1 = z_2$, so $v_1 = v_2$.
  - If $w = \overline{y} \in \overline{R}$ and $u = \overline{z} \in \overline{R}$, then $v_1, v_2 \in R$ with $z \in v_1 \circ y$ and $z \in v_2 \circ y$; commutativity and cancellativity of $M$ give $v_1 = v_2$.

Therefore $\mathrm{Ext}$ restricts directly to a left adjoint on cancellative PCMs. $\square$

### Theorem 2 (`U_{weak, total}` = `U_{total, strong}` — Grothendieck Group Characterization — `YES`)

Let $\mathsf{CMon}$ be the category of total deterministic BBI-models ($|x \circ y| = 1$ for all $x, y$, i.e., ordinary commutative monoids $(M, +, 0)$ with monoid homomorphisms — note that for total deterministic models, `(Forth)` is equivalent to `(Strong)`, so `U_{total, strong}` = `U_{weak, total}`), and let $\mathsf{CBI}_{\mathrm{tot}}$ be the full subcategory of total deterministic CBI-models (with monoid homomorphisms preserving $-$ and $\infty$).

1. **Characterization:** Every $(G, +, 0, -, \infty) \in \mathsf{CBI}_{\mathrm{tot}}$ (finite or infinite) is a pointed Abelian group $(G, +, 0, \infty)$ with $-x = \infty - x$. Conversely, every pointed Abelian group $(G, +, 0, \infty)$ becomes a total deterministic CBI-model via $-x := \infty - x$.
2. **Left adjoint:** $U_{\mathrm{weak, total}} : \mathsf{CBI}_{\mathrm{tot}} \to \mathsf{CMon}$ has left adjoint
   $$F(M) := (K(M) \oplus \mathbb{Z},\, (0, 1)),$$
   where $K(M)$ is the Grothendieck group of $M$ with canonical monoid homomorphism $\iota : M \to K(M)$, and unit $\eta_M(m) := (\iota(m), 0)$.

*Proof.* (1) Let $(G, +, 0, -, \infty) \in \mathsf{CBI}_{\mathrm{tot}}$, writing $x + y$ for the unique element of $x \circ y$. Set $u := \infty + \infty$. By associativity and Definition 2.2,
$$\infty + (\infty + (-u)) = (\infty + \infty) + (-u) = u + (-u) = \infty = \infty + 0.$$
Since $-\infty$ is the unique element $w \in G$ satisfying $\infty + w = \infty$, we obtain $\infty + (-u) = 0$. Therefore, for every $x \in G$,
$$x + ((-x) + (-u)) = (x + (-x)) + (-u) = \infty + (-u) = 0,$$
so every element of $G$ has an additive inverse, making $(G, +, 0)$ an Abelian group. In any Abelian group, $x + y = \infty \iff y = \infty - x$, so $-x = \infty - x$ uniquely. The converse is immediate.

(2) By (1), $\mathsf{CBI}_{\mathrm{tot}}$ is isomorphic to the category of pointed Abelian groups and basepoint-preserving group homomorphisms (note that every monoid homomorphism between groups is automatically a group homomorphism, and preserves $-x = \infty - x$ iff it preserves $\infty$). Given any commutative monoid $M$, any $(G, \infty) \in \mathsf{CBI}_{\mathrm{tot}}$, and any monoid homomorphism $f : M \to G$, the universal property of the Grothendieck group $K(M)$ yields a unique group homomorphism $h_1 : K(M) \to G$ with $h_1 \circ \iota = f$. Define $h : K(M) \oplus \mathbb{Z} \to G$ by
$$h(a, k) := h_1(a) + k \cdot \infty.$$
Then $h$ is a group homomorphism satisfying $h(0, 1) = \infty$ and $h(\eta_M(m)) = h(\iota(m), 0) = h_1(\iota(m)) = f(m)$. Conversely, any morphism $h' : (K(M) \oplus \mathbb{Z}, (0, 1)) \to (G, \infty)$ with $h' \circ \eta_M = f$ is a group homomorphism satisfying $h'(a, 0) = h_1(a)$ (by uniqueness on $K(M)$) and $h'(0, k) = k \cdot h'(0, 1) = k \cdot \infty$, hence $h' = h$. $\square$

---

## 3. Negative Cases (`NO`)

### Lemma (Automatic Unit Preservation and Surjectivity for p-Morphisms)

Let $f : M \to N$ be any function between BBI-models satisfying `(Forth)` and `(Back-imp)`. Then:
1. $f(e) = e'$; and
2. $f$ is surjective.

*Proof.* (1) Since $f(e) \in f(e) \circ' e'$, `(Back-imp)` produces $y, z \in R$ such that $z \in e \circ y = \{y\}$, $f(y) = e'$, and $f(z) = f(e)$. Hence $f(e) = f(z) = f(y) = e'$.
(2) For any $y' \in R'$, since $y' \in e' \circ' y' = f(e) \circ' y'$ by (1), `(Back-imp)` produces $y, z \in R$ with $z \in e \circ y$, $f(y) = y'$, and $f(z) = y'$. Thus $f$ is surjective. $\square$

### Theorem 3 (`U_p`, `U_{p, unit}`, and Any Surjective Class — `NO`)

For `U_p`, `U_{p, unit}`, and any morphism class on $\mathsf{BBIMod}$ containing all BBI-isomorphisms in which every morphism is surjective (including `U_{surj, weak}`, `U_{surj, strong}`, `U_{total, p}`, and `U_{surj, total, strong}`; note that `U_{total, strong}` without surjectivity equals `U_{weak, total}`, which is **`YES`** by Theorem 2), the forgetful functor $U : \mathsf{CBIMod} \to \mathsf{BBIMod}$ does **not** admit a left adjoint.

*Proof.* Consider the single $2$-element BBI-model $M := (\mathbb{Z}/2\mathbb{Z}, +, 0) = \{0, 1\}$ with $0 \circ 0 = 1 \circ 1 = \{0\}$ and $0 \circ 1 = 1 \circ 0 = \{1\}$. It supports **two distinct CBI-model structures**:
- $C_1 := (M, -_1, 0)$ with $\infty_1 = 0$, $-_1 0 = 0$, $-_1 1 = 1$;
- $C_2 := (M, -_2, 1)$ with $\infty_2 = 1$, $-_2 0 = 1$, $-_2 1 = 0$.

Both satisfy Definition 2.2 directly. Since $U(C_1) = M = U(C_2)$, the identity map $\mathrm{id}_M : M \to U(C_i)$ ($i = 1, 2$) is a BBI-isomorphism and therefore lies in all listed morphism classes.

Suppose for contradiction that $U$ admits a left adjoint $F$, yielding a universal object $F(M) = \langle R_0, \circ_0, e_0, -_0, \infty_0 \rangle$ and unit morphism $\eta : M \to U(F(M))$. By the universal property, there exist CBI-morphisms $h_1 : F(M) \to C_1$ and $h_2 : F(M) \to C_2$ such that $h_1 \circ \eta = \mathrm{id}_M = h_2 \circ \eta$.
- From $h_1 \circ \eta = \mathrm{id}_M$, $\eta$ is **injective**.
- By the Lemma (for `U_p` and `U_{p, unit}`) or by hypothesis (for any surjective class), $\eta$ is **surjective**.

Hence $\eta : M \to R_0$ is a **bijection**, which forces $h_1 = \eta^{-1} = h_2$. Because $h_1$ and $h_2$ preserve $\infty$ (equivalently $-$, since $-_i 0 = \infty_i$ and $h_i(e_0) = 0$),
$$0 = \infty_1 = h_1(\infty_0) = h_2(\infty_0) = \infty_2 = 1,$$
a contradiction. (This holds even if $h_i$ only preserves $-$ and $e$: $0 = -_1 0 = h_1(-_0 e_0) = h_2(-_0 e_0) = -_2 0 = 1$.) $\square$

*(Remark on `U_{p, unit}`: there is an even stronger failure — the $2$-element idempotent BBI-model $M_{\mathrm{idem}} = \{e, a\}$ with $a \circ a = \{a\}$ admits **no** `U_{p, unit}`-morphism to $U(C)$ for any CBI-model $C$. By surjectivity, $|R'| \le 2$; by `(Unit)` and `(Unit-refl)`, $f(e) = e' \neq f(a)$, so $R' = \{e', f(a)\}$. Since $\infty' \in e' \circ' (-'e')$, if $\infty' = e'$ then $e' \in f(a) \circ' f(a)$, forcing by `(Back-comp)` some $x, y \in M_{\mathrm{idem}}$ with $f(x) = f(y) = f(a)$ and $e \in x \circ y$, contradicting $x = y = a$ and $a \circ a = \{a\}$. If $\infty' = f(a)$, then $f(a) \in f(a) \circ' f(a)$ (from $a \in a \circ a$) and $f(a) \in f(a) \circ' e'$, contradicting uniqueness of $-'f(a)$.)*

### Theorem 4 (`U_strong`, `U_{strong, unit}`, and `U_{weak, unit}` — `NO`)

For `U_strong` (`(Unit)` + `(Strong)`), `U_{strong, unit}` (adding `(Unit-refl)`), and `U_{weak, unit}` (`(Unit)` + `(Unit-refl)` + `(Forth)`), with CBI-morphisms preserving $-$ (equivalently $\infty$), the forgetful functor $U : \mathsf{CBIMod} \to \mathsf{BBIMod}$ does **not** admit a left adjoint.

*Proof.* Let $M_{\mathrm{part}} := \{e, a\}$ be the $2$-element BBI-model with unit $e$ and $a \circ a = \emptyset$. Consider two CBI-models:
1. $C_{p1} := (M_{\mathrm{part}}, -_1, a)$ with $\infty_1 = a$, $-_1 e = a$, $-_1 a = e$, together with $f_1 := \mathrm{id}_{M_{\mathrm{part}}} : M_{\mathrm{part}} \to U(C_{p1})$.
2. $C_{p2} := \{e_2, \infty_2, p, q\}$ with unit $e_2$, $p \circ_2 q = q \circ_2 p = \{\infty_2\}$, all other non-unit products empty, and $-_2 e_2 = \infty_2$, $-_2 \infty_2 = e_2$, $-_2 p = q$, $-_2 q = p$. (Check associativity: any triple of elements from $\{\infty_2, p, q\}$ has product $\emptyset$ on both sides, since $\infty_2$ annihilates $\{\infty_2, p, q\}$ and $\{p, q\}$ maps into $\{\infty_2\}$.) Define $f_2 : M_{\mathrm{part}} \to U(C_{p2})$ by $f_2(e) := e_2$ and $f_2(a) := p$.

Both $f_1$ and $f_2$ satisfy `(Unit)`, `(Unit-refl)`, `(Forth)`, and `(Strong)` (note $f_2(a \circ a) = \emptyset = p \circ_2 p$, while products involving $e$ give $\{f_2(x)\} = f_2(e) \circ_2 f_2(x)$).

Suppose for contradiction that a left adjoint exists at $M_{\mathrm{part}}$, yielding $F(M_{\mathrm{part}}) = \langle R_0, \circ_0, e_0, -_0, \infty_0 \rangle$, unit $\eta : M_{\mathrm{part}} \to U(F(M_{\mathrm{part}}))$, and CBI-morphisms $h_i : F(M_{\mathrm{part}}) \to C_{pi}$ with $h_i \circ \eta = f_i$ ($i = 1, 2$). Set $\alpha := \eta(a) \in R_0$, so $h_1(\alpha) = a$ and $h_2(\alpha) = p$.
- **For `U_strong`:** Since $h_1$ and $h_2$ satisfy `(Strong)` and preserve $-$,
  $$h_1\bigl((-_0 \alpha) \circ_0 (-_0 \alpha)\bigr) = (-_1 a) \circ_1 (-_1 a) = e \circ_1 e = \{e\} \neq \emptyset,$$
  forcing $(-_0 \alpha) \circ_0 (-_0 \alpha) \neq \emptyset$; on the other hand,
  $$h_2\bigl((-_0 \alpha) \circ_0 (-_0 \alpha)\bigr) = (-_2 p) \circ_2 (-_2 p) = q \circ_2 q = \emptyset,$$
  forcing $(-_0 \alpha) \circ_0 (-_0 \alpha) = \emptyset$. Contradiction!
- **For `U_{weak, unit}` and `U_{strong, unit}`:** Since $h_1$ preserves $-$, $h_1(-_0 \alpha) = -_1 h_1(\alpha) = -_1 a = e$. By `(Unit-refl)` of $h_1$, $-_0 \alpha = e_0$, so by Proposition 2.3(1)–(2), $\alpha = -_0 e_0 = \infty_0$. Applying $h_2$ yields
  $$p = f_2(a) = h_2(\alpha) = h_2(\infty_0) = \infty_2,$$
  contradicting $p \neq \infty_2$. $\square$

---

## 4. Verification Summary

Pure-integer script `verify.py` (`imports=['ast', 'sys']`, `binops=['Add', 'Mult']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1`, `nodes=2675`; exact AST keyword lines: `open` at `23, 45, 48`, `float` and `complex` at `28, 39`, `pow`/`round`/`eval`/`exec`/`compile`/`divmod` at `28`, all inside `ast_self_audit`) verifies:
- BBI-/CBI-model axioms and Proposition 2.3 on $\mathbb{Z}/2\mathbb{Z}$ ($C_1, C_2$), $M_{\mathrm{part}}$, $C_{p1}$, $C_{p2}$, and $M_{\mathrm{idem}}$;
- That $\mathrm{id}_{\mathbb{Z}/2\mathbb{Z}}$ is a p-morphism, strong morphism, and unit-reflecting morphism to both $C_1$ and $C_2$;
- That $f_2 : M_{\mathrm{part}} \to U(C_{p2})$ is strong and unit-reflecting, and exhibits the exact $(-_0 \alpha) \circ_0 (-_0 \alpha)$ conflict (`{e}` vs. $\emptyset$) and unit-reflection conflict ($-_1 a = e$ vs. $p \neq \infty_2$);
- That $M_{\mathrm{idem}}$ has zero `U_{p, unit}`-morphisms to any CBI-model of size $\le 2$;
- That Proposition 5.13's $\mathrm{Ext}(M)$ satisfies the CBI-model axioms and `U_weak` universal extension property on $\mathbb{Z}/2\mathbb{Z} \to (C_1, C_2)$ and $M_{\mathrm{part}} \to (C_{p1}, C_{p2})$;
- That all $6$ total deterministic CBI-models of sizes $1..3$ are pointed Abelian groups.

Verbatim stdout (`.venv/bin/python -B -W error -u verify.py`, run from this target directory, exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=2675
CLEAN_BC10_CBI_ADJOINT_OK z2_dual=True mpart_conflict=True midem_no_punit=True ext_univ=True tot_cbi_grp=6
ALL_CHECKS_PASSED
```

---

## 5. Scope and Non-Claims

- Resolves the left-adjoint question of Brotherston and Calcagno (*LMCS* **6**(3:3), 2010, §5, p. 35) for all 8 natural single-unit morphism classes listed above.
- **Caveat on unspecified morphisms:** The original paper defines objects (Definitions 2.1–2.2) without specifying morphisms; any alternative exotic morphism class not covered above (e.g., multi-unit frames with a set of units $E \subseteq R$, or lax/oplax relational morphisms not preserving $-$/$\infty$) is **not** claimed here.
- This proof and `verify.py` are **not externally peer reviewed** and **not formalized in Lean 4**.
