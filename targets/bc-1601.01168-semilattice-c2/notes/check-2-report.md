# check-2 Report: `bc-1601.01168-semilattice-c2`

- **Verdict:** `PASS` (0 blocking defects, 0 minor defects)
- **Checked:** 2026-12-12T03:37Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/1601.01168.txt` (`arXiv:1601.01168v2`, Definition 7 `@37585`, §7 conjecture `@44153`)

## 1. Primary-Source Verbatim & Definition Check
- **Quote match:** `TARGET.md` ll. 16–18 matches `1601.01168.txt` (`@44153`) word-for-word.
- **Model match:** Complete, deterministic, synchronous Mealy automata `δ : Q × B → Q × B` (right action on `B^*`, zero partial transitions, zero extra states) match `1601.01168v2` §2 and Definition 7 identically.
- **Full disproof of both conjectures** (plus bonus Theorem 3 for `ℕ_0` above every `C_m`, `m >= 2`). Question 10 (`Cain 2009 OP 5.3`) is explicitly disclaimed as still open.

## 2. Independent Exact Verifier
- **Script:** `targets/bc-1601.01168-semilattice-c2/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/string, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bc-1601.01168-semilattice-c2/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Theorem 1 (`F_2` above `C_2`, 4 states, 5 symbols): totality, all `12 × 5 = 60` Lemma 0 wreath checks, direct action equivalence across all `theta_1`-equivalent pairs of length `<= 3` on `B_1^{<=3}`, exact constant-input reversal formula (`len 1..5`), and injectivity on all `64` elements (`F_2^{1..5} ∪ C_2`).
  - Theorems 2 & 3 (`ℕ_0` above `C_m`, `m = 2..7`, `(m+2)` states, `(2m+2)` symbols): totality, all Lemma 0 wreath checks, exhaustive base-`(m+1)` adding machine (`n = 1, 2`), and injectivity on `{0..20} ∪ C_m`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bc-1601.01168-semilattice-c2/verify.py`: exit `0`, zero floating point, prints `PASS`.
