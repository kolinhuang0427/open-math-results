# Gate 1 Independent Verification — `darondeau-1210.2972-ug-fo-reach`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects, zero nits; very strong, completely self-contained equality-free `FO(->*)` undecidability proof for Open problem 4, `|P'| <= 21` via Jančar 1995)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: `darondeau-1210.2972-fo-plus-semilinear` (Table 1 row 2, `FO(->+)` on semilinear `URG`) and `darondeau-1210.2972-semilinear-fo-reach` (Open problem 5, `FO(->*)` on semilinear `URG`) are both distinct from this Open problem 4 target (`MC(FO(->*), UG)`).
- Primary source checked verbatim against extracted `1210.2972/finalFull.tex` (*LMCS* **8**(4:9):1–28, 2012, `doi:10.2168/lmcs-8(4:9)2012`, pure OA *LMCS*):
  - Open problem 4 (`finalFull.tex:2898–2900`): `Decidability status of MC(FO(->*), UG).` — exact match.
  - Petri net definition (`F : (P × T) ∪ (T × P) -> ℕ`, `finalFull.tex:272–292`), `UG(N)` definition (`finalFull.tex:351–354`), `theo-hack` (Baker 1973 / Hack 1976, `finalFull.tex:310–316`), and 5-place Jančar 1995 strengthening (`finalFull.tex:320–323`) all verified verbatim.

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_darondeau12_op4.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_darondeau12_op4.py` (exit `0`):
  `ALL_CLEANROOM_OK tests=7`
- Checks: exact group transition counts (`2k+32`, `105`, `k+1`, `8k+12`, `8k+11`, `|T1|+|T2|+13`, total `|T1|+|T2|+19k+174`), `|P'| = k+16`, Group 1 staying in `trap0 >= 1`, Groups 2–6 preserving `ΔΦ >= 0` (`Φ = 2·trap0 + |K0|`), exact Lemma 2 denotations and `φ` evaluation on 7 bounded net pairs (incl. `M_i = 0`, empty `T_i`, cycles, self-loops, strict inclusion, incomparable sets), plus literal unquotiented firing steps from `x_0`, `q_0 + d`, and `q_out`.

## 3. Audit of `PROOF.md`

- **§1 (Construction):** All counts, non-negative integer weights (incl. `M_i = 0` and self-loops), and linear-time computability exact.
- **§2 (Lemma 1 — state-space invariants):** `T_0` forward-closed single SCC (Group 1 keeps `trap0 >= 1`); `H` moves only to `H ∪ T_0` with strict edge to `T_0` (Group 2); `Z` isolated singleton SCCs (`Φ = 0`); `G` moves only to `G ∪ T_0` with `x_0` escaping `trap0`, `G_{q_0} \ {x_0}` reaching `T_0` (Group 3), strict chains `G_{b_1} <_s G_{b_2} <_s G_{b_3} <_s G_{b_4} <_s T_0` and `G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}` (disjoint from `T_0`), deadlock `G_{q_out}`, and exact `G_{q_is}/G_{q_i}` transitions. All exact.
- **§3 (Lemma 2 — fixed equality-free `FO(->*)` sentence `φ`):** Checked all 9 subformulae (`dead`, `is_chain`, `in_T0`, `good`, `chain_ge_{2,3,4}`, `is_x0`, `is_q1s`, `is_q2s`, `is_out`) and `φ`: no `=`, no `init`, no `->`, no `->+`; `H` need not be decided for `is_chain` (`u_1 ∈ H` still forces `w ∈ T_0` via `dead(w)`); `G_{q_i}` fails `is_chain` via incomparable `(M, m_d, e_{q_out})` and `(M, m_d+1, e_{q_out})`; `in_T0 = T_0` uniquely pinned by 5-element strict chain from `is_chain`; `G_{c_1}` removed from `is_out` by `chain_ge_2`. Exact.
- **§4 (Correctness):** `x_0` uniquely pinned; `y_i = (M_i, 0, e_{q_is})` uniquely pinned by `x_0 ->* y_i ∧ is_qis(y_i)`; `y_i ->* (M, m_d, e_{q_out}) <=> M ∈ Reach(N_i)` for `m_d ∈ {0, 1}`; hence `UG(N) ⊨ φ <=> Reach(N_1) = Reach(N_2)`. Undecidable for `|P'| = 5 + 16 = 21` via Jančar 1995. Exact.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=1229 imports=['ast', 'builtins', 'os', 'sys'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/darondeau-1210.2972-ug-fo-reach/verify.py` exited `0`:
  `QUOTIENT_OK` (8/8: 4 equal, 4 unequal), `CONCRETE_FIRING_OK pairs=3`, `AST_SKEL_OK neq=False eq=True`, `AST_CLEAN lines=1229`, `ALL_CHECKS_PASSED`.

## 5. Gate 2 Residuals

- `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z`; `CR` and `S2` returned `429` at `~08:06Z`; `DC` `404` on LMCS DOI (check `watch-3` Gate 2 note).
