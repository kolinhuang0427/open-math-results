# Disproof of the Unrestricted Converse of Proposition 5.1 and Exact Characterization on $\mathbf{Set}$

- **Target:** [TARGET.md](TARGET.md) — Marcello M. Bonsangue, Helle Hvid Hansen, Alexander Kurz, and Jurriaan Rot, *Presenting Distributive Laws*, *Logical Methods in Computer Science* **11**(3:2), 2015 (`doi:10.2168/LMCS-11(3:2)2015`, `lmcs:1578`, `arXiv:1503.02447`).
- **Answer:** **NO** (the unrestricted converse of Proposition 5.1 is **false**, even in $\mathcal{C} = \mathbf{Set}$ with finitary $F, \mathbb{T}, \mathbb{K}$, surjective $\tau$, and $\mathrm{Hom}_{\mathbf{Set}}(X, FTX) \ne \emptyset$ for every set $X$; and also false in the connected Grothendieck topos $\mathbf{Set}^\to$ with finitary $F$ preserving all colimits, pullbacks, weak pullbacks, monomorphisms, and epimorphisms).
- **Exact positive characterizations:** On $\mathbf{Set}$, the converse holds for all $(\mathbb{T}, \mathbb{K}, \lambda, \kappa, \tau)$ **if and only if** $F$ preserves monomorphisms (equivalently, $F(\emptyset \to 1)$ is injective, which follows from weak-pullback preservation). For general categories $\mathcal{C}$, it holds unconditionally whenever $F = \mathrm{Id}_{\mathcal{C}}$, and whenever every $Y \in \mathcal{C}$ admits a binary coproduct $X = Y + FY$, a morphism $a \colon Y \to FTX$, and monic $FK(\iota_1) \colon FKY \to FKX$ (in particular, in every pointed category with binary coproducts).
- **Companion verifier:** [verify.py](verify.py) (SHA-256 `8e2c1a7fc9bc5b8db91b94aa0d5ecbe84a9b17d4325a1cc46236d07de5a04168`, `6553` AST nodes, `796` lines, `28833` B, `0` `//` ops, `RC=0`; standalone exact finite checks covering small objects and morphisms — note that finite checks corroborate but do not replace the universal proofs below over infinite categories).

---

## 1. Exact Problem Statement and Standing Assumptions

In VoR PDF Section 5 (*Morphisms and Solutions*, p. 17), the authors place **only** the following standing assumptions:

> *"Throughout this Section, we let $\mathbb{T} = \langle T, \eta, \mu \rangle$ and $\mathbb{K} = \langle K, \theta, \nu \rangle$ be monads; and $\lambda \colon TF \Rightarrow FT$ and $\kappa \colon KF \Rightarrow FK$ be distributive laws of $\mathbb{T}$ and $\mathbb{K}$ over $F$, respectively."*

There are no additional restrictions on the category $\mathcal{C}$, the endofunctor $F \colon \mathcal{C} \to \mathcal{C}$, the monads $\mathbb{T}, \mathbb{K}$, the monad morphism $\tau \colon \mathbb{T} \Rightarrow \mathbb{K}$, or the objects $X \in \mathcal{C}$. (Weak-pullback preservation and "plain behaviour functors" appear only in Section 4.1, p. 10, for quotienting distributive laws via equations $\mathcal{E}$.)

Recall the definitions from the VoR PDF:
- **Distributive law:** a natural transformation $\lambda \colon TF \Rightarrow FT$ with $\lambda \circ \eta_F = F\eta$ and $\lambda \circ \mu_F = F\mu \circ \lambda_T \circ T\lambda$.
- **Morphism of distributive laws** (Definition 4.1, p. 10): a monad morphism $\tau \colon T \Rightarrow K$ (i.e., natural with $\tau \circ \eta = \theta$ and $\tau \circ \mu = \nu \circ K\tau \circ \tau_T$) satisfying
  $$F\tau_X \circ \lambda_X = \kappa_X \circ \tau_{FX} \qquad \text{for all } X \in \mathcal{C}. \tag{DL-mor}$$
- **Corecursive equation extension and functors** (Section 5, pp. 17–18): for $\phi \colon X \to FTX$, put $Q\phi = F\tau_X \circ \phi \colon X \to FKX$, $\phi^\lambda = F\mu_X \circ \lambda_{TX} \circ T\phi$, $(Q\phi)^\kappa = F\nu_X \circ \kappa_{KX} \circ K(Q\phi)$, $G_\lambda(\phi) = \langle TX, \mu_X, \phi^\lambda \rangle$, and $I G_\kappa Q(\phi) = \langle KX, \nu_X \circ \tau_{KX}, (Q\phi)^\kappa \rangle$.

Proposition 5.1 (VoR PDF p. 18, verbatim):

> If $\tau \colon \lambda \Rightarrow \kappa$ is a morphism of distributive laws, then for all $\phi \colon X \to FTX$ we have that $\tau_X$ is a $\lambda$-bialgebra morphism
> $$\tau_X \colon G_\lambda(\phi) \to I G_\kappa Q(\phi)$$
> or, equivalently, an $F$-coalgebra morphism $\tau_X \colon \langle TX, \phi^\lambda \rangle \to \langle KX, (Q\phi)^\kappa \rangle$.

*(Minor note on the original proof, VoR PDF p. 19: the diagram label prints $(\text{nat.}\lambda)$ as a harmless typo for $(\text{nat.}\kappa)$.)*

Open problem (VoR PDF Section 6, *Discussion and Conclusion*, p. 21, verbatim):

> *"More technically, it remains an open problem whether a converse of Proposition 5.1 holds. For the special case of $\mathcal{C} = \mathbf{Set}$, such a converse has been proved by Joost Winter (in personal communication). We intend to investigate the general case in future work."*

Because $\tau$ is already a monad morphism, $\tau_X \circ \mu_X = (\nu_X \circ \tau_{KX}) \circ T\tau_X$ holds automatically by naturality of $\tau$ and $\tau \circ \mu = \nu \circ K\tau \circ \tau_T$. Thus the **converse hypothesis** is precisely: for every object $X \in \mathcal{C}$ and every morphism $\phi \colon X \to FTX$,
$$F\tau_X \circ F\mu_X \circ \lambda_{TX} \circ T\phi = F\nu_X \circ \kappa_{KX} \circ KF\tau_X \circ K\phi \circ \tau_X. \tag{H}$$
The **converse conclusion** is that (DL-mor) holds for all $X \in \mathcal{C}$.

---

## 2. Counterexamples Refuting the Unrestricted Converse

### Counterexample 1 (in $\mathcal{C} = \mathbf{Set}$, finitary, surjective $\tau$, $\mathrm{Hom}(X, FTX) \ne \emptyset$ for all $X$)

- **Category:** $\mathcal{C} = \mathbf{Set}$ (connected, complete, cocomplete, locally finitely presentable Grothendieck topos).
- **Endofunctor $F \colon \mathbf{Set} \to \mathbf{Set}$:**
  $$F(\emptyset) = \{0, 1\}, \qquad F(X) = \{0\} \text{ for all } X \ne \emptyset,$$
  with $F(\mathrm{id}_\emptyset) = \mathrm{id}_{\{0,1\}}$ and $F(f)$ the unique map to $\{0\}$ whenever $\mathrm{cod}(f) \ne \emptyset$.
  - *Functoriality:* $F(\mathrm{id}_X) = \mathrm{id}_{F(X)}$ for all $X$. For $f \colon X \to Y$ and $g \colon Y \to Z$, if $Z = \emptyset$ then $X = Y = \emptyset$ and $f = g = \mathrm{id}_\emptyset$; if $Z \ne \emptyset$ then $F(Z) = \{0\}$ is terminal, so $F(g \circ f) = F(g) \circ F(f)$.
  - *Finitary:* A filtered colimit of sets is empty if and only if every object in the diagram is empty (in which case the image diagram under $F$ is constant at $\{0, 1\}$, with colimit $\{0, 1\}$); otherwise the non-empty objects form a cofinal subdiagram (whose image under $F$ is constant at $\{0\}$, with colimit $\{0\}$). Hence $F$ preserves all filtered colimits.
- **Monads and monad morphism:**
  - Let $M = \{0, 1\}$ be the two-element commutative idempotent monoid with unit $0$ and absorbing element $1$ ($0 \cdot m = m \cdot 0 = m$, $1 \cdot 1 = 1$). Let $T(X) = X \times M$ be the corresponding finitary writer monad: $\eta_X(x) = (x, 0)$, $\mu_X((x, m_1), m_2) = (x, m_1 \cdot m_2)$, and $T(f)(x, m) = (f(x), m)$.
  - Let $\mathbb{K} = (\mathrm{Id}_{\mathbf{Set}}, \mathrm{id}, \mathrm{id})$.
  - Let $\tau_X = \pi_1 \colon X \times M \to X$. Then $\tau$ is natural, componentwise surjective (regular epic), satisfies $\tau_X(\eta_X(x)) = \pi_1(x, 0) = x = \mathrm{id}_X(x)$, and satisfies $\tau_X(\mu_X((x, m_1), m_2)) = x = \tau_X(\tau_{TX}((x, m_1), m_2)) = \tau_X(T(\tau_X)((x, m_1), m_2))$. Hence $\tau \colon \mathbb{T} \Rightarrow \mathbb{K}$ is a monad morphism.
- **Distributive laws:**
  - $\kappa = \mathrm{id}_F \colon F \Rightarrow F$ (trivially a distributive law for $\mathrm{Id}_{\mathbf{Set}}$).
  - $\lambda_\emptyset \colon \{0, 1\} \times M \to \{0, 1\}$ given by $\lambda_\emptyset(u, 0) = u$ and $\lambda_\emptyset(u, 1) = 0$ for all $u \in \{0, 1\}$; and $\lambda_X \colon \{0\} \times M \to \{0\}$ the unique constant map for all $X \ne \emptyset$.
  - *Naturality of $\lambda$:* For $f = \mathrm{id}_\emptyset$, trivial. For $f \colon X \to Y$ with $Y \ne \emptyset$, $T(Y) \ne \emptyset$, so $FT(Y) = \{0\}$ is terminal and both composites agree.
  - *Unit law:* At $X = \emptyset$, $\lambda_\emptyset(\eta_{F\emptyset}(u)) = \lambda_\emptyset(u, 0) = u = \mathrm{id}_{\{0,1\}}(u) = F(\eta_\emptyset)(u)$. At $X \ne \emptyset$, $FT(X) = \{0\}$ is terminal.
  - *Multiplication law:* At $X = \emptyset$, $T\emptyset = \emptyset$ so $F\mu_\emptyset = \mathrm{id}_{\{0,1\}}$ and $\lambda_{T\emptyset} = \lambda_\emptyset$. For any $((u, m_1), m_2) \in (F\emptyset \times M) \times M$,
    $$\lambda_\emptyset(\mu_{F\emptyset}((u, m_1), m_2)) = \lambda_\emptyset(u, m_1 \cdot m_2) = \begin{cases} u & \text{if } m_1 = m_2 = 0, \\ 0 & \text{otherwise,} \end{cases}$$
    and
    $$F(\mu_\emptyset)(\lambda_{T\emptyset}(T(\lambda_\emptyset)((u, m_1), m_2))) = \lambda_\emptyset(\lambda_\emptyset(u, m_1), m_2) = \begin{cases} u & \text{if } m_1 = m_2 = 0, \\ 0 & \text{otherwise.} \end{cases}$$
    At $X \ne \emptyset$, $FT(X) = \{0\}$ is terminal.
- **Hypothesis (H) holds non-vacuously for every $X \in \mathbf{Set}$:**
  - Note $|\mathrm{Hom}_{\mathbf{Set}}(X, FTX)| = 1$ for **every** set $X$ (the unique empty map $\emptyset \to \{0, 1\}$ if $X = \emptyset$, and $\mathrm{const}_0$ if $X \ne \emptyset$).
  - For $X = \emptyset$, $T\emptyset = K\emptyset = \emptyset$, so both sides of (H) are the unique empty function $\emptyset \to \{0, 1\}$.
  - For $X \ne \emptyset$, $FKX = FX = \{0\}$ is terminal, so both sides of (H) are the unique map $TX \to \{0\}$.
- **Failure of (DL-mor):** At $X = \emptyset$ and $(1, 1) \in TF(\emptyset) = \{0, 1\} \times M$,
  $$(F\tau_\emptyset \circ \lambda_\emptyset)(1, 1) = \mathrm{id}_{\{0,1\}}(0) = 0 \;\ne\; 1 = \mathrm{id}_{\{0,1\}}(\pi_1(1, 1)) = (\kappa_\emptyset \circ \tau_{F\emptyset})(1, 1).$$

*(Variant 1b: On the same $\mathcal{C} = \mathbf{Set}$ and $F$, taking $\mathbb{K} = \mathbb{T}$, $\tau = \mathrm{id}_T$, $\lambda_\emptyset(u, 1) = 0$, and $\kappa_\emptyset(u, m) = u$ for all $u, m \in \{0, 1\}$ — with $\lambda_\emptyset(u, 0) = u$ and unique maps to $\{0\}$ for $X \ne \emptyset$ — likewise satisfies every axiom and (H) for all $X$, while failing (DL-mor) at $X = \emptyset, (1, 1)$ since $0 \ne 1$. Thus even $\tau = \mathrm{id}_T$ does not rescue the converse.)*

### Counterexample 2 (in $\mathcal{C} = \mathbf{Set} \sqcup \mathbf{Set}$, $F$ an involutive equivalence, surjective $\tau$)

To show that the unrestricted converse fails even when $F$ preserves **all** limits, colimits, monomorphisms, epimorphisms, and pullbacks:

- **Category:** $\mathcal{C} = \mathbf{Set} \sqcup \mathbf{Set}$, with objects $(i, X)$ ($i \in \{0, 1\}$, $X \in \mathbf{Set}$), $\mathrm{Hom}((i, X), (i, Y)) = \mathrm{Hom}_{\mathbf{Set}}(X, Y)$, and $\mathrm{Hom}((i, X), (j, Y)) = \emptyset$ for $i \ne j$.
- **Endofunctor:** $F(i, X) = (1 - i, X)$ and $F(f) = f$, a strict involutive equivalence ($F^2 = \mathrm{Id}_{\mathcal{C}}$), hence finitary and preserving all limits, colimits, monomorphisms, epimorphisms, and pullbacks.
- **Finitary monads and surjective monad morphism:** Let $E_T = \{a, b, c\}$ and $E_K = \{u, v\}$ (disjoint from $X$), and take exception monads $T(i, X) = (i, X + E_T)$ and $K(i, X) = (i, X + E_K)$ (with standard unit $\mathrm{inl}$ and flattening multiplication $\mu(\mathrm{in}(y)) = y$, $\mu(\mathrm{out}(e)) = \mathrm{out}(e)$). Let $\tau_{(i, X)} = \mathrm{id}_X + t_0$ where $t_0(a) = t_0(b) = u$ and $t_0(c) = v$; this is a natural, componentwise surjective monad morphism.
- **Distributive laws:** $\lambda_{(i, X)} = \mathrm{id}_{X + E_T}$ and $\kappa_{(i, X)} = \mathrm{id}_X + \mathrm{swap}_{u, v}$ (swapping $u \leftrightarrow v$ on $E_K$).
  - Naturality of $\kappa$ holds since morphisms act only on $X$.
  - Unit law: $\kappa \circ \theta_F = (\mathrm{id}_X + \mathrm{swap}) \circ \mathrm{inl} = \mathrm{inl} = F\theta$.
  - Multiplication law on $KKF(i, X) = (1 - i, (X + E_{K,\mathrm{in}}) + E_{K,\mathrm{out}})$:
    - $\mathrm{in}(\mathrm{in}(x)) \mapsto \mathrm{in}(x)$ on both sides;
    - $\mathrm{in}(\mathrm{out}(e)) \mapsto \mathrm{out}(\mathrm{swap}(e))$ on both sides (LHS applies $\nu_{FX}$ then $\kappa_X$; RHS applies $K(\kappa_X)$ to get $\mathrm{in}(\mathrm{out}(\mathrm{swap}(e)))$, leaves it fixed under $\kappa_{KX}$ which acts only on $E_{K,\mathrm{out}}$, then flattens via $F\nu_X$);
    - $\mathrm{out}(e) \mapsto \mathrm{out}(\mathrm{swap}(e))$ on both sides (LHS flattens to $\mathrm{out}(e)$ then swaps via $\kappa_X$; RHS is fixed by $K(\kappa_X)$, swapped to $\mathrm{out}(\mathrm{swap}(e))$ by $\kappa_{KX}$, then flattened by $F\nu_X$).
- **Hypothesis (H) and failure:** For every $Z = (i, X)$, $FTZ = (1 - i, X + E_T)$, so $\mathrm{Hom}_{\mathcal{C}}(Z, FTZ) = \emptyset$ and (H) holds vacuously. At $c \in TF(0, X)$,
  $$(F\tau_{(0,X)} \circ \lambda_{(0,X)})(c) = v \;\ne\; u = (\kappa_{(0,X)} \circ \tau_{F(0,X)})(c).$$

### Counterexample 3 (in the connected Grothendieck topos $\mathcal{C} = \mathbf{Set}^\to$, finitary $F$ preserving all colimits and pullbacks, regular-epi $\tau$)

To show that the unrestricted converse fails even in a connected, complete, cocomplete, locally finitely presentable Grothendieck topos with $F$ preserving weak pullbacks (and all colimits, pullbacks, monomorphisms, and epimorphisms):

- **Category:** $\mathcal{C} = \mathbf{Set}^\to$ (objects $u \colon X_0 \to X_1$; morphisms $(f_0, f_1)$ with $u_Y \circ f_0 = f_1 \circ u_X$). Connected, with initial object $0 = (\emptyset \to \emptyset)$ and terminal object $1 = (\{0\} \to \{0\})$.
- **Endofunctor:** $F(X_0 \xrightarrow{u} X_1) = (\emptyset \to X_0)$ and $F(f_0, f_1) = (\mathrm{id}_\emptyset, f_0)$.
  - Note $F(X) = B \times R(X)$ where $B = (\emptyset \to \{0\})$ and $R(X_0 \to X_1) = (X_0 \xrightarrow{\mathrm{id}} X_0)$. Since colimits and pullbacks in $\mathbf{Set}^\to$ are computed pointwise (and $B \times -$ is a left adjoint in the cartesian closed category $\mathbf{Set}^\to$, while $R$ is precomposition with the functor $\mathbf{2} \to \mathbf{2}$ sending $0, 1 \mapsto 0$), $F$ is finitary and preserves **all** colimits (including the empty colimit $0$), **all** pullbacks, **all** weak pullbacks, **all** equalizers, monomorphisms, and epimorphisms. *(It does not preserve the terminal object, since $F(1) = B \ne 1$.)*
- **Finitary monads and regular-epi monad morphism:**
  - Let $M_T = \{0, 1, 2\}$ with unit $0$ and $a \cdot b = a$ for $a, b \in \{1, 2\}$ (associative left-zero band with adjoined unit).
  - Let $M_K = \{0, 1\}$ with unit $0$ and $1 \cdot 1 = 1$.
  - Put $T(X) = X \times (M_T \xrightarrow{\mathrm{id}} M_T)$ and $K(X) = X \times (M_K \xrightarrow{\mathrm{id}} M_K)$ (componentwise writer monads induced by the constant arrow monoid objects $(M_T \xrightarrow{\mathrm{id}} M_T)$ and $(M_K \xrightarrow{\mathrm{id}} M_K)$, with units $(0, 0)$ and componentwise multiplication).
  - Put $\tau_X = \mathrm{id}_X \times (t_m, t_m)$ where $t_m(0) = 0$ and $t_m(1) = t_m(2) = 1$. Since $t_m$ is a surjective monoid homomorphism, $\tau$ is a componentwise surjective (hence regular epic) monad morphism.
- **Distributive laws:** Since $TF(X) = (\emptyset \to X_0 \times M_T) = FT(X)$ and $KF(X) = (\emptyset \to X_0 \times M_K) = FK(X)$:
  - $\lambda_X = \mathrm{id}$ (trivially satisfies naturality, unit, and multiplication laws).
  - $\kappa_X = (\mathrm{id}_\emptyset, (x_0, m) \mapsto (x_0, 0))$. Naturality holds since $f_0$ acts on the first coordinate; unit law holds since $\kappa_X(x_0, 0) = (x_0, 0) = F\theta_X(x_0)$; multiplication law holds since both sides map $((x_0, m_1), m_2) \mapsto (x_0, 0)$ (as $0 \cdot 0 = 0$).
- **Hypothesis (H) and failure:**
  - When $X_0 = \emptyset$: $FT(X) = (\emptyset \to \emptyset) = FK(X)$. If $X_1 = \emptyset$ (i.e., $X = 0$), $\mathrm{Hom}_{\mathbf{Set}^\to}(0, 0)$ has size $1$ and (H) holds trivially; if $X_1 \ne \emptyset$, $\mathrm{Hom}_{\mathbf{Set}^\to}(X, (\emptyset \to \emptyset)) = \emptyset$ (vacuous).
  - When $X_0 \ne \emptyset$: $FT(X)_0 = \emptyset$, so $\mathrm{Hom}_{\mathbf{Set}^\to}(X, FTX) = \emptyset$ (vacuous).
  - At $X = 1 = (\{0\} \to \{0\})$ and $(0, 2) \in TF(1)_1 = \{0\} \times M_T$:
    $$(F\tau_1 \circ \lambda_1)(0, 2) = (0, t_m(2)) = (0, 1) \;\ne\; (0, 0) = \kappa_1(0, 1) = (\kappa_1 \circ \tau_{F1})(0, 2).$$

### Summary Comparison of Counterexamples

| Property | CEX 1 ($\mathbf{Set}$) | CEX 2 ($\mathbf{Set} \sqcup \mathbf{Set}$) | CEX 3 ($\mathbf{Set}^\to$) |
|---|---|---|---|
| Connected, complete, cocomplete, LFP topos | **Yes** | No | **Yes** |
| $F$ finitary | **Yes** | **Yes** | **Yes** |
| $F$ preserves weak pullbacks / pullbacks / monos / epis | No ($F(\emptyset \to 1)$ not mono) | **Yes** ($F^2 = \mathrm{Id}$) | **Yes** (all colimits & pullbacks; not $1$) |
| $\mathbb{T}, \mathbb{K}$ finitary monads | **Yes** | **Yes** | **Yes** |
| $\tau$ componentwise surjective (regular epi) | **Yes** ($\pi_1$) | **Yes** | **Yes** |
| $\mathrm{Hom}(X, FTX) \ne \emptyset$ for all $X$ | **Yes** (size $1$ for all $X$) | No (empty for all $X$) | Only at $X = 0$ (empty if $X_1 \ne \emptyset$) |
| $K(0) \ne 0$ | No ($K(\emptyset) = \emptyset$) | N/A (no initial $0$; $K(i, \emptyset) \ne (i, \emptyset)$) | No ($K(0) = 0$) |

---

## 3. Exact `IFF` Characterization in $\mathbf{Set}$ and General Sufficiency Theorems

To explain exactly why Counterexample 1 arises in $\mathbf{Set}$ despite Joost Winter's claim (and to characterize when the converse *does* hold), we prove two sharp positive results.

### Theorem 1 (General Sufficiency Criterion)

Let $\mathcal{C}$ be any category, $\mathbb{T} = (T, \eta, \mu)$ and $\mathbb{K} = (K, \theta, \nu)$ monads on $\mathcal{C}$, $F \colon \mathcal{C} \to \mathcal{C}$ an endofunctor, $\lambda \colon TF \Rightarrow FT$ and $\kappa \colon KF \Rightarrow FK$ distributive laws, and $\tau \colon \mathbb{T} \Rightarrow \mathbb{K}$ a monad morphism satisfying (H) for all $X \in \mathcal{C}$ and all $\phi \colon X \to FTX$.

1. **Identity functor ($F = \mathrm{Id}_{\mathcal{C}}$):** (DL-mor) holds unconditionally in **every** category $\mathcal{C}$ (no coproducts or limits required).
2. **Coproduct criterion:** If for an object $Y \in \mathcal{C}$, (i) the binary coproduct $X = Y + FY$ exists (with injections $\iota_1 \colon Y \to X$, $\iota_2 \colon FY \to X$), (ii) there exists a morphism $a \colon Y \to FTX$, and (iii) $FK(\iota_1) \colon FKY \to FKX$ is a monomorphism, then $F\tau_Y \circ \lambda_Y = \kappa_Y \circ \tau_{FY}$.

**Proof.**
1. Set $\phi = \eta_X \colon X \to TX$ in (H). Then
   $$\text{LHS} = \tau_X \circ \mu_X \circ \lambda_{TX} \circ T\eta_X = \tau_X \circ \mu_X \circ T\eta_X \circ \lambda_X = \tau_X \circ \lambda_X$$
   (by naturality of $\lambda$ and $\mu_X \circ T\eta_X = \mathrm{id}_{TX}$), and
   $$\text{RHS} = \nu_X \circ \kappa_{KX} \circ K\tau_X \circ K\eta_X \circ \tau_X = \nu_X \circ \kappa_{KX} \circ K\theta_X \circ \tau_X = \nu_X \circ K\theta_X \circ \kappa_X \circ \tau_X = \kappa_X \circ \tau_X$$
   (by functoriality of $K$, $\tau \circ \eta = \theta$, naturality of $\kappa$, and $\nu_X \circ K\theta_X = \mathrm{id}_{KX}$).
2. Let $\phi = [a,\; F(\eta_X \circ \iota_1)] \colon Y + FY \to FTX$, so $\phi \circ \iota_2 = F(\eta_X \circ \iota_1)$. Precomposing (H) with $T\iota_2 \colon TFY \to TX$ yields:
   $$\begin{aligned}
   \text{LHS} \circ T\iota_2
   &= F(\tau_X \circ \mu_X) \circ \lambda_{TX} \circ TF(\eta_X \circ \iota_1) \\
   &= F(\tau_X \circ \mu_X) \circ FT(\eta_X \circ \iota_1) \circ \lambda_Y && (\text{nat. } \lambda) \\
   &= F(\tau_X \circ \mu_X \circ T\eta_X \circ T\iota_1) \circ \lambda_Y \\
   &= F(\tau_X \circ T\iota_1) \circ \lambda_Y && (\mu_X \circ T\eta_X = \mathrm{id}_{TX}) \\
   &= FK\iota_1 \circ F\tau_Y \circ \lambda_Y && (\text{nat. } \tau),
   \end{aligned}$$
   and
   $$\begin{aligned}
   \text{RHS} \circ T\iota_2
   &= F\nu_X \circ \kappa_{KX} \circ KF\tau_X \circ K\phi \circ K\iota_2 \circ \tau_{FY} && (\text{nat. } \tau) \\
   &= F\nu_X \circ \kappa_{KX} \circ KF(\tau_X \circ \eta_X \circ \iota_1) \circ \tau_{FY} \\
   &= F\nu_X \circ \kappa_{KX} \circ KF(\theta_X \circ \iota_1) \circ \tau_{FY} && (\tau \circ \eta = \theta) \\
   &= F(\nu_X \circ K\theta_X \circ K\iota_1) \circ \kappa_Y \circ \tau_{FY} && (\text{nat. } \kappa) \\
   &= FK\iota_1 \circ \kappa_Y \circ \tau_{FY} && (\nu_X \circ K\theta_X = \mathrm{id}_{KX}).
   \end{aligned}$$
   Cancelling the monomorphism $FK(\iota_1)$ on the left gives $F\tau_Y \circ \lambda_Y = \kappa_Y \circ \tau_{FY}$. $\square$

**Corollary (Pointed categories).** If $\mathcal{C}$ is pointed (has a zero object $0$) and has binary coproducts — e.g., $\mathbf{Set}_*, \mathbf{Vect}_k, \mathbf{Ab}, \mathbf{Grp}, \mathbf{Mon}, \mathbf{CMon}, \mathbf{JSL}, \mathbf{Rel}$ — then the converse of Proposition 5.1 holds unconditionally for all $F, \mathbb{T}, \mathbb{K}, \lambda, \kappa, \tau$. *(Take $a = 0 \colon Y \to FTX$; $[\mathrm{id}_Y, 0] \colon Y + FY \to Y$ splits $\iota_1$, so every functor preserves it as a split monomorphism.)*

### Theorem 2 (Exact `IFF` Characterization in $\mathbf{Set}$)

For an endofunctor $F \colon \mathbf{Set} \to \mathbf{Set}$, the following are equivalent:
1. For **all** monads $\mathbb{T}, \mathbb{K}$ on $\mathbf{Set}$, all distributive laws $\lambda \colon TF \Rightarrow FT$ and $\kappa \colon KF \Rightarrow FK$, and all monad morphisms $\tau \colon \mathbb{T} \Rightarrow \mathbb{K}$, condition (H) for all $X \in \mathbf{Set}$ and $\phi \colon X \to FTX$ implies (DL-mor).
2. $F$ preserves monomorphisms.
3. $F(j \colon \emptyset \to 1)$ is injective.

*(In particular, every weak-pullback-preserving functor — hence every polynomial or plain-behaviour functor — satisfies (3), because the pullback of $j, j \colon \emptyset \to 1$ is $(\emptyset, \mathrm{id}_\emptyset, \mathrm{id}_\emptyset)$, so weak-pullback preservation forces $F(j)(u_0) = F(j)(u_1) \implies u_0 = u_1$.)*

**Proof.**
- $(2) \Leftrightarrow (3)$: Clearly $(2) \Rightarrow (3)$. Conversely, every monomorphism $f \colon X \hookrightarrow Y$ with $X \ne \emptyset$ is split and thus preserved by every functor; $\mathrm{id}_\emptyset$ is trivial; and any $f \colon \emptyset \to Y$ ($Y \ne \emptyset$) factors as $g \circ j$ where $g \colon 1 \to Y$ is a split mono, so $F(f) = F(g) \circ F(j)$ is injective whenever $F(j)$ is.
- $(3) \Rightarrow (1)$: If $F \equiv \emptyset$, then $\lambda_Y \colon T\emptyset \to \emptyset$ forces $T\emptyset = \emptyset$ and $\kappa_Y \colon K\emptyset \to \emptyset$ forces $K\emptyset = \emptyset$, so both sides of (DL-mor) are $\mathrm{id}_\emptyset$ for every $Y$. Otherwise $FY \ne \emptyset$ for every non-empty set $Y$ (since if $FY = \emptyset$ for some $Y \ne \emptyset$, every set $Z$ admits a map $Z \to Y$, forcing $FZ = \emptyset$). For every non-empty $Y$, pick $y_0 \in Y$ and $u_0 \in FY$; taking $X = Y + FY$, $a(y) = F(\eta_X \circ \iota_1)(u_0)$, and retraction $[\mathrm{id}_Y, \mathrm{const}_{y_0}]$ for $\iota_1$, Theorem 1(2) yields $F\tau_Y \circ \lambda_Y = \kappa_Y \circ \tau_{FY}$.

  Finally, for $Y = \emptyset$, precompose $F\tau_1 \circ \lambda_1 = \kappa_1 \circ \tau_{F1}$ with $TF(j)$ (where $j \colon \emptyset \to 1$). By naturality of $\lambda, \kappa, \tau$, this gives
  $$FK(j) \circ F\tau_\emptyset \circ \lambda_\emptyset = FK(j) \circ \kappa_\emptyset \circ \tau_{F\emptyset}.$$
  If $K\emptyset \ne \emptyset$, choose $u \colon 1 \to K\emptyset$. Since $\emptyset$ is initial, $u \circ j = \theta_\emptyset$, hence $(\nu_\emptyset \circ Ku) \circ Kj = \nu_\emptyset \circ K\theta_\emptyset = \mathrm{id}_{K\emptyset}$, so $Kj$ (and thus $FK(j)$) is a split monomorphism. If $K\emptyset = \emptyset$, then $K(j) \colon \emptyset \to K1$ is a monomorphism, so $FK(j)$ is injective by $(2)$. Cancelling $FK(j)$ yields $F\tau_\emptyset \circ \lambda_\emptyset = \kappa_\emptyset \circ \tau_{F\emptyset}$.
- $(\neg 3) \Rightarrow (\neg 1)$: Suppose $u_0 \ne u_1 \in F(\emptyset)$ satisfy $F(j)(u_0) = F(j)(u_1)$. Take $M = \{0, 1\}$ ($0$ unit, $1$ absorbing idempotent), $T(X) = X \times M$, $\mathbb{K} = (\mathrm{Id}_{\mathbf{Set}}, \mathrm{id}, \mathrm{id})$, $\tau_X = \pi_1$, and $\kappa = \mathrm{id}_F$. Define $\lambda_X \colon FX \times M \to FTX$ by:
  - for $X \ne \emptyset$: $\lambda_X(u, m) := F(\eta_X)(u)$ for all $u \in FX$ and $m \in M$;
  - for $X = \emptyset$: $\lambda_\emptyset(u, 0) := u$, and $\lambda_\emptyset(u, 1) := u_0$ if $u = u_1$, else $u$.
  - *Naturality:* For $f = \mathrm{id}_\emptyset$, trivial. For $f \colon \emptyset \to X$ with $X \ne \emptyset$, $f = g \circ j$ for some $g \colon 1 \to X$, so $T(f) = \eta_X \circ f = \eta_X \circ g \circ j$ (by initiality of $\emptyset$), whence $FT(f)$ factors through $F(j)$ and satisfies $FT(f)(u_0) = FT(f)(u_1)$. Thus for $(u_1, 1)$, $FT(f)(\lambda_\emptyset(u_1, 1)) = FT(f)(u_0) = FT(f)(u_1) = F(\eta_X)(F(f)(u_1)) = \lambda_X(TF(f)(u_1, 1))$, and all other inputs satisfy $\lambda_\emptyset(u, m) = u$, giving $FT(f)(u) = F(\eta_X \circ f)(u) = \lambda_X(TF(f)(u, m))$. For $f \colon X \to Y$ with $X \ne \emptyset$, naturality of $\eta$ gives $FT(f)(F(\eta_X)(u)) = F(\eta_Y \circ f)(u) = \lambda_Y(TF(f)(u, m))$.
  - *Unit law:* At $X \ne \emptyset$, $\lambda_X(u, 0) = F(\eta_X)(u)$; at $X = \emptyset$, $\lambda_\emptyset(u, 0) = u = F(\eta_\emptyset)(u)$.
  - *Multiplication law:* At $X \ne \emptyset$, on $((u, m_1), m_2)$, LHS is $\lambda_X(u, m_1 m_2) = F(\eta_X)(u)$ and RHS is $F(\mu_X)(\lambda_{TX}(F(\eta_X)(u), m_2)) = F(\mu_X \circ \eta_{TX} \circ \eta_X)(u) = F(\eta_X)(u)$. At $X = \emptyset$, $T\emptyset = \emptyset$ and $F\mu_\emptyset = \mathrm{id}_{F\emptyset}$, so both sides send $(u_1, m_1, m_2)$ to $u_0$ if $(m_1, m_2) \ne (0, 0)$ and to $u_1$ if $m_1 = m_2 = 0$, and fix all $u \ne u_1$.
  - *Hypothesis (H):* At $X = \emptyset$, $T\emptyset = K\emptyset = \emptyset$, so (H) holds trivially (and $\mathrm{Hom}_{\mathbf{Set}}(\emptyset, FT\emptyset) = \{\emptyset \to F\emptyset\}$ is non-empty). At every non-empty set $Y \ne \emptyset$, $F(\tau_Y)(\lambda_Y(u, m)) = F(\tau_Y \circ \eta_Y)(u) = F(\mathrm{id}_Y)(u) = u = \kappa_Y(\tau_{FY}(u, m))$, so (DL-mor) holds componentwise at $Y$. Since $X \ne \emptyset \implies TX = X \times M \ne \emptyset$, (DL-mor) holds at component $TX$, which implies (H) at $X$ for every $\phi \colon X \to FTX$ (by the proof diagram of Proposition 5.1, VoR PDF p. 19, which invokes (DL-mor) at $TX$).
  - *Failure of (DL-mor):* At $X = \emptyset$ and $(u_1, 1) \in F(\emptyset) \times M$, $(F\tau_\emptyset \circ \lambda_\emptyset)(u_1, 1) = u_0 \ne u_1 = (\kappa_\emptyset \circ \tau_{F\emptyset})(u_1, 1)$. $\square$

---

## 4. Scope and Non-Claims

- **Proved here:** Complete disproof of the **literal unrestricted** converse of Proposition 5.1 (Counterexamples 1, 1b, 2, 3), exact `IFF` characterization for $\mathcal{C} = \mathbf{Set}$ (Theorem 2, clarifying the implicit assumption behind Joost Winter's personal communication), and general sufficiency criteria covering $F = \mathrm{Id}_{\mathcal{C}}$ and all pointed categories with binary coproducts (Theorem 1).
- **Refined sub-question left open:** Whether the converse holds when one **simultaneously** imposes all four non-degeneracy conditions: (i) $\mathcal{C}$ is a connected Grothendieck topos (or locally finitely presentable category with binary coproducts), (ii) $F$ is finitary and preserves weak pullbacks (or all pullbacks), (iii) $\mathrm{Hom}_{\mathcal{C}}(X, FTX) \ne \emptyset$ for **every** $X \in \mathcal{C}$, and (iv) $K(0) \ne 0$ (and $\mathbb{T}, \mathbb{K}$ finitary, $\tau$ regular epic). By Theorem 1(2), any counterexample to that refined version must force $FK(\iota_1 \colon Y \to Y + FY)$ to fail to be a monomorphism for some $Y$.
- **Verification note:** [verify.py](verify.py) (SHA-256 prefix `8e2c1a7f`, `6553` AST nodes, `796` lines, `28833` B, `0` `//` ops, `RC=0`) executes exact finite sanity checks on small objects and morphisms; the proofs above hold for all sets and objects without finiteness restrictions. Nothing in this directory is externally peer-reviewed or formalized in Lean 4.
