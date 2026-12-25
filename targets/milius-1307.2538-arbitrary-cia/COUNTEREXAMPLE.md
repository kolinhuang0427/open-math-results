# Refutation (and Exact Split-Epi Extension) of Remark 3.7(3) in Milius–Moss–Schwencke (*LMCS* 2013)

- **Target:** Stefan Milius, Lawrence S. Moss, and Daniel Schwencke, *Abstract GSOS Rules and a Modular Treatment of Recursive Definitions*, *Logical Methods in Computer Science* `9(3:28):1–52` (2013), `doi:10.2168/LMCS-9(3:28)2013`, `arXiv:1307.2538`, `CC-BY-ND 2.0`.
- **Statement:** **Remark 3.7(3)** (VoR p. 17, `cia_ccs_full.tex:1765–1775`), asking whether **Theorem 3.5** (`thm:distcia`, VoR p. 16) and **Theorem 3.6** (`thm:sandwich`, VoR p. 17) extend from the initial cia $(C, c^{-1})$ to an arbitrary cia $(A, a)$ for $H$.
- **Verdict:** **NO in general** (both Theorems 3.5 and 3.6 fail on an explicit 3-element cia in $\mathbf{Set}$ with a strict distributive law $\lambda' : KH \to HK$ and a compatible commutative algebra $b : KA \to A$ satisfying all bialgebra axioms and parameter-free unique solvability `[17]`). **YES** whenever $a : HA \to A$ is a **split epimorphism** ($a \cdot s = \mathrm{id}_A$; in $\mathbf{Set}$ under AC, every surjective cia).

---

## 1. Exact Definitions

Let $\mathcal{A}$ be a category and $H : \mathcal{A} \to \mathcal{A}$ an endofunctor.

- **Completely iterative algebra (cia) (Def. 3.1, VoR p. 15):** An $H$-algebra $a : HA \to A$ is a *cia* if for every flat equation morphism $e : X \to HX + A$, there exists a unique solution $e^\dagger : X \to A$ such that
  $$e^\dagger = [a, \mathrm{id}_A] \cdot (He^\dagger + \mathrm{id}_A) \cdot e.$$
- **Abstract GSOS rule & distributive law (§2, VoR pp. 7–11; Rem. 3.7(1), VoR p. 17):** Let $K : \mathcal{A} \to \mathcal{A}$ be an endofunctor with free monad $(M, \eta, \mu)$ (universal arrow $\kappa : K \to M$, free-algebra structure $\phi : KM \to M$). An abstract GSOS rule is a natural transformation $\ell : K(H \times \mathrm{Id}) \to HM$. It induces a unique distributive law $\lambda : M(H \times \mathrm{Id}) \to (H \times \mathrm{Id})M$ of the monad $M$ over the cofree copointed functor $H \times \mathrm{Id}$ satisfying:
  1. $\lambda \cdot \eta_{H \times \mathrm{Id}} = (H \times \mathrm{Id})\eta$,
  2. $\lambda \cdot \mu_{H \times \mathrm{Id}} = (H \times \mathrm{Id})\mu \cdot \lambda_M \cdot M\lambda$,
  3. $\pi_2 M \cdot \lambda = M\pi_2$,
  4. $\bar\lambda \cdot \phi_{H \times \mathrm{Id}} = H\mu \cdot \ell_M \cdot K\lambda$, where $\bar\lambda \triangleq \pi_1 M \cdot \lambda : M(H \times \mathrm{Id}) \to HM$.
  (In particular, any distributive law $\lambda_0 : MH \to HM$ of a monad $M$ over $H$ gives such a $\lambda$ via $\lambda = \langle \lambda_0 \cdot M\pi_1, M\pi_2 \rangle$.)
- **Compatible $M$-algebra ($\ell$-interpretation on $(A, a)$):** For an arbitrary cia $(A, a)$ (lacking $a^{-1} : A \to HA$), an $\ell$-interpretation is a $K$-algebra $b : KA \to A$ (with Eilenberg–Moore extension $\widehat{b} : MA \to A$ satisfying $\widehat{b} \cdot \eta_A = \mathrm{id}_A$, $\widehat{b} \cdot \mu_A = \widehat{b} \cdot M\widehat{b}$, and $\widehat{b} \cdot \kappa_A = b$) satisfying the compatibility law
  $$b \cdot Ka = a \cdot H\widehat{b} \cdot \ell_A \cdot K\langle \mathrm{id}_{HA}, a \rangle : KHA \to A, \tag{C1}$$
  or for a monad distributive law $\lambda_0 : MH \to HM$,
  $$\widehat{b} \cdot Ma = a \cdot H\widehat{b} \cdot (\lambda_0)_A : MHA \to A. \tag{C2}$$
  (We show in §3 Lemma 0 that `(C1)` implies the full monad law $\widehat{b} \cdot Ma = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle$.)
- **Induced algebras (Thms. 3.5 & 3.6):**
  $$k \triangleq a \cdot H\widehat{b} : HMA \to A, \qquad k' \triangleq \widehat{b} \cdot Ma \cdot MH\widehat{b} : MHMA \to A.$$

---

## 2. Counterexample to Unrestricted Remark 3.7(3) (Both Theorems 3.5 and 3.6 Fail)

Work in $\mathcal{A} = \mathbf{Set}$ (complete, cocomplete, Cartesian closed). Define:

- **Behavior functor:** $HX \triangleq \{0, 1\} \times X$ (finitary polynomial; terminal coalgebra $C = \{0, 1\}^\omega$, iteratable).
- **Syntax functor & free monad:** $KX \triangleq X \times X$ (one binary operation symbol $g$), with free monad $M = K^*$ assigning to each set $X$ the set of finite binary trees with leaves in $X$ (unit $\eta_X(x) = x$, constructor $g(t_1, t_2) = \phi_X(t_1, t_2)$, multiplication $\mu_X$ substituting inner trees into leaves).
- **Strict distributive law $\lambda' : KH \to HK$:**
  $$\lambda'_X\bigl((b_1, x), (b_2, y)\bigr) \triangleq \bigl(0,\; (x, y)\bigr).$$
  This is natural in $X$, defines an abstract GSOS rule $\ell \triangleq H\kappa \cdot \lambda' \cdot K\pi_1 : K(H \times \mathrm{Id}) \to HM$ (writing $\pi_1$ for the first projection, called $\pi_0$ in `cia_ccs_full.tex`), and induces a full monad distributive law $\lambda_0 : MH \to HM$ given recursively on $t \in M(HX)$ by:
  - $(\lambda_0)_X(\eta_{HX}(b, x)) = (b, \eta_X(x))$,
  - $(\lambda_0)_X(g(t_1, t_2)) = \bigl(0,\; g(\pi_2((\lambda_0)_X(t_1)),\; \pi_2((\lambda_0)_X(t_2)))\bigr)$.
  *(Note: $\pi_2((\lambda_0)_X(t)) = M\pi_2(t)$ for every $t \in M(HX)$, and $\pi_1((\lambda_0)_X(t)) = 0$ for every non-leaf tree $t$!)*

  **Verification that $\lambda_0$ is a monad distributive law:**
  - *Unit law:* $(\lambda_0)_X(\eta_{HX}(b, x)) = (b, \eta_X(x)) = H\eta_X(b, x)$.
  - *Multiplication law* $(\lambda_0)_X \cdot \mu_{HX} = H\mu_X \cdot (\lambda_0)_{MX} \cdot M(\lambda_0)_X$ on $T \in M(M(HX))$:
    - If $T = \eta_{MHX}(t)$ is a leaf ($t \in M(HX)$): LHS $= (\lambda_0)_X(t)$; RHS $= H\mu_X((\lambda_0)_{MX}(\eta_{HMX}((\lambda_0)_X(t)))) = H(\mu_X \cdot \eta_{MX})((\lambda_0)_X(t)) = (\lambda_0)_X(t)$.
    - If $T = g(T_1, T_2)$ is non-leaf: then $\mu_{HX}(T) = g(\mu_{HX}(T_1), \mu_{HX}(T_2))$ is also non-leaf, so the first component of **both** LHS and RHS is $0$. For the second component, $\pi_2 \cdot (\lambda_0)_X = M\pi_2$ gives LHS $= M\pi_2(\mu_{HX}(T)) = \mu_X(MM\pi_2(T))$, and RHS $= \mu_X(M\pi_2(M(\lambda_0)_X(T))) = \mu_X(M(M\pi_2)(T)) = \mu_X(MM\pi_2(T))$! (Exact identity in two lines!)

- **3-element cia $(A, a)$ for $H$:** Let $A \triangleq \{0, 1, 2\}$ and define $a : \{0, 1\} \times A \to A$ by:
  $$a(0, x) = 0 \;\;(\forall x \in A), \qquad a(1, 0) = 0, \qquad a(1, 1) = 0, \qquad a(1, 2) = 1.$$
  Notice $\operatorname{im}(a) = \{0, 1\}$ (so $a$ is **not** surjective).

  **Claim 1.** *$(A, a)$ is a completely iterative algebra for $H$.*

  *Proof.* Let $X$ be **any** set (finite or infinite) and $e : X \to (\{0, 1\} \times X) + A$ any flat equation morphism. Define $e^\dagger : X \to A$ by:
  $$e^\dagger(x) \triangleq \begin{cases} p & \text{if } e(x) = \mathrm{inr}(p), \\ 1 & \text{if } e(x) = \mathrm{inl}(1, y) \text{ and } e(y) = \mathrm{inr}(2), \\ 0 & \text{otherwise.} \end{cases}$$
  - *Uniqueness:* Let $s : X \to A$ be any solution of $e$. If $e(x) = \mathrm{inr}(p)$ then $s(x) = p$; if $e(x) = \mathrm{inl}(b, y)$ then $s(x) = a(b, s(y)) \in \operatorname{im}(a) = \{0, 1\}$. Hence for every $y \in X$, $s(y) = 2 \iff e(y) = \mathrm{inr}(2)$. Now if $e(x) = \mathrm{inl}(0, y)$, $s(x) = a(0, s(y)) = 0$; if $e(x) = \mathrm{inl}(1, y)$, then $s(x) = a(1, s(y)) = 1$ iff $s(y) = 2$ iff $e(y) = \mathrm{inr}(2)$, and $s(x) = 0$ otherwise. Thus $s = e^\dagger$.
  - *Existence:* By the exact same 3 cases, $[a, \mathrm{id}_A](He^\dagger + \mathrm{id}_A)(e(x)) = e^\dagger(x)$ for every $x \in X$ (since $e^\dagger(y) = 2 \iff e(y) = \mathrm{inr}(2)$). $\square$

- **Compatible commutative algebra $(A, b)$:** Define $b : A \times A \to A$ by
  $$b(1, 2) = b(2, 1) = 2, \qquad b(x, y) = 0 \quad \text{for all other } (x, y) \in A^2.$$
  Let $\widehat{b} : MA \to A$ be its unique Eilenberg–Moore extension.

  **Claim 2.** *$(A, \widehat{b}, a)$ satisfies `(C1)`, `(C2)`, the $\lambda$-algebra law, and unique solvability of all parameter-free $\ell$-equations and sandwiched $\ell$-equations (`[17]`).*

  *Proof.*
  - `(C2)` on $t \in M(HA)$: If $t = \eta_{HA}(b_0, x)$ is a leaf, both sides equal $a(b_0, x)$. If $t = g(t_1, t_2)$ is non-leaf, then every leaf of $Ma(t_i)$ lies in $\operatorname{im}(a) = \{0, 1\}$, and $b$ maps $\{0, 1\}^2 \to \{0\}$ (and $b(0, 0) = 0$), so by trivial induction $\widehat{b}(Ma(t_i)) \in \{0, 1\}$, hence $\widehat{b}(Ma(t)) = b(\widehat{b}(Ma(t_1)), \widehat{b}(Ma(t_2))) = 0$. Meanwhile $\pi_1((\lambda_0)_A(t)) = 0$, so $a(H\widehat{b}((\lambda_0)_A(t))) = a(0, \dots) = 0$. Equal!
  - `(C1)` follows immediately by restricting `(C2)` to $\kappa_{HA} : KHA \to MHA$ (since $\ell = H\kappa \cdot \lambda' \cdot K\pi_1$).
  - *Parameter-free $\ell$-equations:* Let $e : X \to HMX$ and let $s : X \to A$ satisfy $s = a \cdot H\widehat{b} \cdot HMs \cdot e$. Since $\operatorname{im}(a) = \{0, 1\}$, we have $s(x) \in \{0, 1\}$ for all $x \in X$. Therefore every leaf of $Ms(t)$ lies in $\{0, 1\}$, so $\widehat{b}(Ms(t)) \in \{0, 1\}$ for every $t \in MX$. Since $a(b_0, z) = 0$ for all $b_0 \in \{0, 1\}$ and $z \in \{0, 1\}$, we obtain $s(x) = 0$ for all $x \in X$. Conversely, $s \equiv 0$ is a solution (as $\widehat{b}(M0(t)) = 0$ and $a(b_0, 0) = 0$).
  - *Parameter-free sandwiched $\ell$-equations:* Let $e : X \to MHMX$ and let $s : X \to A$ satisfy $s = \widehat{b} \cdot Ma \cdot MH\widehat{b} \cdot MHMs \cdot e$. Every leaf of $Ma(\dots)$ lies in $\operatorname{im}(a) = \{0, 1\}$, so $s(x) \in \{0, 1\}$ for all $x \in X$. Then for every $t \in MX$, $\widehat{b}(Ms(t)) \in \{0, 1\}$, so $a(H\widehat{b}(HMs(w))) = 0$ for every $w \in HMX$, hence $\widehat{b}(M0(e(x))) = 0$, so $s \equiv 0$ is the unique solution! $\square$

- **Claim 3 (Refutation of Theorem 3.5 and Theorem 3.6).**
  Let $X = \{x, y\}$ and define the flat $HM$-equation $e : X \to HMX + A$ by:
  $$e(x) \triangleq \mathrm{inl}\bigl(1,\; g(\eta_X(x), \eta_X(y))\bigr), \qquad e(y) \triangleq \mathrm{inr}(2).$$
  Let $k \triangleq a \cdot H\widehat{b} : HMA \to A$. A map $s : \{x, y\} \to A$ is a solution of $e$ in $(A, k)$ iff $s(y) = 2$ and
  $$s(x) = k\bigl(1,\; g(\eta_A(s(x)), \eta_A(2))\bigr) = a\bigl(1,\; b(s(x), 2)\bigr).$$
  Evaluating all three candidates for $s(x) \in \{0, 1, 2\}$:
  - $s_0 = (0, 2)$: $a(1, b(0, 2)) = a(1, 0) = 0 = s_0(x)$ — **solution #1!**
  - $s_1 = (1, 2)$: $a(1, b(1, 2)) = a(1, 2) = 1 = s_1(x)$ — **solution #2!**
  - $(2, 2)$: $a(1, b(2, 2)) = a(1, 0) = 0 \ne 2$.

  Hence $e$ has **exactly two distinct solutions** in $(A, k)$, so $(A, k)$ is **not** a cia for $HM$.

  For Theorem 3.6, define the flat $MHM$-equation $e' \triangleq (\eta_{HMX} + \mathrm{id}_A) \cdot e : X \to MHMX + A$ and set $k' \triangleq \widehat{b} \cdot Ma \cdot MH\widehat{b} : MHMA \to A$. Since $\widehat{b} \cdot \eta_A = \mathrm{id}_A$ and $\eta$ is natural,
  $$k' \cdot \eta_{HMA} = \widehat{b} \cdot Ma \cdot MH\widehat{b} \cdot \eta_{HMA} = \widehat{b} \cdot \eta_A \cdot a \cdot H\widehat{b} = a \cdot H\widehat{b} = k.$$
  Therefore $s : X \to A$ is a solution of $e'$ in $(A, k')$ iff $s$ is a solution of $e$ in $(A, k)$. In particular, both $s_0 = (0, 2)$ and $s_1 = (1, 2)$ solve $e'$ in $(A, k')$, so $(A, k')$ is **not** a cia for $MHM$. $\square$

- **Bonus (non-existence too):** Replacing $b$ by $b_0$ where $b_0(0, 2) = b_0(2, 0) = 2$ and $b_0(x, y) = 0$ otherwise still satisfies Claims 1 and 2 identically, yet for the same $e, e'$ we get $a(1, b_0(0, 2)) = 1 \ne 0$, $a(1, b_0(1, 2)) = 0 \ne 1$, and $a(1, b_0(2, 2)) = 0 \ne 2$ — **zero** solutions exist!

- **Scope note on non-uniqueness of $b$:** Because $2 \notin \operatorname{im}(a)$, the compatibility equations `(C1)`/`(C2)` do not constrain $b(x, 2)$ or $b(2, x)$ (indeed, for any non-surjective $a$ in $\mathbf{Set}$ and any free monad $M = K^*$ on a polynomial functor $K$ with an operation of arity $\ge 1$, compatibility only constrains $b$ on $K(\operatorname{im}(a))$). As Theorem 4 below shows, **surjectivity (split epimorphism)** of $a : HA \to A$ is the exact missing hypothesis that restores *both* uniqueness of $\widehat{b}$ *and* Theorems 3.5 and 3.6!

---

## 3. Exact Positive Extension: Split-Epimorphism cias

Let $\mathcal{A}$ be any category, $H : \mathcal{A} \to \mathcal{A}$ an endofunctor, $(M, \eta, \mu)$ a monad on $\mathcal{A}$, and $\lambda : M(H \times \mathrm{Id}) \to (H \times \mathrm{Id})M$ a distributive law of $M$ over $H \times \mathrm{Id}$ satisfying axioms (1)–(3) of §1, with $\bar\lambda = \pi_1 M \cdot \lambda : M(H \times \mathrm{Id}) \to HM$. Let $(A, a : HA \to A)$ be a cia for $H$ and $\widehat{b} : MA \to A$ an Eilenberg–Moore $M$-algebra satisfying:
$$\widehat{b} \cdot Ma = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle : MHA \to A. \tag{C*}$$

**Lemma 0 (From abstract GSOS compatibility `(C1)` to `(C*)`).** *If $M = K^*$ is the free monad on $K$, $\lambda$ is induced by $\ell : K(H \times \mathrm{Id}) \to HM$, and $b = \widehat{b} \cdot \kappa_A$ satisfies `(C1)`, then $\widehat{b}$ satisfies `(C*)`.*

*Proof.* Define $\alpha \triangleq H\widehat{b} \cdot \ell_A \cdot K\langle \mathrm{id}_{HA}, a \rangle : KHA \to HA$, and let $\widehat{\alpha} : MHA \to HA$ be the unique $K$-algebra homomorphism from the free $K$-algebra $(MHA, \phi_{HA})$ to $(HA, \alpha)$ with $\widehat{\alpha} \cdot \eta_{HA} = \mathrm{id}_{HA}$. Equip $HA \times A$ with the $K$-algebra structure $\beta \triangleq \langle H\widehat{b} \cdot \ell_A,\; b \cdot K\pi_2 \rangle : K(HA \times A) \to HA \times A$, and set $\gamma \triangleq H\widehat{b} \cdot \bar\lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle : MHA \to HA$. We verify that both $\langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle$ and $\langle \gamma, \widehat{b} \cdot Ma \rangle$ are $K$-algebra homomorphisms $(MHA, \phi_{HA}) \to (HA \times A, \beta)$ extending $\langle \mathrm{id}_{HA}, a \rangle : HA \to HA \times A$:
- On $\eta_{HA}$: $\widehat{\alpha} \cdot \eta_{HA} = \mathrm{id}_{HA}$ and $\gamma \cdot \eta_{HA} = H\widehat{b} \cdot H\eta_A \cdot \pi_1 \cdot \langle \mathrm{id}_{HA}, a \rangle = \mathrm{id}_{HA}$; likewise $a \cdot \widehat{\alpha} \cdot \eta_{HA} = a = \widehat{b} \cdot \eta_A \cdot a = \widehat{b} \cdot Ma \cdot \eta_{HA}$.
- On $\phi_{HA}$ for $\langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle$: using `(C1)` ($b \cdot Ka = a \cdot \alpha$),
  $$\beta \cdot K\langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle = \langle H\widehat{b} \cdot \ell_A \cdot K\langle \mathrm{id}_{HA}, a \rangle \cdot K\widehat{\alpha},\; b \cdot Ka \cdot K\widehat{\alpha} \rangle = \langle \alpha \cdot K\widehat{\alpha},\; a \cdot \alpha \cdot K\widehat{\alpha} \rangle = \langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle \cdot \phi_{HA}.$$
- On $\phi_{HA}$ for $\langle \gamma, \widehat{b} \cdot Ma \rangle$: using axiom (4) ($\bar\lambda \cdot \phi_{H \times \mathrm{Id}} = H\mu \cdot \ell_M \cdot K\lambda$), $\widehat{b} \cdot \mu_A = \widehat{b} \cdot M\widehat{b}$, naturality of $\ell$, and $\pi_2 M \cdot \lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle = Ma$,
  $$\gamma \cdot \phi_{HA} = H\widehat{b} \cdot H\mu_A \cdot \ell_{MA} \cdot K(\lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle) = H\widehat{b} \cdot \ell_A \cdot K\bigl((H\widehat{b} \times \widehat{b}) \cdot \lambda_A \cdot M\langle \mathrm{id}_{HA}, a \rangle\bigr) = H\widehat{b} \cdot \ell_A \cdot K\langle \gamma, \widehat{b} \cdot Ma \rangle,$$
  and $\widehat{b} \cdot Ma \cdot \phi_{HA} = \widehat{b} \cdot \phi_A \cdot KMa = b \cdot K(\widehat{b} \cdot Ma) = b \cdot K\pi_2 \cdot K\langle \gamma, \widehat{b} \cdot Ma \rangle$.

By freeness of $(MHA, \phi_{HA})$, $\langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle = \langle \gamma, \widehat{b} \cdot Ma \rangle$, whence $\widehat{b} \cdot Ma = a \cdot \widehat{\alpha} = a \cdot \gamma$. $\square$

**Lemma A (Generalized Theorem 2.12).** *Under `(C*)`, for every $e : Y \to HMY$ there is a unique morphism $u : Y \to A$ with $u = a \cdot H\widehat{b} \cdot HMu \cdot e$.*

*Proof.* Form the $H$-coalgebra $e^\sharp \triangleq H\mu_Y \cdot \bar\lambda_{MY} \cdot M\langle e, \eta_Y \rangle : MY \to HMY$. Note that by axiom (3) and $\mu_Y \cdot M\eta_Y = \mathrm{id}_{MY}$,
$$(H\mu_Y \times \mu_Y) \cdot \lambda_{MY} \cdot M\langle e, \eta_Y \rangle = \langle e^\sharp, \mathrm{id}_{MY} \rangle. \tag{$\ast$}$$
Since $(A, a)$ is a cia for $H$, there is a unique $H$-coalgebra-to-algebra homomorphism $h : (MY, e^\sharp) \to (A, a)$, i.e., $h = a \cdot Hh \cdot e^\sharp$.

Next consider the $H$-coalgebra $e^{\sharp\sharp} \triangleq \bar\lambda_{MY} \cdot M\langle e^\sharp, \mathrm{id}_{MY} \rangle : MMY \to HMMY$. We show both $h \cdot \mu_Y$ and $\widehat{b} \cdot Mh$ are $H$-coalgebra-to-algebra homomorphisms $(MMY, e^{\sharp\sharp}) \to (A, a)$:
- For $h \cdot \mu_Y$: by naturality of $\mu$, axiom (2) projected via $\pi_1$, monad associativity $\mu_Y \cdot \mu_{MY} = \mu_Y \cdot M\mu_Y$, naturality of $\bar\lambda$ at $\mu_Y$, and $(\ast)$,
  $$e^\sharp \cdot \mu_Y = H\mu_Y \cdot \bar\lambda_{MY} \cdot \mu_{HMY \times MY} \cdot MM\langle e, \eta_Y \rangle = H\mu_Y \cdot H\mu_{MY} \cdot \bar\lambda_{MMY} \cdot M\lambda_{MY} \cdot MM\langle e, \eta_Y \rangle$$
  $$= H\mu_Y \cdot HM\mu_Y \cdot \bar\lambda_{MMY} \cdot M\lambda_{MY} \cdot MM\langle e, \eta_Y \rangle = H\mu_Y \cdot \bar\lambda_{MY} \cdot M\bigl((H\mu_Y \times \mu_Y) \cdot \lambda_{MY} \cdot M\langle e, \eta_Y \rangle\bigr) = H\mu_Y \cdot e^{\sharp\sharp}.$$
  Hence $h \cdot \mu_Y = a \cdot Hh \cdot e^\sharp \cdot \mu_Y = a \cdot H(h \cdot \mu_Y) \cdot e^{\sharp\sharp}$.
- For $\widehat{b} \cdot Mh$: by $h = a \cdot Hh \cdot e^\sharp$, `(C*)`, and naturality of $\bar\lambda$ at $h$,
  $$\widehat{b} \cdot Mh = \widehat{b} \cdot Ma \cdot MHh \cdot Me^\sharp = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle Hh \cdot e^\sharp,\; a \cdot Hh \cdot e^\sharp \rangle$$
  $$= a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M(Hh \times h) \cdot M\langle e^\sharp, \mathrm{id}_{MY} \rangle = a \cdot H\widehat{b} \cdot HMh \cdot \bar\lambda_{MY} \cdot M\langle e^\sharp, \mathrm{id}_{MY} \rangle = a \cdot H(\widehat{b} \cdot Mh) \cdot e^{\sharp\sharp}.$$

By uniqueness in $(A, a)$, $h \cdot \mu_Y = \widehat{b} \cdot Mh$. Setting $u \triangleq h \cdot \eta_Y : Y \to A$, we get $h = h \cdot \mu_Y \cdot M\eta_Y = \widehat{b} \cdot Mu$, and by naturality of $\eta$, axiom (1), and $\mu_Y \cdot \eta_{MY} = \mathrm{id}_{MY}$:
$$u = h \cdot \eta_Y = a \cdot Hh \cdot H\mu_Y \cdot \bar\lambda_{MY} \cdot \eta_{HMY \times MY} \cdot \langle e, \eta_Y \rangle = a \cdot Hh \cdot H(\mu_Y \cdot \eta_{MY}) \cdot e = a \cdot H\widehat{b} \cdot HMu \cdot e.$$
For uniqueness, if $v : Y \to A$ satisfies $v = a \cdot H\widehat{b} \cdot HMv \cdot e$, then using `(C*)`, $v = \widehat{b} \cdot Mv \cdot \eta_Y$, naturality of $\bar\lambda$ at $\widehat{b} \cdot Mv$, $\widehat{b} \cdot M\widehat{b} = \widehat{b} \cdot \mu_A$, and naturality of $\mu$ at $v$:
$$\widehat{b} \cdot Mv = \widehat{b} \cdot Ma \cdot M(H\widehat{b} \cdot HMv \cdot e) = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle H\widehat{b} \cdot HMv \cdot e,\; v \rangle$$
$$= a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\bigl(H(\widehat{b} \cdot Mv) \times (\widehat{b} \cdot Mv)\bigr) \cdot M\langle e, \eta_Y \rangle = a \cdot H(\widehat{b} \cdot M\widehat{b} \cdot MMv) \cdot \bar\lambda_{MY} \cdot M\langle e, \eta_Y \rangle$$
$$= a \cdot H(\widehat{b} \cdot Mv \cdot \mu_Y) \cdot \bar\lambda_{MY} \cdot M\langle e, \eta_Y \rangle = a \cdot H(\widehat{b} \cdot Mv) \cdot e^\sharp.$$
By uniqueness in $(A, a)$, $\widehat{b} \cdot Mv = h$, hence $v = \widehat{b} \cdot Mv \cdot \eta_Y = h \cdot \eta_Y = u$. $\square$

**Lemma B (Generalized Theorem 2.16).** *Under `(C*)`, for every $e : Y \to MHMY$ there is a unique morphism $u : Y \to A$ with $u = \widehat{b} \cdot Ma \cdot MH\widehat{b} \cdot MHMu \cdot e$.*

*Proof.* Identical to the proof of Theorem 2.16 (`cia_ccs_full.tex:1129–1225`), replacing $c^{-1}$ by $a$ and invoking Lemma A on $\bar e \triangleq H(\mu_{HMY} \cdot Me) : HMY \to HM(HMY)$:
- If $g : HMY \to A$ is the unique solution of $\bar e$ ($g = a \cdot H\widehat{b} \cdot HMg \cdot H\mu_{HMY} \cdot HMe$), set $u \triangleq \widehat{b} \cdot Mg \cdot e : Y \to A$. Using $\widehat{b} \cdot \mu_A = \widehat{b} \cdot M\widehat{b}$ and naturality of $\mu$, $g = a \cdot H(\widehat{b} \cdot \mu_A \cdot MMg \cdot Me) = a \cdot H(\widehat{b} \cdot M(\widehat{b} \cdot Mg \cdot e)) = a \cdot H\widehat{b} \cdot HMu$, so $u = \widehat{b} \cdot M(a \cdot H\widehat{b} \cdot HMu) \cdot e = \widehat{b} \cdot Ma \cdot MH\widehat{b} \cdot MHMu \cdot e$.
- Conversely, if $v$ solves $e$, set $g_v \triangleq a \cdot H\widehat{b} \cdot HMv : HMY \to A$; then $a \cdot H\widehat{b} \cdot HMg_v \cdot \bar e = a \cdot H(\widehat{b} \cdot M(\widehat{b} \cdot Mg_v \cdot e)) = a \cdot H(\widehat{b} \cdot Mv) = g_v$, so by uniqueness in Lemma A, $g_v = g$, whence $v = \widehat{b} \cdot Mg_v \cdot e = \widehat{b} \cdot Mg \cdot e = u$. $\square$

**Theorem 4 (Split-Epimorphism Extension of Theorems 3.5 and 3.6).** *Assume `(C*)` and suppose $a : HA \to A$ is a split epimorphism, i.e., there exists $s : A \to HA$ with $a \cdot s = \mathrm{id}_A$. (In $\mathbf{Set}$ under AC, this is precisely surjectivity of $a$.) Then:*
1. ***Uniqueness of $\widehat{b}$:*** *$\widehat{b} : MA \to A$ is the unique $H$-coalgebra-to-algebra homomorphism from $(MA, \bar\lambda_A \cdot M\langle s, \mathrm{id}_A \rangle)$ to $(A, a)$ (hence is uniquely determined by $a$ and $\lambda$, and independent of the choice of section $s$).*
2. ***Theorem 3.5 holds:*** *$(A, k = a \cdot H\widehat{b})$ is a cia for $HM$.*
3. ***Theorem 3.6 holds:*** *$(A, k' = \widehat{b} \cdot Ma \cdot MH\widehat{b})$ is a cia for $MHM$.*

*Proof.*
1. Precompose `(C*)` with $Ms : MA \to MHA$. Since $a \cdot s = \mathrm{id}_A$, we obtain $\widehat{b} = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle s, \mathrm{id}_A \rangle$. Uniqueness follows immediately because $(A, a)$ is a cia for $H$.
2. Let $e : X \to HMX + A$. Form $\bar e \triangleq \mathrm{can} \cdot (\mathrm{id}_{HMX} + H\eta_A \cdot s) \cdot [e, \mathrm{inr}] : X + A \to HM(X + A)$, where $\mathrm{can} = [HM\mathrm{inl}, HM\mathrm{inr}]$. By Lemma A, $\bar e$ has a unique solution $u : X + A \to A$ satisfying $u = k \cdot HMu \cdot \bar e$.
   - *Identity on $A$:* Precomposing with $\mathrm{inr}$ and using naturality of $\eta$ and $\widehat{b} \cdot \eta_A = \mathrm{id}_A$ gives
     $$u \cdot \mathrm{inr} = k \cdot HM(u \cdot \mathrm{inr}) \cdot H\eta_A \cdot s = a \cdot H\widehat{b} \cdot H\eta_A \cdot H(u \cdot \mathrm{inr}) \cdot s = a \cdot H(u \cdot \mathrm{inr}) \cdot s.$$
     Thus $u \cdot \mathrm{inr}$ solves the flat $H$-equation $\mathrm{inl} \cdot s : A \to HA + A$ in the cia $(A, a)$. Since $a \cdot H(\mathrm{id}_A) \cdot s = a \cdot s = \mathrm{id}_A$, $\mathrm{id}_A$ also solves $\mathrm{inl} \cdot s$. By uniqueness in $(A, a)$, **$u \cdot \mathrm{inr} = \mathrm{id}_A$**.
   - *Existence:* Set $e^\dagger \triangleq u \cdot \mathrm{inl} : X \to A$. Then $HMu \cdot \mathrm{can} = [HMe^\dagger, \mathrm{id}_{HMA}]$, and $k \cdot H\eta_A \cdot s = a \cdot H\widehat{b} \cdot H\eta_A \cdot s = a \cdot s = \mathrm{id}_A$, so
     $$e^\dagger = u \cdot \mathrm{inl} = [k \cdot HMe^\dagger,\; k \cdot H\eta_A \cdot s] \cdot e = [k, \mathrm{id}_A] \cdot (HMe^\dagger + \mathrm{id}_A) \cdot e.$$
   - *Uniqueness:* If $t : X \to A$ is any solution of $e$ in $(A, k)$, set $v \triangleq [t, \mathrm{id}_A] : X + A \to A$. Then $k \cdot HMv \cdot \bar e \cdot \mathrm{inr} = k \cdot H\eta_A \cdot s = a \cdot s = \mathrm{id}_A = v \cdot \mathrm{inr}$ and $k \cdot HMv \cdot \bar e \cdot \mathrm{inl} = [k \cdot HMt, \mathrm{id}_A] \cdot e = t = v \cdot \mathrm{inl}$. Thus $v$ solves $\bar e$, so by Lemma A, $v = u$ and $t = v \cdot \mathrm{inl} = u \cdot \mathrm{inl} = e^\dagger$.
3. Let $e : X \to MHMX + A$. Form $\bar e \triangleq \mathrm{can}' \cdot (\mathrm{id}_{MHMX} + \eta_{HMA} \cdot H\eta_A \cdot s) \cdot [e, \mathrm{inr}] : X + A \to MHM(X + A)$, where $\mathrm{can}' = [MHM\mathrm{inl}, MHM\mathrm{inr}]$. By Lemma B, $\bar e$ has a unique solution $u : X + A \to A$ with $u = k' \cdot MHMu \cdot \bar e$. Since $k' \cdot \eta_{HMA} = \widehat{b} \cdot \eta_A \cdot a \cdot H\widehat{b} = k$ (by naturality of $\eta$ and $\widehat{b} \cdot \eta_A = \mathrm{id}_A$), the exact same three calculations using $k' \cdot \eta_{HMA} \cdot H\eta_A \cdot s = k \cdot H\eta_A \cdot s = a \cdot s = \mathrm{id}_A$ show:
   - $u \cdot \mathrm{inr} = a \cdot H(u \cdot \mathrm{inr}) \cdot s$, hence $u \cdot \mathrm{inr} = \mathrm{id}_A$ by uniqueness in $(A, a)$;
   - $e^\dagger = u \cdot \mathrm{inl}$ solves $e$ in $(A, k')$;
   - for any solution $t$ of $e$ in $(A, k')$, $[t, \mathrm{id}_A]$ solves $\bar e$, hence equals $u$ by Lemma B, so $t = u \cdot \mathrm{inl}$. $\square$

*(Remark on unary monads: if $M$ is a monad preserving binary coproducts with $A$, i.e., $M(Y + A) \cong MY + MA$ — as for a unary signature $KX = \Sigma_1 \times X$ — and $\lambda_0 : MH \to HM$ is a monad distributive law with `(C2)`, then Theorem 3.5 holds for **every** cia $(A, a)$, even non-surjective, by applying $(A, a)$ to $e^\sharp = [\mathrm{inl} \cdot H\mu_X \cdot (\lambda_0)_{MX},\; \mathrm{inr} \cdot \widehat{b}] \cdot Me : MX \to HMX + A$ (via the isomorphism $M(HMX + A) \cong MHMX + MA$) and noting both $h \cdot \mu_X$ and $\widehat{b} \cdot Mh$ solve the corresponding flat $H$-equation on $MMX$ with parameters $A$. Thus operations of arity $\ge 2$ — as in §2 — are also required for the counterexample to Theorem 3.5.)*
