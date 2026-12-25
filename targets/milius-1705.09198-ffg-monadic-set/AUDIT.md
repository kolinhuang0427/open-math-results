# Blind Adversarial Audit — `milius-1705.09198-ffg-monadic-set`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, the *LMCS* VoR PDF, and `arXiv:1911.06346v2`)
- **Target:** `targets/milius-1705.09198-ffg-monadic-set/`
- **Primary Sources Verified:**
  1. Stefan Milius, *Proper Functors and Fixed Points for Finite Behaviour*, *LMCS* **14**(3:22):1–32 (2018), `doi:10.23638/lmcs-14(3:22)2018`, `https://lmcs.episciences.org/4847/pdf` (32 pp., CC-BY-4.0 verified p. 32; SHA-256 byte-for-byte identical to `arXiv:1705.09198v4`).
  2. Stefan Milius, Jiří Adámek, and Henning Urbat, *On the Behaviour of Coalgebras with Side Effects and Algebras with Effectful Iteration*, `arXiv:1911.06346v2` (55 pp., Sep 2021; extended journal version of CMCS 2018).
- **Pass-1 Verdict:** `NEEDS_FIX` (0 mathematical defects, 0 `verify.py` defects; 3 primary-source numbering & raw LaTeX macro hygiene fixes in `TARGET.md`/`PROOF.md`).
- **Pass-2 Verdict:** **`PASS`** (0 defects, 0 nits; all 3 Pass-1 primary-source fixes cleanly verified against rendered PDFs, `GREP_CLEAN`, `verify.py` untouched & re-run exit `0`).

---

## 1. Pass-2 Verification of Pass-1 Fixes (**ALL RESOLVED**)

Inspected `git diff targets/milius-1705.09198-ffg-monadic-set/`, full patched `TARGET.md` (70 lines) and `PROOF.md` (233 lines), ran raw-macro grep (`GREP_CLEAN`), and re-ran untouched `verify.py`:
1. **`PROOF.md` L12:** Fixed open-problem citations to *LMCS* `14(3:22):1–32` (2018), **Section 7, p. 28** and `arXiv:1911.06346v2`, **Section 5, p. 52**.
2. **`PROOF.md` L85, L103, L162:** Fixed *LMCS* 2018 references to **Assumption 4.1, p. 18** and **Proposition 4.5 (VoR pp. 19–20)**; fixed `arXiv:1911.06346v2` references to **Section 2.4 Eq. (2.1), Notation 3.1, Definition 3.2, Definition 4.3 (pp. 8, 15–16, 21)**, **Theorem 4.26(1) (pp. 48–49)**, and **Theorem 4.24 (p. 45)**; removed all raw `\ref{...}` macros.
3. **`TARGET.md`:** Replaced raw `\Set`, `\ffgElgot`, `\alg`, `\C`, `Remark \ref{R:app}(3)` with exact rendered VoR notation and **Remark 4.4(3), p. 21**; replaced all `.tex` source line refs with rendered VoR/preprint section, page, and theorem numbers; bare `status: candidate` preserved.

---

## 2. Mathematical & Primary-Source Audit (**PASS — 0 defects, 0 nits**)

Every single mathematical claim in `PROOF.md` was verified step-by-step against the exact standing hypotheses (*LMCS* 2018 Assumptions 3.1 p. 13 & Assumption 4.1 p. 18; `arXiv:1911.06346v2` Assumption 4.1 p. 19):

1. **Setup & Equivalence Transport:** Invariance of monadicity under equivalence over $\mathbf{Set}$, preservation of filtered colimits / reflexive coequalizers / surjective $T$-algebra morphisms from sifted-colimit preservation, and standard facts **(F1)** (counit $\varepsilon_R$ as reflexive coequalizer via $L\eta_{UR}$) and **(F2)** (regular epis = surjective $T$-algebra morphisms = coequalizers of reflexive kernel pairs) are 100% rigorous.
2. **Part 1 ($\mathsf{Alg}(F) \to \mathbf{Set}$ monadic):**
   - Left adjoint via $\omega$-chain $Y_0 = Y$, $Y_{n+1} = Y + FY_n$ with connecting map $w_0 = \mathrm{inl}$ validly yields the free $F$-algebra on $Y$.
   - Extensions $\tilde{t} : L(UB) \to A$ and $\tilde{s} : LC \to B$ satisfy $g \cdot \tilde{t} = \varepsilon_B$ and $f \cdot \tilde{t} = \tilde{s} \cdot Lc_0$; factoring $c \cdot b \cdot F\varepsilon_B = c \cdot b \cdot F\tilde{s} \cdot F(Lc_0)$, descending to kernel pair $(p_1, p_2)$ via naturality of $\varepsilon$, canceling the reflexive coequalizer $F\varepsilon_R$, and invoking preservation of $c = \mathrm{coeq}(p_1, p_2)$ cleanly produce the unique $\gamma : FC \to C$ and verify Beck's Theorem (including the $C = \emptyset$ edge case).
3. **Part 2 ($\mathsf{Bloom}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ monadic):**
   - *LMCS* 2018 Proposition 4.5 (pp. 19–20) gives an identity-on-morphisms isomorphism $\mathsf{Bloom}^{\mathrm{ffg}}(F) \cong (\phi F, \zeta^{-1}) / \mathsf{Alg}(F)$ strictly over $\mathbf{Set}$.
   - Finitariness of the monad from Part 1 ensures $\mathsf{Alg}(F)$ is lfp (hence has binary coproducts), giving left adjoint $X \mapsto (\mathrm{inl} : (\phi F, \zeta^{-1}) \to (\phi F, \zeta^{-1}) + L_1 X)$ and strict creation of split coequalizers via $h_C := c \cdot h_B$.
4. **Key Lemma ($S^+ = \ker(U(\mathrm{id}_W + c))$):**
   - Proof of (1) ($\mathrm{id}_W + c = \mathrm{coeq}(u, v)$, reflexive, surjective) and (2) ($S^+$ is reflexive, symmetric via $\mathrm{swap}_B$, transitive, and a $T$-subalgebra via finitariness of $T$, split-mono inclusions $S^k \hookrightarrow S^+$ when $U(W+B) \neq \emptyset$, and split-epi endpoint maps $q_k : P_k \twoheadrightarrow S^k$, inducing quotient $T$-algebra $Q = U(W+B)/S^+$) is airtight, including the $U(W+B) = \emptyset$ edge case.
5. **Part 3 ($\mathsf{Elg}^{\mathrm{ffg}}(F) \to \mathbf{Set}$ monadic):**
   - Left adjoint exists by `arXiv:1911.06346v2` Theorem 4.26(1) (pp. 48–49) composed with $L \dashv U$.
   - Step 1 (lift $\hat{e}$ along surjective $\mathrm{id}_{FX} + c$), Step 2 (kernel-pair free lifts $\tilde{\alpha}, \tilde{\beta} : L(UR) \rightrightarrows A$, uniform finite chain bound $K = \max_{x \in X_0} k_x$ using finiteness of $X_0$, lift along surjective $\mathrm{id}_{FX} + \varepsilon_R$, and all 16 equalities proving $c \cdot (e^{(i)})^\ddagger = c \cdot (e^{(i+1)})^\ddagger$, plus $X_0 = \emptyset$ and $X \cong LX_0$ cases), Step 3 ($c$ solution-preserving), Step 4 (Solution, Weak Functoriality via lifting $h : Z \to C$ for ffg $Z$, Compositionality via (P1)/(P2) and $X+Y$ ffg), Step 5 (uniqueness), and Step 6 (coequalizer universal property) are all 100% airtight.
6. **Remarks 1–3:** Many-sorted extension to $(\mathbf{Set}^S)^T$ (including empty-sort edge cases), sharpness witness $F(A) = \mathrm{Ann}_2(A)$ on $\mathbf{Ab}$ ($|C| = 4$ vs. coequalizer $\mathbb{Z}/2$ of size $2$), and free ffg-Bloom algebra formula are all completely valid.

---

## 3. Verification Runs

- **Target verifier (re-run untouched in Pass 2):** `.venv/bin/python -B -W error -u targets/milius-1705.09198-ffg-monadic-set/verify.py` -> exit `0`:
  ```
  PASS part1_tensor: |R|=8, unique gamma(1,1)=1, s/t non-hom, free lifts exact
  PASS part3_ffg_elgot: lift_pairs=384, comp=256, wf=16
  PASS key_lemma_s_ne_s2: (xbx, yby) in S^2 \ S, both map to x^2 = y^2
  PASS ann2_nonmonadic: |C2|=4, coeq in Alg(Ann_2) has size 2 (not monadic)
  ALL CHECKS PASSED
  ```
  AST audit confirmed 575 lines, 0 floats, 0 complex, 0 `Div`/`FloorDiv`.
- **Independent zero-shared-code check (`/tmp/audit4_milius_independent.py`):** exit `0` (`INDEPENDENT_MILIUS_AUDIT_PASSED`):
  - Fresh `Z/9 x Z/9 => Z/9 -> Z/3` non-Ab-split coequalizer verified Part 1 on trilinear $F(X) = X \otimes X \otimes X$ (unique $\gamma(1,1,1) = 1$, $|R| = 27$) and Part 3 on nilpotent $b(y) = 3y$ ($324$ lifts checked, kernel-pair $\tilde{\alpha}, \tilde{\beta}$ chain verified).
  - Independent Key Lemma check on the length-2 $FX$-slice of $FX * \mathbb{Z}/2$ verified $|S| = 240 < |S^2| = |S^+| = |\ker| = 272$ and $(xbx, yby) \in S^2 \setminus S$.
  - Fresh Remark 2 witness $F(G) = \mathrm{Ann}_3(G)$ on $B = \mathbb{Z}/9 \times \mathbb{Z}/3 \twoheadrightarrow C = \mathbb{Z}/3 \times \mathbb{Z}/3$ confirmed $|C| = 9$ vs. coequalizer size $3$.
