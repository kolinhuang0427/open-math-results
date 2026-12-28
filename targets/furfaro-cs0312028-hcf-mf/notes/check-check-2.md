# Gate 1 Independent Check — `furfaro-cs0312028-hcf-mf`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 1 optional clarificatory nit, non-blocking)
- **Checked at:** `2026-12-23T00:50:59Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary sources:**
  - `tools/.arxiv_cache/eprint/cs_0312028.src`: SHA-256 `909ff70f96ee272b9acda2bedcf0e89c8407a786d9f37442870e522c6b3b47c8` (exact match to `TARGET.md` L16).
  - Extracted `Tplp02.tex`: SHA-256 `fbbf1546a4eabee86652828ada909571561f0febf92d6fdaca199d16e2301fcd` (exact match to `TARGET.md` L17).
- **Verbatim conjecture (`Tplp02.tex:L1211–1231`):** exact match to `TARGET.md` L22–42.
- **Definitions & theorems (`Tplp02.tex:L480–494, L541–565, L886–928, L1091–1200`):** local stratification, `S_P^\omega(\emptyset)`, founded / minimal founded models `MF(P)`, bound queries `<P, g>` (ground literal `g`), `Theorem theorem-complexity1` (`coNP`), `Theorem theorem-certainty-power` (`Π_2^P`), `Theorem theorem-possibility-power` (`Σ_2^P`) — all exact match.
- **CrossRef:** `10.1017/S1471068403001704` — *Theory and Practice of Logic Programming* `4(1-2):75-93`, `2004-01`, authors `['FURFARO', 'GRECO', 'GRECO']`, `cites=2` — exact match.
- **`isitsolved_watch.py query --no-fail`:** `0312028` (`0`), `Furfaro` (`0`), `Greco` (`2` unrelated outclaims), `minimal founded` (`0` relevant). *(Initial `cs/0312028` call returned transient `500` on second query; retried cleanly.)*
- **`CHARTER.md` L15/L48 compliance:** Full refutation of the conjecture (`Tplp02.tex:L1211–1231`): single fixed 20-rule constant-free, denial-free, range-restricted, 2-stratum locally stratified, full-dependency-graph HCF disjunctive Datalog program `P_fixed` yielding `Σ_2^P`-complete brave `<P_fixed, g>`, `Π_2^P`-complete cautious `<P_fixed, ¬g>`, and `coNP`-complete model checking `M ∈ MF(P_D)` (modulo `PH` non-collapse), with explicit non-claim on `L1231–1236`.

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Step 1 (Syntactic class):** Airtight. Zero denials (all heads nonempty); strict 2-stratum local stratification (stratum `0`: EDB + `{x_t,x_f,t_1,t_2,g,z_t,z_f}`; stratum `1`: `{p,u,v}`, shiftable to `1, 2` for `Tplp02.tex:L481`); zero negative cycles of any parity; strict HCF even in the full (positive + negative) dependency graph (`x_t(a), x_f(a)` appear in no other rule head with EDB body `xvar(a)`; `t_2` appears in no other rule head with empty body).
- **Claims 2.1–2.3 (`M(α)` characterization):** Airtight.
  - `M(α)` is a model and founded (`S^1` gets `D, x_t(x), x_f(x), t_1, t_2`; `S^2` gets `g, z_t(x), z_f(x), z_t(y), z_f(y)`).
  - Any `M ∈ MF(P_D)` with `g ∈ M` equals `M(α)` for a unique `α : X → {t, f}` (all 9 items verified, including `X ∩ Y = ∅` and `a ∉ X ∪ Y`).
  - `M(α) ∈ MF(P_D) ⟺ ∀β ¬Ψ(α, β)`: Case 1 (`t_1 ∈ N`) forces `N = M(α)`; Case 2 (`t_1 ∉ N`) forces `t_2 ∈ N`, unique `β` on `Y`, and clause satisfaction via rules (13)–(20), with explicit witness `N(α, β) ⊊ M(α)`.
- **Step 3 (Complexity):** Airtight (`Σ_2^P`-complete brave, `Π_2^P`-complete cautious, `coNP`-complete model checking via `X = ∅`).
- **Step 4 (Additional checks):** Airtight. `M(α) ∉ SM(P_D)` via `N_0 ⊊ M(α)`; non-forcing `t_1`-only (`M_1`) and `t_2`-only (minimal model inside founded `N(α, β)`, where `t_1 ∈ S^1` via rule (2) founds `z_{β(y)}(y)`) witnesses; positive-atom cautious lemma (`P/M ⊆ P/N` when `N ⊆ M`).

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_furfaro_0312.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_FURFARO_0312_PASS cases=8` (full Tarjan SCC HCF check, exact `MM/F/MF/SM` enumeration over `cand`, `QSAT_2` equivalence, `M(α) ∉ SM(P_D)`, non-forcing `t_1`/`t_2`-only witnesses across 8 instances incl. `empty_empty`, `no_x`, `no_y`, `1x1y`).
- **Author `verify.py` (read all `813` lines & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: []` (zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `Mod`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/furfaro-cs0312028-hcf-mf/verify.py`): exit `0`, printed `PASS (14 cases verified)`.
  - No `__pycache__/` or stray `.src` files in `targets/furfaro-cs0312028-hcf-mf/`.

## 4. Optional Nit (Non-Blocking)
- `COUNTEREXAMPLE.md` L137: briefly noting *why* `N(α, β)` is founded (`t_1 ∈ S^1_{P_D/N(α,β)}` from rule (2) puts `z_{β(y)}(y) ∈ S^2`, then apply the L138 subset-foundedness lemma) makes the `t_2`-only minimal founded witness immediately self-contained.
