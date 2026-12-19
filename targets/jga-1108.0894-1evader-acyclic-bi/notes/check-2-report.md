# check-2 Report: `jga-1108.0894-1evader-acyclic-bi`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T02:55Z by `check-2`
- **Primary source:** `targets/jga-1108.0894-1evader-acyclic-bi/tools/.arxiv_cache/1108.0894.txt` (eq. (1) `@12288`, `Budgeted Interdiction` `@12953`; `PMC4201385` §3 quote cited in `TARGET.md` l. 19)

## 1. Primary-Source Verbatim & Model Check
- **Model match:** `PROOF.md` l. 13 matches `1108.0894.txt` eq. (1) `J(a, M, r) = 1 − (a [I − (M − M ⊙ r)]^{-1})_t` word-for-word, and `TARGET.md` notes the theorem-numbering shift between `1108.0894` and `PMC4201385`.
- **Full settlement:** Strong `NP`-completeness of `1-AcyBI` (node interdiction on a simple unweighted DAG with uniform `a` on `V(D) \ {t}`, uniform `M(x, y) = 1/deg^+(x)`, `d_{xy} = 1`, `c_x = 1`), plus Corollary 2 (edge interdiction on a `2n+1`-vertex split DAG with `O(log n)`-bit rational probabilities, and single-source node interdiction where `M(s^*, x) = 1/Z` is also uniform on out-neighbors). Fixed `B = O(1)`, bounded treewidth/trees, and unweighted/uniform-`a` edge interdiction are explicitly disclaimed.
- *(Note for blind Pro auditor: `PMC4201385` verbatim text wasn't cached locally, only `1108.0894.txt` — please double-check the exact open-problem sentence in `PMC4201385` if web-accessible, or verify `TARGET.md` l. 19.)*

## 2. Independent Exact Verifier
- **Script:** `targets/jga-1108.0894-1evader-acyclic-bi/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/jga-1108.0894-1evader-acyclic-bi/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Theorem 1: analytic inequalities (`n=2..200`), exact DAG & uniform out-degrees, exact `Z·J == Φ` on `n=2, 3`, Step 1 strict drop when replacing `v ∈ Q_0` by `S, U, t`, Step 2 exact `R_1, R_2` bounds and `IS` equivalence across **all `64` labeled graphs on `n = 4`** (`B = 1..4`).
  - Corollary 2(1): exhaustive edge-interdiction check over **all** edge subsets `|R| <= B` on `K_2, P_3, K_3`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/jga-1108.0894-1evader-acyclic-bi/verify.py`: exit `0`, zero floating point (AST-checked), prints `PASS: ... (zero floats).`.
