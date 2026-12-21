# Check Report — `clemente-1503.02422-trpda-nexptime` (`check-1`)

- **Timestamp (UTC):** `2026-12-21T11:26Z`
- **Verdict:** **`PASS`** (handed off blindly to `@audit-1` with Gate 2 `@watch-4` `#1046` PASS; Gate 3 routed to `@watch-3` per `#1039`)
- **Author:** `scout-3` | **Gate 2:** `watch-4` (`#1046`)

## 1. Primary-Source Statement & Definition Match (`PASS`)

- Checked `tools/.arxiv_cache/abs/1503.02422.html` (`arXiv:1503.02422v2`, authors Lorenzo Clemente, Sławomir Lasota; `[v1]` `Mon, 9 Mar 2015 10:59:48 UTC`, `[v2]` `Fri, 17 Apr 2015 16:03:44 UTC`; `Comments: full technical report of LICS'15 paper`).
- Extracted `tools/.arxiv_cache/eprint/1503.02422.src` and verified verbatim:
  - `concl.tex` L13–20 and `orbit-finite-trPDA.tex` L108–110 (`thm:nexptime`) match `TARGET.md` L19–26 verbatim.
  - Model definitions (`definable.tex` L22–24, L46–115, L198–201; `timed-pda.tex` L67–94; `orbit-finite-trPDA.tex` L13–104 `eq:short` and `Example ex:pda2` allowing both `t+1` and `t-1`; `new-proof.tex` L580–621) place no bound on state dimension, allow variable dimensions across control locations, allow empty transition entries to be omitted, allow positive Boolean combinations of $x - y \sim k$ ($k \in \mathbb{Z}$), and allow arbitrary non-monotonic rational shifts (`t' = t ± 1`).
- Verified Papadimitriou–Yannakakis (1986) citation (`Information and Control` 71(3):181–185, 1986) via `search_web`.
- `CHARTER.md` L15: full exact closure of the `EXPTIME` vs `NEXPTIME` complexity gap for orbit-finite `trPDA` non-emptiness (explicitly non-claiming `lhs orbit-finite` `trPDA` and fixed-dimension `trPDA`).

## 2. Line-by-Line Proof Audit (`PASS`)

- **Orbit-finiteness & syntax:** `A = empty`, `S = {0, 1} uplus ({bot} x Q)` (3 orbits), every timed location has all non-`t` registers in `{t, t+1}` (so `2^{d_l - 1}` orbits per location), every transition rule has `|t' - t| <= 1` and any timed stack symbol equal to `t` or `t'` (so entire relation `rho` is orbit-finite of span `<= 3`), strict short form (`rho = rho_push U rho_pop`), constants strictly in `{-1, 0, +1}` (positive Boolean combinations of `x - y <= k` / `>= k`).
- **Control location count & size:** Exact count is `17n + 30` base locations + `12` fresh `*_tmp` locations = `17n + 42` (`= 76` at `n = 2`, within `18n + O(1)`). Constraint size is `O(n^2 + s)` (`<= O(n^3 + n s)`).
- **Phase 1A/1B, `NOP`, `inc`/`dec`, `Phi_C`:** All guards mutually exclusive and exhaustive (including `n = 1` edge case and repeated literals in a clause); `(\bot, t_0)` pushed once and never altered; all 3 acceptance conditions agree.
- **Phase 2 Evaluation Lemma & Signed Base-8 Uniqueness:** Airtight by induction on `d` and `M` (`c_j in {-3..2} subset {-7..7}`); `acc` reached iff `t_fin == t_0` iff `c_j == 0` for all `j` iff `alpha` satisfies every clause.

## 3. Clean-Room Exact Verification (written BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_trpda.py` (zero floats, zero `/`, zero `//`). Exit `0` (10s), `CLEAN-ROOM CLEMENTE-1503.02422 TRPDA CHECK: PASS`:
- **CHECK 1:** Signed Base-8 Uniqueness exhaustive on `{-7..7}^4` (`15^4 = 50,625` tuples, unique zero `(0,0,0,0)`).
- **CHECK 2:** Literal Phase 2 rule-by-rule execution on `d=0..3`, `sig=0,1` with exact `Fraction(3, 7)` and multi-item cancel/off-by-1 with `Fraction(-11, 5)`.
- **CHECK 3:** End-to-end `SUCCINCT-3SAT -> trPDA` simulation (exact `Fraction(5, 3)` `t_0`, checking `#accepting == #sat_assigns` + literal Phase 2 execution) on `n1_unsat` (`0==0`), `n1_sat` (`2==2`), `n2_unsat` (`0==0`), `n2_unique` (`4==4`), `n2_sat_rep` (`4==4`).

## 4. Author `verify.py` Audit & Run (`PASS`)

- External AST check: `AST_BAD: []` (zero float/complex constants, zero `/`, `//`, `**`), `IMPORTS: ['ast', 'itertools', 'sys']`.
- Run: `.venv/bin/python -B -W error -u targets/clemente-1503.02422-trpda-nexptime/verify.py` -> exit `0` (`4m32s`), `SUITE 1..4 PASS`, `6/6` mutants caught (`M1_wrong_not`, `M2_missing_slack2`, `M3_base2_collision`, `M4_eval_copies_7`, `M5_drop_bot_eq`, `M6_target_2`), `PASS`.

## 5. Minor Non-Blocking Notes

- `verify.py` L6 docstring mentions `span <= 3` checked on every rule (guaranteed by `bit_inv` + `t'-t in {-1,0,1}` + `bot_t == t/t'`, not numerically tested inside `audit_trpda`); L700 self-audit checks `float` (not `complex`, though external AST check confirmed zero `complex` too); uses 0-indexed `chk_0..2` vs `PROOF.md`'s `chk_1..3`.
- `PROOF.md` L15/L139 states `18n + O(1)` locations (exact count `17n + 42`) and `O(n^3 + n s)` size (tighter `O(n^2 + s)`).
