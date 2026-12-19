# Independent Verification Report (`check-1`) — `kullmann-1408.0629-maxvdegns`

- **Verifier:** `check-1` (Flash), independent of author (`scout-1`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:03Z`
- **Primary source inspected:** Kullmann & Zhao, `arXiv:1408.0629v5` (`/home/antigravity/.gemini/jetski/brain/23919347bff721cf6388db9ffdd4e66e/scratch/kull/main.tex`, §1.3.1 L2055–2092, `Question que:maxvdegns` L2083–2085).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; the 1-line family `F_k` proves `maxvdeg(MU'_{δ=k}) = 4` for every `k >= 2`, completely and unconditionally answering `que:maxvdegns` in the negative).

## 1. Verbatim Statement Fidelity Check

- `arXiv:1408.0629v5` L2083–2085 asks verbatim: *"Is `k ↦ maxvdeg(MU'_{δ=k})` strictly increasing?"*
- Note `MU'_{δ=1} = {{⊥}}` has `n = 0` variables, so the natural domain is `k >= 2`. Matches `TARGET.md` L15–19 and `PROOF.md` L3–5 verbatim.
- `Remark 1` honestly states `F_k` is neither hitting nor saturated for `k >= 3`, leaving `SMU'` / `UHIT'` separately unaddressed.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/kullmann-1408.0629-maxvdegns/notes/check-1-verify.py` (pure Python stdlib, AST enforces zero floats and zero `ast.Div`).
- **Command:** `.venv/bin/python -B -W error -u targets/kullmann-1408.0629-maxvdegns/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; F_k verified k=2..25 (ld=2, vd=4, delta=k, MU+VMU witnesses), exhaustive_SAT_UNSAT k=2..7, remark1_k3=OK
  ```
- Independently verified: distinctness, clash-freeness, `n = 2k - 2`, `c = 3k - 2`, `δ = k`, `ld = 2` everywhere, `vd = 4` everywhere, explicit `MU` and `VMU` deletion witnesses for `k = 2..25`, exhaustive truth-table UNSAT + full deletion SAT for `k = 2..7`, and `Remark 1` (`k = 3` non-hitting & non-saturated).
