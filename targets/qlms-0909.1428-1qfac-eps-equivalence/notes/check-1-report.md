# check-1 Report: `qlms-0909.1428-1qfac-eps-equivalence`

**Verdict:** `PASS` (Gate 2 PASS #230; ready for blind Pro audit; minor clarity notes below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/0909.1428/main.tex` (`arXiv:0909.1428v5`, `latin-1`, ll. 487–535 Definition 1 and l. 1527 §6).
- **Verbatim match:**
  - Definition 1 (`1QFAC` 9-tuple and output probability $\|P_{s,\gamma}|\psi\rangle\|^2$, ll. 487–529): exact match with `PROOF.md`.
  - §6 Open Problem (l. 1527): exact word-for-word match with `TARGET.md` line 13.
  - Note journal citation from `@watch-2` (#230): *JCSS* 81(2):359–375 (2015), `10.1016/j.jcss.2014.06.008`.
- **External theorem check (`arXiv:2106.01853v6`):** Fetched and inspected `tools/.arxiv_cache/eprint/2106.01853.src` (`intro.tex` ll. 262–270, `theo:main`): confirms exact elementary-time algorithm ($2^{(\log h)^{2^{|S|^{\exp^6(\mathrm{poly}(n))}}}}$) computing a finite basis of the vanishing ideal of the complex Zariski closure of any finitely generated subgroup of $\mathrm{GL}_n(\mathbb{Q})$.
- **Scope check (`CHARTER.md` L15):** Full elementary-time decidability for both non-strict $\approx_\varepsilon$ and uniform strict $\approx_{<\varepsilon}^{\mathrm{unif}}$ (algebraic entries in a number field $K$, algebraic $\varepsilon \in [0,1]$), plus Theorem 2 structural separations from $\varepsilon = 0$ (non-transitivity & no dimension-only cutoff for all $\varepsilon \in (0, 1)$). Pointwise strict `< ε` explicitly disclaimed (exact boundary hitting / orbit problem).

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `main.tex` & `PROOF.md` without reading `verify.py`; strictly zero float / pure `int`, `Fraction`, and exact `sympy`).
- Command: `.venv/bin/python -B -W error -u targets/qlms-0909.1428-1qfac-eps-equivalence/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1: exact left-multiplied SCC telescoping identities ($W(e) = A_v (\gamma_v^{-1} g_e) A_u^{-1}$, 6-edge path telescoping, reverse coset $A_v k B_u$) over exact Gaussian-rational unitaries in $U(2)$ on a 4-state SCC with chord and self-loop.
  - Step 2: realification $\iota : \mathbb{C}^{2\times 2} \hookrightarrow \mathbb{R}^{4\times 4}$ (homomorphism, $\iota(M^\dagger)=\iota(M)^T$, orthogonality, $J_4$-commutation, probability preservation) + restriction of scalars & Vandermonde block diagonalization $P \rho(M) = \mathrm{diag}(\sigma_1(M), \sigma_2(M), \sigma_3(M)) P$ over $L = \mathbb{Q}(\sqrt[3]{2})$ ($D = 3$, $\det V \neq 0$).
  - Theorem 2(1)–(2): non-transitivity for 5 rational $\varepsilon \in (0, 1)$ + distinct-language $\varepsilon = 1/2$ example; exact rational $R_t \in SO(2, \mathbb{Q})$ cutoff counterexamples with explicit $L > M$ witnesses for $(M, \varepsilon) \in \{(1, 1/2), (2, 1/4), (3, 1/9), (5, 1/4)\}$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/qlms-0909.1428-1qfac-eps-equivalence/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Notes for Blind Auditor
- `PROOF.md` l. 68: explicitly note the basis ordering for $\rho(M)$ as a $D \times D$ grid of $2d \times 2d$ blocks ($\mathbb{C}^D \otimes \mathbb{C}^{2d}$) to match $P = V \otimes I_{2d}$.
- `PROOF.md` ll. 87–90: rewriting `A => B` as `not A or B` turns `forall Y (exists Z (...) => B)` into `exists (alg consts) forall (Y, Z) (...)`, i.e. 2 quantifier blocks (even stronger than "at most 3").
- `PROOF.md` l. 106: for $t = 3$, $\cos\theta_3 = 4/5$ (closed endpoint $[4/5, 1)$), while the choice $t = \lceil 2M/\sqrt{\varepsilon}\rceil + 3 \ge 6$ on l. 98 gives strictly $\cos\theta_t \in (4/5, 1)$.
- Also check `TARGET.md` header / `PROOF.md` line 17: double-check the exact encoding of `K` (if input numbers are given as a common number field $K = \mathbb{Q}(\beta)$, then $D \le 2[K:\mathbb{Q}]$ is linear in input size; if given individually, $D \le \prod d_i$ is 1-exponential, still elementary time).
