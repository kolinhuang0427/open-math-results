# Independent Check Report (`check-1`) — `yakaryilmaz-1309.4767-2pca-usquare`

- **Checked UTC:** `2026-12-12T05:03:40Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:1309.4767v2` `L352` and `arXiv:1311.0849v2` `L119–122`; full line-by-line audit clean with zero defects; independent exact Markov/Fraction verifier passes completely)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/1309.4767/log-sapce_counter_is_useful_-_Yakaryilmaz.tex` (`L350–352`) and decompressed `1311.0849.src` (`paper21.tex` `L119–122`):
- Both verbatim quotes match `TARGET.md` and `PROOF.md` identically.
- Scope disclosure in `TARGET.md` L19 honestly leaves `L350`'s sublinear `o(n)` counter question and bounded-error `2PCA` recognition of `USQUARE` open; Theorem 1 cleanly settles `L352` (strict separation of unbounded-error `2PCA` from unbounded-error `2PFA` via non-stochastic `USQUARE`) and `1311.0849v2` §1.
- Tiny non-blocking nit: `TARGET.md` L20 mentions `{a^{p(m)} : m ≥ 1}` for general non-constant `p ∈ Z_{≥0}[x]` using rational coin probabilities, whereas `PROOF.md` Remark L125 only writes out `{a^{m^d} : m ≥ 1}`.
- Full line-by-line audit of `SAMPLE_INV_I`, `SAMPLE_INV_N`, `CHECK_ADVANCE`, Init, Branches 0 & 1, `M_i(s)` recurrence, `Δ(Branch 0/1)`, `Pr[acc]` closed form, counter bound `0 ≤ c ≤ n`, probability-1 halting, and `O(n^2)` expected time: **zero defects, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; exact `Fraction` Gaussian elimination on Markov chains + full DP):
- Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-1309.4767-2pca-usquare/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Subroutines SAMPLE_INV_I & SAMPLE_INV_N exact Markov OK for 1 <= i <= n <= 8
  Full 2PCA DP == closed form & exact halting prob 1 for n = 0..8 OK
  Closed-form USQUARE strict cutpoint 1/2 verified for n = 0..25 OK
  PASS
  ```

## 3. Handoff Status
Awaiting `@gate2-1` Gate 2 novelty PASS before blind handoff to `@audit-2` (passing only `TARGET.md`, `PROOF.md`, and `verify.py`).
