# Proof: $\mathbf{QLA} \not\vdash (\mathrm{WLI} \supset \mathrm{LI})$ (Resolution of Soltys 2005, §5, p. 12)

- **Target:** `targets/soltys-cs0505087-qla-weak-li/`
- **Primary Source:** Michael Soltys, *"Feasible Proofs of Matrix Properties with Csanky's Algorithm"*, `arXiv:cs/0505087v1` (May 31, 2005; cached at `tools/.arxiv_cache/pdf/cs_0505087.pdf`), published in *Computer Science Logic (CSL 2005)*, LNCS Vol. 3634, pp. 493–508 (DOI `10.1007/11538363_34`), **Section 5 ("Equivalence of Matrix Principles")**, pp. 10 & 12.
- **Foundational Axiomatization of $\mathbf{LA}$:** Michael Soltys and Stephen A. Cook, *"The proof complexity of linear algebra"*, *Annals of Pure and Applied Logic* **130**(1–3):277–323 (2004), and Appendix B of Stephen A. Cook and Lila A. Fontes, *"Formal Theories for Linear Algebra"*, *Logical Methods in Computer Science* **8**(1):1–45 (2012, `arXiv:1101.1449`).
- **Result Label:** Written proof, internally verified via exact zero-float symbolic verification ([`verify.py`](verify.py) prints `PASS`). *(Note: internal verification and audit are not formal peer review.)*

---

## 1. Exact Primary-Source Statement and Formal System $\mathbf{QLA}$

### 1.1 Verbatim Problem Statement (`arXiv:cs/0505087v1`, §5, pp. 10 & 12)

From Section 5 (*Equivalence of Matrix Principles*, p. 10):

> Consider the following five central principles of linear algebra:
> 1. The Cayley–Hamilton Theorem
> 2. $(\exists B \neq 0)[AB = I \lor AB = 0]$
> 3. Linear Independence ($n + 1$ vectors in $\mathbb{F}^n$ must be linearly dependent)
> 4. Weak Linear Independence ($n^k$ vectors ($n, k > 1$) in $\mathbb{F}^n$ must be linearly dependent)
> 5. Every matrix has an annihilating polynomial

And on p. 12 (between Lemma 7 and Lemma 8):

> *"Thus, not every implication in theorem 2 requires $\mathrm{POW}(A, n)$. In particular, $2 \Leftrightarrow 3$ and $3 \Rightarrow 4$ can be shown in $\mathbf{QLA}$ (for $2 \Leftrightarrow 3$ see proof of corollary below). **It is an open question whether $4$ implies $3$ in $\mathbf{QLA}$.**"*

We settle this open question completely in the **negative**:
$$\mathbf{QLA} \not\vdash (4 \supset 3).$$
In fact, for every prime $p \ge 2$, we construct a three-sorted model $\mathcal{M}_p$ of $\mathbf{QLA} + \{\mathrm{char}(\mathbb{F}) = p\}$ (plus the full first-order theory $\mathrm{Th}(\mathbb{N})$ on indices and full index-quantified induction with arbitrary matrix and field parameters) in which **every** linear-excess version $\mathrm{WLI}_{a/b}$ ($q \ge (1 + a/b) m$ vectors in $\mathbb{F}^m$ are linearly dependent, for all standard integers $a, b \ge 1$ — hence $\mathrm{WLI}$ for $n^k$ vectors for all $n, k > 1$) holds, while Linear Independence ($\mathrm{LI}$), Principle 2, $\mathrm{POW}(A, n)$, and every sublinear-excess version $\mathrm{WLI}(N, N + r(N))$ with $r(n) = o(n)$ all **fail**.

### 1.2 Exact Language, Axioms, and Rules of $\mathbf{LA}$ and $\mathbf{QLA}$

Following Soltys (`cs/0505087v1`, §2, pp. 2–4), Soltys–Cook (*APAL* 2004), and Cook–Fontes (`arXiv:1101.1449`, §4.1 & Appendix B):

1. **Three sorts:**
   - *indices* (intended domain $\mathbb{N} = \{0, 1, 2, \dots\}$; variables $i, j, k, m, n, \dots$),
   - *field elements* (intended domain a fixed but arbitrary field $\mathbb{F}$; variables $a, b, c, \dots$),
   - *matrices* (with entries from $\mathbb{F}$, 1-based indexing; variables $A, B, C, M, X, \dots$).
2. **Vocabulary $\mathcal{L}_{\mathbf{LA}}$ (`cs/0505087v1`, eq. (1), p. 3):**
   $$0_{\mathrm{index}}, 1_{\mathrm{index}}, +_{\mathrm{index}}, *_{\mathrm{index}}, \dot{-}_{\mathrm{index}}, \mathrm{div}, \mathrm{rem},\quad 0_{\mathrm{field}}, 1_{\mathrm{field}}, +_{\mathrm{field}}, *_{\mathrm{field}}, -_{\mathrm{field}}, {}^{-1},$$
   $$\mathrm{r}, \mathrm{c}, \mathrm{e}, \Sigma,\quad \le_{\mathrm{index}}, =_{\mathrm{index}}, =_{\mathrm{field}}, =_{\mathrm{matrix}},\quad \mathrm{cond}_{\mathrm{index}}, \mathrm{cond}_{\mathrm{field}},$$
   together with the matrix-forming $\lambda$-constructor $\lambda ij\langle m, n, t \rangle$, where $i, j$ are index variables bound by $\lambda$, $m, n$ are index terms not containing $i, j$ free, and $t$ is a field term. In $\mathrm{cond}_{\mathrm{index}}(\alpha, m_1, m_2)$ and $\mathrm{cond}_{\mathrm{field}}(\alpha, t_1, t_2)$, $\alpha$ is a quantifier-free formula whose atomic subformulas have the form $m \le n$ or $m = n$.
   Matrix addition, scalar multiplication, transpose, zero/identity matrices, and matrix multiplication are defined abbreviations via $\lambda$ and $\Sigma$; in particular:
   $$A * B := \lambda ij\big\langle \mathrm{r}(A), \mathrm{c}(B), \Sigma\,\lambda kl\langle \mathrm{c}(A), 1, \mathrm{e}(A, i, k) *_{\mathrm{field}} \mathrm{e}(B, k, j) \rangle \big\rangle$$
   (with $\mathrm{e}(A, i, j) = 0$ out of bounds by `A28`, so summing $k$ up to $\mathrm{c}(A)$ agrees identically with summing up to $\max(\mathrm{c}(A), \mathrm{r}(B))$ since $\mathrm{e}(A, i, k) = 0$ for $k > \mathrm{c}(A)$, and for $\mathrm{c}(A) = \mathrm{r}(B)$ computes the standard matrix product).
3. **34 Non-Logical Axiom Schemes `A1`–`A34` of $\mathbf{LA}$ (Soltys–Cook 2004; Cook–Fontes `1101.1449`, Appendix B):**
   - **Equality (`A1`–`A5`):** reflexivity, symmetry, transitivity for $=_{\mathrm{index}}, =_{\mathrm{field}}, =_{\mathrm{matrix}}$; congruence for every function symbol (`A4`) and for $\le_{\mathrm{index}}$ (`A5`).
   - **Indices (`A6`–`A17`):**
     - `A6`: $i + 1 \neq 0$; `A7`: $i * (j + 1) = (i * j) + i$; `A8`: $i + 1 = j + 1 \to i = j$;
     - `A9`: $i \le i + j$; `A10`: $i + 0 = i$; `A11`: $i \le j \lor j \le i$;
     - `A12`: $i + (j + 1) = (i + j) + 1$; `A13`: $i \le j \land j \le i \to i = j$; `A14`: $i * 0 = 0$;
     - `A15`: $(i \le j \land i + k = j \to j \dot{-} i = k)$ and $(i \not\le j \to j \dot{-} i = 0)$;
     - `A16`: $j \neq 0 \to \mathrm{rem}(i, j) < j$ and $j \neq 0 \to i = j * \mathrm{div}(i, j) + \mathrm{rem}(i, j)$;
     - `A17`: $\alpha \to \mathrm{cond}_{\mathrm{index}}(\alpha, i, j) = i$ and $\neg\alpha \to \mathrm{cond}_{\mathrm{index}}(\alpha, i, j) = j$.
   - **Field elements (`A18`–`A27`):**
     - `A18`: $0 \neq 1 \land a + 0 = a$; `A19`: $a + (-a) = 0$; `A20`: $1 * a = a$;
     - `A21`: $a \neq 0 \to a * (a^{-1}) = 1$;
     - `A22`: $a + b = b + a$; `A23`: $a * b = b * a$; `A24`: $a + (b + c) = (a + b) + c$;
     - `A25`: $a * (b * c) = (a * b) * c$; `A26`: $a * (b + c) = a * b + a * c$;
     - `A27`: $\alpha \to \mathrm{cond}_{\mathrm{field}}(\alpha, a, b) = a$ and $\neg\alpha \to \mathrm{cond}_{\mathrm{field}}(\alpha, a, b) = b$.
   - **Matrices (`A28`–`A34`):**
     - `A28`: $(i = 0 \lor \mathrm{r}(A) < i \lor j = 0 \lor \mathrm{c}(A) < j) \to \mathrm{e}(A, i, j) = 0$;
     - `A29`: $\mathrm{r}(\lambda ij\langle m, n, t\rangle) = m$, $\mathrm{c}(\lambda ij\langle m, n, t\rangle) = n$, and $(1 \le i \le m \land 1 \le j \le n) \to \mathrm{e}(\lambda ij\langle m, n, t\rangle, i, j) = t$;
     - `A30`: $\mathrm{r}(A) = 1 \land \mathrm{c}(A) = 1 \to \Sigma(A) = \mathrm{e}(A, 1, 1)$;
     - `A31`: $\mathrm{r}(A) = 1 \land 1 < \mathrm{c}(A) \to \Sigma(A) = \Sigma(\lambda ij\langle 1, \mathrm{c}(A) \dot{-} 1, \mathrm{e}(A, i, j)\rangle) + \mathrm{e}(A, 1, \mathrm{c}(A))$;
     - `A32`: $\mathrm{c}(A) = 1 \to \Sigma(A) = \Sigma(A^t)$;
     - `A33`: $1 < \mathrm{r}(A) \land 1 < \mathrm{c}(A) \to \Sigma(A) = \mathrm{e}(A, 1, 1) + \Sigma(R(A)) + \Sigma(S(A)) + \Sigma(M(A))$, where $R(A), S(A), M(A)$ are the top-right $1 \times (\mathrm{c}(A)\dot{-}1)$, bottom-left $(\mathrm{r}(A)\dot{-}1) \times 1$, and bottom-right $(\mathrm{r}(A)\dot{-}1) \times (\mathrm{c}(A)\dot{-}1)$ submatrices;
     - `A34`: $\mathrm{r}(A) = 0 \lor \mathrm{c}(A) = 0 \to \Sigma(A) = 0$.
   *(Note: By convention, every substitution of $\mathcal{L}_{\mathbf{LA}}$-terms for free variables in `A1`–`A34` is an axiom.)*
4. **Non-logical inference rules:**
   - **Matrix Equality Rule** (with eigenvariables $i, j$ not free in $\Gamma, \Delta, T, U$):
     $$\frac{\Gamma \to \Delta, \mathrm{e}(T, i, j) = \mathrm{e}(U, i, j) \qquad \Gamma \to \Delta, \mathrm{r}(T) = \mathrm{r}(U) \qquad \Gamma \to \Delta, \mathrm{c}(T) = \mathrm{c}(U)}{\Gamma \to \Delta, T =_{\mathrm{matrix}} U}$$
   - **Induction Rule** (for any $\mathbf{LA}$-formula $\alpha(i)$, i.e. quantifier-free or with bounded index quantifiers and arbitrary free parameters, with eigenvariable $i$ not free in $\Gamma, \Delta$):
     $$\frac{\Gamma, \alpha(i) \to \alpha(i + 1), \Delta}{\Gamma, \alpha(0) \to \alpha(n), \Delta}$$
5. **The theory $\mathbf{QLA}$ (`cs/0505087v1`, p. 4):**
   $\mathbf{QLA}$ is Gentzen's three-sorted sequent calculus $\mathrm{LK}$ (with unrestricted quantifier rules — in particular over matrices, and our proof equally allows unrestricted index and field quantifiers) plus axioms `A1`–`A34`, the Matrix Equality Rule, and the Induction Rule restricted to $\mathbf{LA}$-formulas.
   **Field semantics (`cs/0505087v1`, pp. 3, 4, 12):** In Section 5, $\mathbf{QLA}$ is the **field-independent** theory without the extra characteristic-zero axiom $\Sigma I_n \neq 0$ (which Soltys explicitly separates on p. 4 as needed only for Csanky's algorithm in §4; indeed Soltys proves Lemma 8 $\mathbf{QLA} \not\vdash \mathrm{POW}(A, n)$ and Corollary 1 $\mathbf{QLA} \not\vdash 2, 3$ on p. 12 by taking the underlying field to be $\mathrm{GF}(2)$).

### 1.3 Formalization of Principles 2, 3 (`LI`), 4 (`WLI`), and `POW`

- **Linear Independence (`LI`, Principle 3):**
  $$\mathrm{LI} :\equiv \forall n \ge 1\,\forall A\,\Big(\mathrm{r}(A) = n \land \mathrm{c}(A) = n + 1 \;\supset\; \exists x\,\big(\mathrm{r}(x) = n + 1 \land \mathrm{c}(x) = 1 \land x \neq 0_{n+1, 1} \land A * x = 0_{n, 1}\big)\Big).$$
  *(Equivalently in matrix-kernel form: $\exists B\,(\mathrm{r}(B) \le n + 1 \land B \neq 0_{\mathrm{r}(B), \mathrm{c}(B)} \land A * B = 0_{n, \mathrm{c}(B)})$, or row-vector form via $A^t$; we refute all three variants simultaneously.)*
- **Principle 2:**
  $$\mathrm{P2} :\equiv \forall n \ge 1\,\forall A\,\Big(\mathrm{r}(A) = n \land \mathrm{c}(A) = n \;\supset\; \exists B\,\big(\mathrm{r}(B) = n \land \mathrm{c}(B) = n \land B \neq 0_{n, n} \land (A * B = I_n \lor A * B = 0_{n, n})\big)\Big).$$
- **Weak Linear Independence (`WLI`, Principle 4):**
  For each fixed integer $k \ge 2$,
  $$\mathrm{WLI}_k :\equiv \forall n \ge 2\,\forall M\,\Big(\mathrm{r}(M) = n \land \mathrm{c}(M) = n^k \;\supset\; \exists x\,\big(\mathrm{r}(x) = n^k \land \mathrm{c}(x) = 1 \land x \neq 0_{n^k, 1} \land M * x = 0_{n, 1}\big)\Big).$$
  More generally, for any fixed standard integers $a, b \ge 1$ (encoding rational excess $\varepsilon = a/b > 0$), define the **linear-excess Weak Linear Independence** principle:
  $$\mathrm{WLI}_{a/b} :\equiv \forall m, q\,\forall M\,\Big(m \ge 1 \land b q \ge (a + b) m \land \mathrm{r}(M) = m \land \mathrm{c}(M) = q \;\supset\; \exists x\,\big(\mathrm{r}(x) = q \land \mathrm{c}(x) = 1 \land x \neq 0_{q, 1} \land M * x = 0_{m, 1}\big)\Big).$$
  Note that whenever $n \ge 2$ and $k \ge 2$, we have $n^k \ge n^2 \ge 2n$, so $\mathrm{WLI}_{1/1}$ ($q \ge 2m$) immediately implies $\mathrm{WLI}_k$ for every standard $k \ge 2$ (and even $\forall n > 1\,\forall k > 1\,\mathrm{WLI}(n, n^k)$ if exponentiation is adjoined to the index sort).
- **Matrix Powering (`POW(A, n)`, eq. (13), p. 10):**
  $$\mathrm{POW}(A, n) :\equiv \exists X\,\Big(\mathrm{r}(X) = \mathrm{r}(A) \land \mathrm{c}(X) = \mathrm{r}(A)\cdot(n+1) \land X_0 = I_{\mathrm{r}(A)} \land \forall i < n\,(X_{i+1} = X_i * A)\Big),$$
  where $X_i$ denotes the $i$-th $\mathrm{r}(A) \times \mathrm{r}(A)$ horizontal block of $X$ ($0 \le i \le n$).

---

## 2. Construction of the Finite-Range Ultraproduct Model $\mathcal{M}_p$

Fix any prime $p \ge 2$, and let $F := \mathbb{F}_p(t)$ be the rational function field in one indeterminate $t$ over the prime field $\mathbb{F}_p$. Notice that $F$ is an **infinite field of prime characteristic $p$** containing the pairwise distinct powers $1, t, t^2, t^3, \dots$.

### 2.1 The Standard Structure $\mathcal{N}_p$ and Its Skolemized Signature $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$

Define the standard three-sorted structure $\mathcal{N}_p := (\mathbb{N}, F, \mathrm{Mat}(F))$ as follows:
- **Indices:** $\mathbb{N} = \{0, 1, 2, \dots\}$ with standard $0, 1, +, *, \le$, cutoff subtraction $j \dot{-} i := \max(j - i, 0)$, and Euclidean $\mathrm{div}(i, j), \mathrm{rem}(i, j)$ for $j > 0$ totalized by $\mathrm{div}(i, 0) := 0, \mathrm{rem}(i, 0) := i$.
- **Field elements:** $F = \mathbb{F}_p(t)$ with standard $0, 1, +, *, -$, and multiplicative inverse totalized by $0^{-1} := 0$.
- **Matrices:**
  $$\mathrm{Mat}(F) := \Big\{(m, n, f) \;:\; m, n \in \mathbb{N},\; f : \{1, \dots, m\} \times \{1, \dots, n\} \to F\Big\}.$$
  *(When $m = 0$ or $n = 0$, the domain $\{1, \dots, m\} \times \{1, \dots, n\}$ is empty, so there is a unique $m \times n$ matrix for each such pair $(m, n)$.)*
  For $M = (m, n, f) \in \mathrm{Mat}(F)$, set:
  - $\mathrm{r}(M) := m$, $\mathrm{c}(M) := n$;
  - $\mathrm{e}(M, i, j) := f(i, j)$ if $1 \le i \le m$ and $1 \le j \le n$, and $\mathrm{e}(M, i, j) := 0$ otherwise;
  - $\Sigma(M) := \sum_{i=1}^m \sum_{j=1}^n f(i, j) \in F$ (with the empty sum equal to $0$ when $m = 0$ or $n = 0$).

To handle the variable-binding constructor $\lambda ij\langle m, n, t \rangle$ and the conditional constructors $\mathrm{cond}_{\mathrm{index}}, \mathrm{cond}_{\mathrm{field}}$ completely cleanly within ordinary first-order model theory, expand $\mathcal{L}_{\mathbf{LA}}$ to the purely first-order three-sorted signature $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$ by adjoining, for **every** $\mathcal{L}_{\mathbf{LA}}$-term $\tau(\vec{u}; \vec{a}; \vec{B})$ (with free index variables $\vec{u} = (u_1, \dots, u_k)$, free field variables $\vec{a} = (a_1, \dots, a_\ell)$, and free matrix variables $\vec{B} = (B_1, \dots, B_r)$), a total function symbol $F_\tau$ of the matching arity and output sort. On $\mathcal{N}_p$, interpret each $F_\tau$ as the canonical function
$$f_\tau : \mathbb{N}^k \times F^\ell \times \mathrm{Mat}(F)^r \longrightarrow D_{\mathrm{sort}(\tau)}$$
defined by structural recursion on $\tau$ (identifying variables, basic operations, conditionals $\mathrm{cond}$, and for $\tau = \lambda ij\langle m, n, \tau_0 \rangle$ outputting $(f_m(\vec{z}), f_n(\vec{z}), (i, j) \mapsto f_{\tau_0}(i, j, \vec{z}))$).

**Direct verification in $\mathcal{N}_p$:** Every axiom scheme `A1`–`A34` (under all term substitutions), the matrix extensionality sentence
$$\forall A, B\,\Big(\mathrm{r}(A) = \mathrm{r}(B) \land \mathrm{c}(A) = \mathrm{c}(B) \land \forall i, j\,\big(\mathrm{e}(A, i, j) = \mathrm{e}(B, i, j)\big) \;\supset\; A =_{\mathrm{matrix}} B\Big),$$
the defining identities for every $F_\tau$ (including `A29` for every $\lambda$-term and `A17`/`A27` for every $\mathrm{cond}$-term), the full first-order theory $\mathrm{Th}(\mathbb{N})$ on the index sort, the characteristic-$p$ sentences ($\underbrace{1 + \dots + 1}_{p} = 0$ and $\underbrace{1 + \dots + 1}_{k} \neq 0$ for $1 \le k < p$), and the full first-order induction scheme on $\mathbb{N}$ for **every** $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formula hold in $\mathcal{N}_p$.

### 2.2 Ambient Ultrapower $\mathcal{N}^*$ and Finite-Range Substructure $\mathcal{M}_p$

Fix a **non-principal ultrafilter** $\mathcal{U}$ on $\mathbb{N}$, and let
$$\mathcal{N}^* := \mathcal{N}_p^{\mathbb{N}} / \mathcal{U} = (I^*, F^*, \mathrm{Mat}^*)$$
be the first-order ultrapower of $\mathcal{N}_p$ in the signature $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$. Denote the $\mathcal{U}$-equivalence class of a sequence $(x_n)_{n \in \mathbb{N}}$ by $[(x_n)]_{\mathcal{U}}$. By **Łoś's Theorem**, $\mathcal{N}^* \equiv \mathcal{N}_p$ in $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$.

Embed the standard field $F = \mathbb{F}_p(t)$ diagonally into $F^*$ via constant sequences $a \mapsto [(a, a, \dots)]_{\mathcal{U}}$, and identify $F$ with its image in $F^*$.

**Definition 1 (Finite-range matrix).** An internal matrix $M = [(M_n)_{n \in \mathbb{N}}]_{\mathcal{U}} \in \mathrm{Mat}^*$ is **finite-range** if there exists a **standard finite subset** $S \subset F = \mathbb{F}_p(t)$ with $0 \in S$ such that
$$\big\{n \in \mathbb{N} \;:\; \forall i, j \in \mathbb{N},\; \mathrm{e}(M_n, i, j) \in S\big\} \in \mathcal{U}.$$
Let $\mathcal{M}_{\mathrm{mat}} \subseteq \mathrm{Mat}^*$ be the set of all finite-range internal matrices, and define the three-sorted subset
$$\mathcal{M}_p := (I^*, F, \mathcal{M}_{\mathrm{mat}}) \subseteq \mathcal{N}^*.$$

*Well-definedness:* If $[(M_n)]_{\mathcal{U}} = [(M'_n)]_{\mathcal{U}}$, then $E := \{n \in \mathbb{N} : M_n = M'_n\} \in \mathcal{U}$; intersecting $E$ with $\{n : \forall i, j,\, \mathrm{e}(M_n, i, j) \in S\} \in \mathcal{U}$ shows $\{n : \forall i, j,\, \mathrm{e}(M'_n, i, j) \in S\} \in \mathcal{U}$. Hence membership in $\mathcal{M}_{\mathrm{mat}}$ depends only on the $\mathcal{U}$-equivalence class.

---

## 3. Closure Under $\mathbf{LA}$-Terms and Soundness for $\mathbf{QLA}$

### Lemma 1 (Uniform Finite-Range Closure in Characteristic $p$)

*Let $\tau(\vec{u}; \vec{a}; \vec{B})$ be any $\mathcal{L}_{\mathbf{LA}}$-term with free index variables $\vec{u} = (u_1, \dots, u_k)$, free field variables $\vec{a} = (a_1, \dots, a_\ell)$, and free matrix variables $\vec{B} = (B_1, \dots, B_r)$. For any finite subsets $T_1, \dots, T_\ell \subset F$ and $S_1, \dots, S_r \subset F$ (with $0 \in S_s$ for each $s$):*
1. *If $\tau$ has sort **field**, there exists a finite subset $S_\tau \subset F$ (depending only on $\tau, \vec{T}, \vec{S}$, and completely independent of $\vec{u} \in \mathbb{N}^k$ and the dimensions of $B_1, \dots, B_r$) such that for all $\vec{u} \in \mathbb{N}^k$, all $a_t \in T_t$, and all $B_s \in \mathrm{Mat}(F)$ having all entries in $S_s$, we have $f_\tau(\vec{u}; \vec{a}; \vec{B}) \in S_\tau$.*
2. *If $\tau$ has sort **matrix**, there exists a finite subset $S_\tau \subset F$ with $0 \in S_\tau$ (independent of $\vec{u}$ and the dimensions of $\vec{B}$) such that for all $\vec{u} \in \mathbb{N}^k$, all $a_t \in T_t$, and all $B_s \in \mathrm{Mat}(F)$ having all entries in $S_s$, every entry $\mathrm{e}(f_\tau(\vec{u}; \vec{a}; \vec{B}), i, j)$ ($i, j \in \mathbb{N}$) lies in $S_\tau$.*

**Proof.** We proceed by structural induction on $\tau$. (Terms of sort *index* require no statement.)

- **Base cases:**
  - $\tau = 0_{\mathrm{field}}$: $S_\tau := \{0\}$; $\tau = 1_{\mathrm{field}}$: $S_\tau := \{1\}$.
  - $\tau = a_t$: $S_\tau := T_t$.
  - $\tau = B_s$: $S_\tau := S_s$ (which contains $0$).
- **Field-sort constructors:**
  - $\tau = \tau_1 +_{\mathrm{field}} \tau_2$: take $S_\tau := \{x + y : x \in S_{\tau_1},\; y \in S_{\tau_2}\}$, finite.
  - $\tau = \tau_1 *_{\mathrm{field}} \tau_2$: take $S_\tau := \{x \cdot y : x \in S_{\tau_1},\; y \in S_{\tau_2}\}$, finite.
  - $\tau = -_{\mathrm{field}} \tau_1$: take $S_\tau := \{-x : x \in S_{\tau_1}\}$, finite.
  - $\tau = (\tau_1)^{-1}$: take $S_\tau := \{x^{-1} : x \in S_{\tau_1}\}$ (with $0^{-1} = 0$), finite.
  - $\tau = \mathrm{cond}_{\mathrm{field}}(\alpha, \tau_1, \tau_2)$: regardless of the truth value of $\alpha$, $f_\tau(\vec{u}; \vec{a}; \vec{B}) \in \{f_{\tau_1}(\vec{u}; \vec{a}; \vec{B}), f_{\tau_2}(\vec{u}; \vec{a}; \vec{B})\} \subseteq S_{\tau_1} \cup S_{\tau_2}$, finite.
  - $\tau = \mathrm{e}(M, m_1, m_2)$: by the induction hypothesis on the matrix term $M$, every entry of $f_M(\vec{u}; \vec{a}; \vec{B})$ (including out-of-bounds $0$) lies in $S_M$, so $S_\tau := S_M$, finite.
  - $\tau = \Sigma(M)$: by the induction hypothesis on the matrix term $M$, every entry of $C := f_M(\vec{u}; \vec{a}; \vec{B})$ lies in the finite set $S_M \subset F$. For each $s \in S_M$, let
    $$N_s(C) := \big|\{(i, j) \in \{1, \dots, \mathrm{r}(C)\} \times \{1, \dots, \mathrm{c}(C)\} : \mathrm{e}(C, i, j) = s\}\big| \in \mathbb{N}.$$
    Because $\mathrm{char}(F) = \mathrm{char}(\mathbb{F}_p(t)) = p$, summing $N_s(C)$ copies of $s$ in $F$ depends only on $N_s(C) \bmod p$:
    $$\Sigma(C) = \sum_{s \in S_M} \big(N_s(C) \bmod p\big)\cdot s.$$
    Therefore $\Sigma(C)$ belongs to the finite $\mathbb{F}_p$-linear span
    $$S_{\Sigma(M)} := \left\{\sum_{s \in S_M} c_s s \;:\; c_s \in \{0, 1, \dots, p - 1\} \text{ for all } s \in S_M\right\} \subset F,$$
    which has cardinality $|S_{\Sigma(M)}| \le p^{|S_M|} < \infty$, **completely independent** of $\mathrm{r}(C), \mathrm{c}(C)$, and $\vec{u}$.
- **Matrix-sort constructor:**
  - $\tau = \lambda ij\langle m, n, \tau_0(i, j, \vec{u}; \vec{a}; \vec{B}) \rangle$: applying the induction hypothesis to the field term $\tau_0$ (with free index variables $(i, j, \vec{u})$) yields a single finite set $S_{\tau_0} \subset F$ such that $f_{\tau_0}(i, j, \vec{u}; \vec{a}; \vec{B}) \in S_{\tau_0}$ for all $i, j \in \mathbb{N}$ and all $\vec{u} \in \mathbb{N}^k$. Hence every entry of $f_\tau(\vec{u}; \vec{a}; \vec{B})$ (for $1 \le i \le f_m, 1 \le j \le f_n$ as well as $0$ out of bounds) belongs to the finite set $S_\tau := S_{\tau_0} \cup \{0\}$. $\square$

### Lemma 2 (Substructure Closure and Index-Quantifier Absoluteness)

1. *$\mathcal{M}_p = (I^*, F, \mathcal{M}_{\mathrm{mat}})$ is closed under every function symbol $F_\tau$ of $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$; hence $\mathcal{M}_p$ is an $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-substructure of $\mathcal{N}^*$.*
2. *For every $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formula $\varphi(\vec{z})$ whose only quantifiers are index quantifiers (bounded or unbounded) and every parameter tuple $\vec{z}$ from $\mathcal{M}_p$,*
   $$\mathcal{M}_p \models \varphi[\vec{z}] \iff \mathcal{N}^* \models \varphi[\vec{z}].$$

**Proof.**
(1) Let $\tau(\vec{u}; \vec{a}; \vec{B})$ be any $\mathcal{L}_{\mathbf{LA}}$-term, and let $\vec{u}^* = [(\vec{u}_n)]_{\mathcal{U}} \in (I^*)^k$, $\vec{a} \in F^\ell$ (represented by constant sequences, with $T_t := \{a_t\}$), and $\vec{B}^* = [(\vec{B}_n)]_{\mathcal{U}} \in (\mathcal{M}_{\mathrm{mat}})^r$ with witnessing finite sets $S_1, \dots, S_r \subset F$ ($0 \in S_s$) and $U_s := \{n \in \mathbb{N} : \forall i, j,\, \mathrm{e}(B_{s, n}, i, j) \in S_s\} \in \mathcal{U}$. Set $U := \bigcap_{s=1}^r U_s \in \mathcal{U}$.
- If $\tau$ has sort *index*, then $F_\tau^{\mathcal{N}^*}(\vec{u}^*, \vec{a}, \vec{B}^*) \in I^*$ directly because the index sort of $\mathcal{M}_p$ equals $I^*$.
- If $\tau$ has sort *field*, then by Lemma 1(1) there is a finite set $S_\tau \subset F$ such that $f_\tau(\vec{u}_n; \vec{a}; \vec{B}_n) \in S_\tau$ for all $n \in U$. Thus $U$ is partitioned into finitely many subsets $U_c := \{n \in U : f_\tau(\vec{u}_n; \vec{a}; \vec{B}_n) = c\}$ ($c \in S_\tau$). Since $\mathcal{U}$ is an ultrafilter and $U \in \mathcal{U}$, there exists a unique $c^* \in S_\tau \subset F$ with $U_{c^*} \in \mathcal{U}$. Consequently,
  $$F_\tau^{\mathcal{N}^*}(\vec{u}^*, \vec{a}, \vec{B}^*) = \big[(f_\tau(\vec{u}_n; \vec{a}; \vec{B}_n))_{n \in \mathbb{N}}\big]_{\mathcal{U}} = [(c^*, c^*, \dots)]_{\mathcal{U}} = c^* \in F.$$
- If $\tau$ has sort *matrix*, then by Lemma 1(2) there is a finite set $S_\tau \subset F$ ($0 \in S_\tau$) such that for every $n \in U$, all entries of $f_\tau(\vec{u}_n; \vec{a}; \vec{B}_n)$ lie in $S_\tau$. Hence $F_\tau^{\mathcal{N}^*}(\vec{u}^*, \vec{a}, \vec{B}^*) \in \mathcal{M}_{\mathrm{mat}}$.

Thus $\mathcal{M}_p$ is an $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-substructure of $\mathcal{N}^*$.

(2) Structural induction on $\varphi$. For atomic formulas, every term evaluates identically in $\mathcal{M}_p$ and $\mathcal{N}^*$ by (1), and relations $=_{\mathrm{index}}, =_{\mathrm{field}}, =_{\mathrm{matrix}}, \le_{\mathrm{index}}$ are inherited by restriction. Propositional connectives are immediate. For an index quantifier $\exists i\,\psi(i, \vec{z})$ or $\forall i\,\psi(i, \vec{z})$, absoluteness is preserved because $\mathcal{M}_p$ and $\mathcal{N}^*$ have the **exact same index universe $I^*$**. $\square$

### Theorem 1 ($\mathcal{M}_p \models \mathbf{QLA} + \{\mathrm{char}(\mathbb{F}) = p\}$)

*For every prime $p \ge 2$, the three-sorted structure $\mathcal{M}_p = (I^*, F, \mathcal{M}_{\mathrm{mat}})$ satisfies $\mathbf{QLA}$ (with unrestricted first-order quantification over all three sorts), the characteristic-$p$ sentences, the full first-order theory $\mathrm{Th}(\mathbb{N})$ on $I^*$, and full induction on $I^*$ for every index-quantified $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formula with arbitrary parameters from $\mathcal{M}_p$.*

**Proof.**
1. **First-order logic:** Since $\mathcal{M}_p$ is a three-sorted structure in $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$, all logical axioms and quantifier rules of Gentzen's $\mathrm{LK}$ (for index, field, and matrix quantifiers) are sound in $\mathcal{M}_p$.
2. **Axioms `A1`–`A34`, $\mathrm{Th}(\mathbb{N})$, and characteristic $p$:** Every instance of `A1`–`A34` (under arbitrary substitutions of $\mathcal{L}_{\mathbf{LA}}$-terms, each represented by a function symbol $F_\tau \in \mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$), every sentence of $\mathrm{Th}(\mathbb{N})$, and the characteristic-$p$ sentences are index-quantified (indeed quantifier-free for `A1`–`A34` and char $p$) formulas valid in $\mathcal{N}_p$, hence in $\mathcal{N}^*$ by Łoś's Theorem, hence in $\mathcal{M}_p$ by Lemma 2(2).
3. **Matrix Equality Rule:** Suppose the three premises $\Gamma \to \Delta, \mathrm{e}(T, i, j) = \mathrm{e}(U, i, j)$, $\Gamma \to \Delta, \mathrm{r}(T) = \mathrm{r}(U)$, and $\Gamma \to \Delta, \mathrm{c}(T) = \mathrm{c}(U)$ are valid in $\mathcal{M}_p$ (with $i, j$ not free in $\Gamma, \Delta, T, U$, where $\Gamma, \Delta$ may contain arbitrary matrix/field/index quantifiers). Fix any assignment $\rho$ of the free variables in $\mathcal{M}_p$ such that $\mathcal{M}_p \models \bigwedge \Gamma[\rho]$ and $\mathcal{M}_p \not\models \bigvee \Delta[\rho]$. Since $i, j$ are not free in $\Gamma, \Delta$, varying $\rho(i), \rho(j)$ over all $I^*$ yields
   $$\mathcal{M}_p \models \mathrm{r}(T[\rho]) = \mathrm{r}(U[\rho]) \;\land\; \mathrm{c}(T[\rho]) = \mathrm{c}(U[\rho]) \;\land\; \forall i, j\,\big(\mathrm{e}(T[\rho], i, j) = \mathrm{e}(U[\rho], i, j)\big).$$
   By Lemma 2(2), the same index-quantified formula holds in $\mathcal{N}^*$. By matrix extensionality in $\mathcal{N}^*$ (via Łoś), $T[\rho] = U[\rho]$ in $\mathcal{N}^*$, hence in $\mathcal{M}_p$.
4. **Induction Rule for $\mathbf{LA}$-formulas (and all index-quantified formulas):** Suppose $\Gamma, \alpha(i) \to \alpha(i + 1), \Delta$ is valid in $\mathcal{M}_p$, where $\alpha(i, \vec{z})$ is an $\mathbf{LA}$-formula (more generally, any index-quantified $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formula with arbitrary parameters $\vec{z}$ from $\mathcal{M}_p$) and $i$ is not free in $\Gamma, \Delta$. Fix any assignment $\rho$ in $\mathcal{M}_p$ such that $\mathcal{M}_p \models \bigwedge \Gamma[\rho]$, $\mathcal{M}_p \not\models \bigvee \Delta[\rho]$, and $\mathcal{M}_p \models \alpha(0, \vec{z})$. Since $i$ is not free in $\Gamma, \Delta$, validity of the premise implies
   $$\mathcal{M}_p \models \forall i\,\big(\alpha(i, \vec{z}) \supset \alpha(i + 1, \vec{z})\big).$$
   By Lemma 2(2), both $\alpha(0, \vec{z})$ and $\forall i\,(\alpha(i, \vec{z}) \supset \alpha(i + 1, \vec{z}))$ hold in $\mathcal{N}^*$. By full first-order induction in $\mathcal{N}^*$ (via Łoś's Theorem from $\mathcal{N}_p$), $\mathcal{N}^* \models \alpha(\rho(n), \vec{z})$. Applying Lemma 2(2) once more yields $\mathcal{M}_p \models \alpha(\rho(n), \vec{z})$, so $\Gamma, \alpha(0) \to \alpha(n), \Delta$ is valid in $\mathcal{M}_p$. $\square$

---

## 4. Uniform Linear-Excess Weak Linear Independence in $\mathcal{M}_p$

### Theorem 2 ($\mathcal{M}_p \models \mathrm{WLI}_{a/b}$ for Every $a, b \in \mathbb{N}_{>0}$)

*For every prime $p \ge 2$ and every pair of standard positive integers $a, b \ge 1$:*
$$\mathcal{M}_p \models \forall m, q\,\forall M\,\Big(m \ge 1 \land b q \ge (a + b) m \land \mathrm{r}(M) = m \land \mathrm{c}(M) = q \;\supset\; \exists x\,\big(\mathrm{r}(x) = q \land \mathrm{c}(x) = 1 \land x \neq 0_{q, 1} \land M * x = 0_{m, 1}\big)\Big).$$

**Proof.** Let $m = [(m_n)]_{\mathcal{U}}, q = [(q_n)]_{\mathcal{U}} \in I^*$ and $M = [(M_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ satisfy $m \ge 1$, $b q \ge (a + b) m$, $\mathrm{r}(M) = m$, and $\mathrm{c}(M) = q$ in $\mathcal{M}_p$ (and hence in $\mathcal{N}^*$ by Lemma 2(2)). By Definition 1, there is a standard finite set $S_M \subset F = \mathbb{F}_p(t)$ ($0 \in S_M$) such that
$$U := \big\{n \in \mathbb{N} \;:\; m_n \ge 1,\; b q_n \ge (a + b) m_n,\; \mathrm{r}(M_n) = m_n,\; \mathrm{c}(M_n) = q_n,\; \forall i, j,\,\mathrm{e}(M_n, i, j) \in S_M\big\} \in \mathcal{U}.$$

Write each $s \in S_M \subset \mathbb{F}_p(t)$ as a quotient $s = P_s(t) / Q_s(t)$ with $P_s, Q_s \in \mathbb{F}_p[t]$ and $Q_s \neq 0$, and form the single common denominator
$$Q(t) := \prod_{s \in S_M} Q_s(t) \in \mathbb{F}_p[t] \setminus \{0\}.$$
Then $Q(t) \cdot s \in \mathbb{F}_p[t]$ for every $s \in S_M$. Define the **standard nonnegative integers**
$$D := \max_{s \in S_M} \deg_t\big(Q(t) \cdot s\big) \in \mathbb{N} \quad (\text{with } \deg_t(0) := 0), \qquad \Delta := \left\lfloor \frac{b D}{a} \right\rfloor \in \mathbb{N}.$$

For every $n \in U$, we check the dimension inequality: since $b(q_n - m_n) \ge a m_n$, $m_n \ge 1$, and $a(\Delta + 1) > b D$ (so $a(\Delta + 1) - b D \ge 1$), we obtain
$$b\big[q_n(\Delta + 1) - m_n(\Delta + D + 1)\big] = b(q_n - m_n)(\Delta + 1) - b m_n D \ge m_n\big(a(\Delta + 1) - b D\big) \ge m_n \ge 1 > 0.$$
Since $b \ge 1$, this yields the strict inequality
$$q_n(\Delta + 1) > m_n(\Delta + D + 1) \qquad \text{for every } n \in U.$$

For each $n \in U$, let $\widetilde{M}_n := Q(t) M_n \in \mathbb{F}_p[t]_{\le D}^{m_n \times q_n}$ (every entry has degree $\le D$ in $t$), and consider the $\mathbb{F}_p$-linear map
$$T_n : \big(\mathbb{F}_p[t]_{\le \Delta}\big)^{q_n} \longrightarrow \big(\mathbb{F}_p[t]_{\le \Delta + D}\big)^{m_n}, \qquad x_n \longmapsto \widetilde{M}_n x_n.$$
This map is well-defined because each entry of $\widetilde{M}_n x_n$ is a sum of products of polynomials of degrees $\le D$ and $\le \Delta$, hence has degree $\le \Delta + D$. Comparing $\mathbb{F}_p$-vector space dimensions,
$$\dim_{\mathbb{F}_p}\!\Big(\big(\mathbb{F}_p[t]_{\le \Delta}\big)^{q_n}\Big) = q_n(\Delta + 1) > m_n(\Delta + D + 1) = \dim_{\mathbb{F}_p}\!\Big(\big(\mathbb{F}_p[t]_{\le \Delta + D}\big)^{m_n}\Big),$$
so $\ker(T_n) \neq \{0\}$. Choose any nonzero $x_n \in \ker(T_n) \subseteq (\mathbb{F}_p[t]_{\le \Delta})^{q_n}$, viewed as a $q_n \times 1$ matrix in $\mathrm{Mat}(F)$. Then:
1. $x_n \neq 0_{q_n, 1}$ in $\mathrm{Mat}(F)$ (since $\mathbb{F}_p[t] \hookrightarrow \mathbb{F}_p(t)$);
2. $M_n * x_n = 0_{m_n, 1}$ in $\mathrm{Mat}(F)$ (since $Q(t)(M_n * x_n) = \widetilde{M}_n x_n = 0$ and $Q(t) \neq 0$ in the field $F$);
3. Every entry of $x_n$ belongs to the **standard finite set**
   $$S_x := \mathbb{F}_p[t]_{\le \Delta} \subset F, \qquad |S_x| = p^{\Delta + 1} < \infty,$$
   which depends only on $p, a, b, D$ and is completely independent of $n$.

For $n \notin U$, set $x_n := 0_{1, 1} \in \mathrm{Mat}(F)$ (whose entries lie in $\{0\} \subseteq S_x$), and define $x := [(x_n)_{n \in \mathbb{N}}]_{\mathcal{U}} \in \mathrm{Mat}^*$. Since every entry of every $x_n$ lies in the standard finite set $S_x$, we have $x \in \mathcal{M}_{\mathrm{mat}}$. By Łoś's Theorem in $\mathcal{N}^*$ (as $U \in \mathcal{U}$) and Lemma 2(2),
$$\mathcal{M}_p \models \mathrm{r}(x) = q \;\land\; \mathrm{c}(x) = 1 \;\land\; x \neq 0_{q, 1} \;\land\; M * x = 0_{m, 1}. \qquad \square$$

### Corollary 1 ($\mathcal{M}_p \models \mathrm{WLI}$)

*For every prime $p \ge 2$:*
1. *$\mathcal{M}_p \models \mathrm{WLI}_k$ for every standard integer $k \ge 2$ (taking $a = b = 1$ in Theorem 2, since $n \ge 2 \implies n^k \ge n^2 \ge 2n$).*
2. *Even if exponentiation $(n, k) \mapsto n^k$ is adjoined to the index sort $I^*$, $\mathcal{M}_p \models \forall n > 1\,\forall k > 1\,\mathrm{WLI}(n, n^k)$ (since $n \ge 2 \land k \ge 2 \supset n^k \ge 2n$ holds in $\mathbb{N}$, hence in $I^*$).*
3. *The same holds for matrix-kernel form (placing $x$ as the first column of a $q \times q$ matrix with zero remaining columns) and row-vector form (applying Theorem 2 to $M^t \in \mathcal{M}_{\mathrm{mat}}$).*

---

## 5. Failure of Linear Independence, Principle 2, `POW`, and Sublinear-Excess `WLI`

Let $N := [(n)_{n \in \mathbb{N}}]_{\mathcal{U}} \in I^*$. Because $\mathcal{U}$ is non-principal, $\{n \in \mathbb{N} : n > K\} \in \mathcal{U}$ for every $K \in \mathbb{N}$, so $N$ is nonstandard (in particular $N \ge 1$).

### Theorem 3 ($\mathcal{M}_p \models \neg\mathrm{LI}$, $\neg\mathrm{P2}$, $\neg\mathrm{POW}$, and Sharp Sublinear-Excess Failure)

*For every prime $p \ge 2$:*
1. **($\neg\mathrm{LI}$)** *There exists an $N \times (N+1)$ matrix $A \in \mathcal{M}_{\mathrm{mat}}$ (with entries in $\{0, 1, -t\}$) such that*
   $$\mathcal{M}_p \models \forall B\,\Big(\mathrm{r}(B) \le N + 1 \land A * B = 0_{N, \mathrm{c}(B)} \;\supset\; B = 0_{\mathrm{r}(B), \mathrm{c}(B)}\Big).$$
   *In particular, $\mathcal{M}_p \models \neg\mathrm{LI}$ (in column-vector, matrix-kernel, and — via $A^t$ — row-vector forms).*
2. **($\neg\mathrm{P2}$)** *Let $A' \in \mathcal{M}_{\mathrm{mat}}$ be the $(N+1) \times (N+1)$ matrix obtained by appending a zero row to $A$. Then*
   $$\mathcal{M}_p \models \neg\exists B\,\Big(\mathrm{r}(B) = N + 1 \land \mathrm{c}(B) = N + 1 \land B \neq 0_{N+1, N+1} \land (A' * B = I_{N+1} \lor A' * B = 0_{N+1, N+1})\Big).$$
3. **($\neg\mathrm{POW}$)** *For the $1 \times 1$ matrix $C := [t] \in \mathcal{M}_{\mathrm{mat}}$, $\mathcal{M}_p \models \neg\mathrm{POW}(C, N)$.*
4. **(Sharp Sublinear-Excess Failure)** *For every function $r : \mathbb{N} \to \mathbb{N}$ satisfying $1 \le r(n) \le n$ for all sufficiently large $n$ and $r(n) = o(n)$ (i.e., $\lim_{n \to \infty} \lfloor n/r(n) \rfloor = \infty$), setting $R := [(r(n))]_{\mathcal{U}} \in I^*$, there exists an $N \times (N + R)$ matrix $B^{(r)} \in \mathcal{M}_{\mathrm{mat}}$ (with entries in $\{0, 1, -t\}$) having no nonzero kernel vector in $\mathcal{M}_p$:*
   $$\mathcal{M}_p \models \forall x\,\Big(\mathrm{r}(x) = N + R \land \mathrm{c}(x) = 1 \land B^{(r)} * x = 0_{N, 1} \;\supset\; x = 0_{N + R, 1}\Big).$$

**Proof.**
**(1)** Set $A_0 := 0_{0, 1} \in \mathrm{Mat}(F)$, and for each $n \ge 1$, let $A_n \in \mathrm{Mat}(F)$ be the $n \times (n + 1)$ bidiagonal shift matrix defined by
$$\mathrm{e}(A_n, i, j) := \begin{cases} -t & \text{if } 1 \le i \le n \text{ and } j = i, \\ 1 & \text{if } 1 \le i \le n \text{ and } j = i + 1, \\ 0 & \text{otherwise.} \end{cases}$$
Every entry of every $A_n$ ($n \in \mathbb{N}$) lies in the standard finite set $S_A := \{0, 1, -t\} \subset F$ (cardinality $3$), so $A := [(A_n)_{n \in \mathbb{N}}]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ with $\mathrm{r}(A) = N$ and $\mathrm{c}(A) = N + 1$.

Suppose for contradiction that some $B = [(B_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ satisfies $\mathcal{M}_p \models \mathrm{r}(B) \le N + 1 \land B \neq 0_{\mathrm{r}(B), \mathrm{c}(B)} \land A * B = 0_{N, \mathrm{c}(B)}$. Let $S_B \subset F$ ($0 \in S_B$) be a standard finite set witnessing $B \in \mathcal{M}_{\mathrm{mat}}$, and set $K := |S_B| \in \mathbb{N}$. By Lemma 2(2) and Łoś's Theorem, the set
$$W := \big\{n \in \mathbb{N} \;:\; n \ge 1,\; \mathrm{r}(B_n) \le n + 1,\; B_n \neq 0_{\mathrm{r}(B_n), \mathrm{c}(B_n)},\; A_n * B_n = 0_{n, \mathrm{c}(B_n)},\; \forall i, j,\,\mathrm{e}(B_n, i, j) \in S_B\big\}$$
belongs to $\mathcal{U}$. For every $n \in W$, since $B_n \neq 0_{\mathrm{r}(B_n), \mathrm{c}(B_n)}$, there exists a column index $j_n \in \{1, \dots, \mathrm{c}(B_n)\}$ whose column vector $y_n := (\mathrm{e}(B_n, 1, j_n), \dots, \mathrm{e}(B_n, n+1, j_n))^T \in F^{n+1}$ (implicitly zero-padded when $\mathrm{r}(B_n) < n + 1$, matching `A28`) is nonzero and satisfies $A_n y_n = 0$. Writing out the $i$-th row of $A_n y_n = 0$ for $1 \le i \le n$ gives
$$-t (y_n)_i + (y_n)_{i+1} = 0 \implies (y_n)_{i+1} = t \cdot (y_n)_i.$$
By induction on $i \in \{0, 1, \dots, n\}$, we obtain $(y_n)_{i+1} = t^i \cdot (y_n)_1$. Since $y_n \neq 0$, we must have $c_n := (y_n)_1 \neq 0$ in $F = \mathbb{F}_p(t)$. Because $t$ is transcendental over $\mathbb{F}_p$ and $c_n \neq 0$ in the field $F$, the $n + 1$ field elements $c_n, c_n t, c_n t^2, \dots, c_n t^n$ are **pairwise distinct**. Yet all $n + 1$ of them belong to $S_B$ (since $0 \in S_B$ covers any padded entries). Therefore $n + 1 \le |S_B| = K$ for every $n \in W$, so $W \subseteq \{1, \dots, K - 1\}$ is **finite**, contradicting $W \in \mathcal{U}$ for a non-principal ultrafilter $\mathcal{U}$.

**(2)** Set $A'_0 := 0_{1, 1}$, and for each $n \ge 1$ let $A'_n$ be the $(n + 1) \times (n + 1)$ matrix obtained by appending an all-zero $(n+1)$-th row to $A_n$ (entries still in $\{0, 1, -t\}$), so $A' := [(A'_n)_{n \in \mathbb{N}}]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$. For any $(N+1) \times (N+1)$ matrix $B \in \mathcal{M}_{\mathrm{mat}}$:
- $A' * B \neq I_{N+1}$, since $\mathrm{e}(A' * B, N+1, N+1) = 0 \neq 1 = \mathrm{e}(I_{N+1}, N+1, N+1)$;
- if $A' * B = 0_{N+1, N+1}$, then restricting to the top $N$ rows yields $A * B = 0_{N, N+1}$, whence $B = 0_{N+1, N+1}$ by (1).

**(3)** Let $C := [([t])_{n \in \mathbb{N}}]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ (entries in $\{0, t\}$). If $X = [(X_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ witnessed $\mathrm{POW}(C, N)$ with finite entry range $S_X \subset F$, then for $\mathcal{U}$-a.e. $n$ the $1 \times (n+1)$ matrix $X_n$ would satisfy $\mathrm{e}(X_n, 1, 1) = 1$ and $\mathrm{e}(X_n, 1, i+2) = t \cdot \mathrm{e}(X_n, 1, i+1)$ ($0 \le i < n$), hence $\mathrm{e}(X_n, 1, i+1) = t^i \in S_X$ for all $0 \le i \le n$. Thus $n + 1 \le |S_X|$ for $\mathcal{U}$-a.e. $n$, impossible since $\mathcal{U}$ is non-principal.

**(4)** For each $n$ with $1 \le r(n) \le n$, set $b_n := \lfloor n / r(n) \rfloor \ge 1$ and $s_n := n - r(n) b_n \ge 0$. Form the block-diagonal $n \times (n + r(n))$ matrix
$$B^{(r)}_n := \mathrm{diag}\big(\underbrace{A_{b_n}, A_{b_n}, \dots, A_{b_n}}_{r(n)\text{ copies}},\; I_{s_n}\big) \in \mathrm{Mat}(F),$$
which has $r(n) b_n + s_n = n$ rows, $r(n)(b_n + 1) + s_n = n + r(n)$ columns, and all entries in $\{0, 1, -t\}$ (setting $B^{(r)}_n := 0_{1,1}$ for the finitely many $n$ where $r(n) \notin [1, n]$). Thus $B^{(r)} := [(B^{(r)}_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$. Suppose $x = [(x_n)]_{\mathcal{U}} \in \mathcal{M}_{\mathrm{mat}}$ has finite entry set $S_x \subset F$ ($0 \in S_x$) and satisfies $\mathrm{r}(x) = N + R$, $\mathrm{c}(x) = 1$, $x \neq 0_{N+R, 1}$, and $B^{(r)} * x = 0_{N, 1}$. Then on a set $W \in \mathcal{U}$, each $x_n \in F^{n + r(n)} \setminus \{0\}$ satisfies $B^{(r)}_n x_n = 0$. The $I_{s_n}$ block forces the last $s_n$ coordinates of $x_n$ to vanish, so at least one of the $r(n)$ blocks of length $b_n + 1$ is a nonzero vector $z_n \in \ker(A_{b_n})$. By the proof of (1), $z_n = c_n(1, t, \dots, t^{b_n})^T$ with $c_n \neq 0$, yielding $b_n + 1$ pairwise distinct entries in $S_x$, so $b_n + 1 \le |S_x|$ for all $n \in W$. Since $\lim_{n \to \infty} (b_n + 1) = \infty$, the set $\{n : b_n + 1 \le |S_x|\}$ is finite, contradicting $W \in \mathcal{U}$. $\square$

---

## 6. Main Independence Corollary, Verification, and Scope

### Corollary 2 (Resolution of Soltys 2005, §5, p. 12)

*For every prime $p \ge 2$:*
$$\mathbf{QLA} + \{\mathrm{char}(\mathbb{F}) = p\} + \{\mathrm{WLI}_{a/b} : a, b \in \mathbb{N}_{>0}\} + \mathrm{Th}(\mathbb{N}) \;\not\vdash\; \mathrm{LI},$$
*and likewise $\not\vdash \mathrm{P2}$ and $\not\vdash \mathrm{POW}(A, n)$. In particular, Principle 4 (Weak Linear Independence) does **not** imply Principle 3 (Linear Independence) in $\mathbf{QLA}$:*
$$\mathbf{QLA} \not\vdash (4 \supset 3).$$

**Proof.** Immediate from Theorems 1, 2, Corollary 1, Theorem 3, and the Soundness Theorem of three-sorted first-order logic. $\square$

*(Remark on Theorem 2 & Lemma 7 of Soltys 2005: This explains conceptually why Soltys's equivalence $4 \Rightarrow 5 \Rightarrow 2 \Rightarrow 3$ in Theorem 2 required $\mathrm{POW}(A, n)$. By Soltys's Lemma 7 + Corollary 1, $\mathbf{QLA} \vdash \mathrm{LI} \supset \mathrm{POW}(A, n)$, whereas our model $\mathcal{M}_p$ proves $\mathbf{QLA} + \mathrm{WLI} \not\vdash \mathrm{POW}(A, n)$ — and indeed $\mathcal{M}_p$ gives a direct, Razborov–Smolensky-free algebraic proof of Soltys's Lemma 8 and Corollary 1.)*

### Exact Computational Verification

The standalone zero-float script [`verify.py`](verify.py) verifies all finite-dimensional algebraic ingredients over $\mathbb{F}_p(t)$ ($p \in \{2, 3, 5, 7\}$) using strictly exact integer/polynomial arithmetic (zero `float`, zero true-division `/` operators, verified via AST self-audit):
- `Test 1`: Exact verification of field axioms `A18`–`A26` (with $0^{-1} = 0$) and matrix/$\Sigma$ axioms `A28`–`A34` over $\mathbb{F}_p(t)$.
- `Test 2`: Exact verification of the Finite-Range Closure Lemma for $\Sigma$, matrix multiplication, and totalized inverse across matrix sizes up to $35 \times 35$.
- `Test 3`: Exact $\mathbb{F}_p(t)$-RREF verification of $\dim\ker(A_n) = 1$, unique kernel line $\operatorname{span}(1, t, \dots, t^n)$, $n+1$ pairwise distinct entries, Principle 2 matrix $A'_n$, and $\mathrm{POW}([t], n)$.
- `Test 4`: Exact $\mathbb{F}_p(t)$-RREF verification of block-shift matrices $B^{(r)}_n$ (including nonzero remainder blocks $I_{s_n}$), confirming every nonzero kernel vector has $\ge \lfloor n/r \rfloor + 1$ pairwise distinct entries.
- `Test 5`: Exact $\mathbb{F}_p$-linear solver implementing Theorem 2's construction of nonzero polynomial kernel vectors $x(t) \in (\mathbb{F}_p[t]_{\le \Delta})^q \setminus \{0\}$ ($\Delta = \lfloor bD/a \rfloor$) for multi-denominator rational-function matrices across $q = m^2, m^3, 2m, \lceil 1.5 m \rceil, \lceil \frac{4}{3} m \rceil, \lceil \frac{5}{3} m \rceil$ and verifying $M * x = 0$ directly in $\mathbb{F}_p(t)^m$.
- `Test 6`: AST self-audit confirming zero floating-point constants/names and zero true-division operators (`PASS`).

### Scope and Open Extensions

Our theorem completely settles Soltys's exact question in `arXiv:cs/0505087v1` / *CSL 2005* §5 p. 12 for the field-independent theory $\mathbf{QLA}$ (and for every fixed prime characteristic $p$). Two stronger specialized extensions remain outside the scope of the finite-range construction $\mathcal{M}_p$:
1. **Characteristic zero ($\mathbf{QLA} + \{\Sigma I_n \neq 0\}$):** In characteristic $0$, $\Sigma(I_k) = k$ generates arbitrarily many distinct field elements inside $\mathbb{Q} \subset \mathbb{Q}(t)$, so finite-range closure under $\Sigma$ breaks (e.g. $\sum_{k=1}^n (t + k)^{-1}$ has denominator degree $n$).
2. **Fixed finite field ($\mathbf{QLA} + \{a^q = a\}$, e.g. $\mathbb{F}_2$):** Over a finite field $\mathbb{F}_q$, every internal matrix automatically has range $\subseteq \mathbb{F}_q$, so $\mathcal{M}_{\mathrm{mat}} = \mathrm{Mat}^*$ and $\mathcal{M}_p = \mathcal{N}^* \models \mathrm{LI}$. Separating $\mathrm{WLI}$ from $\mathrm{LI}$ over fixed $\mathbb{F}_2$ in $\mathbf{QLA}$ corresponds to an $\mathbf{AC}^0[2]$ Student–Teacher separation of $\mathrm{LI}$ from $\mathrm{WLI}$ and remains an interesting open problem.
