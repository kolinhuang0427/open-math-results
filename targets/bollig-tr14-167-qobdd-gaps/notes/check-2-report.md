# check-2 Report: `bollig-tr14-167-qobdd-gaps`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T03:06Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR14-167.txt` (`ECCC TR14-167`, Definition 2–3 pp. 3–4, Concluding Remarks OP 2 & OP 3 p. 14)

## 1. Primary-Source Verbatim & Definition Check
- **Quote match:** `TARGET.md` ll. 20 & 23 match `TR14-167.txt` (`@42417`) word-for-word.
- **Definition match:** Complete/`π-QOBDD`, `π-OBDD`, and `π-OBDD_w` match `TR14-167` §2 verbatim, and both conventions (with/without constant internal nodes, with/without 2 sinks) are handled simultaneously.
- **Full settlement:** Resolves both OP 2 (`NO`, sharp `Θ(n)` ratio via explicit `f_m(s, X, Y, Z) = (¬s ∧ EQ_m(X, Y)) ∨ (s ∧ AND_m(Z))` on `3m+1` essential variables with exact `π_1-OBDD = π_2-OBDD = 3·2^m + m - 2`) and OP 3 (`YES`, `QOBDD(f_n) / OBDD_w(f_n) <= 32` [or `<= 16` incl. constants] for every `n >= 6` via elementary union bound). OP 1 and explicit-`f_n` variant of OP 3 are explicitly disclaimed.
- *(Zero blocking or minor math defects found.)*

## 2. Independent Exact Verifier
- **Script:** `targets/bollig-tr14-167-qobdd-gaps/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`math.factorial`/`math.comb`/`Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bollig-tr14-167-qobdd-gaps/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Theorem 1: truth-table essentiality of all `3m+1` vars and exact `(OBDD, QOBDD, QOBDD_nc)` counts for both `π_1` and `π_2` across `m = 1..4` (`n = 4, 7, 10, 13`).
  - Theorem 2: partition `[2^t+t, 2^{t+1}+t]` (`n=6..200`), Step 1 tail sum (`<= 2M - 1`), exact binomial bound (`n=6`), exact union bound (`n=6..200`), induction (`t=3..10`), and `M/4 - 2 >= M/8`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bollig-tr14-167-qobdd-gaps/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATIONS PASSED (zero floats, zero true-div ops).`.
