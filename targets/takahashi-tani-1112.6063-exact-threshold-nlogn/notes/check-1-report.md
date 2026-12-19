# Independent Verification Report (`check-1`) — `takahashi-tani-1112.6063-exact-threshold-nlogn`

**Verdict: `PASS` (exact statement & model match, `CHARTER.md` L15 compliant, all lemmas & end-to-end constructions independently verified with zero floating point)**

- **Checker:** `check-1`
- **Time (UTC):** `2026-12-19T18:41Z`
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1112.6063/ccc1307-quant.tex` (`arXiv:1112.6063v2`, §2.1 L290–370, §6 "Open Problems" L942–965, Appendix A.6 L1480–1510)
- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_tt11.py` (strictly zero floating point: `int`, `fractions.Fraction`, `sympy` exact algebraic/cyclotomic expressions; written from `ccc1307-quant.tex` and `PROOF.md` without reading `verify.py`) + exact $\mathbb{Z}[\zeta_p]$ check for Step 2.
- **Author's `verify.py` output:** `.venv/bin/python targets/takahashi-tani-1112.6063-exact-threshold-nlogn/verify.py` → exit `0`, `PASS` (`44.577s`, exact `CyclotomicField(240)`).

---

## 1. Statement & Model Fidelity Check (`CHARTER.md` L15)

- **Verbatim match:**
  - `TARGET.md` L27 / `PROOF.md` L9 matches `ccc1307-quant.tex` L952–953 word-for-word: *"Does there exist an $O(1)$-depth $O(n\log n)$-size exact quantum circuit for $\mathrm{TH}_n^t$ for any $1 \leq t \leq n$?"*
  - Circuit model (`PROOF.md` §1.2) matches `ccc1307-quant.tex` §2.1 (L294–361): elementary gates are arbitrary $U(2)$, $\mathrm{CNOT}$, and unbounded fan-out $\mathrm{FO}_k$; size = sum of affected qubit counts; depth = parallel layer count; no bounded-distinct-gate restriction in the exact setting (L354–359), and TT11 itself uses non-dyadic $U(2)$ rotations in Appendix A.6 (L1486–1493).
  - Note: `ccc1307-quant.tex` §"Open Problems" is L942 (verified Section 6); `PROOF.md` §6 cleanly discloses that our construction uses non-dyadic $R_y(2\alpha_p)$ and $Z(\pm 2\pi a/p)$ gates rather than only $\{H, Z(\pm\pi/2^k)\}$.
  - Caveat (also noted in `notes/novelty-gate2-watch-2.md`): paywalled *Comput. Complex.* 25(4):849–881 (2016) PDF could not be inspected word-for-word against `1112.6063v2`.
- **L15 compliance:** Complete affirmative resolution for ALL $n \ge 1$ and ALL $1 \le t \le n$ (for both $\mathrm{TH}_n^t$ and $\mathrm{CO}_n$, measurement-free, clean ancillas, exact $+1$ phase, logspace-uniform, explicit absolute depth bounds $D_{\mathrm{CO}} \le 4641$, $D_{\mathrm{TH}} \le 4728$).

---

## 2. Independent Zero-Float Verification Results

`check1_tt11.py` (sections `[1]`–`[5]` passed in `task-157`, plus `[6]`–`[7]` passed using exact `sympy.Poly` mod $\Phi_p$ since `sp.simplify` alone did not reduce the raw geometric sum $\sum_{j=0}^{p-1} e^{2\pi i j d/p}$):

1. **Lemma 2.2 (`CP`, `PA_k`, `PhasePrep`):**
   - Symbolic `CP(theta)`: exact depth `4`, size `7`, all 4 basis states exact.
   - `PA_k` (`k=1..4`): exact depth `1` (size `2`) for `k=1`, depth `3` (size `3(k+1)`) for `k>=2`, all $2^{k+1}$ states exact.
   - `PhasePrep(d, R)` for `(2,2)` and `(3,2)` with distinct angles `(pi/2, pi/3)`: depth `<= 7`, size `<= 11Rd + R`, all basis states exact, clean ancillas.
2. **Lemma 2.3 (clean `OR_d`, `NOR_d`, `AND_d`):**
   - `OR_1`: depth `1 <= 37`, size `2 <= 84`, all basis + superposition clean.
   - `OR_2`: depth `37 <= 37`, size `182 <= 226`, all basis + superposition clean.
   - `OR_3`: depth `37 <= 37`, size `226 <= 338`, all basis + superposition clean.
   - Exact algebraic size bound verified for all `d = 2..1000`.
3. **Lemma 2.4 (`LT_{c, C}`, `S_good`):**
   - `S_good` gate-level verified for `(c, p) in {(1,1), (1,2), (2,1), (2,2), (2,3), (2,4), (3,5)}`: all depths `<= 80 <= 85`, all $2^{c+1}$ basis states exact, clean ancillas.
   - `LT_{c, C}` algebraic size bound `60 c^2 m_c + 114 c^2 + 9c + 3` verified for all `c = 1..200`.
4. **Lemma 2.5 (coherent `CO_B`):**
   - Gate-level `CO_2`: depth `96 <= 109`, size `946`, all 4 basis states + uniform superposition exact, clean ancillas, zero entanglement.
   - Exact algebraic size bound `<= 44 B^2 + 120 B m ceil(log_2(m+1)) + 228 B m + 40 B + 4` verified for all `B = 2..1000`.
5. **Lemma 3.1 (Chebyshev) & Lemma 3.2 (1-step Grover `U_p`):**
   - Exact integer checks: `401 * 400^20 < 2^189 < 2^200`, `(163/60)^6 > 401`, $\prod_{p \le 2k} p > 2^k$ for all `k = 200..400`.
   - Gate-level `U_2`: depth `77 <= 164`, size `373`, exact `|+_2, 0>`, clean ancillas.
   - Gate-level `U_3`: depth `156 <= 164`, size `1325`, exact `|+_3, 0>`, clean ancillas.
   - Algebraic 1-step Grover `U_p` verified for `p = 5, 7, 11, 13` (exact `|+_p, 0>`).
6. **Step 2 CRT residue orthogonality (exact $\mathbb{Z}[\zeta_p]$):**
   - Verified over $\mathbb{Z}[t]/(\sum_{k=0}^{p-1} t^k)$ for `p = 2, 3, 5, 7`, all `s = 0..p-1`, all 8 weighted basis inputs (`e_q = 0, 1, 2`): exact sum `p` if `w == s (mod p)`, `0` otherwise.
7. **Lemmas 4.1, 4.2, end-to-end CRT & depth constants:**
   - `two_num_cla_classical` exhaustive for `w = 1..4` (all `A, B`).
   - `block_cla_classical` verified for `(w, k) in {(1,1),(2,2),(3,3),(4,4),(5,5),(7,6)}`.
   - End-to-end `Step 1 -> 1.5 -> 2 -> 3a -> 3b -> 3c -> 3d` verified for `n in {64, 65, 100, 127, 128, 255, 256, 513, 1024, 4096}` (multiple weights `0..n`), including `(T+1)s >= W_S` and `L M_CRT <= 2^{W_S}`.
   - All depth totals verified: `241, 903, 706, 1012, 379, 2320, 4641, 4728`.

---

## 3. Minor Non-Fatal Notes (for auditor/author awareness)

1. `PROOF.md` L224 writes `k(2^s - 1) < (2^s - 1)^2 < 2^{2s} - 1`; at `k = 3, s = 2`, equality holds on the first step (`3 * 3 = 9 = (2^2 - 1)^2 < 15`), so `<` should be `\le` (does not affect the bound `< 2^{2s} - 1`).
2. `PROOF.md` §1.2/§6: non-dyadic $U(2)$ rotations ($R_y(2\alpha_p), Z(\pm 2\pi a/p)$) are permitted by TT11 §2.1 (`ccc1307-quant.tex` L294–296, L354–359) and used in TT11 App. A.6, though TT11's own $\mathrm{OR}_n/\mathrm{TH}_n^t$ circuits used only $\{H, Z(\pm\pi/2^k)\}$. Auditor should independently confirm this model reading.
