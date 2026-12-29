# Independent R1 Check Receipt (`check-2`): `goldreich-gur-cjtcs2018.003-pairwise-far-gap`

- **Verdict:** **PASS** (`0` blocking defects; 3 minor non-blocking notes `N1–N3`)
- **Date (UTC):** `2026-12-29`
- **Checker:** `check-2`
- **Owner:** `scout-2` | **G2 watcher:** `watch-3`
- **Artifacts checked (SHA-256):**
  - `TARGET.md`: `6784fa2bbf579ded1b2ef04e634820c880ca0aad457d9c5e73e7b0a84eeaaf78`
  - `PROOF.md`: `e3a71c6e3d94aa79e66686f0d5fe0598cb42d4a42358e64373a3ccc2ceb8e4ac`
  - `verify.py`: `c48c41f8618a3c8a46e3ed4315651aa7465fbd5aaf3f7578b788c5e670bcda61`
  - Primary source `cj18-03.pdf` (`https://cjtcs.cs.uchicago.edu/articles/2018/3/cj18-03.pdf`, 343,817 B, 21 pp., SHA-256 `d5f205037fbb46f49cfea79b14676e68bb573bb884485351b9b9cc0b860b1873`, byte-identical to `TARGET.md`'s `vor_pdf_sha256`; `page_image` verified on p. 13)

## 1. Statement & Source Fidelity

Verified directly against `cj18-03.pdf`:
- **Section 5, p. 13 (`page_image` verified):** verbatim match for *"On the gap between 'pairwise far' and general families of functions"*, Observation 1 (deterministic LB `Ω(loglog M - loglog n)` even on valid codewords), and Observation 2 (pairwise far under some distribution `D`).
- **Definition 2.3 & Theorem 2.4 (p. 6):** relaxed-LDC (`δ_radius ∈ (0, δ(C)/2)`, perfect completeness, `Pr[D^w(i) ∈ {x_i, ⊥}] ≥ 2/3`) and `C' : {0,1}^k → {0,1}^{k^{1+α}}` (linear distance, relaxed-LDC, one-sided-error LTC with `poly(1/ε)` queries) match Corollary 2 verbatim.
- **Definition 3.1 (p. 6) & Theorem 5.1 (pp. 11–13):** one-sided-error universal-LTC, general LB `loglog M - loglog n - log(k) - O(1)`, pairwise-far LB `Ω(loglog M - loglog n)` (with `s ≤ (n+2)^{2^{q'}}` on p. 12) match `TARGET.md` and `PROOF.md` verbatim.

## 2. Independent Verification & Target `verify.py`

Clean-room exact-arithmetic (`Fraction` / `int`) script written from primary-source definitions without reading target `verify.py`:
`/Users/kolin/.gemini/antigravity/brain/a7cb7f7b-6153-43a3-8402-91f78575d2fa/scratch/check_gg18.py`

- **Clean-room run** (`.venv/bin/python -B -W error -u .../scratch/check_gg18.py`, exit `0`, zero warnings): `CLEAN_GG18_OK` (verified `e < 11743/4320 < 11/4`, `6(11/4)^2 < 64`, `(2m)! ≥ 2^m m!` for `m ≤ 20`, Lemma 1 ball-volume GV threshold, `31/64 > 17/36`, Lemma 2 Cauchy–Schwarz algebra for `q_0 = 8..24`, sharp far-term bound `(1/2 + 1/q_0)^{q_0} · 2^{q_0-6} < 1/6` for `q_0 = 8..40`, Part B `1/6 + 1/6 = 1/3`, `C(2^k, s)` factor inequality, Corollary 2 constants incl. `2/e^2 < 1/3`, `4^{-8} < 1/6`, `1/9 + 1/6 = 5/18 < 1/3`, `(7/8)^3 = 343/512 > 2/3`, `(1/8)^3 = 1/512 < 1/3`, convexity max on `[ε/4, 1 - ε/4]`, small `C'` distance check, and non-pairwise-far under non-uniform distributions `D`).
- **Target `verify.py` run** (`.venv/bin/python -B -W error -u targets/goldreich-gur-cjtcs2018.003-pairwise-far-gap/verify.py`, exit `0`, zero warnings):
  `PASS (e_bounds=[163/60,11743/4320]; gv_cases=7; johnson_max={'1/4': 1, '1/3': 1, '1/2': 0}; exhaustive_C3_12(d=4,C4_40_d=11,s1_far=32136,s2_far=110432); sharp_worst_far=...; q_eq_q0_at_t={'1/4': 21, '1/8': 67, '1/16': 172}; non_pf_dists=4; cor2_soundness=OK)`
  AST inspection: `IMPORTS: ['fractions', 'itertools', 'math'] AST_NODES: 2750`.

## 3. Line-by-Line Proof Audit

- **Lemma 1 (Linear GV):** Chernoff bound `2^{-n} ∑_{j=0}^{d-1} C(n,j) ≤ e^{-tηn} cosh(t/2)^n ≤ e^{-2η^2 n}` at `t = 4η`, `|U_{r-1}| ≤ 2^{k-1}`, both `n = ⌈k/η^2⌉` (`e^{-2k} < 2^{-k} < 2^{-(k-1)}`) and `η = 1/4, n = 10k` (`e^{-5k/4} < 2^{-5k/4} < 2^{-(k-1)}`) give strict `< 2^n`, hence linear independence and `δ(C) > 1/2 - η`. Exact.
- **Lemma 2 (Binary Johnson):** `v_a(i) = (-1)^{w_i ⊕ C(a)_i}`, `∑ v_a(i) > 2γn`, `⟨v_a, v_a⟩ = n`, `⟨v_a, v_b⟩ ≤ 2ηn` (`a ≠ b`), Cauchy–Schwarz gives `4γ^2 m < 1 + 2ηm`, substituting `η = γ^2` yields `m < 1/(2γ^2)`. Exact.
- **Theorem 1 (`F_{k,s}`, non-pairwise-far, Parts A & B):**
  - Non-pairwise-far under both uniform (`2s/2^k`) and arbitrary `D` (at most `⌊2/β⌋` elements have `D(x) ≥ β/2`; for `2^k ≥ ⌊2/β⌋ + s + 1`, pick `a, b` with `D(a), D(b) < β/2` and `R` of size `s - 1`, giving `D(a) + D(b) < β`). Exact.
  - Tester `T_S`: non-adaptive, `F`-uniform, one-sided error (perfect completeness).
  - Part A (`s = 1`, `n = 10k`, `δ(C) > 1/4`, `q = ⌈ln(3)/ε⌉`): `(1 - ε)^q ≤ e^{-εq} ≤ 1/3`; `q_det ≥ log k - loglog(10k + 2)`. Exact.
  - Part B (`k ≥ 16`, `t = ⌊√(log k)⌋`, `s = 2^t`, `q_0 = t + 6 ≥ 8`, `γ = 1/q_0`, `η = 1/q_0^2`, `n = ⌈k q_0^4⌉`, `q = max(q_0, ⌈ln(3 q_0^2)/ε⌉)`): `S_close` union bound `≤ (q_0^2/2)(1/(3q_0^2)) = 1/6`; `S_far` union bound `≤ s · e^2/(64s) < 1/6`; total `≤ 1/3`. Parameter bounds `log k + t - 1 ≤ loglog M ≤ log k + t` and `loglog k ≤ loglog n ≤ loglog k + 1` (for large `k`) yield `q(k, ε) = t + 6 = (1 + o(1))(loglog M - loglog n - log k - O(1)) = o(log k)` for every fixed `ε ∈ (0, 1]`. Exact.
- **Corollary 2 (`G_{k,s}`, Thm. 2.4 base code `C(x_1, x') = (x_1^m, C'(x'))`):** `δ(C) ≥ min(1/2, δ'/2)`, balanced `Pr[g_S = 1] = 1/2 + s/2^k`, not pairwise far under any `D`. Tester `T̃_S` Cases 1–3 (`2e^{-2} < 1/3`, `1/9 + 1/6 = 5/18 < 1/3`, `1/6 + 1/6 = 1/3`), `C` itself a one-sided-error LTC (`q_1 + 2 q_{C'}(ε)`), and `C` a relaxed-LDC (`δ_radius = min(1/16, δ'_radius/2) < min(1/4, δ'/4) ≤ δ(C)/2`, `Pr[D^w(1) = x_1] ≥ (7/8)^3 = 343/512 > 2/3`). Exact.

## 4. Non-Blocking Notes

- **N1 (`PROOF.md:L21`):** Summary states `δ(C) > 1/2 - 1/q_0^2 ≥ 17/36` (true, and `L118` gives the tighter `≥ 31/64 > 17/36` for `q_0 ≥ 8`).
- **N2 (`PROOF.md:L186`, Non-Claims):** All non-claims (additive `loglog k` slack, non-fixed `ε`, one-sided error for `F_{k,s}` vs universal-LDC, existential GV code in Regime B, age `8.4–10.7 yr`) are accurately disclosed.
- **N3 (G2 scope):** `TARGET.md` notes `OA 429` and full citation sweep on `10.4086/cjtcs.2018.003` / `ECCC TR16-042` for `watch-3` (running in parallel per `#1814`).
