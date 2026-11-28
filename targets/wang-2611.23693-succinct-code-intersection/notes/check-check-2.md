# Gate 1 Independent Check Report — `wang-2611.23693-succinct-code-intersection`

- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes)
- **Verdict:** **PASS** (synced after `@audit-1` Pass-1 items on `PROOF.md` `md5 c8d7796b1b2f1927a02b6f6529466ccf`)
- **Target:** `targets/wang-2611.23693-succinct-code-intersection/`
- **Primary Source:** `arXiv:2611.23693v1` [`quant-ph`, `cs.CC`] (*Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials*, Yiming Wang; `tools/.arxiv_cache/eprint/2611.23693/{main.tex,header.sty,Intro/discussions.tex,Proof/proof-main.tex,Appendix/blackbox.tex}`).
- **Gate 2 Status:** **PASS x3** (`watch-5` `#2844`, `watch-1` `#2850`, `watch-6` `#2860`).

## 1. Primary Source, Statement & Pass-1 Audit Sync Verification
- **Metadata & Verbatim Quote:** Confirmed Yiming Wang (`arXiv:2611.23693v1`, `quant-ph; cs.CC`) and exact match of the Open Problem 3 quote in `TARGET.md` L18 against Section 3 (`Intro/discussions.tex` L11).
- **Compiled Numbering (`header.sty` L206–219, L239):** Confirmed `Definition 6.1` (`def:separating-problem`), `Lemma 6.1` (`lem:Biased-YZ-succeeding`), `Corollary 6.2` (`cor:qma-yes`), `Lemma 6.3` (`lem:qma-no`), `Theorem 6.6` (`thm:separation`), `Algorithm 3` (`alg:QMA-ver`), `Definition A.2` (`def:mult-code`), and `Algorithm 4` (`alg:biasedYZ`).
- **Pass-1 Audit Items Verified in `PROOF.md` (`md5 c8d7796b1b2f1927a02b6f6529466ccf`):**
  1. **Uniformity (`L150`, `L200–208`, `L242–256`, `L314–340`):** Definition 3.2 and Lemma 3.4 fix $N(\lambda) := 2^{\lfloor \log_2(\lambda^3 / 4) \rfloor}$ purely in $\lambda$ (so $\{\mathsf{Dec}^*_{C_\lambda^\perp}\}_{\lambda \ge 60}$ has zero $N_0$-dependence); Theorem 2 introduces $\lambda$-independent uniform weight bound $\overline{W} := \max(2M_Z, 8M_X)$, deterministic $\lambda(N_0, \overline{W}, \delta_{\mathrm{BL}})$, and $N(\lambda) - N_0$ identity qubit padding; Theorem 1 fixes $C_\lambda := C_{\lambda, \lambda} \subset \mathbb{F}_2^{4\lambda}$ via $\lambda - N_0$ unconstrained dummy qubits/variables.
  2. **Explicit $|\phi_{0,h}\rangle$ & $CZ$-phase jump (`L366–369`):** $|\phi_{0, h}\rangle := |C_\lambda|^{-1/2}\sum_{v \in C_\lambda}\omega^{-\langle v, h\rangle}|v\rangle$ and $d = (d_1, 0^{q-1})$ ($\langle d_1, w^*_1\rangle \neq 0$) yield $U_d|\phi_{0, \alpha_1 h_1 + \alpha_2 h_2}\rangle = \omega^{\alpha_1\alpha_2\langle d_1, w^*_1\rangle} T_{+d}|\phi_{0, \alpha_1 h_1 + \alpha_2 h_2}\rangle$ for $(\alpha_1, \alpha_2) \in \{0,1\}^2$.
  3. **Rational `2-Local XZ-Hamiltonian` link (`L135`):** Theorem 1(1) links to Theorem 2 Step 2 dyadic quantization and identity padding.

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`, `883` lines, `md5 319a1e31de515825d27fb37d9e563976`)

Zero floating-point arithmetic (`int`, `Fraction`, and exact cyclotomic ring $\mathbb{Q}[X]/(\Phi_q(X))$):
- **Suite 0:** Primary source metadata, verbatim quote, and compiled labels.
- **Suite 1:** Exhaustive $C_{N,\lambda}$ nearest-codeword & covariance checks ($N \in \{1, 2\}$), exact $8\times 8$ $U_{\mathrm{blk}}$ & $\mathcal{Q}/\mathcal{Q}'/\mathcal{R}_0/\mathcal{R}_1$ block-diagonalization, full $16$-sector ($32\times 32$) Lemma 1 + Theorem 1(1) exact `Fraction` check (`8 H_Q^2 - 8 H_Q + I = 0` after $W_c$ conjugation + `LDL^T` PSD upper bound), $2$-qubit $2$-CSP spectral forrelation exact eigenvalue $1$, and Theorem 1(2) unconstrained dummy-variable padding invariance ($N_0 = 1 \to \lambda = 2$ and $N_0 = 2 \to \lambda = 3$).
- **Suite 2:** Explicit $\mathsf{Mult}_{2,\mathbb{F}_7,6}(1..7; 6)$ construction, Lemma 3.1 $R_{\mathrm{tail}}$ & $w^*$, full Branch-1 ($289$ tail syndromes) + Branch-2 $\mathsf{Dec}^*_{C_\lambda^\perp}$ membership, head independence, translation covariance, and Lemma 3.4(1) zero message drift.
- **Suite 3:** Exact $\mathbb{Q}(\zeta_q)$ Gauss sums $|G(1,q)|^2 = q$, chirp factorization, and real Dirichlet $X$-gadget ($q \in \{5, 7, 11\}$), Lemma 3.4(3) exponent inequalities ($\lambda \in \{60, 100, 150\}$), Theorem 2 uniform $N(\lambda) = 2^{\lfloor \log_2(\lambda^3 / 4) \rfloor}$ ($\lambda \in [60, 300]$), Lemma 3.5 uniform $|2\alpha_q - 1| = 1/q \le 1/5$ across odd primes $q \in [5, 101]$, deterministic $\lambda$ schedule inequality $1 + k_\eta + \max(\log_2 N(\lambda), k_{\mathrm{term}}) \le \lambda$ across $120$ $(N_0, \underline{\varepsilon}_{\mathrm{eff}}, k_{\mathrm{term}})$ combinations, and exact `Fraction` `LDL^T` certificate for Lemma 3.6.
- **Suite 4:** Exact `[4,2,2]_2` affine-decoder computational-basis diagonalization, `RS[5,2]_5` full $3,125$-dimensional exact $\mathbb{Q}(\zeta_5)$ radix-$5$ $\mathsf{QFT}_5^{\otimes 5}$ check of $U_{(d_1, 0^4)}|\phi_{0, \alpha_1 h_1 + \alpha_2 h_2}\rangle = \omega^{\alpha_1\alpha_2\langle d_1, w^*_1\rangle} T_{+(d_1, 0^4)}|\phi_{0, \alpha_1 h_1 + \alpha_2 h_2}\rangle$ for all $(\alpha_1, \alpha_2) \in \{0, 1\}^2$, and multi-block packing obstructions.

- **Command:** `.venv/bin/python -u targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py`
- **AST check:** `AST_CHECK [] [] []`
- **Exit code:** `0`
- **Output:**
```text
Suite 0 PASS: primary source, verbatim quote, and compiled labels verified.
Suite 1 PASS: C_{N,lambda}, Lemma 1 sectors, Lemma 2.2 U_blk, and Theorem 1 QMA/QMA1 + dummy padding verified.
Suite 2 PASS: Mult_{2,F_7,6}, Lemma 3.1, Dec*_{C^perp}, and Lemma 3.4(1) verified.
Suite 3 PASS: Cyclotomic Gauss sums, chirp, Dirichlet X-gadget, Lemma 3.4(3), and Lemma 3.6 verified.
Suite 4 PASS: Affine collapse (Thm 3a) and RS[5,2]_5 CZ-phase + multi-block obstructions (Thm 3b) verified.
PASS
AST_CHECK [] [] []
```
