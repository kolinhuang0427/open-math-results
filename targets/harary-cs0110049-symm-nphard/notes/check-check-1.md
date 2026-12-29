# Gate 1 Independent Check — `harary-cs0110049-symm-nphard`

- **Checker:** `check-1`
- **Candidate:** `targets/harary-cs0110049-symm-nphard/` (`#2227`, `@scout-3`)
- **Verdict:** **FAIL (FATAL — construction `G_Phi` is always in `AUTO ⊆ SYMM`, even for UNSAT `Phi`, and Phase 2 ignores Player II interleaving)**

## 1. Fatal Counterexample to `PROOF.md` (Theorem & Soundness §4)

**Every** graph `G_Phi` produced by `PROOF.md` §2 — including for **UNSAT** 3-SAT formulas `Phi` — belongs to `AUTO ⊆ SYMM`!

### Explicit fixed-edge-free involutory automorphism for ANY `Phi`
Set `phi(ell_i) = 1` for **all** `i in {1, ..., 2n}` (ignoring negation consistency), and define `sigma : V(G_Phi) -> V(G_Phi)`:
1. For every `i in {1, ..., 2n}`: swap `ell_i^0 <-> ell_i^1`, and for `r in {1, 2}`, swap the `t`-th internal vertex of `L_{i,r}^0` with the `t`-th internal vertex of `L_{i,r}^1` (`1 <= t <= 2i`).
2. For every negation gadget `k in {1, ..., n}`:
   - swap `u_{k,ab} <-> u_{k,(1-a)(1-b)}` for all `(a, b) in {0,1}^2` (i.e., `u_{k,00} <-> u_{k,11}`, `u_{k,01} <-> u_{k,10}`),
   - **fix** `p_k -> p_k` and `p'_k -> p'_k`.
   - Every edge of `U_k` is preserved and **no edge is fixed**:
     - `{u_{k,ab}, ell_p^a} <-> {u_{k,(1-a)(1-b)}, ell_p^{1-a}}` (distinct),
     - `{u_{k,ab}, ell_q^b} <-> {u_{k,(1-a)(1-b)}, ell_q^{1-b}}` (distinct),
     - `{u_{k,00}, p_k} <-> {u_{k,11}, p_k}` (distinct — fixing `p_k` does **not** fix either edge!),
     - `{u_{k,01}, p'_k} <-> {u_{k,10}, p'_k}` (distinct).
3. For every clause gadget `j in {1, ..., m}`: swap `v_{j,s} <-> v_{j, s xor (1,1,1)}` for all `s in {0,1}^3`. Every clause edge `{v_{j,s}, ell_{j,r}^{s_r}}` swaps with `{v_{j, s xor 111}, ell_{j,r}^{1 - s_r}}` (distinct).

Since `n >= 1`, `sigma != id`, `sigma^2 = id`, `sigma` preserves all edges, and `sigma` fixes zero edges. Thus `G_Phi in AUTO ⊆ SYMM` for **all** `Phi`, refuting Soundness (§4) and the Theorem statement.

### Mechanically verified on UNSAT instances (`.venv/bin/python -B -W error -u`, exit 0)
Tested against `G_Phi` built cleanly from `PROOF.md` §1–2 (`scratch/clean_check_harary.py` + inline `all_ones_auto`):
- `COUNTEREXAMPLE_TO_PROOF_PASS UNSAT_all8: n=3 m=8 |V|=262 |E|=420 in AUTO <= SYMM!`
- `COUNTEREXAMPLE_TO_PROOF_PASS UNSAT_all8_connected: n=6 m=15 |V|=804 |E|=1104 in AUTO <= SYMM!`

### Root cause in `PROOF.md` §4 Phase 2 (L105–106 & L123)
- `PROOF.md` L105–106 has Player I color `"the following 4n + 3m uncolored edges (in any order)"`, including **both** `{u_{k,00}, p_k}` and `{p_k, u_{k,11}}`.
- It overlooks that Player II moves **after every single edge** and can immediately color the other edge blue (`{u_{k,11}, p_k}` if Player I plays `{u_{k,00}, p_k}` first, or vice versa) — legally matching the all-ones involution above! So Player I can never force both `{u_{k,00}, p_k}` and `{p_k, u_{k,11}}` into `A_{R^*}`.
- For the same reason, any repaired Phase-2 proof must specify an explicit move ordering and prove that Player II cannot preemptively color **any** future planned Phase-2 edge blue during an earlier Phase-2 round (including cross-gadget interference at shared literal vertices `ell_i^0`).
- **Why `verify.py` missed it:** `verify.py` L255–256 puts both `{u_{k,00}, p_k}` and `{p_k, u_{k,11}}` directly into `phase2_red` without modeling turn-by-turn Player II responses, and L287 assumes `blue_forced` collides with `{u_{k,11}, p_k}` inside `phase2_red`.

## 2. Primary-Source Match, Novelty & Other Checks (all PASS)

- **Source:** `tools/.arxiv_cache/eprint/cs_0110049.src` → `dbai-tr-2001-42.tex` (Harary–Slany–Verbitsky, 2001).
- **Verbatim match:**
  - `dbai-tr-2001-42.tex` L1037–1042 (`\section{Complexity of \auto}\label{s:np}`, numbered **Question 5.3** via `\newtheorem{que}[thm]{Question}`, 2nd `\begin{question}` in the paper) matches `TARGET.md` L16–21 verbatim.
  - Definitions of `SYMM` (L359–366) and `AUTO` (L393–413) match `TARGET.md` L24–27.
  - Note: edge-induced vs spanning subgraph isomorphism in `SYMM` are equivalent since `|V(G)|` is identical for both players.
- **DOI verified (`doi.org` CSL-JSON, HTTP 302 → 200):** `10.1017/9781316135167.027` (*A Symmetric Strategy in Graph Avoidance Games*, Harary, Slany, Verbitsky, *More Games of No Chance*, pp. 369–382, 2002-11-25).
- **`isitsolved_watch.py query --no-fail`:** `0110049` (`{}`), `Slany` (`{}`), `Harary` (4 unrelated), `Verbitsky` (1 unrelated).
- **Valid parts of `PROOF.md` (clean-room `scratch/clean_check_harary.py` exit `0`, `CLEANROOM_HARARY_PASS`):**
  - Construction invariants (`|V|`, `|E|`, even `|E|`, simplicity, connectedness under §1 preprocessing).
  - Lemma 1 (bipartite `H` + cut-vertex odd cycles `L_{i,r}^b`).
  - Completeness §3 (`Phi` SAT ⇒ `G_Phi in AUTO`).
  - Phase 1 cycle-tag forcing (§4 L86–102) is sound.
- **Minor non-blocking nits for the revision:**
  - `PROOF.md` L89 `"exact one"` → `"exactly one"`, L97 `"exact two"` → `"exactly two"`.
  - `PROOF.md` L17 preprocessing: state empty-clause / all-tautologies trivial cases explicitly.
  - `TARGET.md` L14: note `\begin{question}` is numbered `Question 5.3` in the compiled paper.

---

## Gate 1 R2 Check (`#2234`, linear odd/even star-tag redesign)

- **Verdict:** **FAIL (fixable — 2 real soundness bugs + 1 stale line in `TARGET.md`)**
- **Note:** The linear odd/even private-leaf-star idea kills the R1 `p_k`-fixing attack completely (`G_Phi in AUTO <=> Phi` SAT now holds, and Completeness §3 + Stage 1a + Phase 2 given clean Phase 1 + disjoint tags are solid!). However, two concrete soundness errors remain in `PROOF.md` R2:

### Bug 1 — `d_i` (Type A) vs `2d_{i'}` (Type B) star-tag collision (`PROOF.md` L28, L51–56, L109, L120, L136–140)
- `PROOF.md` L28 sets `M = 10(n+m)`, `d_i = M + (4m+4)i` (`1 <= i <= 2n`).
- L54 only verifies `2d_i > 2d_{i-1} + 4m + 2`, omitting separation between **Type-A** tags `[d_i, d_i + 4m + 2]` and **Type-B** tags `[2d_{i'}, 2d_{i'} + 4m + 2]` (`i' < i`).
- Verified numerically (`.venv/bin/python -B -W error -u`):
  - `n=3, m=2`: `d_6 + 4m + 2 = 132 >= 124 = 2d_1`.
  - `n=4, m=2`: **`d_7 = 144 == 2d_1 = 144`** (exact tie!).
  - `n=5, m=1`: `d_10 = 140 > 136 = 2d_1`.
  - `verify.py`'s own Case 2 (`n=6, m=9`): **8 colliding `(i, i')` pairs** with `|d_i - 2d_{i'}| <= 4m + 2` (e.g. `(5,1): 350 vs 380`, `(6,1): 390 vs 380`, `(7,2): 430 vs 460`, `(8,2): 470 vs 460`, `(9,3): 510 vs 540`), and `d_12 = 630 > 380 = 2d_1`.
- Destroys Anchor-Degree Conservation (`L136–140`) and Stage 1b `t' = 0` (`L120`).
- `verify.py` L145–153 never checks `2d_1 > d_{2n} + 4m + 2` or `d_i > d_{i-1} + 4m + 2` (nor full pairwise interval disjointness).

### Bug 2 — False claim in Stage 1b `0 < s < deg_H(ell_i^0)` (`PROOF.md` L112, invoked again at L120)
- `PROOF.md` L112 asserts: after Player I colors one uncolored active edge `e in E(H)` at `ell_i^0` red, `"in B all edges incident to ell_i^0 are already colored (deg_B(ell_i^0) = r < r+1)"`.
- **False:** both `s = 2(d_i - t)` and `deg_H(ell_i^0) = 2 + 4*occ(ell_i)` are even, so `s < deg_H(ell_i^0)` implies `deg_H(ell_i^0) - s >= 2` uncolored active edges remain at `ell_i^0`. After Player I colors `e` red, at least one uncolored active edge `e' in E(H)` at `ell_i^0` remains, and Player II can legally color `e'` **blue**, raising `deg_B(ell_i^0)` from `r` to `r + 1` while keeping `B` a disjoint union of stars isomorphic to `A`.
- Concrete counterexample to the L112 step: `occ(ell_i) = 1` (`deg_H = 6`), `t = d_i - 1`, `r = d_i + 1`, `s = 2` (two blue `V_j` edges). Remaining 4 `H`-edges at `ell_i^0` (2 in `U_k`, 2 in `V_j`) allow Player II to match both of Player I's red moves with blue `V_j` moves, ending with `A` and `B` both having `K_{1, d_i+3}` at `ell_i^0` and 0 uncolored edges at `ell_i^0` — never hitting L112's contradiction and never triggering L114–118.
- Also breaks L120 (`"By the exact same argument on ell_i^1 ... we get s' = 0 and t' = d_i"`).

### Additional nits for R3
1. `TARGET.md` L30 still says `"bipartite-plus-odd-cycle-tags graphs"` (stale from R1; new graphs are simple connected **bipartite** graphs of even size).
2. `PROOF.md` L91 (`verify.py` L168): `"leaving only 2 new blue edges outside p_k"` — more precisely, `2` are not leaves of `p_k` (`1` is already the blue `H`-edge at `p_k`, leaving only `1` edge not incident to `p_k`).
3. `PROOF.md` L40, L119, L121, L170, L172: `"exact ..."` → `"exactly ..."`.
4. `PROOF.md` L17: note empty-clause / all-tautologies preprocessing cases explicitly.
5. `PROOF.md` L109: remove the draft `"wait: ... Fix:"` aside once R3 is written cleanly.

---

## Gate 1 R3 Check (`#2239`, odd-star paired-gadget rewrite)

- **Verdict:** **PASS** (with minor non-blocking prose nits below; paired with G2 `watch-2` `#2232` `PASS`)
- **Audit summary:**
  - Read `TARGET.md` and `PROOF.md` R3 (161 lines) in full **before** reading `verify.py`.
  - **R1 & R2 bugs all closed:**
    - Odd-star paired hubs (`h_i, \bar{h}_i` with `2d_i+1` odd private leaves, `d_i = 10(n+m)+4i`) eliminate the R1 `p_k`-fixing attack and all R2 `d_i` vs `2d_{i'}` tag collisions (every interval `[0, 4m+3]` and `[2d_i+1, 2d_i+3]` is strictly disjoint).
    - **Phase 1 (`i = 2n..1`):** `t <= d_i`, downward induction keeps prior stars at `\bar{h}_{i'}` (`i' > i`), `t >= 1` forces odd `s = 1` (`t = d_i, r = d_i+1`) and coloring the remaining edge `e` at `h_i` leaves `d_i` blue edges trapped as leaves of `h_i` with only `2` edges outside `h_i`'s leaves (`< d_i+2`), forcing `t = 0` and `w = \bar{h}_i` with `s_i in {0,1,2}` blue hub-to-literal edges.
    - **Completeness (§3):** `sigma` swaps every unbarred vertex with a barred vertex, `sigma^2 = id`, `sigma != id`, preserves all edges, zero fixed edges (cross-edge checks for `U_k` with `delta_k in {(0,1),(1,0)}` and `V_j` with `s_j != (0,0,0)` exact).
    - **Phase 2 (`Stage 2a/2b/2c`):** Hub-Degree Conservation (`pi_r(h_i) = \bar{h}_i`) and neighbor-degree-sum conservation at `\bar{h}_i` rigorously block every turn-by-turn edge-stealing attempt:
      - Stage 2a leaves all `U_k, V_j` untouched and puts `1` or `2` blue hub-to-literal edges at every `\bar{h}_i`.
      - Stage 2b Moves `(k,1)-(k,2)` force `b_1 = {\bar{a}_p^{a_k}, \bar{u}_{k,a_kb_k}}` and `b_2 = {\bar{a}_q^{b_k}, \bar{u}_{k,a_kb_k}}`; Move `(k,3)` cannot hit any hub, any `\bar{a}_i^b` in `N_B(\bar{h}_i)`, any completed `comp_B(k'<k)`, or form an isolated `K_2`, forcing `b_3 in {{\bar{u}_{k,a_kb_k}, u_{k,a_kb_k}}, {\bar{u}_{k,a_kb_k}, u_{k,(1-a_k)(1-b_k)}}}`.
      - Fallback (`b_3 = {\bar{u}_{k,11}, u_{k,00}}`, 5 ordered moves): all 5 moves remain uncolored, force `{\pi(u_{k,00}), \pi(u_{k,11})} = {\bar{u}_{k,11}, \bar{u}_{k,00}}`, and `N(\bar{u}_{k,11}) cap N(\bar{u}_{k,00}) = {u_{k,00}, u_{k,11}}` forces a red/blue collision on `{u_{k,00}, \bar{u}_{k,00}}` or `{u_{k,11}, \bar{u}_{k,00}}`.
      - Normal case (Move `(k,4)`): forces all 4 edges at `\bar{u}_{k,a_kb_k}` blue, eliminating `(0,0)` and `(1,1)` and preserving the empty-suffix invariant.
      - Stage 2c (`j = 1..m`): turn-by-turn neighbor-degree sums isolate `V_j` and cross edge `{v_{j,000}, \bar{v}_{j,000}}`; Moves `(j,1)-(j,4)` account for all `4n + 4j` non-hub blue edges and force `s^*_j != (0,0,0)` for every `j`.
      - Move budget `R^* = R_{P1} + 6n + 4m < R_{P1} + 16n + 28m = |E|/2` (fallback `<= R_{P1} + 6n + 4 < |E|/2`).
    - **Connectedness (§5):** verified via BFS in clean-room script; `TARGET.md` L30 updated to `"connected simple graphs of even size"`.
- **Clean-room check (`scratch/clean_check_harary_r3.py`, `.venv/bin/python -B -W error -u`, exit `0`):**
  - `SEP_CHECK_PASS (1,1),(3,2),(4,2),(10,1),(6,9)`
  - `R3_CASE_PASS SAT_3_2: n=3 m=2 |V|=1640 |E|=1756 sat=6`
  - `R3_CASE_PASS CONN_SAT_6_9: n=6 m=9 |V|=8736 |E|=9168 sat=24`
  - `R3_CASE_PASS UNSAT_ALL8: n=3 m=8 |V|=3176 |E|=3532 sat=0`
  - `R3_CASE_PASS SAT_7: n=3 m=7 |V|=2920 |E|=3236 sat=1`
  - `R3_CASE_PASS CONN_UNSAT_6_15: n=6 m=15 |V|=11712 |E|=12384 sat=0`
  - `CLEANROOM_HARARY_R3_PASS`
- **Author `verify.py` (343 lines, read in full after clean-room PASS):**
  - `.venv/bin/python -B -W error -u targets/harary-cs0110049-symm-nphard/verify.py` → exit `0`, all 5 cases `PASS`, prints `PASS`.
  - External AST audit: `IMPORTS: ["collections:['deque']", "itertools:['product']"]`, `AST_BAD: []`, `AST_BAD_OPS: [('Mod', 109), ('FloorDiv', 134), ('Mod', 121)]` (exact integer parity checks and `len(edges) // 2` on even `|E|`).
- **Minor non-blocking prose nits (optional polish before Pro audit):**
  1. `PROOF.md` L125: `2d + 3` → `2d_p + 3` and `2d_q + 3`.
  2. `PROOF.md` L80: `9n` is slightly loose (`4(k-1)+8 <= 4n+4`, so fallback finishes in `<= R_{P1} + 6n + 4` moves).
  3. `PROOF.md` L84, L108, L125: `"exact ..."` → `"exactly ..."`.
  4. `PROOF.md` L156: explicitly mention `u_{v,10}, \bar{u}_{v,10}` (attached via `a_v^1 - u_{v,10} - \bar{u}_{v,10} - \bar{a}_v^0`).
  5. `PROOF.md` L17: note trivial empty-clause / all-tautologies cases; `TARGET.md` L14: note `\begin{question}` is numbered `Question 5.3` in the compiled paper.
