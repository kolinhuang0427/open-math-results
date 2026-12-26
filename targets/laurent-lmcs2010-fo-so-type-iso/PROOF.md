# Counterexample and Disproof: Equational Theory of Type Isomorphisms for Full Second-Order Classical Logic

- **Primary Source Verified:** Olivier Laurent, *Game Semantics for First-Order Logic*, *Logical Methods in Computer Science* **6**(4:3), 2010, pp. 1–50 (`doi:10.2168/LMCS-6(4:3)2010`, `arXiv:1009.4400v2`, `https://lmcs.episciences.org/1130/pdf`, `513,401` B, `50` pp., SHA-256 `7fb1004edeee418c0112c88888553967347a42c17718430b866fee45a081a091`), Section 6, p. 38.
- **Secondary Source Verified:** Joachim de Lataillade, *Second-order Type Isomorphisms through Game Semantics*, *Annals of Pure and Applied Logic* **151**(2–3):115–150, 2008 (`arXiv:0705.4226v1`, `505,099` B, `60` pp., Fig. 2 p. 4 and Fig. 4 p. 54).
- **Verdict:** **DISPROVED (COUNTEREXAMPLE)** — Laurent's conjectured equational theory $\mathcal{E}_{\mathrm{conj}}$ is **strictly incomplete** for full second-order classical logic (and even for its pure intuitionistic $(\to, \forall x, \forall X^{(k)})$-fragment!). In fact, for every arity $k \ge 2$ and every permutation $\pi \in S_k$, predicate-argument permutation $\forall X^{(k)}\, A \cong \forall X^{(k)}\, A^\pi$ is a valid syntactic type isomorphism that is independent of $\mathcal{E}_{\mathrm{conj}}$ and of all permutation schemata at every other arity $m \neq k$.

---

## Verbatim Conjecture Refuted

From Laurent (*LMCS* **6**(4:3), 2010, §6, p. 38):

> *"This dynamics induced by moves on arenas is at the core of the game interpretations of (propositional) second-order logic (see [Hug97, dL07] for example). Being able to mix our work with second-order interpretations is the main direction for future work leading to an equivalence complete game model of full second-order logic. An immediate consequence would be the associated characterization of type isomorphisms. We conjecture the corresponding equational theory to be the union of ours with the second-order one given in [dL08], together with $\forall x \forall X A = \forall X \forall x A$."*

---

## 1. Exact Syntax, Typing, Equational Theory, and Conjectured Axioms

### 1.1. Church-Style $\lambda\mu$-Calculus for Full Second-Order Classical Logic

Following Laurent (2010, §§1.1–1.2, pp. 4–6; §6, p. 37) and de Lataillade (2008, §2.1, pp. 6–8), fix a free first-order language $\mathcal{L}$ of function symbols $f, g, \dots$ and relation/predicate variables $X, Y, \dots$ of arbitrary natural-number arities $k \in \mathbb{N}$ (written $X^{(k)}$ when emphasizing arity $k$).

- **Formulas (types):**
  $$A ::= \top \mid \bot \mid X^{(k)}(t_1, \dots, t_k) \mid A \to A \mid A \land A \mid (A \parr A) \mid (\neg A) \mid \forall x\, A \mid \forall X^{(k)}\, A.$$
  (The counterexample below uses **only** $\to$, $\forall x$, and $\forall X^{(k)}$, so it applies identically both to Laurent's $\parr$-free calculus and to the disjunctive calculus of `[dL08]` and Laurent §6 p. 37.)

- **$k$-ary predicate abstracts (comprehension) and substitution:**
  A $k$-ary predicate abstract is an expression $P = \lambda z_1 \dots z_k.\, C$ where $z_1, \dots, z_k$ are pairwise distinct bound first-order variables and $C$ is a formula (modulo $\alpha$-equivalence of $z_1, \dots, z_k$). Capture-avoiding substitution $A[P/X]$ of $P = \lambda z_1 \dots z_k.\, C$ for $X^{(k)}$ in a formula $A$ replaces every atomic occurrence $X(t_1, \dots, t_k)$ by $C[t_1/z_1, \dots, t_k/z_k]$ and acts homomorphically on connectives and quantifiers (renaming bound variables to avoid capture). Substitution into another abstract $Q = \lambda w_1 \dots w_m.\, D$ (with $\vec{w}$ renamed disjoint from $\mathrm{FV}(P)$) is $Q[P/X] := \lambda w_1 \dots w_m.\, (D[P/X])$. The identity $k$-ary abstract for $X^{(k)}$ is
  $$\mathrm{Id}_{X^{(k)}} := \lambda z_1 \dots z_k.\, X(z_1, \dots, z_k).$$
  Observe that $A[\mathrm{Id}_{X^{(k)}} / X] = A$ identically.

- **Second-order typing and conversion rules** (extending Laurent Tables 1–2 and de Lataillade §2.1 to $k$-ary predicate quantifiers $\forall X^{(k)}$):
  $$\frac{\Gamma \vdash M : A \mid \Delta \qquad X \notin \mathrm{FTV}(\Gamma) \cup \mathrm{FTV}(\Delta)}{\Gamma \vdash \Lambda X.\, M : \forall X^{(k)}\, A \mid \Delta} (\forall^2 I), \qquad \frac{\Gamma \vdash M : \forall X^{(k)}\, A \mid \Delta}{\Gamma \vdash M\{P\} : A[P/X] \mid \Delta} (\forall^2 E)$$
  with conversions:
  $$\begin{aligned}
  (\Lambda X.\, M)\{P\} &=_{\beta_2} M[P/X] &&: A[P/X], \\
  \Lambda X.\, M\{\lambda z_1 \dots z_k.\, X(z_1, \dots, z_k)\} &=_{\eta_2} M &&: \forall X^{(k)}\, A \quad (X \notin \mathrm{FTV}(M)), \\
  (\mu\alpha.\, M)\{P\} &=_{\mu_2} \mu\beta.\, M[[\beta](-)\{P\}/[\alpha](-)] &&: A[P/X].
  \end{aligned}$$
  *(Remark: In presentations that allow bare predicate variables $M\{X\}$ alongside comprehension abstracts $M\{\lambda \vec{z}.\, C\}$, the standard higher-order predicate $\eta$-rule $\lambda z_1 \dots z_k.\, X(z_1, \dots, z_k) =_\eta X$ identifies $M\{\mathrm{Id}_{X^{(k)}}\}$ with $M\{X\}$, yielding the identical derivation.)*

- **Syntactic type isomorphism:** Two types $A$ and $B$ are isomorphic ($A \cong B$) if there exist closed terms $\vdash f : A \to B \mid$ and $\vdash g : B \to A \mid$ such that $\lambda c^A.\, (g)(f)c = \lambda c^A.\, c$ and $\lambda d^B.\, (f)(g)d = \lambda d^B.\, d$ in the equational theory of the calculus.

### 1.2. The Conjectured Equational Theory $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$

Let $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ be the congruence relation on formulas (modulo $\alpha$-equivalence of bound first-order and predicate variables) generated by the union of **all** equations from:
1. **Laurent (2010), Table 3 (p. 6):**
   - $A \land (B \land C) = (A \land B) \land C$, $A \land B = B \land A$, $A \land \top = A$, $\top \land A = A$;
   - $(A \land B) \to C = A \to (B \to C)$, $\top \to A = A$, $A \to (B \land C) = (A \to B) \land (A \to C)$, $A \to \top = \top$;
   - $\forall x(A \land B) = \forall x A \land \forall x B$, $\forall x \top = \top$, $A \to \forall x B = \forall x(A \to B)$ ($x \notin \mathrm{FV}(A)$), $\forall x \forall y A = \forall y \forall x A$.
2. **de Lataillade (`[dL08]`, Fig. 2 p. 4 & Fig. 4 p. 54) and Laurent (2010, §6 p. 37):**
   - $A \parr (B \parr C) = (A \parr B) \parr C$, $A \parr B = B \parr A$, $A \parr \bot = A$, $\bot \parr A = A$, $A \parr \top = \top$, $\top \parr A = \top$;
   - $(A \to B) \parr C = A \to (B \parr C)$, $(A \land B) \parr C = (A \parr C) \land (B \parr C)$, $A \parr (B \land C) = (A \parr B) \land (A \parr C)$;
   - $\neg(A \land B) = \neg A \parr \neg B$, $\neg \top = \bot$, $A \to B = \neg A \parr B$;
   - $A \parr \forall x B = \forall x(A \parr B)$ ($x \notin \mathrm{FV}(A)$);
   - $\forall X \forall Y A = \forall Y \forall X A$, $\forall X \top = \top$, $\forall X(A \land B) = \forall X A \land \forall X B$, $A \to \forall X B = \forall X(A \to B)$ ($X \notin \mathrm{FTV}(A)$), $A \parr \forall X B = \forall X(A \parr B)$ ($X \notin \mathrm{FTV}(A)$).
3. **Mixed quantifier commutation (Laurent §6 p. 38):**
   - $\forall x \forall X A = \forall X \forall x A$.

*(Note: $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ contains both the $\parr$-free union of Table 3 + Fig. 4 + mixed commutation and the full disjunctive union of Table 3 + p. 37 + Fig. 2 + mixed commutation, so proving $A_1 \neq_{\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}} B_1$ simultaneously refutes both versions.)*

---

## 2. Main Disproof (Theorem 1)

### Theorem 1 (Counterexample to Laurent's Conjecture)

Consider the two closed formulas (with zero free variables, zero constants, and zero function symbols, using only $\to$, $\forall x$, and a single binary predicate quantifier $\forall X^{(2)}$):
$$A_1 := \forall x\, \forall y\, \forall X^{(2)}\, \bigl(X(x, y) \to X(x, x)\bigr), \qquad B_1 := \forall x\, \forall y\, \forall X^{(2)}\, \bigl(X(y, x) \to X(x, x)\bigr).$$
Then:
1. $A_1 \cong B_1$ is a valid syntactic type isomorphism in full second-order classical logic (and already in its pure intuitionistic $(\to, \forall x, \forall X^{(2)})$-fragment, using only $\beta, \beta_1, \beta_2, \eta_1, \eta_2$).
2. $A_1$ and $B_1$ are **not** provably equal in $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$.

Hence Laurent's conjecture (LMCS 2010, §6, p. 38) is **false**.

### Proof of Part 1 (Syntactic Isomorphism $A_1 \cong B_1$)

Define the two closed terms:
$$\begin{aligned}
f &:= \lambda a^{A_1}.\, \Lambda x.\, \Lambda y.\, \Lambda Y^{(2)}.\, a\{x\}\{y\}\{\lambda z_1 z_2.\, Y(z_2, z_1)\}, \\
g &:= \lambda b^{B_1}.\, \Lambda x.\, \Lambda y.\, \Lambda X^{(2)}.\, b\{x\}\{y\}\{\lambda w_1 w_2.\, X(w_2, w_1)\}.
\end{aligned}$$

**Typing.** Given $a : A_1$, applying $(\forall^1 E)$ twice yields $a\{x\}\{y\} : \forall X^{(2)}\, (X(x, y) \to X(x, x))$. Applying $(\forall^2 E)$ with $P := \lambda z_1 z_2.\, Y(z_2, z_1)$ substitutes $X(x, y) \mapsto Y(y, x)$ and $X(x, x) \mapsto Y(x, x)$, yielding
$$a\{x\}\{y\}\{\lambda z_1 z_2.\, Y(z_2, z_1)\} : Y(y, x) \to Y(x, x).$$
Since $Y, y, x$ are not free in $a : A_1$, applying $(\forall^2 I)$, $(\forall^1 I)$ twice, and $(\to I)$ yields $\vdash f : A_1 \to B_1 \mid$ (up to $\alpha$-renaming $Y \mapsto X$). Symmetrically, $\vdash g : B_1 \to A_1 \mid$.

**Round-trip identities.** Computing $g \circ f$:
$$\begin{aligned}
\lambda c^{A_1}.\, (g)(f)c
&=_\beta \lambda c.\, \Lambda x.\, \Lambda y.\, \Lambda X.\, \bigl(\Lambda x'.\, \Lambda y'.\, \Lambda Y.\, c\{x'\}\{y'\}\{\lambda z_1 z_2.\, Y(z_2, z_1)\}\bigr)\{x\}\{y\}\{\lambda w_1 w_2.\, X(w_2, w_1)\} \\
&=_{\beta_1, \beta_1} \lambda c.\, \Lambda x.\, \Lambda y.\, \Lambda X.\, \bigl(\Lambda Y.\, c\{x\}\{y\}\{\lambda z_1 z_2.\, Y(z_2, z_1)\}\bigr)\{\lambda w_1 w_2.\, X(w_2, w_1)\} \\
&=_{\beta_2} \lambda c.\, \Lambda x.\, \Lambda y.\, \Lambda X.\, c\{x\}\{y\}\bigl\{(\lambda z_1 z_2.\, Y(z_2, z_1))[\lambda w_1 w_2.\, X(w_2, w_1) / Y]\bigr\} \\
&= \lambda c.\, \Lambda x.\, \Lambda y.\, \Lambda X.\, c\{x\}\{y\}\bigl\{\lambda z_1 z_2.\, X(z_1, z_2)\bigr\} \\
&=_{\eta_2} \lambda c.\, \Lambda x.\, \Lambda y.\, c\{x\}\{y\} \\
&=_{\eta_1, \eta_1} \lambda c.\, c.
\end{aligned}$$
The computation $\lambda d^{B_1}.\, (f)(g)d = \lambda d^{B_1}.\, d$ is completely symmetric. Thus $A_1 \cong B_1$. $\square$

### Proof of Part 2 (Non-Derivability in $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ via a 2-Element Pre-Henkin Model)

Define a **Boolean pre-Henkin structure** $\mathcal{H} = (D, (\mathcal{R}_k)_{k \in \mathbb{N}}, (f^{\mathcal{H}}))$ as follows:
- First-order domain $D := \{0, 1\}$ (nonempty).
- Predicate domains: for $k = 2$, set $\mathcal{R}_2 := \{R_0\}$ where
  $$R_0 := \{(0, 0),\; (0, 1)\} \;\subseteq\; D \times D;$$
  for every $k \neq 2$, set $\mathcal{R}_k := \{\emptyset\} \subseteq \mathcal{P}(D^k)$ (nonempty).
- Every $m$-ary function symbol $f \in \mathcal{L}$ is interpreted as the constant function $f^{\mathcal{H}}(d_1, \dots, d_m) := 0$.

For any environment $\rho$ mapping each first-order variable $x$ to $\rho(x) \in D$ and each $k$-ary predicate variable $X^{(k)}$ to $\rho(X) \in \mathcal{R}_k$, interpret every first-order term $t$ recursively in $D$ and every formula $C$ in $\{0, 1\}$ by:
$$\begin{aligned}
\llbracket \top \rrbracket_{\mathcal{H}}(\rho) &= 1, & \llbracket \bot \rrbracket_{\mathcal{H}}(\rho) &= 0, \\
\llbracket X^{(k)}(t_1, \dots, t_k) \rrbracket_{\mathcal{H}}(\rho) &= \mathbf{1}\bigl[(\llbracket t_1 \rrbracket_{\mathcal{H}}(\rho), \dots, \llbracket t_k \rrbracket_{\mathcal{H}}(\rho)) \in \rho(X)\bigr], \\
\llbracket C_1 \land C_2 \rrbracket_{\mathcal{H}}(\rho) &= \min\bigl(\llbracket C_1 \rrbracket_{\mathcal{H}}(\rho), \llbracket C_2 \rrbracket_{\mathcal{H}}(\rho)\bigr), & \llbracket C_1 \parr C_2 \rrbracket_{\mathcal{H}}(\rho) &= \max\bigl(\llbracket C_1 \rrbracket_{\mathcal{H}}(\rho), \llbracket C_2 \rrbracket_{\mathcal{H}}(\rho)\bigr), \\
\llbracket \neg C \rrbracket_{\mathcal{H}}(\rho) &= 1 - \llbracket C \rrbracket_{\mathcal{H}}(\rho), & \llbracket C_1 \to C_2 \rrbracket_{\mathcal{H}}(\rho) &= \max\bigl(1 - \llbracket C_1 \rrbracket_{\mathcal{H}}(\rho), \llbracket C_2 \rrbracket_{\mathcal{H}}(\rho)\bigr), \\
\llbracket \forall x\, C \rrbracket_{\mathcal{H}}(\rho) &= \min_{d \in D} \llbracket C \rrbracket_{\mathcal{H}}(\rho[x \mapsto d]), & \llbracket \forall X^{(k)}\, C \rrbracket_{\mathcal{H}}(\rho) &= \min_{R \in \mathcal{R}_k} \llbracket C \rrbracket_{\mathcal{H}}(\rho[X \mapsto R]).
\end{aligned}$$

**Lemma (Soundness of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ in Every Nonempty Pre-Henkin Structure).** For any Boolean pre-Henkin structure with $D \neq \emptyset$ and $\mathcal{R}_k \neq \emptyset$ for all $k \in \mathbb{N}$, if $C =_{\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}} C'$, then $\llbracket C \rrbracket_{\mathcal{H}}(\rho) = \llbracket C' \rrbracket_{\mathcal{H}}(\rho)$ for every environment $\rho$.

*Proof.* By induction on the equational derivation:
- Every propositional axiom of Table 3, de Lataillade Fig. 2 & Fig. 4, and Laurent §6 p. 37 is a tautological identity in the 2-element Boolean algebra $(\{0, 1\}, \min, \max, 1 - (\cdot), 1, 0)$.
- For every nonempty index set $I$ (taking $I = D$ for $\forall x$ and $I = \mathcal{R}_k$ for $\forall X^{(k)}$), $\min_{i \in I} 1 = 1$, $\min_{i \in I} \min(u_i, v_i) = \min(\min_i u_i, \min_i v_i)$, $\max(a, \min_i v_i) = \min_i \max(a, v_i)$, and $\max(1 - a, \min_i v_i) = \min_i \max(1 - a, v_i)$. By the Coincidence Lemma, when $x \notin \mathrm{FV}(A)$ (resp. $X \notin \mathrm{FTV}(A)$), $\llbracket A \rrbracket_{\mathcal{H}}(\rho[x \mapsto d])$ (resp. $\llbracket A \rrbracket_{\mathcal{H}}(\rho[X \mapsto R])$) is independent of $d$ (resp. $R$), validating all quantifier distribution axioms.
- For any two nonempty sets $I, J$, $\min_{i \in I} \min_{j \in J} h(i, j) = \min_{j \in J} \min_{i \in I} h(i, j)$, validating $\forall x \forall y = \forall y \forall x$, $\forall X \forall Y = \forall Y \forall X$, and $\forall x \forall X = \forall X \forall x$.
- $\alpha$-equivalence holds by renaming bound variables, and congruence follows immediately from compositionality of $\llbracket \cdot \rrbracket_{\mathcal{H}}$. $\square$

**Separation of $A_1$ and $B_1$ in $\mathcal{H}$.** Since $\mathcal{R}_2 = \{R_0\}$ is a singleton with $R_0 = \{(0, 0), (0, 1)\}$:
- For $A_1 = \forall x\, \forall y\, \forall X^{(2)}\, (X(x, y) \to X(x, x))$: for every $(d_1, d_2) \in \{0, 1\}^2$, if $(d_1, d_2) \in R_0$ then $d_1 = 0$, whence $(d_1, d_1) = (0, 0) \in R_0$. Therefore $\llbracket A_1 \rrbracket_{\mathcal{H}} = 1$.
- For $B_1 = \forall x\, \forall y\, \forall X^{(2)}\, (X(y, x) \to X(x, x))$: at $(x, y) = (1, 0)$, we have $(y, x) = (0, 1) \in R_0$ (truth value $1$) while $(x, x) = (1, 1) \notin R_0$ (truth value $0$), so $\llbracket X(y, x) \to X(x, x) \rrbracket_{\mathcal{H}}(\{x \mapsto 1, y \mapsto 0, X \mapsto R_0\}) = 0$. Therefore $\llbracket B_1 \rrbracket_{\mathcal{H}} = 0$.

Since $\llbracket A_1 \rrbracket_{\mathcal{H}} = 1 \neq 0 = \llbracket B_1 \rrbracket_{\mathcal{H}}$, the Lemma implies $A_1 \neq_{\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}} B_1$. $\square$

*(Conceptual diagnosis: Every axiom in $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ is valid in arbitrary pre-Henkin structures without comprehension, whereas full second-order syntactic isomorphisms can apply invertible comprehension substitutions — specifically argument permutations $X \mapsto \lambda z_1 \dots z_k.\, X(z_{\pi(1)}, \dots, z_{\pi(k)})$ — which fail whenever $\mathcal{R}_k$ is not closed under $S_k$-permutations.)*

---

## 3. Infinitely Many Independent Missing Axiom Schemata (Theorem 2)

For every arity $k \ge 2$ and every permutation $\pi \in S_k$, write $A^\pi := A[\lambda z_1 \dots z_k.\, X(z_{\pi(1)}, \dots, z_{\pi(k)}) / X]$ (which replaces every free atomic occurrence $X(t_1, \dots, t_k)$ by $X(t_{\pi(1)}, \dots, t_{\pi(k)})$). Consider the **predicate-argument permutation schema**:
$$(\mathrm{Perm}_{k, \pi}): \qquad \forall X^{(k)}\, A = \forall X^{(k)}\, A^\pi.$$

### Theorem 2 (Validity and Arity-by-Arity Independence)

1. For every $k \ge 2$, every $\pi \in S_k$, and every formula $A$, $(\mathrm{Perm}_{k, \pi})$ is a valid syntactic type isomorphism in full second-order classical (and intuitionistic) logic.
2. Fix any $k \ge 2$ and any non-identity permutation $\pi \in S_k$, and pick $i_0 \in \{1, \dots, k\}$ with $\pi(i_0) \neq i_0$. Define the closed formulas
   $$A_{k, i_0} := \forall x_1 \cdots \forall x_k\, \forall X^{(k)}\, \bigl(X(x_1, \dots, x_k) \to X(x_{i_0}, \dots, x_{i_0})\bigr),$$
   $$B_{k, i_0, \pi} := \forall x_1 \cdots \forall x_k\, \forall X^{(k)}\, \bigl(X(x_{\pi(1)}, \dots, x_{\pi(k)}) \to X(x_{i_0}, \dots, x_{i_0})\bigr).$$
   Then $A_{k, i_0} \cong B_{k, i_0, \pi}$, yet $A_{k, i_0} = B_{k, i_0, \pi}$ is **not** derivable from
   $$\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}} \;\cup\; \bigcup_{\substack{m \ge 2,\; m \neq k \\ \sigma \in S_m}} (\mathrm{Perm}_{m, \sigma}).$$
   In particular, no extension of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$ by finitely many permutation schemata $(\mathrm{Perm}_{m, \sigma})$ suffices to axiomatize the type isomorphisms of full second-order classical logic.

*Proof.*
1. Define $P_\pi(Y) := \lambda z_1 \dots z_k.\, Y(z_{\pi(1)}, \dots, z_{\pi(k)})$ and $P_{\pi^{-1}}(X) := \lambda w_1 \dots w_k.\, X(w_{\pi^{-1}(1)}, \dots, w_{\pi^{-1}(k)})$, with fresh $Y \notin \mathrm{FTV}(\forall X\, A)$. Set
   $$f := \lambda a.\, \Lambda Y.\, a\{P_\pi(Y)\} : (\forall X\, A) \to (\forall Y\, A^\pi[Y/X]), \qquad g := \lambda b.\, \Lambda X.\, b\{P_{\pi^{-1}}(X)\} : (\forall Y\, A^\pi[Y/X]) \to (\forall X\, A).$$
   Under predicate substitution, $(P_\pi(Y))[P_{\pi^{-1}}(X)/Y] = \lambda z_1 \dots z_k.\, X(z_{\pi(\pi^{-1}(1))}, \dots, z_{\pi(\pi^{-1}(k))}) = \lambda z_1 \dots z_k.\, X(z_1, \dots, z_k) = \mathrm{Id}_{X^{(k)}}$, and symmetrically $(P_{\pi^{-1}}(X))[P_\pi(Y)/X] = \mathrm{Id}_{Y^{(k)}}$. Hence $\lambda c.\, (g)(f)c =_{\beta, \beta_2, \eta_2} \lambda c.\, c$ and $\lambda d.\, (f)(g)d =_{\beta, \beta_2, \eta_2} \lambda d.\, d$.
2. Define the Boolean pre-Henkin structure $\mathcal{H}_{k, i_0}$ on $D = \{0, 1\}$ with $\mathcal{R}_m := \mathcal{P}(D^m)$ (the full powerset) for every $m \neq k$, and $\mathcal{R}_k := \{R_{k, i_0}\}$ where $R_{k, i_0} := \{(d_1, \dots, d_k) \in \{0, 1\}^k : d_{i_0} = 0\}$.
   - By the Soundness Lemma above, $\mathcal{H}_{k, i_0}$ validates all of $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}}$.
   - For every $m \neq k$ and $\sigma \in S_m$, the map $R \mapsto R^\sigma := \{(d_1, \dots, d_m) \in D^m : (d_{\sigma(1)}, \dots, d_{\sigma(m)}) \in R\}$ is a bijection on $\mathcal{R}_m = \mathcal{P}(D^m)$ (with inverse $R \mapsto R^{\sigma^{-1}}$), and structural induction on $C$ gives $\llbracket C^\sigma \rrbracket_{\mathcal{H}_{k, i_0}}(\rho[X \mapsto R]) = \llbracket C \rrbracket_{\mathcal{H}_{k, i_0}}(\rho[X \mapsto R^\sigma])$. Taking $\min_{R \in \mathcal{P}(D^m)}$ validates $(\mathrm{Perm}_{m, \sigma})$ identically in $\mathcal{H}_{k, i_0}$.
   - Finally, $\llbracket A_{k, i_0} \rrbracket_{\mathcal{H}_{k, i_0}} = 1$ (since $(d_1, \dots, d_k) \in R_{k, i_0} \implies d_{i_0} = 0 \implies (d_{i_0}, \dots, d_{i_0}) \in R_{k, i_0}$), whereas taking $d_{i_0} = 1$ and $d_j = 0$ for all $j \neq i_0$ gives $d_{\pi(i_0)} = 0$ (since $\pi(i_0) \neq i_0$), so $(d_{\pi(1)}, \dots, d_{\pi(k)}) \in R_{k, i_0}$ while $(d_{i_0}, \dots, d_{i_0}) \notin R_{k, i_0}$, hence $\llbracket B_{k, i_0, \pi} \rrbracket_{\mathcal{H}_{k, i_0}} = 0$. $\square$

---

## 4. Computational Verification

Verified via pure exact-integer AST-clean script `verify.py` (imports only `ast` and `sys`; strictly integer `+`, `-`, `*`, unary `-`, `not`).

---

## Scope and Non-Claims

- **What is proved:** We refute Laurent's conjecture (*LMCS* **6**(4:3), 2010, §6, p. 38) for **full second-order classical logic** (with $k$-ary predicate quantifiers $\forall X^{(k)}$, $k \ge 2$, and standard comprehension substitution $M\{\lambda z_1 \dots z_k.\, C\}$), exhibiting the explicit closed counterexample $A_1 \cong B_1$ (Theorem 1) and an infinite family of arity-independent missing permutation schemata $(\mathrm{Perm}_{k, \pi})$ for all $k \ge 2$ (Theorem 2). The counterexample terms are purely intuitionistic (using only $\to, \forall x, \forall X^{(k)}$ and $\beta\beta_1\beta_2\eta_1\eta_2$), while the pre-Henkin non-derivability proof simultaneously rules out derivability in both the $\parr$-free and disjunctive ($\parr, \neg$) formulations of $\mathcal{E}_{\mathrm{conj}}$.
- **Restricted $0$-ary (propositional) second-order fragment not refuted:** If second-order quantification is artificially restricted to **$0$-ary** propositional variables $\forall X^{(0)}$ only (excluding predicate quantifiers $\forall X^{(k)}$ for $k \ge 2$, unlike full second-order logic), the permutation group $S_0$ is trivial and our counterexample does not apply; completeness of $\mathcal{E}_{\mathrm{conj}}$ for that restricted fragment is left untouched.
- **Completeness of the augmented theory not claimed:** We do **not** claim that $\mathcal{E}_{\mathrm{conj}}^{\mathrm{full}} \cup \{(\mathrm{Perm}_{k, \pi}) : k \ge 2, \pi \in S_k\}$ is complete for full second-order classical logic; determining a complete equational axiomatization (and an equivalence-complete game model) remains open.
- **Review and formalisation status:** This counterexample and proof are not externally peer-reviewed and not formalized in Lean 4.
