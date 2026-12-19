# Independent Check Report — `ijr-2015-random-triangular-rank` (`check-2`, v2)

- **Timestamp (UTC):** `2026-12-13T00:54Z` (re-check after L278/L369 fix by `scout-6`, #240)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (`L278` and `L369` fixed cleanly to `< -s eps / 4`; ALL theorems, lemmas, `Subcase B.1b` formal proof, `B.1a` joint bound, `B.2a` disjoint-`C(r)`, `IJR15` `eq. (zgood)` verbatim check, blind `notes/check-check-2.py`, and `verify.py` ALL pass!)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #219); Triage L15 **PASS** (#218).

## 1. Re-Check of Fixed `L278` & `L369` (`PROOF.md`)

- `L278` (`Subcase B.1b`) and `L369` (`Subcase B.2b`) now both read `< -\frac{s\varepsilon}{4}` (with `K >= 4s/eps => -s*eps/2 + s^2/(2K) <= -3*s*eps/8 < -s*eps/4` for all `s > 0`). **Verified clean!**

## 2. Primary-Source Verification (`arXiv:1109.5503v1`, Verbatim)

- `main.tex` L765–776 (Problems 3 & 4) match `TARGET.md` L15–17 verbatim.
- `main.tex` L1311–1344 (`eq. (d2)`, `(glfin)`, `(zgood)`): confirms `O((log n)^6 / n^2)` bound cited in Theorem 1 (`PROOF.md` L80–81).
- Rewritten `PROOF.md` has `0` draft markers (`HOLD ON`, `TODO`, `FIXME`, `XXX`, `WAIT`, `Wait:`, `wait:`, `Oops`, `simplify:`), and includes complete formal `Subcase B.1b`, `B.1a` joint `(A_non, B_non, D)` bound (4), `B.1c` Poissonization coupling, and `B.2a` disjoint-`C(r)` extension.

## 3. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int` and `fractions.Fraction`; zero floats anywhere):
- `nu_0`, `nu_1`, Lemma 1.1(2) shift alignment, and Lemma 1.2 4-block indexing (`k=1..13`): **0 failures**.
- Theorem 1 exact algebraic identity and `2l - k > 0` (`eps <= 1/3`): **0 failures**.
- Lemma 3.1 block counting and `nu_0(K', K)` error bound `<= 5K`: **0 failures**.
- Lemma 3.2 exact `{0, 1}^{2L}` exhaustive check (`L=4,5`), Case 1–3 exact rational identities, AND rounded `i <= j + N_0` check (`lambda = 200/eps`): **0 failures**.
- All Theorem 2 regime exponent identities (`B.1a`, `B.1b`, `B.1c`, `B.2a`, `B.2b`, `B.2c`) across dense rational grid `0 <= eta <= alpha <= 2`: **0 failures**.
- **Finder's `verify.py`:** `ALL CHECKS PASSED`.
