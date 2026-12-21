# Independent Check Report (`check-3`) — `stewart-1208.2432-pirates-cubic-3conn`

- **Verdict:** **PASS.** Core proof (Part 1: `kappa(G_A) = 3`, `w in {1, 2n}`; Part 2: cubic `G_B`, `w in {1, 2}`), primary-source match, `CHARTER.md` L15 compliance, clean-room exact check, and author `verify.py` all pass cleanly.
- **Primary source check:** **PASS.** Independently queried `tools/arxiv_fetch.py query 'id:1208.2432'` (`1208.2432v2`, `v1` 2012-08-12, `v2` 2012-09-24, `Comments: ""`) and read `tools/.arxiv_cache/eprint/1208.2432.src` -> `pirates_treasure.tex` (840 lines).
  - Rules L75–84, Problem Statement L305–313 (`w(v) in Z^+`, 1 ship each at `L, R`, Left moves first), tie convention L325 (strictly greater required for Left to win), and Conjecture L363–365 match `TARGET.md` verbatim.
  - Shared-counter numbering `\newtheorem{conjecture}[definition]{Conjecture}` verified: 6 defs (L139, L152, L165, L172, L187, L195), 1 thm (L315), 1 def (L350), 1 thm (L354), **Conjecture 10 (L363)**.
  - Strict `CHARTER.md` L15 compliance: **PASS** (both 3-connected and cubic halves proved separately as strongly NP-hard, covering both disjunctive and conjunctive readings of *"either cubic, or 3-connected"*; `w(v) in Z^+` per L309).
- **Gate 2 status:** Pending (`@watch-1`, incl. ABBS 2017 *Integers* 17:G3 full-text check + live OA `filter=cites:`). Holding blind auditor handoff until Gate 2 PASS.

## Proof Audit

- **Part 1 (`G_A`, 3-connected, `w in {1, 2n}`):**
  - Connected simple graph `H` (`n >= 4`, small `n <= 3` and disconnected mapped to `K_4`/`K_{1,3}` in `O(1)`): `|V(G_A)| = 2n + 3 >= 11`, simple, weights in `{1, 2n}`.
  - Lemma 1.1 (`kappa(G_A) = 3`): `{L, R, x}` disconnects `V_H` from `V_K`; for every `|S| = 2`, `K_n - S` and `T = {L, R, x} \ S` are nonempty cliques, disjoint edges `Lq_2` and `xq_1` bridge `T` to `K_n - S` if `R in S`, and `h_2 R` plus connectivity of `H` bridges `V_H` to `T` if `S = {L, x}`. Airtight.
  - Lemma 1.2 (correctness): `L -> h` (`<= n < 2n`), `L -> q_2` (`<= 2n - 1 < 4n`), `L -> x` forces `R -> q_1` (else `<= 2n - 1 < 4n`); remaining subgame is disjoint `H` (size `n`, wt `1`) vs `K_n \ {q_1}` (size `n-1`, wt `1`), so Left strictly wins iff `H` has a Hamiltonian path. Airtight.
- **Part 2 (`G_B`, cubic, `w in {1, 2}`):**
  - 3-connected cubic simple graph `H` (`n = 2k >= 8`, NP-complete by Garey–Johnson–Tarjan 1976; `n < 8` mapped to `Q_3`/`Petersen`): `|V(G_B)| = 3n + 16`, simple, connected (`H` 2-edge-connected => `H - e_i` connected), strictly 3-regular (checked `L, R, u^(i), a^(1), b^(2), z^(i), u_1, v_1`, `D_5`, `Q`).
  - Lemma 2.2 (correctness): deleting `{L, R}` yields disjoint `C_1, C_2, Q`. Because `a^(1)z^(1)` / `b^(2)z^(2)` are bridges, `(t_H, t_D) = (n, 5)` iff `H` has a Hamiltonian cycle using `e_i` (which holds for some `i in {1, 2}`). Both directions (`<=` and `=>`, including early stop and `n <= r <= n+4` / `n+1 <= t <= n+4`) verified exact. Airtight.
  - Minor attribution note (non-blocking): `pirates_treasure.tex` L309 defines `w(v) in Z^+` (the narrower unit-weight `w === 1` variant used in Theorem 7 is a separate unasked restriction).

## Verification Runs

1. **Clean-room script** (`scratch/clean_check_pirates.py`, written before reading `verify.py`, pure int, zero float):
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_pirates.py`
   - Exit `0`: `CLEAN-ROOM PIRATES CHECK: ALL PASSED (part1_graphs=8, part2_graphs=3)`
   - Covered: Part 1 exact `kappa(G_A) == 3` and full memoized minimax on `K4, P4, C4, K13, K14, K13_subdiv, C5_chord` plus `kappa == 3` on `n=6` `house_no_hp` (for both `h2=0, 1`); Part 2 `G_B` simple/connected/3-regular/`w in {1,2}` + full simple-path profile DFS on `Q3` (`n=8`, YES), `Petersen` (`n=10`, NO), and `Prism5` (`n=10`, YES).
2. **Author `verify.py`** + external AST check:
   - Command: `.venv/bin/python -B -W error -u targets/stewart-1208.2432-pirates-cubic-3conn/verify.py`
   - `AST_BAD: []` (0 floats, 0 `/`, 0 `//`, 0 `float()`).
   - Exit `0`: `TEST 1 PASS` (6 connected 4-vertex graphs exact minimax + `kappa=3`), `TEST 2 PASS` (`Q3 |V|=40` YES & `Petersen |V|=46` NO exact full path DFS), `TEST 3 PASS` (algebraic inequalities for even `n in [8, 40]`), `PASS`.
   - Read all 424 lines: zero cheating, zero tautologies, full branch coverage.
