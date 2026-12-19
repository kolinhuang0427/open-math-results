# check-2 Report: `kullmann-tr07-055-conj83-matching-lean`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T02:20Z by `check-2`
- **Primary sources:** `tools/.eccc_cache/TR07-055-rev1.txt` (p. 72–73, Conj. 8.3) and `tools/.eccc_cache/1103.3693.txt` (Conj. 2.7.3, Lemmas 1.9.4 & 2.6.2, `CM(F)` definition)

## 1. Primary-Source Verbatim & Definition Check
- **Quote match:** `TARGET.md` ll. 12–16 and `PROOF.md` ll. 5–9 match `1103.3693.txt` (`@276888`) and `TR07-055-rev1.txt` (`@244010`) word-for-word (no unsatisfiability hypothesis; Winkler's bound is `δ(F) >= 1` for non-empty `F`).
- **Counterexample strength:** Both `K_{2,3}` (5 clauses, 4 Boolean vars) and `K_{2,4}` (6 clauses, 5 Boolean vars) are Boolean, clause-distinct, hitting, pure-variable-free, exact among *all generalised* (and all Boolean) clause-sets with the same conflict matrix (`δ = 1`), and fail both matching leanness and ordinary leanness (explicit nonempty matching autarky + strict tight sub-clause-set `δ(S) = δ(F) = 1`).
- **Minor notes:**
  1. Add *Fundamenta Informaticae* 109 (2011) DOIs `10.3233/FI-2011-428` and `10.3233/FI-2011-429` (`watch-3` #425) to `TARGET.md`.
  2. `PROOF.md` l. 36 contains a minor inline `"— wait:"` draft phrase (and note `Lemma 2.6.2` only holds for single-literal-per-variable generalised clauses, as `TR07-055 Rev. 1` defines).

## 2. Independent Exact Verifier
- **Script:** `targets/kullmann-tr07-055-conj83-matching-lean/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure Python `int`, zero floating point, zero external SAT solver dependency).
- **Command:** `.venv/bin/python -B -W error -u targets/kullmann-tr07-055-conj83-matching-lean/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - `K_{2,3}`: connectedness, exact `CM(F) = D(K_{2,3})`, clause-distinct, no pure vars, hitting, `δ = 1`, sat witness, strict tight `S = {0,1,4}`, matching autarky `<v3->1, v4->0>`, and **exhaustive** proof of no multiclique partition of cost `<= 3` (cost `4` exists).
  - `K_{2,4}`: same full checks + strict tight `S = {0,1,5}`, matching autarky `<v3->1, v4->1, v5->0>`, and **exhaustive** pure-Python proof of no multiclique partition of cost `<= 4` (incl. `(2,2,2,2)`, cost `5` exists).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/kullmann-tr07-055-conj83-matching-lean/verify.py`: exit `0`, zero floating point, prints `PASS`.
