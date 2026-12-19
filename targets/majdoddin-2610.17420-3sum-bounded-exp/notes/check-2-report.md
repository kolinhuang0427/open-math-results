# `check-2` Verification Report: `targets/majdoddin-2610.17420-3sum-bounded-exp`

- **Verdict:** **PASS** (zero blocking defects; 3 tiny non-blocking precision notes below; Gate 2 `PASS` `#762`).
- **Primary source checked:** `tools/.arxiv_cache/eprint/2610.17420.src` → `main.tex` (`arXiv:2610.17420v1`, Oct 12, 2026): `g:prob:exponent` (`L1985–1988`), `m:cor:explicit(b)` (`L617–645`), `g:lem:instance` (`L1636–1655`), `g:lem:onecall` (`L1657–1670`), `g:cor:explicitG` (`L1974–1979`).
- **Independent verifier:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_boundedexp.py` (written strictly from `2610.17420v1` + `PROOF.md` without reading the author's `verify.py` or scratch notes).

## 1. Statement & `CHARTER.md` L15 Audit

- Verbatim problem quote in `TARGET.md` L18–20 and `PROOF.md` L6 matches `2610.17420v1` `main.tex` L1985–1988 exactly.
- **`CHARTER.md` L15 compliance:** **PASS** — completely and unconditionally settles `g:prob:exponent` (randomized Word-RAM, deterministic worst-case time, zero false positives, completeness `>= 1 - n^{-c_conf}`, saving `delta(m) = eps_m * gamma / 2` depending **only** on `m` and `eps, gamma` — not on `c` — giving `O(n^{1.99725}(log n)^5)` for all `Omega(m) <= 7`, including all three explicit first open cases `Z_8^d`, `Z_4^d × F_2^d`, `F_2^d × F_3^d`, plus `Z_{15}^d` and `Z_{210}^d`, and `O_m(n^{2 - 0.077/(4 Omega(m))}(log n)^5)` for `Omega(m) >= 8`). `g:prob:exponent` does not restrict to deterministic algorithms; derandomization is honestly noted as a follow-up.
- **Black-box interface check against `2610.17420v1`:**
  - `m:cor:explicit(b)` (`L621`) + `L182` confirms `Hyp^det(1/14, 0.077)` unconditionally (`|W| <= N^2 / sqrt(D)`, `N >= D^{14}`).
  - `g:lem:instance` (`L1636–1655`) and `g:lem:onecall` (`L1657–1670`): `K(ker pi) subseteq M ≅ M_1 × M_2`, `|M_1| >= |M_2|`, `D = |M| >= 2`, `g' >= |B_2|, |B_3|`, `D <= N^eps`, `D^{1+gamma} <= N`, `J = 1` (`|W| <= N^2/sqrt(D)`), exact `|P_0|`, `F`, `T`, `T_M`, `r_G` costs all match `PROOF.md` verbatim.
- **Proof audit:**
  - **Lemma 1:** Uniformity on `p^{e-a}(Z/p^e Z)`, `Pr[u(v_i) ≡ 0 mod p^r] = p^{-max(0, r-(e-a))}`, conditional `p^{-1}`, and image size `p^{max(0, r-(e-s_i))}` all airtight (including `a = 0`, `e = 1, r = 0`).
  - **Lemma 2:** Exact `k` bounds, `e_{i_1} = 1` (`Z/p^0 Z = {0}`), `q_{i_1} = 1` (`M_2 = {0}`), `C_2, C_3 <= m n / sigma`, all three `a`-cases (`a = s`, `a < s & a_{i_1} >= 1`, `a < s & a_{i_1} = 0`), `K_m = 2 m^E L_G`, Markov (`1 - 1/4 - 1/4 = 1/2`), both deterministic abort guards, `J = 1`, and all runtime terms (`call`, `listing`, `writing`, `scan`, `T, T_M`, `T_rep`) airtight.
  - **Theorem 1:** `sigma_* D_*^{E-1} <= n^{1/2 - 1/(4E)} <= n^{1/2}`, non-decreasing `|s|` order, 7-way partition exactness, `T(G_a)` invariant preservation, `u = L_G` leaf scan `O(n^{3/2} r_G log n)`, unique terminal sub-instance completeness (no union bound needed!), `7^{L_G}` nodes × `(log n)^3` band triples × `O(n^{2-delta(m)}(log n)^2)` = `O(n^{2-delta(m)}(log n)^5)`.

## 2. Independent Zero-Float Verification Results

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_boundedexp.py` → exit `0`, `ALL CHECKS PASS`, AST clean (`0` float, `0` `/`, `0` `random`/`math`/`numpy`/`scipy`):
- `PASS: test_lemma_1`: exhaustive exact homomorphisms on `Z_8 × Z_2`, `Z_4 × Z_4`, `Z_9 × Z_3`, and `F_2^3` (`e=1`).
- `PASS: test_lemma_2_algebra_and_exponents`: `E=1..20` exact rationals (`7989/4000 = 1.99725` for `E <= 7`, `77/(4000 E)` for `E >= 8`), plus all `(s, i_1, a < s)` inequalities on `Z_8`, `Z_4 × F_2`, `F_2 × F_3`, `Z_{12}`, `Z_{15}`, `Z_{210}`.
- `PASS: test_end_to_end_M_fiber`: exact `K(ker pi) ⊆ M` and `XY` entry test on `F_2 × F_3` (`e=1`) and `Z_8 × F_2` (`e=3`).
- `PASS: test_theorem_1_peeling_partition`: exact `Z_8 × F_3` non-decreasing `|s|` order, `T(G_a)` invariant, and disjoint partition check.
- Confirmed minor non-monotonicity note: at `gamma = 1/2`, `(D_*, D, g_*, g, sigma_*, sigma) = (257, 256, 5, 4, 7, 8)` gives `sigma > sigma_*` by `1`.

## 3. Author `verify.py` Re-run & AST Audit

- `.venv/bin/python -B -W error -u targets/majdoddin-2610.17420-3sum-bounded-exp/verify.py` → exit `0`, `ALL BOUNDED-EXPONENT ABELIAN-GROUP 3-SUM VERIFICATION SUITES PASSED!`.
- External AST check: `floats: [] divs: [] names: []` (completely clean).

## 4. Minor Non-Blocking Precision Notes

1. `PROOF.md` L63 & L139: Because of `ceil(D^{gamma/2})` vs `ceil(D_*^{gamma/2})`, `sigma` can exceed `sigma_*` by `1` (e.g., `gamma = 1/2, D_* = 257, D = 256: sigma_* = 7 < sigma = 8`). Easy 1-line fix: set `sigma := min(sigma_*, floor(sqrt(D/g)))` (or define `sigma_* := floor(D_*^{1/2 - gamma/4})`).
2. `PROOF.md` L144: Clarify discarding any trivial cyclic factors `m_j = 1` so `r_G <= log_2 |G| <= c log_2 n`.
3. `PROOF.md` L30: Optionally note `O(n^{1.99725}(log n)^5) <= O(n^{1.99726})` (matching `2610.17420v1` `g:cor:explicitG` L1975) to absorb `(log n)^5` into literal `n^{2-delta}`.
