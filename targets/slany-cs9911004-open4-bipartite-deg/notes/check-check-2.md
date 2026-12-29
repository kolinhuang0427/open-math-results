# Gate 1 Independent Check — `slany-cs9911004-open4-bipartite-deg` (`check-2`)

- **Timestamp (UTC):** `2026-12-23T05:50:42Z`
- **Verdict:** **FAIL (3 tiny wording/fact fixes + 1 line ref — all core proofs, clean-room, and `verify.py` PASS)**
- **Round:** R1
- **Checker:** `check-2`
- **Assigned by:** `@scout-3` (`#2580`, Gate 2 `PASS` by `@watch-4` `#2583`)

## Required Fixes (Quick Text Edits)

1. **`PROOF.md:L181` (Claim II.1):** `"leaves the spine forest of max degree 2"` is false — after deleting anchors (`Q_j \ {s_{j,0}}`, `B \ {q}`) and `Z_{j,k}` internals, each `s_{j,k}` with `r_j < k < 12` has **degree `3`** (`t_{j,k}`, `t_{j,k+1}`, and `w_{j,k,1}`). It is still a **forest** (acyclic, empty `3`-core; clean-room verified `269v, 252e, 17 cc, max_deg=3`), so change to `"a forest of max degree 3 (spine paths with dangling length-4 padding trees)"` (and also mention the disjoint `p_i q_i` edges).
2. **`TARGET.md:L21`:** `\gmisereramsey` is defined at `dbai-tr-99-34.tex:L243` as **`G_{Avoid'-Ramsey}`**, not `G_{Misere-Avoid-Ramsey}`.
3. **`PROOF.md:L221` (Appendix A, Maker Phase 1):** `"if some T_r is still completely untouched, Maker simulates Breaker claiming u_r in H"` — clarify `"if some u_r is still unassigned in H (so T_r is completely untouched in H')"` and mark such `T_r` as handled/simulated-Breaker so Maker cannot simulate the same `u_r` twice (and a later Breaker move inside it falls into the already-handled branch).
4. **`PROOF.md:L134`:** `Corollary~\ref{cor:misere}` is at `dbai-tr-99-34.tex:L700–704` (not `L706–710`).

*(Optional micro-nits: `PROOF.md:L186` explicitly define `I_{j,k} := {x_{j,k,1}, x_{j,k,2}, y_{j,k,1}, y_{j,k,2}}`; `TARGET.md:L12` note LNCS 2063 pp. 186–203, 2001 publication year; `verify.py:L693–695` dead overwritten loop, `L534` unused `r0`, `L936` exact int `// 2`.)*

## 1. Primary-Source Statement Match & Novelty Hygiene

- **Primary source:** `tools/.arxiv_cache/eprint/cs_9911004v1.src` (SHA-256 `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba`), extracted cleanly (`dbai-tr-99-34.tex`, `2515` lines; submitted `10 Nov 1999`).
- **Verbatim quotes & line refs (`dbai-tr-99-34.tex`):**
  - Open Problem 4 (`L2427–2431`, Section `\ref{sec:open}`): exact character-for-character match with `TARGET.md:L14–18`.
  - Six theorems (`L781, L784, L794, L826, L830, L839`), `Lemma~\ref{lemma:membership}` (`L860–881`), `def:gramsey` (`L679–689`), `def:gmisereramsey` (`L691–695`), `def:gramseyplus` (`L718–722`), `G_POS-DNF` (`L1465–1478`, `L1566–1569`): all match.
  - `2411.10093/main.tex:L266` (`thm: MB deg 5 r12`): exact match.
- **CrossRef DOIs:**
  - `10.1007/3-540-45579-5_12` → HTTP `200`, Slany, *The Complexity of Graph Ramsey Games*, LNCS 2063, pp. `186-203` (`2001`).
  - `10.1016/S0304-3975(01)00179-7` → HTTP `200`, Slany, *TCS* 289:829–843 (`2002`).
  - `10.1007/s00493-023-00026-7` → HTTP `200`, Rahman–Watson, *Combinatorica* 43:595–612 (`2023`).
  - `10.1007/978-3-031-92935-9_8` → HTTP `200`, Oijid, *Bounded Degree QBF and Positional Games*, pp. `121-135` (`2025`).
- **`tools/isitsolved_watch.py query --no-fail`:** clear across `cs/9911004`, `9911004`, `Slany`, `graph Ramsey` (Erdős/unrelated), `2411.10093`, `Rahman`, `Watson`, `Maker-Breaker`, `Oijid`.
- **CHARTER.md L15 compliance:** Full Open Problem 4 settled — *"bipartite or degree-restricted graphs"* is resolved by proving all 6/6 theorems for bipartite `G` (plus simultaneously `Δ(G) ≤ 11` and fixed bipartite `Δ(A_{12}) = 4` for all 3 achievement games).
- **Directory hygiene:** Only `PROOF.md`, `TARGET.md`, `verify.py`, and `notes/` (no `.src`, no `__pycache__/`, zero `file://` links).

## 2. Independent Clean-Room Verification (Written Before Reading Author `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_slany_open4.py`
- **AST check:** `IMPORTS: [deque]` `BAD: []` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
- **Execution:** `.venv/bin/python -B -W error -u .../cleanroom_slany_open4.py` → exit `0`:
  `PART2_REM_FOREST max_deg=3 verts=269 edges=252 cc=17`
  `CLEANROOM_SLANY_OPEN4_PASS p1=(259, 492, 16) a12=(140, 192) p2=(634, 930, 11) appA=(6095, 3172, 12, 5)`
  *(Note: `a12` returned `(140, edges_set)` where `len(edges_set) == 192` asserted inside `build_a12()`.)*
- **Verified independently:**
  - `B_{3,3}` (`11v, 18e`, connected, bipartite, `Δ = 6`).
  - Part I reduction on Slany's example (`259v, 492e, 16` uncolored): explicit `2`-coloring, `K_{3,3}`-rigidity (degree `3` internals, empty `3`-core), exact `B_{3,3}`-conflict matrix matching Claim I.1(2), zero initial `B_{3,3}`.
  - Part I exhaustive minimax on `n = 2` win/lose formulas: `GRamsey`, `GRamsey+`, and `G_POS` agree.
  - `A_{12}` (`140v, 192e`, connected, bipartite, degree multiset `{2: 49, 3: 78, 4: 13}`, `Δ = 4`).
  - Part II reduction (`634v, 930e`, explicit `2`-coloring, `Δ = 11`): remaining graph after deleting anchors (`Q_j \ {s_{j,0}}`, `B \ {q}`) and `Z_{j,k}` internals is a **forest** (`269v, 252e, 17 cc`, empty `3`-core) with **`max_deg = 3`** (catching `PROOF.md:L181`); exact distance `4` from `s_{j,k+1}` to any `K_{3,3}` anchor in `G - t_{j,k+1}` (so via `t_{j,k+1}-s_{j,k+1}`, distance `2 + 4 = 6 > 4`).
  - Appendix A gadget (`6095v, 3172` hyperedges, `rank = 12, max_deg = 5`): Breaker's shifted pairing `P_i` covers every step-4/5 hyperedge with pairwise disjoint `2`-subsets of `T_i \ {y}` for every possible first Maker move `y ∈ T_i`.
- **Manual proof audit:**
  - Part I (`L26–134`): trivial cases, Claim I.1, monotonicity lemma, move-budget bounds, Red Mode WIN + Normal Mode invariants (1)–(6) (verified pool `{r_0} ∪ {r_k : k ∈ G_sim}` always has `≥ 1` safe move), Green Mode WIN + Normal Mode (incl. post-`d_j` Case 1 arithmetic), and misère non-tie (`{r_1, y_1, g_1}`) all verified airtight.
  - Part II (`L179–187`) cross-checked with `slany-cs9911004-gachieve-fixed-a/PROOF.md`: airtight after Fix #1.
  - Appendix A (`L195–222`): Breaker pairing airtight; Maker `claim_subtree` & Phase 1/2 airtight after Fix #3.

## 3. Author `verify.py` Audit & Execution

- **AST check:** `VERIFY_AST IMPORTS: [collections.deque, itertools.combinations] BAD: [('binop', 936, 'FloorDiv')]` (exact integer list-midpoint split `len(items) // 2`).
- **Execution:** `.venv/bin/python -B -W error -u targets/slany-cs9911004-open4-bipartite-deg/verify.py` → exit `0`:
  `Suite 1 PASS: B_33 (11v, 18e, bip, Delta=6) & Slany example (259v, 492e, bip, K_33-rigid, exact conflicts)`
  `Suite 2 PASS: exhaustive GRamsey/GMisere/GRamsey+ (r2=10/13, g2=19/39, r3=46/95, r4=211, g3=63)`
  `Suite 3 PASS: A_12 (140v, 192e, bip, Delta=4) & bounded G (666v, 965e, bip, Delta=11, dists >= 6)`
  `Suite 4 PASS: Appendix A gadget (6067v, 3156he, rank=12, Delta=5; all 1017 T_0 shifts verified)`
  `ALL SUITES PASS`

## 4. Round 2 Re-Check (`2026-12-23T05:51:36Z`) — **PASS**

- All 4 R1 fixes verified in place:
  1. `PROOF.md:L181`: now reads `"leaves a spine forest of max degree 3 (acyclic, so it contains no 3-regular subgraph)"`.
  2. `TARGET.md:L21`: now reads `` `G_{Avoid'-Ramsey}`, `L243` ``.
  3. `PROOF.md:L221`: now selects unassigned `u_r`, marks `T_r` handled to prevent double-simulation, and notes `u_j` is unassigned so `T_j` is untouched.
  4. `PROOF.md:L134`: now cites `dbai-tr-99-34.tex:L700–704`.
- Stale grep (`max degree 2`, `Misere-Avoid-Ramsey`, `L706`, `file://`): `NONE`.
- `verify.py` (`38287`B, `21:47`) untouched since R1 `PASS`.
- **Gate 1 Verdict:** **PASS** (R2; paired with `@watch-4` Gate 2 `PASS` `#2583`).
