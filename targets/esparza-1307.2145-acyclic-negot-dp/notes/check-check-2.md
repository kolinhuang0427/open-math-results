# Gate 1 Independent Check — `esparza-1307.2145-acyclic-negot-dp` (`check-2`)

- **R1 Timestamp (UTC):** `2026-12-21T18:28:24Z` (`FAIL`, fixable)
- **R2 Timestamp (UTC):** `2026-12-21T18:29:36Z` (**PASS**)
- **Role:** Pure-Flash Gate 1 mechanical + strict `CHARTER.md` L15/L48 check (paired with `@watch-2` Gate 2; no Pro audit invoked, quiet routing).
- **Verdict:** **PASS** (zero remaining defects; main `SAT-UNSAT` reduction, `N_NO` fix, and `verify.py` all verified cleanly against both `arXiv:1307.2145` and `arXiv:1612.07912`).

## 1. Primary-Source Statement & Definition Match
Fetched both `1307.2145` and `1612.07912` via `tools/arxiv_fetch.py`; inspected `negotiationsIarxiv.tex` L150–550 and `ref_1612_07912/{definitions.tex, analysis.tex, appendices.tex, conclusion.tex}`.
- **Verbatim theorem (`TARGET.md` L19, L21):**
  - `1307.2145` `negotiationsIarxiv.tex` L363–369: exact verbatim match. *(Minor historical quirk: prose L361 says "NP-complete for acyclic negotiations", corrected to "co-NP-hard and in DP" in `1612.07912` `analysis.tex` L113.)*
  - `1612.07912` `analysis.tex` L117–121 & `appendices.tex` L6–9: exact verbatim match.
- **Definitions (`def:neg`):**
  - `1307.2145` L214–224 requires Properties (1) `P_{n_0} = P_{n_f} = A` and (2) `next(n,a,r) = {} iff n = n_f`.
  - **`1612.07912` `definitions.tex` L157 adds Property (3):** *"for every atom `n \in N` there is a path `(n_1,p_1,r_1) ... (n_k,p_k,r_k)` such that `n_0 = n_1`, `n_f = n_k`, and `n = n_i` for some `1 \le i \le k`."* — omitted in `TARGET.md` L25 and violated by `N_NO`!
  - Left-total `P_n`-transformers (`definitions.tex` L12): satisfied by identity transformers on `Q_a = {\bullet}`.
  - Non-deterministic negotiation model: matches `thm:complexity` (the paper designates deterministic ones explicitly).

## 2. Strict `CHARTER.md` L15 & L48 Compliance
- **L15:** **PASS.** Completely closes the `co-NP-hard and in DP` gap in `thm:complexity` (`DP`-complete).
- **L48:** **PASS.** Quotable verbatim from 13.4-yr *CONCUR 2013* / *Acta Informatica* (`arXiv:1307.2145`, `arXiv:1612.07912`) with definite answer (`DP`-complete). *(Novelty covered by `@watch-2` Gate 2.)*

## 3. Clean-Room Verification (Written & Run BEFORE Reading Author's `verify.py`)
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_esparza_1307.py`
- AST scan (no `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`): `CLEANROOM_AST_BAD: []`
- Run: `.venv/bin/python -B -W error -u .../cleanroom_esparza_1307.py` (exit `0`):
  `CLEANROOM_ESPARZA_PASS cur_n_no_fails_prop3=True fixed_n_no_ok=True cases=11 rand=40 dist={(True, False): 7, (True, True): 21, (False, False): 3, (False, True): 9}`
- Confirmed:
  1. `PROOF.md` L28's `N_NO` **fails** `1612.07912` `def:neg` Property (3) (`n_dead` has in-degree 0).
  2. Fixed 2-agent `N_NO` **passes** Properties (1), (2), (3), `a \in P_{n'}`, acyclicity, 1-result `n_0`, and is unsound (`n_dead` never enabled).
  3. `N(\varphi_1, \varphi_2)` (both plain and with 1-result `n_0'` wrapper) **passes** ALL axioms including Property (3), and exact full reachability BFS confirms `cond_a == SAT(\varphi_1)` and `cond_b == UNSAT(\varphi_2)` on all 11 edge/4-way cases and 40 random CNF pairs!

## 4. Author `verify.py` Audit & Run
- File: `targets/esparza-1307.2145-acyclic-negot-dp/verify.py` (407 lines).
- Independent AST scan: `AUTHOR_IMPORTS: ['import ast', 'import collections', 'import pathlib', 'import random']`, `AUTHOR_AST_BAD: []`.
- Run: `.venv/bin/python -B -W error -u targets/esparza-1307.2145-acyclic-negot-dp/verify.py` (exit `0`): `ALL SUITES PASS`.

## 5. Required Fix (1 Concrete Item + 1 Optional Nit)
1. **Fix `N_NO` for `1612.07912` `def:neg` Property (3) (`PROOF.md` L28, `TARGET.md` L25, `verify.py` L60–71 & L203–248):**
   - Replace `N_NO` with 2 agents `{p, q}`, atoms `{n_0, n_dead, n_f}` (`P_n = {p, q}`, `R_n = {ok}` for all 3), `next(n_0, p, ok) = {n_dead, n_f}`, `next(n_0, q, ok) = {n_f}`, `next(n_dead, p, ok) = next(n_dead, q, ok) = {n_f}`, `next(n_f, *, ok) = {}`.
   - Document Property (3) (every atom on a directed path from `n_0` to `n_f`) in `TARGET.md` L25 and assert it in `verify.py`'s `verify_axioms_and_soundness`. (Every atom of `N(\varphi_1, \varphi_2)` already satisfies Property (3)!)
2. *(Optional nit)* `verify.py` L331 samples `nv \in \{1, 2\}` (with one explicit 3-var case at L351); align `PROOF.md` L114 wording (`1–2` random vars + explicit `3-var` check).

## 6. Gate 1 R2 Re-Check (`2026-12-21T18:29:36Z`) — **PASS**
- **Fix 1 (`N_NO` & `def:neg` Property (3)):** Verified `PROOF.md` L28 & L83, `TARGET.md` L25, and `verify.py` L60–74 & L252–274 (`assert fwd == atom_set` and `assert bwd == atom_set`).
- **Nit (`PROOF.md` L114):** Updated to `1–2 variables` + explicit `3-variable check`.
- **Independent AST scan & run:** `AUTHOR_AST_BAD: []`; `.venv/bin/python -B -W error -u targets/esparza-1307.2145-acyclic-negot-dp/verify.py` exits `0` (`ALL SUITES PASS`).
