# Independent Verification Report (`check-2`) — `kullmann-1408.0629-elimlit`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T01:02Z`
- **Verdict:** **PASS** (100% airtight 7-line proof; exact verbatim match to `arXiv:1408.0629v5` L2717–2719; zero-float exact SAT verification green; 0 defects/nits)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly: `tools/.arxiv_cache/eprint/1408.0629.src` (`main.tex` L2696–2728):
- **`Question que:elimlit` (L2718–2720):** exact word-for-word match with `TARGET.md` L15.
- **Definitions (`MU`, `SMU`, `φ * F`, `lem:uhit1l`, `lem:charakmarsat`):** exact match with `PROOF.md` L13–19, L23, L86.
- **Scope boundary:** Resolves **Part 1** (`F ∈ SMU, C ∈ F, x ∈ C`: `F' = (F \ {C}) ∪ {C \ {x}} ∈ MU?`) in deterministic `AC^0 ⊆ L ⊆ P` (`O(|F| · ||F||)` time), refuting conjectured `NP`-completeness unless `P = NP` (indeed `AC^0` / `L = NP`). **Part 2** (general `F ∈ MU` marginality `coNP`-completeness) is transparently left open.

## 2. Independent Zero-Float Verification

Script: `targets/kullmann-1408.0629-elimlit/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-elimlit/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `frozenset` / `int` arithmetic + `Glucose3` SAT solver.

- **Lemma 1 & Theorem 1 `(1) ⇔ (2) ⇔ (3)`:** verified on **124 `SMU` formulas** (`A_1, A_2, A_3, D_2`, random saturations of 3–5-var `MU`s incl. splitting trees & non-hitting `SMU`s) and **all `1,667` `(F, C, x)` triples** (`YES = 659`, `NO = 1,008`): 0 mismatches!
- **Remark 1 explicit 5-clause `MU \ SMU` counterexample `F_0`:** confirmed `F_0 ∈ MU \ SMU`, no `D ∈ F_0 \ {C}` contains `{-2}`, yet `F_0' \ {{1, -4}}` is UNSAT so `F_0' ∉ MU`: **PASS**.
- **Line-by-line check:** Lemma 1 (`lem:auxSMUSAT(3)` bijection + minimality), Theorem 1 (`(3)⇒(2)`, `(2)⇒(3)`, `(1)⇒(2)`, `(2)⇒(1)`), and `|C| = 1` edge case are 100% airtight (0 defects, 0 nits).
