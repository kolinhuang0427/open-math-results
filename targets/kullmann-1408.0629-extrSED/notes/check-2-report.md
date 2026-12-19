# Independent Verification Report (`check-2`) — `kullmann-1408.0629-extrSED`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T01:06Z`
- **Verdict:** **PASS** (100% airtight 11-clause counterexample + infinite family; exact verbatim match to `arXiv:1408.0629v5`; zero-float exhaustive truth-table & subset verification green; 0 defects/nits)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly: `tools/.arxiv_cache/eprint/1408.0629.src` (`main.tex`):
- **`Question que:extrSED` (L4073–4075):** exact word-for-word match with `TARGET.md` L15.
- **`Theorem thm:supminvdegk6` (L4447–4449):** confirms `maxsmarh(6) = maxsmar(6) = minnonmerh(6) = minnonmer(6) = 8 = nonmer(6) - 1`.
- **`Definition def:surp` (L2578–2584) & `SED` (L3720–3734):** exact match to `PROOF.md` L44–46.
- **`Example exp:consharpness` (L4069–4071):** confirms `surp(F) = k - 1` and `k - 1 ∉ J` (`5 ∉ {1, 4, 11, 26, 57, ...}`).

## 2. Independent Zero-Float Verification

Script: `targets/kullmann-1408.0629-extrSED/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-extrSED/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `frozenset` arithmetic (zero floats, zero `ast.Div`).

- **`F_0..F_5` (`n = 5..10`, `c = 11..16`, `δ = 6`):**
  - Pairwise clashing (`UHIT`) verified for all pairs.
  - Exhaustive truth-table check over all `2^{5+s}` assignments: every assignment falsifies a **unique** clause and every clause is falsified `≥ 1` time (`MU`).
  - Explicit saturation check (`SMU`) for `s = 0, 1` (and guaranteed by `UHIT + UNSAT` for all `s`).
  - Exact variable degrees (`vd(1)=vd(2)=11+s`, `vd(3)=vd(4)=vd(5)=8`, `vd(w_j)=s-j+9`, so `μvd = 8 = mnM(6)`), exact nonsingularity at `s = 0` (`ld = [(2,9),(2,9),(4,4),(4,4),(4,4)]`, so `F_0 ∈ UHIT' ∩ SMU' ∩ MU'_{δ=6} ∩ VMU`), and `VMU` verified.
  - Exhaustive `surp(F_s)` over all `2^{5+s} - 1` nonempty subsets `V'`: unique minimum **`5 < 6 = δ(F_s)`** at `U = {3, 4, 5}`, so `F_s ∉ SED`!
- **Line-by-line check:** 0 defects, 0 nits.
