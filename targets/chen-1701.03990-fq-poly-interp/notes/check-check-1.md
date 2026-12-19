# Independent Check Report (`check-1`): `targets/chen-1701.03990-fq-poly-interp/`

**Verdict: `PASS`** (primary-source fidelity verified, AH95 char-`p` validity verified against two independent primary/survey sources, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#137) and Gate 2 `PASS` (#139, `notes/novelty-gate2.md`) — cleared for blind audit.

---

## 1. Primary-Source & Characteristic-`p` Verification

1. **Chen, Childs, & Hung (`arXiv:1701.03990v2`, `main.tex`; *Proc. R. Soc. A* 474(2209):20170480, 2018):**
   - `k_{\mathbb{C}}(n, d)` definition (`L123–128`): verbatim match (`n+1` for `d=2, n>=2`; `ceil(J/(n+1))+1` for `(4,3),(2,4),(3,4),(4,4)`; `ceil(J/(n+1))` otherwise).
   - `Z_k(x, y)_j = \sum_{i=1}^k y_i x_i^j` (`L249–250`), §4 optimality (`Lemmas 4.1–4.2`, max success prob `|R_k|/q^J`), Abstract `L88`, §5 `L818` & `L820`: verbatim match, zero quantifier drift. Note `PROOF.md` L30 explicitly disclaims the stronger speculative `k_{F_q} <= k_R`.

2. **Alexander–Hirschowitz Characteristic-`p` Validity (`PROOF.md` L63):**
   - Verified directly against **Couveignes (Nov 9, 2026)** (`interpolation.pdf`, Theorem 6.1, Remark 6.3, and Table 1): double-point Hermite interpolation of order 2 (`E(x) = DZ_{k_0}(x, 1)^T`) holds over **every field** (all characteristics `p >= 0`) with the exact same five exception families (citing Hirschowitz *Manuscripta Math.* 50 (1985) §1.5 and Alexander–Hirschowitz *Invent. Math.* 107 (1992) Thm 0.1). Only the *Waring rank / Terracini* equivalence breaks in char `p <= d`, and `PROOF.md` does NOT use Terracini's lemma or Waring rank!
   - Also verified in **Brambilla–Ottaviani (`arXiv:math/0701409`, `ahjpaa.tex` L115–120)**: confirms `[AH1]` states the Hermite interpolation theorem over any infinite field (no char-0 restriction).
   - **Minor non-blocking citation notes:** In the arXiv `.tex` of `math/0701409`, the char-`p` remark (`L115–120`) is unnumbered prose (confirm journal numbering if quoting "Remark 1.1"). Also, AH95 states points in `\mathbb{P}^n_{\mathbb{K}}`, and dehomogenizing on the dense open affine chart `(\mathbb{A}^n)^{k_0} \subset (\mathbb{P}^n)^{k_0}` preserves `f \in \mathfrak{m}_{P_i}^2` identically.

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `arXiv:1701.03990v2` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, exact integer/`GF(p^r)` arithmetic only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Runs (`-B -W error -u`, exit `0`):
- **Lemma 1 full rank `J` across `20` `(n, d)` pairs × `5` characteristics (`GF(2^8), GF(3^4), GF(5^2), GF(7^2), GF(101)`):** includes ALL 4 AH exceptions `(4,3),(2,4),(3,4),(4,4)`, `d = 2, 4, 6` in char `2`, `d = 3, 6` in char `3`, and `d = 5` in char `5`. Exact transpose identity `E(x) = DZ_{k_0}(x, 1)^T` and exact degree sum `\sum |j| = \frac{nd}{n+1} J <= d J` verified on every case -> **PASS**.
- **AH95 exceptions deficient in chars `2, 3, 5`:** `(4,3,7), (2,4,5), (3,4,9), (4,4,14), (2,2,2), (3,2,3)` remain strictly deficient while `k_0` achieves full rank `J` -> **PASS**.
- **Direct `d = 2` explicit proof (`P_0 = 0, P_r = e_r`):** verified over `GF(2), GF(3), GF(5)` for `n = 1..8` -> **PASS**.
- **Lemma 3 Step 3.1 (Multivariate Hensel lifting mod `eps^10`):** verified in chars `2, 3, 5` (including degenerate excess-dim fiber `F_1 = t_1^2 - t_1, F_2 = t_1 t_2` alongside smooth isolated root `(1, 0)`) -> **PASS**.
- **Lemma 2+3 exhaustive fiber checks:** `(n=1, d=2)` over `GF(4), GF(3), GF(5)` (using valid col `(x_1, y_1, y_2)` specialization in char `2`) -> **PASS**.
- **Theorem 1 exact `R_{k_0}, R_{2k_0}`:** `(1, 2)` over `GF(2,3,4,5,7,8,9)` and `(1, 3)` over `GF(2,3,4,5)` (`q > d` gives exact 100% `R_{2k_0} = F_q^J`; Part (1) & Lemma 4 checked unconditionally) -> **PASS**.
- **Theorem 1(2) integer threshold inequality:** verified exact for `n = 1..4, d = 1..4` -> **PASS**.
- **Lemma 4 adversarial cone-pigeonhole:** `75` non-`Z_k` cones across `GF(2), GF(3), GF(4), GF(5)` -> **PASS**.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** Lemma 1 (`\ker E(x) = V_{n,d}(x)` via division-free shifted Taylor expansion + AH95 + Leibniz degree bound), Lemma 2 (complete Schwartz–Zippel induction + averaging + commutation of specialization and differentiation), Lemma 3 (Step 3.1 binomial expansion `2N+2 >= N+2`, Step 3.2 Gröbner-free total-degree-decreasing reduction modulo `\widetilde{G}_j` over `\Omega = \mathbb{F}_q((\varepsilon))`, Step 3.3 Lagrange interpolation surjectivity of `\mathrm{ev}`), Lemma 4 (char-free affine-line cone pigeonhole), and Theorem 1 (double counting + Part (2) algebra) are completely rigorous with zero logical gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/chen-1701.03990-fq-poly-interp/verify.py` -> **exit `0`, `PASS`** (all 4 suites OK, including exact `R_{k_0}, R_{2k_0}` on `(1,4)` over `GF(5)` and `(2,2)` over `GF(4), GF(3)`).
