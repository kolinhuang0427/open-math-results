# Gate 1 Independent Verification — `worman-dmtcs388-3color-twinless-tiling`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking prose remarks)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (41L), `PROOF.md` (173L), `verify.py` (700L), `notes/novelty-scout-3.md` (35L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `owner: scout-3`, `outcome: proved`, top-level `source`, `doi`, `vor_url`, `license` present. Local dedup clean (`0` collisions). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://inria.hal.science/hal-00966510v1/document` (`HTTP 200`, `288,018` B, SHA-256 `67bd2239ad11f4a6fdb033e311d7fdc7d79721aef997446bf650f7e08095cb43`, 21 pp. = HAL cover + journal pp. 107–126). Visually inspected `page_image` + `page_text` for PDF pp. 1–2, 19 and `page_text` for pp. 3–11:
  - **PDF pp. 1–2 (p. 107):** *On the Tileability of Polygons with Colored Dominoes*, Chris Worman & Boting Yang, *DMTCS* vol. **9** (9:1), 2007, 107–126, `received September 12th, 2006, accepted February 21st, 2007`, `doi:10.46298/dmtcs.388`, `hal-00966510v1`, HAL Authorization / `© 2007 DMTCS`. Exact match.
  - **PDF pp. 3–8 (pp. 108–113):** Confirms definitions of layout polygon, colored domino, twin, $D_k$, `TWINLESS TILING`, twin-forcing arrangement, color partition graph, $\chi(P)$, and Theorem 3.7 ($\chi(P) \le 4$ for every $k$-tileable layout polygon, tight).
  - **PDF p. 19 (p. 124):** Verbatim **§6 Open Problems** quote matches `TARGET.md:21` word-for-word (*"We are interested in characterizing those layout polygons that require at most three colors in any $k$-tiling for $k \ge 2$. Also, we are interested in the computational complexity of tiling such layout polygons."*).

## 2. Independent Line-by-Line Proof Audit

- **§1 (Lemma 1, Color-Partition Graph):** Verified all three parts: (1) $k$-tiling inducing $M \iff G(P, M)$ loopless and $\chi(G(P, M)) \le k$; (2) loopless $\Rightarrow$ no twin-forcing arrangement; (3) subgraph $H$ of $G(Q, M_Q)$ forces $\chi(G(P, M)) \ge \chi(H)$. Sound.
- **§2 (Lemma 1b & Lemma 2, Explicit Gadget Inventory):** Independently reconstructed every gadget directly from the coordinate formulas in `PROOF.md` and exhaustively enumerated all valid matchings (both standalone and with $2 \times 2$ terminal stubs):
  - `VAR` (20 cells, 0 holes): exactly 2 valid matchings (`HHHH`, `VVVV`), both $\chi = 2$.
  - `H_FORCED` (8 cells, 0 holes): exactly 1 valid matching (`H`), $\chi = 2$, 0 leaks.
  - `NEG` / `NEG_V` (16 cells, 1 hole, shift `(5,0)`/`(0,5)`): exactly 2 (`HV`, `VH`), both $\chi = 2$ (rotation swaps `H↔V`, preserving negation).
  - `SPACER` / `SPACER_V` (20 cells, 1 hole, shift `(3,0)`/`(0,3)`): exactly 2 (`HH`, `VV`), both $\chi = 2$, 0 leaks.
  - `CLAUSE` (34 cells, 2 holes): verified on `(L,D,R)`, `(U,L,R)`, `(U,D,R)`, and `(L,L,R)` — exact 7 valid matchings (`{H,V}^3 \ {(V,V,V)}`), $\chi \le 3$ on all 7, explicit odd cycles on `(H,H,H)` ($C_5$) and `(V,V,H)` ($K_3$).
  - `TRIGGER` $T(w)$ (56 cells, 3 holes): exactly 2 valid matchings — $M_0$ (`w = H`, 8v/10e, explicit $K_4$ on components of `(1,0),(3,0),(3,3),(6,0)`, $\chi = 4$) and $M_1$ (`w = V`, 9v/9e, $K_4$-free, $\chi = 3$), 0 leaks.
  - `L_BEND` (12 cells), `Z_BEND` (32 cells), `ZB_BUMP` (60 cells, shift `(16,0)`): all 0 holes, exactly 2 valid matchings (`HH`, `VV`), $\chi = 2$, **0 open leaks** under Lemma 1b.
- **§3 (Lemma 3, Universal `{1,2,3}`-Color Decoupling):** Verified both interface propagation cases (`P_∥` and `P_⊥`), `L_BEND` conversion, and exhaustively verified all $9 + 36 = 45$ endpoint color pairs on both `Z_BEND` and `ZB_BUMP` extend to a proper $3$-coloring. Sound.
- **§4–§6 (Assembly, Theorem 1, Theorem 2):** Verified `PLANAR 3,4SAT` scaling ($S = 400$), corridor space budget (`106 < 200`, lateral $\le 30$), parity alignment in both $x, y \bmod 2$, component bridging via `CLAUSE(tap_1, tap_2, H_FORCED)`, optional strict $\chi = 3$ witness `CLAUSE(a, a, H_FORCED)`, `P_1(φ) ∈ C_{≤3}^∀` and exact equivalence with satisfiability (Theorem 1), and `P_2(φ)` clause tree `CLAUSE_1(a, b, ¬t_1)` + `CLAUSE_2(t_1, c, w)` + `TRIGGER(w)` giving guaranteed $4$-tileability, $\chi \le 3$ when satisfiable, and forced $K_4$ ($\chi = 4$) when unsatisfiable (Theorem 2). Sound.

## 3. Minor Non-Blocking Prose Remarks

1. **`PROOF.md:33` (`Lemma 1b` corner block offset):** `[2k+4, 2k+5] × [0, 1]` matches `Z_BEND` and `ZB_BUMP` (first arm width `6`); `L_BEND` has first arm width `4` (corner block `[2k+2, 2k+3] × [0, 1]`, identical twin-forcing contradiction; `OPEN_LEAKS=0` verified on all three).
2. **`PROOF.md:83` (`Lemma 3` when $k = 4$):** On `TRIGGER` $T(w_j)$ in matching $M_0$ ($\chi = 4$), permute the $4$-coloring $c_{T(w_j)}$ so its single terminal pair `{(5,-2), (6,-2)}` takes colors in $\{1, 2\} \subseteq \{1, 2, 3\}$; every other gadget already has $\chi \le 3$, so all chain endpoint pairs lie in $\mathcal{P}_\parallel \cup \mathcal{P}_\perp \subseteq \{1, 2, 3\}^2$.
3. **`PROOF.md:122` (component-bridging `VAR_3` splices):** When $r \ge 2$ components share a face, chaining components sequentially (or scaling $S$ by $O(n + m)$, still polynomial) ensures a single edge segment is never spliced $r - 1$ times inside the fixed $400$-unit budget.

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_worman07.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  GADGET_OK VAR cells=20 holes=0 std=2 ext=2
  GADGET_OK H_FORCED cells=8 holes=0 std=1 ext=1
  GADGET_OK NEG cells=16 holes=1 std=2 ext=2
  GADGET_OK SPACER cells=20 holes=1 std=2 ext=2
  GADGET_OK CLAUSE_LDR cells=34 holes=2 std=7 ext=7
  GADGET_OK CLAUSE_ULR cells=34 holes=2 std=7 ext=7
  GADGET_OK CLAUSE_UDR cells=34 holes=2 std=7 ext=7
  GADGET_OK CLAUSE_LLR cells=34 holes=2 std=7 ext=7
  GADGET_OK TRIGGER cells=56 holes=3 std=2 ext=2
  GADGET_OK L_BEND cells=12 holes=0 std=2 ext=2
  GADGET_OK Z_BEND cells=32 holes=0 std=2 ext=2
  GADGET_OK ZB_BUMP cells=60 holes=0 std=2 ext=2
  CLEAN_ROOM_WORMAN07_OK
  ```
- **External strict AST audit on `verify.py` (700L, read in full):** `EXT_AST_HITS: [('Import', 21, ['ast']), ('Import', 22, ['sys'])]` — zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`.
- **Finder's `verify.py`, executed with `.venv/bin/python -B -W error -u targets/worman-dmtcs388-3color-twinless-tiling/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  VAR_OK standalone=2 extended=2 chi=2
  H_FORCED_OK standalone=1 extended=1 tor=('H',) chi=2
  NEG_OK standalone=2 extended=2 rotated=2 chi=2
  SPACER_OK standalone=2 extended=2 rotated=2 chi=2
    CLAUSE_ODD_CYCLE ('H', 'H', 'H') len= 5
    CLAUSE_ODD_CYCLE ('V', 'V', 'H') len= 3
  CLAUSE_OK standalone=7 ext_LDR=7 ext_ULR=7 forbidden=VVV max_chi=3
  TRIGGER_OK standalone=2 extended=2 H->chi=4(K4) V->chi=3
  BENDS_DECOUPLERS_OK L=12 Z=32(45/45) ZB_BUMP=60(45/45) OPEN_LEAKS=0
  THM2_CLAUSE_TREE_TRUTH_TABLE_OK 8/8
  STRICT_CHI3_WITNESS_OK
  ALL_CHECKS_PASSED
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/worman-dmtcs388-3color-twinless-tiling/`.

## 5. Gate 2 Routing Note

- Per `notes/novelty-scout-3.md`, `OA` is on `429` cooldown, `S2 search` hit `429`, and `DBLP` returned `500`. Please also check citers of Worman–Yang's *CCCG 2005* and *ISAAC 2005* (*LNCS* 3827, pp. 859–868) precursor versions if accessible (plus standard `Palomar`/`MD`/`GH`/web sweeps).
