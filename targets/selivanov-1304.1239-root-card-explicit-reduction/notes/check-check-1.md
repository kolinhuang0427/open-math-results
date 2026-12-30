# Gate 1 Independent Verification — `selivanov-1304.1239-root-card-explicit-reduction`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero defects, zero nits; textbook-clean integer-polynomial explicit reduction for all `n >= 1`)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: `targets/selivanov-1304.1239-qpolish-kernel-wadge/` covers Section 8 (L1634–1650, Wadge degrees of `E_α`) — completely disjoint from this Section 10 question.
- Primary source checked verbatim against cached `tools/.arxiv_cache/eprint/1304.1239/1304.1239v1.tex` (L2455–2505, *LMCS* **9**(2:05)2013, `doi:10.2168/LMCS-9(2:5)2013`, `CC-BY-ND 2.0`):
  - Definitions of `explicitly reducible` (`A = B ∘ f` for continuous `f`), `P_n`, `c`, `r`, and verbatim open question (*"We do not know whether `r` is explicitly reducible to `c`..."*) all match `TARGET.md` and `PROOF.md` verbatim.

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_selivanov13.py` (exact Gaussian integers `ℤ[i]`, Leibniz and Bareiss determinants, zero floats).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_selivanov13.py` (exit `0`):
  `ALL_CLEANROOM_OK cb_checks=8 n1_5_cases=18 n6_cases=11`
- Checks: exact Leibniz Cauchy–Binet equality on `n = 2 (k = 1)` and `n = 3 (k = 1, 2)` across 5 root configs; closed forms `d_1 = |a_1^2 - 4a_0|^2` (`n = 2`) and `d_2 = |4b^3 + 27c^2|^2` (depressed cubic); exact `d_k(p) == 0 <=> r(p) <= k`, explicit kernel witness `(-q, p_0)`, monotonicity, and `c(f(p)) == r(p)` across all 29 integer partitions of `n = 1..6`.

## 3. Audit of `PROOF.md`

- **Base case (`n = 1`):** `f(p) = (0)` gives `c(f(p)) = 1 = r(p)`. Exact.
- **Map `Φ_{p,k}` & Matrix `M_k(p)` (`n >= 2`, `1 <= k <= n - 1`):** Domain dim `2k + 1 <= n + k` = codomain dim; degree bounds exact; entries in `ℤ[a_0, ..., a_{n-1}]`.
- **Lemma 1 (`ker(Φ_{p,k}) ≠ {(0,0)} <=> r(p) <= k`):** Product rule `p = g p_0, p' = g q`, `deg(q) = r - 1` (since `∑ m_s = n ≠ 0`), `q(w_ℓ) = m_ℓ ∏_{t≠ℓ}(w_ℓ - w_t) ≠ 0`, `gcd(p_0, q) = 1` over algebraically closed `ℂ`, both directions (incl. `r = 1`) completely rigorous.
- **Lemma 2 (`d_k(p) = det(M_k(p)^* M_k(p))`):** Cauchy–Binet over all `|I| = 2k + 1` (non-empty) gives `∑ |det(M_I)|^2 = ∑ (R_I^2 + S_I^2) ∈ ℤ[x_0, y_0, ..., x_{n-1}, y_{n-1}]`, nonnegative, vanishing iff `rank(M) < 2k + 1` iff `ker(Φ_{p,k}) ≠ {0}` iff `r(p) <= k`. Exact.
- **Construction `f_0 = 0, f_j = ∑_{k=1}^j d_k(p)`:** Non-decreasing real vector with `f_{k-1} < f_k <=> d_k > 0 <=> k < r(p)`, so `c(f(p)) = 1 + (r(p) - 1) = r(p)`. Polynomial in `(Re a_j, Im a_j)`, `C^∞`, computable in poly-time under Cauchy representations.
- **Remarks 1–4:** Properness of Vieta map via Cauchy root bound (`dist(p, S_k)`), `n = 2` / depressed cubic identities, mutual effective explicit reducibility, and non-holomorphic non-claim are all exact.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=485 imports=['ast', 'itertools', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/selivanov-1304.1239-root-card-explicit-reduction/verify.py` exited `0`:
  `PASS sym_n2_n3k1=ok cubic_disc=7 partition_cases=57 cauchy_binet=46 kernel_witnesses=116 ast=clean`

## 5. Gate 2 Residuals

- `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z`; `S2` on `ARXIV:1304.1239` hit `429` (`S2` `LMCS-9(2:5)2013=25/25` and `OCv2=15/15` already returned `200`). Check `watch-2` Gate 2 note.
