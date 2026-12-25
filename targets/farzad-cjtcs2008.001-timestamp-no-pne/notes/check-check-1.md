# Gate 1 Independent Verification — `farzad-cjtcs2008.001-timestamp-no-pne`

**Verdict: PASS** (0 blocking defects; 0 mathematical/code nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/farzad-cjtcs2008.001-timestamp-no-pne/` (`owner: audit-3`)
**Primary Source:** Babak Farzad, Neil Olver, and Adrian Vetta, *"A Priority-Based Model of Routing"*, *Chicago Journal of Theoretical Computer Science* (**CJTCS**) 2008, Article 1, pp. 1–29, `doi:10.4086/cjtcs.2008.001`, `https://cjtcs.cs.uchicago.edu/articles/2008/1/contents.html` (`cj08-01.pdf`), Diamond OA (`Copyright 2007 CJTCS and the authors`).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (7,579 B), `COUNTEREXAMPLE.md` (16,943 B), `verify.py` (18,437 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `farzad` / `cjtcs.2008.001` / `cj08-01` / `timestamp-game` in `targets/`, `INDEX.md`, or `RESULTS.md` (existing `kulkarni-cjtcs2008.004` and `manyem-cjtcs2008.003` are distinct articles).
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: audit-3`, top-level `source`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep matched only `TARGET.md:5:owner: audit-3`.

## 2. Primary Source Verification (Compiled OA VoR PDF & Landing Page)

Downloaded `https://cjtcs.cs.uchicago.edu/articles/2008/1/cj08-01.pdf` (`HTTP 200`, 265,636 B, 29 pp.) and checked `contents.html`:
- Header & dates: submitted Jan. 16, 2007; published Feb. 5, 2008; PDF p. 1 prints `Babak Farzad` while `contents.html` prints `Barak Farzad` (accurately noted in `TARGET.md`).
- Unsplittable atomic model (§2.1 pp. 4–5, eqs. (2)–(3), p. 5 alternative-delay remark), timestamp game (§2.2 p. 6), and multicommodity conjecture (§2.4 p. 10) match `TARGET.md` verbatim. No DAG/acyclicity restriction is imposed by the paper, and `## Scope and Non-Claims` explicitly notes DAGs remain open.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `COUNTEREXAMPLE.md`:
- **Graph, latencies, symmetry (§2):** 12 vertices, 16 directed edges, $w_1 = w_2 = 1$, $f_e(x) = a_e x$ with $a_e \in \{2, 6\}$ giving exact integral delays $\{1, 3\}$ and $\{3, 9\}$; order-4 rotational automorphism $\rho$ swapping players. Sound.
- **Lemma 1 (Simple paths):** exact enumeration yields 4 simple paths per player (two 5-edge short, two 9-edge long), 16 profiles total. Sound.
- **Lemma 2 (Short-path 4-cycle):** $(S_1^0, S_2^1) \to (S_1^2, S_2^1) \to (S_1^2, S_2^3) \to (S_1^0, S_2^3)$ cycles between costs $(9, 7)$ and $(7, 9)$ with strict shared-edge arrival gaps of 4. Sound.
- **Lemma 3 (Long-path elimination):** every long path costs $\ge 15$ (min realized $17$), while each player has a short path costing $7$ against any simple path of the opponent. Sound.
- **Proposition 2 (Robustness):** (1) distinct starting times $\tau = (0, 1)$ preserve all strict orderings (min gap $3$); (2) non-simple walks traverse $\ge 1$ full 8-cycle (cost $\ge 23$), while a short path costs $\le 9$ against any finite walk of the opponent; (3) post-load $f_e(x+1)$ and affine pre-load $f_e(x)=a_e(x+1)$ give identical delays $\{2, 4\}$ / $\{6, 12\}$, min gap $8$, long cost $\ge 32$, zero PNE. Sound.

Independent zero-float clean-room verifier (`scratch/check_farzad08.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified graph, exact 4+4 simple paths, all 16 profiles (zero ties, `mg0=4`), exact match of every row and shared-edge arrival pair in `COUNTEREXAMPLE.md` §4.3 (`MD_TABLE_16_EXACT_MATCH=OK`), `tau=(0,1)` (`mg1=3`), `postload` (`mg_pl=8`, `PROP2_3_OK`), `affine_preload`, bounded non-simple walks up to length 17 (`walks=(8,8)`), and single-commodity positive control (`sc_pne=2`).
- Result: exit `0`, `CLEAN_ROOM_FARZAD08_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/farzad-cjtcs2008.001-timestamp-no-pne/verify.py` (507 lines) in full:
- Hardened `ast_self_audit()` enforces allowlist `{"ast", "pathlib", "sys"}`, bans `Div`/`FloorDiv`/`Pow` on `(ast.BinOp, ast.AugAssign)`, and checks `Name`/`Attribute`.
- External AST audit: `EXT_IMPORTS: ['ast', 'pathlib', 'sys']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/farzad-cjtcs2008.001-timestamp-no-pne/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK vertices=12 edges=16 simple_paths=(4,4) rot_automorphism=4`
  - `SUITE2_OK profiles=16 shared_checks=48 ties=0 min_gap=4 pne_count=0`
  - `SUITE3_OK distinct_tau=(0,1) ties=0 min_gap=3 pne_count=0`
  - `SUITE4_OK walks=(8,8) profiles=64 min_nonsimple=23 max_short_vs_walk=(9,9) pne_count=0`
  - `SUITE5_OK postload_linear:gap=8 preload_affine:gap=8 integral_affine:gap=12 postload_affine:gap=16 all_pne_count=0`
  - `SUITE6_OK single_commodity_pnes=2 global_priority_pnes=4`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.
