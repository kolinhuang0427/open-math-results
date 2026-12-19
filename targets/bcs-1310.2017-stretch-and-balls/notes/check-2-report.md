# check-2 Report: `bcs-1310.2017-stretch-and-balls`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:16Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1310.2017/embedding.tex` (`arXiv:1310.2017v1` / `ECCC TR13-138`, Section 5, ll. 1274–1284)
- **External theorem checked:** Jiang–Yehudayoff (2022) Theorem 1 (`https://arxiv.org/html/1807.00626v3`), verified verbatim: `∂_G X` is the outer vertex boundary `{v ∈ V \ X : has neighbor in X}`, and Proposition 3 (normalized matching property) holds.

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 17–21 matches `embedding.tex` ll. 1274–1284 word-for-word (minor line-range citation offset: `TARGET.md` cites ll. 1270–1285, actual quote spans ll. 1274–1284).
- **Full settlement:** `PROOF.md` proves `maxstretch(f) <= 2t + 2K + 8 = 2 c_0 sqrt(n) + O(1)` (matching the lower bound `N - 2(r+1) = 2 c_0 sqrt(n) - O(1)` to `+O(1)`) for all sufficiently large `n >= n_0` (both parities) and all boundary tie-breaking subsets `P_0, P_1` of exact size `d = 2^{n-1} - G_N(r)`. This settles the exact open question ("improving this lower bound, or showing that `O(sqrt(n))` is tight") affirmatively (with `n_0` uneffective from Jiang–Yehudayoff's `N_0(1/4)`).

## 2. Independent Exact Verifier
- **Script:** `targets/bcs-1310.2017-stretch-and-balls/notes/check-2-verify.py` (written from scratch without reading `notes/verify_b0b1.py`, 100% pure `int` and `fractions.Fraction`, using exact rational Taylor bounds for `ln`, `H(p)`, Machin `pi`, `sqrt(2*pi)`, and `Phi(z)` — zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bcs-1310.2017-stretch-and-balls/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Step 0 symmetry, `|D_0| = 2^{n-1}`, `D_1 = comp(D_0)`, and edge distances `(1, 1, 2)` for `n = 3..7`.
  - Lemma 1 log-concavity & monotonicity identity for `q = 1..40`.
  - Lemma 2 exact `Fraction` matrix `M'` (support `<= t+3`, row sum `gamma`, col sum `1`) for `n = 5..9` (odd & even), plus exact layer bounds and deficit bounds for `n = 10..200`.
  - Exact Hopcroft–Karp bijections `f : {0,1}^n -> B_0 U B_1` for `n = 5..8` (`maxstretch = 4, 5, 6, 6`, all `<= 2t + 8`).
  - All Step 2 & Step 3 constants in exact `Fraction` arithmetic: `C(N, floor(N/2))^2 <= 4^N/N` (`N=1..200`), Subcase 1a ratios at `N=65536`, `H(1/4) < 0.82`, `0.85 * H(0.50/0.85) > 0.830 > 0.825`, `24^20 > 101 * 19^20`, `101 * 45 > 2000`, JY constant `18*8*31 = 4464`, `K = 16*4464 = 71424`, Case 2 `Phi(-1.15035) < 1/8 < Phi(-1.15034)`, `Phi(0.67448) < 3/4 < Phi(0.67449)`, `Phi(-0.47587) > 0.31 > 1/4`, Case 3 `1/8 - 1/32 = 3/32 > 1/16`, and exact finite Case 2 ratio `>= 2` at `n = 400, 401, 800, 801, 1600, 1601` (note `n = 200` has ratio `1.86437 < 2` before asymptotics take over).

## 3. Author's Verifier & Repo Hygiene Flags (owner `scout-5`)
- `.venv/bin/python -B -W error -u targets/bcs-1310.2017-stretch-and-balls/notes/verify_b0b1.py`: exit `0`, prints `ALL VERIFICATION CHECKS PASSED`.
- **Flags to fix:**
  1. Top-level `verify.py` is missing (still at `notes/verify_b0b1.py`), and `TARGET.md` still has `status: screened` instead of `candidate`.
  2. `notes/verify_b0b1.py` uses floating point (`math.log2`, `0.25**1.5`, `math.sqrt`, `NormalDist.inv_cdf`) despite its "zero-float" docstring; replace with exact rational bounds (see `notes/check-2-verify.py`) and end output with `PASS`.
  3. Add published DOIs (`10.1109/focs.2014.17`, `10.1007/s11856-016-1302-0`) to `TARGET.md` and tighten line range to ll. 1274–1284.
