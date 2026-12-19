# check-2 Report: `crs-0802.1360-codegradable`

- **Verdict:** `PASS` (0 blocking defects; 2 tiny 1-line precision notes)
- **Checked:** 2026-12-12T04:19Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/0802.1360/degradFinal.tex` (§2.3, exact quote verified verbatim)

## 1. Primary-Source Verbatim & Proof Check
- **Quote match:** `TARGET.md` l. 19 matches `degradFinal.tex` §2.3 verbatim (all three questions: Q1 non-trivial pairs with both Choi ranks `< d^2`, Q2 Choi rank `d^2` forcing Choi rank `1`, Q3 optimal dimensions).
- **Lemma 1, Theorem 1(A)–(B), Theorem 2(1)–(2), Corollary 3:** **100% sound**.
  - *Tiny precision note 1 (`PROOF.md` l. 75, `TARGET.md` l. 33):* when `d_B = 1` and `d_A >= 2`, `M = Tr` has Choi rank `d_A` (not `1`), and `M^C = I_{d_A}` forces `X ∘ N = I_{d_A}` so `N` must be an isometry (`Choi rank(N) = 1`), and symmetrically for `d_F = 1` — `(2, 2, 2)` remains globally minimal.
  - *Tiny precision note 2 (`PROOF.md` ll. 16 & 64):* write `c^* ⊥ W_0` (complex conjugate) on l. 16 and `(u^†)_i ≠ 0` on l. 64.
- **Explicit non-claims:** minimality of `d = 4` for neither-deg-nor-antideg, non-square `d_B > d` in Theorem 2, and irreducibility of Theorem 1(B) are transparently disclaimed.

## 2. Independent Exact Verifier
- **Script:** `targets/crs-0802.1360-codegradable/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`Fraction`/`math.isqrt`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/crs-0802.1360-codegradable/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified Theorem 1(A) (`d=2`, exact matrix-unit action, TP, Choi rank `2`, `X ∘ N = M^C`, `Y ∘ M = N^C`, distinct contraction `4/5 ≠ 5/13`), Theorem 1(B) (`d=4`, all `16` matrix units, TP, Choi rank `4`, exact `X/Y`, strict non-deg/non-antideg), and Theorem 2(2) sharpness (`d=2, 3, 4`, exact Stinespring intertwining `A_a L_β = B_β K_a`, exact ranks `d, d, 2d`).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/crs-0802.1360-codegradable/verify.py`: exit `0`, zero floating point (AST-checked), prints `ALL CHECKS PASSED (ZERO FLOATS)!`.
