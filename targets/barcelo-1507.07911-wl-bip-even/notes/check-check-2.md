# Gate 1 Independent Check — `barcelo-1507.07911-wl-bip-even` (R1)

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T21:55:48Z`
- **Verdict:** **`PASS`** (zero blocking issues; 3 tiny optional docstring/metadata nits below).

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Inspected `tools/.arxiv_cache/eprint/1507.07911/pathsjournalrevised.tex` (`4265` lines, `v4`, `2015-10-05`, `Comments: 39 pages`, no `Journal-ref:` on `abs/1507.07911`).
  - `L396–404` (undirected-graph database representation), `L429–444` (WL grammar), `L448–536` (path/walk semantics incl. `ExistsT` clauses 1–3 and `ExistsPi` clauses 1–2), `L3663–3667` (`(B)` and `(C2)` conjecture), and `L4171–4174` (Conclusions restatement) match `TARGET.md` L21–32 **verbatim**.
  - Aside at `L3700–3707` confirmed (RL formula for connected odd-size graphs asks for a Hamiltonian path of even edge count, which fails on $K_{1,4}$).
- **CrossRef DOI:** `10.2168/LMCS-11(4:1)2015` → Pablo Barceló, Gaelle Fontaine, Anthony Widjaja Lin, *Expressive Path Queries on Graph with Data*, *Logical Methods in Computer Science*, Volume `11`, Issue `4`, `2015-10-05`, `c=5`.
- **`isitsolved_watch.py query --no-fail`:** Checked `1507.07911` (`0`), `Barcelo` (`0`), `Fontaine` (`1` open + `3` outclaim + `2` report, all unrelated), `Hellings` (`26` open + `5` outclaim + `1` program + `1` receipt + `3` report, all unrelated), `walk logic` (`2` conjecture + `1` program + `1` report, all unrelated).
- **CHARTER L15/L48 scope:** Complete exact settlement in **both** graph models: **Theorem 1 (YES)** for both `(B)` (incl. disconnected & self-loops) and `(C2)` (all nonempty incl. $|V|=1,2$ & self-loops; `Empty` disjunct noted for $V=\emptyset$) on undirected graphs (`L396–404`), refuting `L3667`; **Corollary 1** (order-invariant $\mathrm{MSO}_1$ on connected undirected $|V|\ge 3$); **Theorem 2 (NO)** for underlying `(B)` and weak-connectivity `(C2)` on general directed graphs over $\Sigma = \{a\}$. Strong connectivity+even and no-directed-odd-cycle cleanly excluded as non-claims.

---

## 2. Independent Mathematical Audit (`PASS`)

- **Helpers (`PROOF.md` §1):** `exists v`, `Edge`, `NeqEdge`, `Reach` (symmetric $E$ + length-$1$ walk), `DegGe2`, `Loopless`, `Connected`, `Exactly2`, `Ge3` all valid WL formulas with fresh variables and injective $\kappa$.
- **Lemma 1 (3-Bounce Subset Encoding, `PROOF.md` §2.1):**
  - `Mark_2` (9 positions, 6-edge core `[t_1, t_7]`, flanked by $t_0, t_8 \notin \{v, w\}$) and `G(v_j)` (11 positions, 2-edge flanks $\{v_j, a_j\}$, 6-edge core $\{v_j, b_j\}$, simple connectors $P_j$ of length $\ge 1$): maximal non-core edge run $\le 2 + 1 + 2 = 5 < 6$ (tight when $|E(P_j)| = 1$, $a_j = v_{j+1}$, $a_{j+1} = v_j$). Soundness & completeness airtight.
  - `Mark_1` (7 positions, 6-edge run `[t_0, t_6]`) and `H(v_j)` (11 positions, $\deg_{C'}(u_j) \ge 2$ since $C'$ connected and $|V(C')|\ge 3$, simple connectors $P_j$ of length $\ge 0$): non-core run $\le 4$ ($|E(P_j)|=0$), $\le 5$ ($|E(P_j)|=1$), $\le 3$ ($|E(P_j)|\ge 2$), all $< 6$. Exact length $7$ prevents swapping $u_j, v_j$ inside the core. Airtight.
- **Theorem 1(a) `(B)` (`PROOF.md` §2.2):** `Loopless` catches self-loops; `exists pi_2` nested inside `forall r` colors each component independently; $|V(C)|\le 2$ loopless is $K_1$/$K_2$ (bipartite, vacuous); $|V(C)|\ge 3$ extends 2-coloring of $C[V_2(C)]$ uniquely to leaves $V_1(C)$ (each neighbor lies in $V_2(C)$). Airtight.
- **Theorem 1(b) `(C2)` (`PROOF.md` §2.3):** Handles $|V|=1,2$ directly; for connected $|V|\ge 3$, `CoversAll(pi)` + `First`/`MinFirst`/`MaxFirst`/`NextFirst` orders $V$ bijectively by first occurrence, and `InS(pi_2, pi_1, t)` encodes alternating odd/even membership (`b_1=1, b_{k+1}=1-b_k, b_n=0 \iff n$ even). Airtight.
- **Corollary 1 (`PROOF.md` §2.4):** Single outer covering walk + fresh `(pi_{2,X}, pi_{1,X})` per `exists X` + `Edge`/`Sim`/`<` captures all order-invariant $\mathrm{MSO}_1$ on connected undirected $|V|\ge 3$. Airtight.
- **Theorem 2 (`PROOF.md` §3):** `H_m` ($3m$ nodes, underlying $C_{3m}$, bipartite iff $m$ even, max directed walk length $2$). Exact WL-to-`FO(E)` translation `T(phi; tau, sigma)` covers all 7 WL grammar clauses (incl. `ExistsT` clauses 1–3 and alpha-renaming against re-quantification). Self-contained $q$-round EF game ($R_i = 4^{q-i}$, $r = q \cdot 4^q + 1$, $2R_0+1 < 6r$, Case 1 triangle inequality $2R_{i+1} < R_i = 4R_{i+1}$, Case 2 $i(2R_{i+1}+1) < q \cdot 4^q < 2r < 2r+1$, $R_q = 1$ partial digraph isomorphism). Airtight.

---

## 3. Clean-Room & Author `verify.py` Verification (`PASS`)

- **Clean-room script (written BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_barcelo_1507.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
  ```
  LEMMA1_AND_THM1_OK: connected_n34=42, subset_checks=453, K14/K23/K3_tight/disc/loops=ok
  THM2_HM_OK: m=2..8 max_walk=2, bip==(m even), EF_ball_iso(H_30,H_33,R=4)=ok
  CLEANROOM_BARCELO_1507_PASS
  ```
- **Author `verify.py`:** External AST check: `VERIFY_AST: CLEAN` (zero `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`; imports only `collections`, `itertools`). Run `.venv/bin/python -B -W error -u targets/barcelo-1507.07911-wl-bip-even/verify.py` → `exit 0`:
  ```
  SUITE 1 PASS: WL AST syntax/sort/no-shadow/closedness verified (phi_B, phi_C2, Empty)
  SUITE 2 PASS: graphs=38 (2+6+21+9), S2_tests=968 (max_noncore_run=5), S1_tests=123 (max_noncore_run=5)
  SUITE 3 PASS: K2_loops_walks=1022, P3_loop_len9_walks=305, K_{1,4}_no_Ham_confirmed
  SUITE 4 PASS: exhaustive_n1to4=1098 graphs + 20 witnesses + direct WL-AST body checks + empty-graph check
  SUITE 5 PASS: H_m(m=2..11) max_walk_len=2, ball_isos(r=2..5), WL->FO(E) 5 formulas verified, EF ineqs q=0..6, 200 simulated q=2 EF games on (H_66, H_67)
  ALL SUITES PASS
  ```

---

## 4. Optional Minor Notes (non-blocking)

- `verify.py` L20 & L1508 comment mentions `"vs brute-force WL on H_4 and H_5"`; actual brute-force WL comparison runs on `H_2` and `H_3` (L1589), while `H_4, H_5` run FO evaluation only for `wlA, wlC, wlE` (L1597).
- `TARGET.md` L16 writes plural `"Graphs with Data"`; arXiv `abs` and CrossRef both write singular `"Graph with Data"`.
- `TARGET.md` L52 receipt lists `Libkin` rather than co-authors `Fontaine`, `Lin`, `Hellings` (checked `Fontaine` & `Hellings` here — `0` relevant hits).
