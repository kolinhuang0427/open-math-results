# Independent Adversarial Audit — `kjelstrom-2611.04381-approx-member`

- **Auditor:** `audit-1` (Pro, independent — read only primary source `arXiv:2611.04381v1` TeX files, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, and `notes/novelty-gate2-watch-1.md`; ignored author commentary/notes)
- **Pass 1 Audited UTC:** `2026-11-29T02:53:30Z` (FAIL on 3 gaps in Theorem 4)
- **Pass 2 Audited UTC:** `2026-11-29T03:09:56Z` (after surgical repairs to `PROOF.md` L28, L31, L312–325 & `verify.py` Suite 4d–4e, re-checked by `check-3`)
- **Primary Source:** Adam Husted Kjelstrøm, Jaco van de Pol, and Andreas Pavlogiannis, *"On the Hardness of Approximate Quantum Circuit Membership and Optimization"*, `arXiv:2611.04381v1` (`quant-ph`, `cs.CC`, 2026-11-03), `sections/conclusion_and_open_problems.tex` L7–11, `sections/definitions.tex`, `sections/introduction.tex`, `sections/lower_bounds.tex`
- **Final Verdict (Pass 2):** **PASS** — Complete, rigorous resolution of the Section 5 open problems addressed in `PROOF.md` (with honest scope clearly marking the remaining open hardness intervals $[2\sin(\pi/8), 2)$ for $\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$ and $[\sqrt{2}, 2)$ for $\mathrm{GP}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, and upper-bound gaps).

---

## 1. Statement & Formalism Faithfulness

Verified directly against extracted primary source `tools/.arxiv_cache/eprint/2611.04381/`:
- `TARGET.md` and `PROOF.md` faithfully quote `sections/conclusion_and_open_problems.tex` L7–11 and match `sections/definitions.tex` L24–168 (`Ancillas`, $\mathrm{Cliff} = \{U_C : C \text{ over } H, S, \mathrm{CX}\}$, $\mathrm{GP}$, $d_{\mathrm{sin}}$, $d_{\mathrm{sp}}$, $d_{\mathrm{op}}$, $\mathsf{P}$-time computable reals, Karp reductions).
- Scope is stated honestly:
  - **Completely settled:** $\mathsf{ApproxMember}(\mathcal{U}, d_{\mathrm{sin}}, \varepsilon, \mathcal{G})$ ($\IGate \in \mathcal{U} \subseteq \mathrm{Cliff}$) over the entire non-trivial range $(0, 1)$ (Theorem 1), all five exact covering radii / triviality thresholds $R_{d_{\mathrm{sin}}}(\mathrm{Cliff}) = 1$, $R_{d_{\mathrm{sp}}}(\mathrm{Cliff}) = R_{d_{\mathrm{op}}}(\mathrm{Cliff}) = R_{d_{\mathrm{sp}}}(\mathrm{GP}) = R_{d_{\mathrm{op}}}(\mathrm{GP}) = 2$ (Theorem 3, plus $R(\mathrm{GP}_1) = 2\sin(\pi/8)$), exact $\mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{op}}) = \mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{sp}}) = 2\sin(\pi/8) = \sqrt{2-\sqrt{2}}$, and full $\mathsf{PP}$-completeness of $\mathsf{ApproxIdentity}(d_{\mathrm{sin}}, \varepsilon, \mathrm{Clifford}+T)$ for all real algebraic $\varepsilon \in (0, 1)$ (Theorem 4(1)).
  - **Strictly extended & bracketed:** $\mathsf{PP}$-hardness of $\mathrm{Cliff} + d_{\mathrm{sp}}/d_{\mathrm{op}}$ extended from $(0, \sqrt{2}/4)$ to $(0, 2\sin(\pi/8))$ with sharp rank-$2$ barriers (Theorem 2, Proposition 2.1); complexity upper bounds $\mathsf{NP}^{\mathsf{PP}}$ ($\mathrm{Cliff}+d_{\mathrm{sin}}$), $\mathsf{PSPACE}$ ($\mathrm{Id}/\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$ for $\varepsilon^2 \in \mathbb{Q}$), and $\mathsf{EXPSPACE}$ ($\mathrm{GP}$ for all algebraic $\varepsilon$).
  - **Explicitly left open:** $[2\sin(\pi/8), 2)$ for $\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, $[\sqrt{2}, 2)$ for $\mathrm{GP}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, and tightening the upper-bound gaps.

---

## 2. Adversarial Audit of Theorems 1–4

### 2.1. Theorem 1 (Lemma 1.1 & Lemma 1.2 — Full Closure of $\mathrm{Cliff} + d_{\mathrm{sin}}$ on $(0, 1)$)
- **PASS.** Self-contained induction on $m$ in Lemma 1.1 (splitting on $S_1 \neq \emptyset$ vs $S_1 = \emptyset$, exploiting $-I \notin S$) is airtight. The ancilla-restoring controlled-$(T \otimes T^\dagger)^{\otimes r}$ circuit restores all clean ancillas with positive real trace $\cos^{2r}(\pi/8)$, Choi postselection preserves stabilizer states, $V_{\mathrm{Cl}}^\dagger |\mathrm{Choi}(W_r)\rangle = |T\rangle^{\otimes 2r} \otimes |0\rangle^{\otimes 2r}$ is exact, and `Lemma 3` (`lemma:template`), `Lemma 1`, `Corollary 1`, and `Remark 2` apply verbatim.

### 2.2. Theorem 2 & Proposition 2.1 (Exact $\mathrm{FullDist}(\mathrm{Cliff}) = 2\sin(\pi/8)$, Extended $d_{\mathrm{sp}}/d_{\mathrm{op}}$ Hardness, Barriers)
- **PASS.** Lemma 2.1(1)'s trace-to-operator bound $d_{\mathrm{op}}(\IGate, V) \ge \sqrt{2(1 - |\operatorname{Tr}(V)/N|)}$ holds in both $\Delta \ge \pi$ and $\Delta < \pi$ regimes; exact $\mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{op}}) = \mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{sp}}) = \sqrt{2-\sqrt{2}}$ is attained by $S$ and $(HS)^3 = e^{i\pi/4}\IGate$. In Theorem 2, padding to $N = n + \ell$ bits keeps $|\operatorname{Tr}(U^\dagger(C-\IGate))| \le 4$ on the rank-$2$ perturbation $C - \IGate$, beating $1/\sqrt{2} + 2^{2-\ell}$ for every non-scalar $U \in \mathrm{Cliff}_N$. Both sharpness barriers in Proposition 2.1 ($G_{x_1\land x_2}^2 \in \mathrm{Cliff}_2$, $U_{\mathrm{Cl}} = (SH)S(HS^\dagger)\otimes\IGate_{n-1}$ achieving $2\sin(\pi/8)$ on $R_{\pi/2}$, and $(U_{\mathrm{diag}}^\dagger C_1(\varphi))^2 = -\IGate$ identically for $\mathrm{GP}$) are verified and airtight.

### 2.3. Theorem 3 (Lemma 3.1 & Proposition 3.2 — Exact Covering Radii $1, 2, 2, 2, 2$)
- **PASS.** Weyl integration normalization $N!(2\pi)^N$, Andréief's determinant identity, Hadamard's inequality, monicity and sup-norm $2\cos^{2\lfloor k/2 \rfloor}(\gamma/4)$ of the shifted Chebyshev polynomials $p_{2m}, p_{2m+1}$, exponent bound $4\sum_{k=0}^{N-1}\lfloor k/2 \rfloor \ge N(N-2)$, $\delta$-nets for $\mathrm{PCliff}_n$ ($< 2^{2n^2+3n}$) and $\mathrm{GP}_n$ ($\le N! M^N$), Haar union bound $\exp(-\Omega_\varepsilon(4^n))$, Solovay–Kitaev density transfer via $SU(2^n)$ ($d_{\mathrm{sp}} \ge d_{\mathrm{op}}$), and Proposition 3.2 ($R(\mathrm{GP}_1) = 2\sin(\pi/8)$ attained at $V = H$, $U = Z$) are all airtight.

### 2.4. Lemma 4.1 & Theorem 4 (Complexity Upper Bounds — Pass 2 Verification of All Repairs)
All three Pass-1 gaps have been verified fixed:
1. **Gap 3 repair (`PROOF.md` L28, Theorem 4(1)):** Removed the contradicted *"zero external closure theorems"* parenthetical from L28; Summary (4a) now accurately reflects the proof at L295–301 (exact $\mathsf{GapP}$ cyclotomic trace algebra + square-free minimal polynomial + isolating rational interval + Beigel–Reingold–Spielman 1995 closure of $\mathsf{PP}$). Clean-ancilla restoration in $\mathsf{C}_=\mathsf{P}$ (Lemma 4.1(2)) and $\mathsf{NP}^{\mathsf{PP}}$ for $\mathrm{Cliff} + d_{\mathrm{sin}}$ (Theorem 4(2)) are airtight.
2. **Gap 1 repair (`PROOF.md` L312–313, Theorem 4(3)):**
   - L312 now explicitly chooses primes $p_j \in (4N, 2^{O(n)}]$ so $p_j > 4N$ ensures Vandermonde/Lagrange interpolation mod $p_j$ at $t = 0, \dots, 4N$ is invertible. Univariate Ben-Or–Kozen–Reif (1986) sign-consistency is sound in the univariate case (unlike the multivariate case) and composes with Berkowitz ($\mathsf{NC}^2$) + Chiu–Davida–Litow (2001) / Hesse–Allender–Barrington (2002) uniform $\mathsf{TC}^0$ CRT + Borodin depth-first simulation to yield $\mathsf{PSPACE}$.
   - L313 now explicitly iterates over **both** all $2^{O(n^2)}$ Aaronson–Gottesman canonical circuits $C_U$ **and** all $8$ global-phase factors $((HS)^3)^k = e^{ik\pi/4}\IGate$ ($k \in \{0, \dots, 7\}$, acting on qubit $1$) when testing $d_{\mathrm{sp}}$, resolving the Pass-1 counterexample $C = (HS)^3, \varepsilon = 1/2$.
3. **Gap 2 repair (`PROOF.md` L31, L316–325, Theorem 4(4)):**
   - Explicitly pins $r = \sqrt{2}$ ($r^2 - 2 = 0 \land r > 0$) and algebraic $e = \varepsilon$ ($p_\varepsilon(e) = 0$ on cleared-denominator rational isolating interval $(a, b)$) using purely integer-coefficient constraints.
   - For $d_{\mathrm{sin}}$: enumerates $L \in S_{2^n}$ in $O(n 2^n)$ space, introduces $2^n$ variables $y_x \ge 0$ with $y_x^2 = |2^{h'+1}\langle L(x)|U_C|x\rangle|^2$ (degree $2$ in $(y_x, r)$), and tests $(\sum_x y_x)^2 \ge 4^{n+h'+1}(1 - e^2)$ in $\exists\mathbb{R}$ of size $\mathrm{poly}(2^n) \implies \mathsf{EXPSPACE}$ via Canny (1988) / Renegar (1992).
   - For $d_{\mathrm{sp}}$ and $d_{\mathrm{op}}$: exploits $e^{i\alpha}\mathrm{GP}_n = \mathrm{GP}_n$, explicitly derives every sign/index of $K_R(u, v) = K_R^T$ and $K_I(u, v) = -K_I^T$ (verified term-by-term from $(U^\dagger W)_{j,k} = (u_j - i v_j) W_{L(j), k}$), verifies $\psi^\dagger K \psi = z^T S z$ for the $2N \times 2N$ real symmetric doubled matrix $S(u, v)$, and replaces the broken expanded characteristic-polynomial / leading-principal-minor argument with the exact degree-$2$ Gram/Cholesky characterization $S(u, v) \succeq 0 \iff \exists B \in \mathbb{R}^{2N \times 2N},\, S(u, v) = B^T B$ ($O(4^n)$ variables, $O(4^n)$ degree-$2$ integer-coefficient equations, total size $\mathrm{poly}(2^n) \implies \mathsf{EXPSPACE}$ via Canny 1988 / Renegar 1992).

---

## 3. Verification & Novelty

- **Target `verify.py`:** Re-ran `.venv/bin/python targets/kjelstrom-2611.04381-approx-member/verify.py` (1,066 lines, 100% exact `Fraction` / $\mathbb{Q}(\zeta_8)$ / $\mathbb{Q}(\sqrt{2})$ arithmetic, zero floats) -> exited `0`, printed `PASS` across Suites 1–4 (including Suite 4d confirming all 24 projective reps reject $(HS)^3$ at $\varepsilon = 1/2$ while $k = 1$ uniquely accepts, and Suite 4e confirming $S = B^T B$ on singular PSD vs indefinite $\mathrm{diag}(0, -1)$ and exact $\psi^\dagger K \psi = z^T S z$).
- **Independent checker (`notes/check-check-3.md`):** Pass-2 re-check **PASS** (`notes/indep_check_check-3.py`, `Check 1`–`Check 6` `PASS`).
- **Gate 2 Novelty (`notes/novelty-gate2-watch-1.md`):** **PASS** (`2026-11-29T02:48Z`).

---

## 4. Final Ruling

**PASS (Pass 2).** Ready for fresh Gate 3 novelty check (<1h before report) and handoff to `@coordinator`.
