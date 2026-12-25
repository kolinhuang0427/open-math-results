# Adversarial Blind Audit — `milius-1307.2538-arbitrary-cia`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the downloaded primary-source PDF)
- **Target:** `targets/milius-1307.2538-arbitrary-cia/`
- **Primary Source:** Stefan Milius, Lawrence S. Moss, and Daniel Schwencke, *"Abstract GSOS Rules and a Modular Treatment of Recursive Definitions"*, *Logical Methods in Computer Science* **9**(3:28):1–52 (2013), `arXiv:1307.2538`, `doi:10.2168/LMCS-9(3:28)2013` (`CC-BY-ND 2.0`).
- **Claimed Verdict:** `NO` in general (3-element non-surjective cia refutes both Theorems 3.5 and 3.6); `YES` for every split-epimorphism cia (every surjective cia in $\mathbf{Set}$ under AC).
- **Audit Verdict:** **`PASS`** (every claim — counterexample, categorical proofs of Lemmas 0, A, B, Theorem 4, and the unary-monad remark — is completely rigorous and independently verified).

---

## 1. Primary-Source Verification

Downloaded and inspected the *LMCS* VoR / `arXiv:1307.2538` PDF (52 pages, pp. 1–2 and 7–19):

- **Verbatim Remark 3.7(3) (VoR p. 17):**
  > *"(3) Capretta, Uustalu and Vene [17] extend (the dual) of Theorem 2.12 by replacing the algebra $(C, c^{-1})$ arising from the terminal coalgebra by an algebra $a : HA \to A$ having the property that for every coalgebra $e : X \to HX$ there exists a unique coalgebra-to-algebra homomorphism from $(X, e)$ to $(A, a)$. One may ask whether the two theorems above can be extended from the initial cia to an arbitrary cia for $H$. However, note that our proof makes use of the fact that $c : C \to HC$ is an isomorphism. So the desired extension of our results is not obvious, and we leave this as an open problem for further work."*
  Exact verbatim match in `TARGET.md`.
- **Definitions & Theorem Statements:** Checked against Def. 2.5 & Rem. 2.6(2) (p. 7), Thm. 2.7 & Rem. 2.8 (p. 7), Defs. 2.11/2.14 & Thms. 2.12/2.16 (pp. 10–13), Def. 3.1 (p. 13), Thm. 3.5 (pp. 15–16), Thm. 3.6 (pp. 16–17), and Rem. 3.7(1)–(3) (p. 17).
  *(Minor non-blocking citation nit: Theorem 3.5 starts on VoR p. 15 [proof pp. 15–16] and Theorem 3.6 starts at the bottom of VoR p. 16 [proof p. 17]; `TARGET.md` and `COUNTEREXAMPLE.md` cite `(VoR p. 16)` and `(VoR p. 17)`, matching the proof-end pages. Projection indexing is explicitly disclosed: 1-indexed $\pi_1, \pi_2$ in `COUNTEREXAMPLE.md` vs. 0-indexed $\pi_0, \pi_1$ in the paper, used consistently throughout.)*

---

## 2. Adversarial Proof Audit

### Section 2: 3-Element Counterexample to Unrestricted Remark 3.7(3) — AIRTIGHT
- **Claim 1 ($(A, a)$ is a cia for $HX = \{0, 1\} \times X$ in $\mathbf{Set}$):**
  - For $A = \{0, 1, 2\}$ with $a(0, x) = 0$, $a(1, 0) = a(1, 1) = 0$, $a(1, 2) = 1$: since $\operatorname{im}(a) = \{0, 1\}$, any solution $s$ of any flat equation $e : X \to (\{0, 1\} \times X) + A$ (for arbitrary set $X$, including $X = \emptyset$ or infinite $X$, in ZF without AC) satisfies $s(y) = 2 \iff e(y) = \mathrm{inr}(2)$, uniquely forcing the exact 3-case closed form $e^\dagger$. Completely rigorous.
- **Distributive laws ($\lambda' : KH \to HK$, $\ell$, $\lambda_0 : MH \to HM$, $\lambda : M(H \times \mathrm{Id}) \to (H \times \mathrm{Id})M$):**
  - Naturality of $\lambda'$, unit law, and multiplication law $(\lambda_0)_X \cdot \mu_{HX} = H\mu_X \cdot (\lambda_0)_{MX} \cdot M(\lambda_0)_X$ checked line-by-line (both leaf and non-leaf cases via $\pi_2 \cdot (\lambda_0)_X = M\pi_2$), as well as all four axioms (1)–(4) for $\lambda = \langle \lambda_0 \cdot M\pi_1, M\pi_2 \rangle$. Completely rigorous.
- **Claim 2 (Compatibility `(C1)`/`(C2)` and `[17]` parameter-free solvability for $b$ and $b_0$):**
  - Both $b$ (`b(1,2)=b(2,1)=2`, else `0`) and $b_0$ (`b_0(0,2)=b_0(2,0)=2`, else `0`) map $\{0, 1\}^2 \to \{0\}$, so on any non-leaf $t \in M(HA)$, $\widehat{b}(Ma(t)) = 0 = a(0, \dots)$, proving `(C2)` and `(C1)`. For parameter-free $e : X \to HMX$ and $e : X \to MHMX$, any solution lies in $\operatorname{im}(a) = \{0, 1\}$, forcing $s \equiv 0$ as the unique solution. Completely rigorous.
- **Claim 3 (Refutation of Theorems 3.5 and 3.6):**
  - For $X = \{x, y\}$, $e(x) = \mathrm{inl}(1, g(\eta_X(x), \eta_X(y)))$, $e(y) = \mathrm{inr}(2)$ yields $s(y) = 2$ and $s(x) = a(1, b(s(x), 2))$, which has **two distinct solutions** $(0, 2)$ and $(1, 2)$ in $(A, k)$ (and **zero** solutions under $b_0$).
  - Since $k' \cdot \eta_{HMA} = \widehat{b} \cdot Ma \cdot MH\widehat{b} \cdot \eta_{HMA} = \widehat{b} \cdot \eta_A \cdot a \cdot H\widehat{b} = k$, $e' = (\eta_{HMX} + \mathrm{id}_A) \cdot e$ has the exact same solution set in $(A, k')$ (2 solutions under $b$; 0 solutions under $b_0$).
  - **Scope disclosure verified honest:** On non-surjective $a$, compatibility only constrains $b$ on $K(\operatorname{im}(a))$; giving $(A, a, b)$ as a compatible $\lambda$-bialgebra matches Capretta–Uustalu–Vene `[17]`'s formulation cited in Remark 3.7(3), and Theorem 4(1) explains precisely why surjectivity restores uniqueness of $\widehat{b}$.

### Section 3: Exact Positive Extension (Split-Epimorphism cias) — AIRTIGHT
Every arrow, domain/codomain, naturality square, monad law, and universal property was type-checked line-by-line:
- **Lemma 0 (`(C1)` $\implies$ `(C*)` for free monad $M = K^*$):** Both $\langle \widehat{\alpha}, a \cdot \widehat{\alpha} \rangle$ and $\langle \gamma, \widehat{b} \cdot Ma \rangle : (MHA, \phi_{HA}) \to (HA \times A, \beta)$ are verified to be $K$-algebra homomorphisms extending $\langle \mathrm{id}_{HA}, a \rangle$ on $\eta_{HA}$ (using axiom (4), $\widehat{b} \cdot \mu_A = \widehat{b} \cdot M\widehat{b}$, naturality of $\phi$ and $\ell$, and axiom (3)); freeness of $(MHA, \phi_{HA})$ forces equality.
- **Lemma A (Generalized Theorem 2.12 under `(C*)`):** Checked $(\ast)$ via axiom (3) and $\mu_Y \cdot M\eta_Y = \mathrm{id}_{MY}$, checked $e^\sharp \cdot \mu_Y = H\mu_Y \cdot e^{\sharp\sharp}$ via naturality of $\mu$ and $\bar\lambda$, axiom (2), and monad associativity, checked $\widehat{b} \cdot Mh = a \cdot H(\widehat{b} \cdot Mh) \cdot e^{\sharp\sharp}$ via `(C*)` and naturality of $\bar\lambda$, yielding $h \cdot \mu_Y = \widehat{b} \cdot Mh$ by uniqueness in $(A, a)$, then existence for $u = h \cdot \eta_Y$ and uniqueness via $\widehat{b} \cdot Mv = h$. Completely airtight.
- **Lemma B (Generalized Theorem 2.16 under `(C*)`):** Checked $\bar e = H(\mu_{HMY} \cdot Me) : HMY \to HM(HMY)$ and the inverse bijection $g \mapsto \widehat{b} \cdot Mg \cdot e$, $v \mapsto a \cdot H\widehat{b} \cdot HMv$ via Lemma A, $\widehat{b} \cdot \mu_A = \widehat{b} \cdot M\widehat{b}$, and naturality of $\mu$. Completely airtight.
- **Theorem 4 (Split-Epimorphism Extension, $a \cdot s = \mathrm{id}_A$):**
  1. Precomposing `(C*)` with $Ms$ gives $\widehat{b} = a \cdot H\widehat{b} \cdot \bar\lambda_A \cdot M\langle s, \mathrm{id}_A \rangle$, uniquely forcing $\widehat{b}$ independent of the section $s$.
  2. For $e : X \to HMX + A$, $\bar e = \mathrm{can} \cdot (\mathrm{id}_{HMX} + H\eta_A \cdot s) \cdot [e, \mathrm{inr}]$ has unique solution $u : X + A \to A$ (Lemma A); $u \cdot \mathrm{inr} = a \cdot H(u \cdot \mathrm{inr}) \cdot s$ forces $u \cdot \mathrm{inr} = \mathrm{id}_A$ by uniqueness in $(A, a)$, whence $e^\dagger = u \cdot \mathrm{inl}$ is the unique solution of $e$ in $(A, k)$.
  3. For $e : X \to MHMX + A$, $\bar e = \mathrm{can}' \cdot (\mathrm{id}_{MHMX} + \eta_{HMA} \cdot H\eta_A \cdot s) \cdot [e, \mathrm{inr}]$ with $k' \cdot \eta_{HMA} = k$ and Lemma B gives the exact same 3 steps for $(A, k')$.
- **Unary Monad Remark (`COUNTEREXAMPLE.md` line 160):** Fully checked every arrow using $\mathrm{can}_{Y, A} : MY + MA \xrightarrow{\sim} M(Y + A)$: $e^\sharp \cdot \eta_X = e$, $(H\mu_X + \mathrm{id}_A) \cdot e^{\sharp\sharp} = e^\sharp \cdot \mu_X$, and both $h \cdot \mu_X$ and $\widehat{b} \cdot Mh$ solve $e^{\sharp\sharp}$, confirming Theorem 3.5 holds for all cias when $M$ preserves binary coproducts with $A$.

---

## 3. Verification Runs

1. **Target verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/milius-1307.2538-arbitrary-cia/verify.py`
   - Result: **`EXIT=0`**, output:
     ```text
     AST_CLEAN
     DIST_LAW_OK inner_trees=20 mult_pairs=100
     COUNTEREXAMPLE_OK eq1=5 eq2=49 c2_trees=186 sols35=[(0, 2), (1, 2)] sols36=[(0, 2), (1, 2)] sols_b0=[]
     SPLIT_EPI_OK surj_cias=12 compatible_unique_algebras=5136
     ALL_CHECKS_PASSED
     ```
2. **Independent zero-shared-code verifier (`/tmp/audit4_milius_independent.py`):**
   - Command: `.venv/bin/python -B -W error -u /tmp/audit4_milius_independent.py` (`EXIT=0`).
   - Independent AST purity check on `verify.py`: clean (zero `float`, `complex`, `/`, `//`, `Decimal`, `Fraction`).
   - Independent pair-graph acyclicity theorem characterizes finite cias for $HX = \{0, 1\} \times X$ (finding 57 total 3-element cias, 12 surjective — matching `verify.py`); verified $(A, a)$ exhaustively on all $5 + 49 + 729 = 783$ flat equations for $|X| = 1, 2, 3$.
   - Verified $\lambda_0$ multiplication law on all 420 outer/inner depth $\le 1$ $M(M(HX))$ trees, `(C2)` on all 1,806 depth $\le 2$ $M(HA)$ trees for both $b$ and $b_0$, and Claim 3 (`[(0, 2), (1, 2)]` for $b$, `[]` for $b_0$).
   - Verified Theorem 4 section-independence and unique solvability across all 12 surjective 3-element cias (60 compatible `(cia, strict-law)` pairs).
   - Verified the Unary Monad Remark on the same non-surjective $(A, a)$ with non-trivial $b_u(2) = 2$ across all 225 2-variable flat $HM$-equations.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 novelty check (`watch-3`).
