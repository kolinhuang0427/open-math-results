# Gate 1 Independent Check — `check-1`

- **Target:** `targets/tantau-1412.6396-eso-prefix-bipartite/` (`arXiv:1412.6396v1`, Tantau, *STACS 2015*, *LIPIcs* **30**:703–715, `doi:10.4230/LIPIcs.STACS.2015.703`)
- **Verdict:** **PASS (Gate 1 R2)** *(all 4 required fixes + all 4 optional nits from R1 verified cleanly; zero remaining defects — paired with `@watch-1` Gate 2 `PASS` `#1588`, staged for blind Pro audit queue)*

## Gate 1 R2 Verification (`2026-12-21T20:09Z`)

- **`PROOF.md` L197–203 (Bucket C3 2nd bullet):** Verified completely — handles non-signed `(E12, N12)` via Lemma 3.1(ii), signed `(E12, N12)` with `E02 in {EQ, NEQ}` via safe value on `R0` (`SL=L`), and signed `(E12, N12)` with `|E02|=3` via exact Depth-1 Monotonicity (`SL=L`, plus `<= 2` global assignments when both `E12, N12 in {EQ, NEQ}`).
- **`PROOF.md` L204–215 (Bucket C4):** False `FULL` parenthetical removed; 4 disjoint subcases `7656 + 5376 + 272 + (192 + 32) = 13,528` verified completely (including `(a,b) not in R_eq` `32` tuples and `(a,b) in R_eq` `192` tuples).
- **`PROOF.md` L281–282 (Triple 4), L376 (Thm 6), L476 (Thm 11 `E_1 aee`), Ref 2 (`GKS 2004`):** All verified cleanly (including Triple-4 `(K, K)` optional singleton `C_2` edge case).
- **Author `verify.py` R2 re-run:** `.venv/bin/python -B -W error -u targets/tantau-1412.6396-eso-prefix-bipartite/verify.py` exits `0` (`AST_BAD: []`, `EXT AST OPS: []`, `FLOAT/COMPLEX: []`, `4440 coupled C3 & 13528 C4 vs 2-SAT (0 mismatches)`, `Triple-4 (K,ind) 300/300 & (K,K) 300/300`, `ALL SUITES PASS`).

## 1. Primary-Source Match, Bibliography & `CHARTER.md` L15 Compliance

- **Cached arXiv source verified:** `tools/.arxiv_cache/abs/1412.6396.html` (`v1`, `cs.LO; cs.CC`, `Comments: Technical report version of a STACS 2015 paper`, no `Journal-ref:`) and `tools/.arxiv_cache/eprint/1412.6396.src` (`main.tex`, `2037` lines).
- **Verbatim `.tex` match confirmed:** `main.tex` L276–299 (`thm:main`), L495–580 (`lem:lower-e1e1ae`, `lem:lower-e2ae`, `A_3`/$C_6$, `A_2`/$C_4$, `not-UFA`), L1998–2020 (open problem: *"including those of trees, infinite words, and bipartite graphs"*).
- **DOIs verified:**
  - DataCite `10.4230/LIPIcs.STACS.2015.703` → *LIPIcs, Volume 30, STACS 2015*, pp. `703–715`, `2015` (CrossRef 404 is expected for LIPIcs).
  - CrossRef `10.1145/972639.972646` → *J. ACM* **51**(2):312–362, `2004-03` (minor nit: CrossRef title omits `: Charting the tractability frontier`).
  - CrossRef `10.1016/0196-6774(87)90018-6` → *J. Algorithms* **8**(3):385–394, `1987-09`.
  - CrossRef `10.1145/1391289.1391291` → *J. ACM* **55**(4):1–24, `2008-09`.
  - CrossRef `10.1016/j.dam.2013.10.016` → *Discrete Appl. Math.* **166**:91–96, `2014-03`.
  - CrossRef `10.1137/S0895480100384055` → *SIAM J. Discrete Math.* **16**(3):449–478, `2003-01`.
- **`CHARTER.md` L15 scope:** Full gap-free classification of $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P)$ for every syntactic ESO prefix pattern over finite bipartite basic graphs (trees, infinite words, and general SO explicitly non-claimed).

## 2. Independent Line-by-Line Audit & Clean-Room Verification

Clean-room scripts written prior to reading author's `verify.py` (run with `.venv/bin/python -B -W error -u`):
- `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_tantau.py`:
  - `CHECK1_256: {'signed': 144, 'safeB': 24, 'A_force': 72, 'B_force': 12, 'ferrers': 4}`
  - `BUCKETS_524288: {'C1': 155433, 'C2': 105787, 'C3': 249524, 'C4': 13528, 'C5': 16}` (exact match)
  - `C5`: all `16` tuples have `E00, E01, E02 in {EQ, NEQ}` and `(E12, N12)` among the 4 Ferrers pairs.
  - `THM6_TRANSFER_LINKS_PASS`
  - **Caught the 3 Bucket C3/C4 issues below!**
- `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_tantau2.py` (exit `0`, `CLEANROOM_TANTAU_PART2_PASS`):
  - `E1AAA_CANON_MINS = 8` (exact match, incl. `R_1..R_11` and `L >= 11` containing `(0,0)`)
  - `THM5` (Z3 over all `P_3` triples): `reach_s_eq_t=False`, `reach_cycle=False`, `unreach_rev=True [('z1','z2','z3')]`, `unreach_empty=True [('z1','z2','z3')]`
  - `THM10` (Z3 over all `z in V`): UNSAT `|V|=63 -> []`, SAT `|V|=78 -> ['z*']`
  - `THM9` (Z3): 3 SAT + 1 UNSAT (`|V|=48..84`) exact

Lemma 1, Theorem 2 ($E^* aa = \mathsf{FO}$), Theorem 3 Part A ($E_1 e aa \supseteq \mathsf{L}$), Helper Lemma 3.1 (`Check1`), Case 1, Case 2 Buckets C1/C2/C5, Theorem 4 ($E_1 aaa = \mathsf{L}$), Theorem 5 ($E_1 eeeaa = \mathsf{NL}$), and Theorems 6–10 (all NP-hardness proofs) are 100% sound.

### Required Fixes Before Passing Gate 1
1. **`PROOF.md` L197 (Theorem 3, Bucket C3, 2nd bullet) — REAL LOGICAL GAP (theorem still true!):**
   - Claims applying Helper Lemma 3.1(ii) to eliminate $T_{01}$ onto $T_{10}$ *"reduces $T_{01}$'s constraint on $T_{10}$ to unary constraints or signed $2$-SAT; in either remaining case, $T_{10}$ only acts on $L_0$ via $E_{02}$ (and $R_0$ on $L_0$ via $E_{00}$), which is identical to same-side Case 1 ($\mathsf{L}$)"*.
   - **False as written:** There are `4,440` C3 tuples with non-empty unary $E_{01}$, non-unary $E_{00}, E_{02}$, and non-trivial signed 2-SAT $(E_{12}, N_{12})$ (at least one in `{EQ, NEQ}`), e.g. `('NEQ', 'U[(0,1)]', 'L3((1,0))', 'NEQ', 'FULL')` or `('L3((1,1))', 'U[(0,0),(0,1)]', 'L3((1,1))', 'EQ', 'NEQ')`. In the signed-2-SAT branch, $T_{01}$ is **not** eliminated — it remains coupled to $T_{10}$, so it does not directly become Case 1 when $E_{00}$ or $E_{02}$ has size 3!
   - **Clean fix (all `4,440` tuples are genuinely in $\mathsf{L}$):** First note that if `E02` is signed and `E00` is `NAND/OR` (forbidding `(c,c)`), unforced vertices of $R_0$ take safe value `1-c`, leaving signed 2-SAT ($\mathsf{SL} = \mathsf{L}$). If `E02` has size $3$ (forbidding `(a,b)`):
     - If both $E_{12}, N_{12} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ or one is a unary product $\neq \text{full}$, then $T_{01} \cup T_{10}$ has at most $2$ global assignments after fixing vertices incident to the unary-product relation (guess in $\mathsf{FO}$, leaving `Check1` on $(L_0, R_0)$).
     - Otherwise one of $E_{12}, N_{12}$ is $\text{full}$ and the other is in $\{\mathrm{EQ}, \mathrm{NEQ}\}$ (exhaustively, no other pair exists). Propagate forced pins from $E_{01} = A \times B$ along $E_{00}$ (if $E_{00} \in \{\mathrm{EQ},\mathrm{NEQ}\}$ or forbids `(c,c)` on $R_0$) and along the active `(E12, N12)` graph via Reingold (`SL = L`), then propagate any forced `a \in L_0` to `1-b \in T_{10}` (and forced `b \in T_{10}` to `1-a \in L_0`) and along components of $T_{01} \cup T_{10}$ and $L_0 \cup R_0$ (depth $\le 2$ — check no contradiction with $E_{01}$ pins or $E_{00}$!). Assign every remaining unforced component/vertex of $T_{10}$ to `1-b`, of $L_0$ to `1-a`, and (for `E00` of size 3 forbidding `(c,c)`) of $R_0$ to `1-c` (or for `E00 in {EQ,NEQ}`, unforced $K$ sets $L_0 = 1-a$). (Also note the $E_{00} \in \{\text{full}, \text{empty}\}$/unary case and $E_{02}$ unary symmetric case — plus test in `verify.py` if easy!)
   - *(Note: Also verify `E00` when `E02` is fixed directly in `L197` — if `E00 = NAND/OR`, `Check1` handles `(L_0, R_0)` in `L`, not just `SL`!)*
2. **`PROOF.md` L198 (Theorem 3, Bucket C4) — FALSE parenthetical:**
   - States `"(not full since C1/C2 already cover all signal tuples with N_{12} = full or E_{12} = full!)"`.
   - **False:** `432` tuples in C4 have `E12 == FULL` or `N12 == FULL` (e.g., `('NEQ', 'NEQ', 'L3((1,1))', 'U[(1,1)]', 'FULL')`, `('NEQ', 'NEQ', 'L3((1,1))', 'EMPTY', 'FULL')`). Drop the parenthetical (Subcase (i) handles them fine as long as the *other* relation is $A \times B \neq \text{full}$).
3. **`PROOF.md` L200 (Theorem 3, Bucket C4 Subcase (ii)) — FALSE reasoning for `16` tuples:**
   - States *"Moreover, because C1 failed (no constant solution), State 0 and State 1 cannot both avoid $(a, b)$: without loss of generality State 1 sets $A_k \equiv a$ and $B_k \equiv b$ (violating $(a, b)$ across any two State-$1$ components!)."*
   - **False for `16` tuples** (e.g., `('NEQ', 'NEQ', 'NEQ', 'L3((1,0))', 'EQ')` where $N_{12} = \mathrm{EQ}$ has states $(0,0),(1,1)$ while $E_{12}$ forbids $(1,0)$): State $0$ and State $1$ each avoid $(a,b)$ internally, **but** a State-$0$ component and a State-$1$ component violate $(a, b)$ across each other! Fix: add that if $(a, b) \notin \{\text{State }0, \text{State }1\}$, all nontrivial components $C_1, \dots, C_r$ must pick the **same** state ($2$ branches: all State $0$ or all State $1$, each fixing all $C_k$ and leaving $I_{01} \times I_{10}$ under $E_{12}$, reducing to Case 1 $\subseteq \mathsf{L}$).
4. **`PROOF.md` L464 (Theorem 11, `E_1 aee`) — minor false clause:**
   - States *"and $c = p_1$ forces $M(u_0) \neq M(u_1)$"*. False because $p_1$ is also adjacent to all of $X$. Fix: drop that claim (only $c = u_0$ forcing $M(p_1) \neq M(p_2)$ is needed; in the forward direction, $M(u_0)=1, M(u_1)=0, M(p_1)=1, M(p_2)=0$ satisfies $X \cup \{u_0, u_1, p_1, p_2\}$).

### Optional Minor Nits
- `PROOF.md` L269 (Triple 4, `(K_{a,b}, ind)`): state `k = |Z \cap U|` explicitly so `deg(w) >= k` / `<= k` and `|N(u_1) \cap (M \cap W)| <= 1` are immediately transparent.
- `PROOF.md` L270 (Triple 4, `(K_{a,b}, K_{c,d})`): when `|M \cap W| <= 2`, note guessing those `<= 2` vertices fixes all of `W`, leaving `FO` check on `U` (and clarify `|M \cap W| >= 3` handles even 3 distinct singleton components).
- `PROOF.md` L364 (Theorem 6): clarify *"adjacent to $p_2$ (avoiding color $2$)"*.
- `PROOF.md` Ref 2: CrossRef title omits `: Charting the tractability frontier`.

## 3. Author `verify.py` Execution & External AST Audit

- Command: `.venv/bin/python -B -W error -u targets/tantau-1412.6396-eso-prefix-bipartite/verify.py`
  - Exit: `0`
  - Output: `AST_BAD: []`, Suites 1–6 all `PASS` (`5355` prefixes, `120/120` twin-quotient, `256` Check1 + `524,288` 5-tuples + `500/500` Ferrers+XOR, `4,096` pairs + `300/300` Triple-4, `6/6` digraphs `20862` `P_3` triples, `10` minimal NP prefixes), `ALL SUITES PASS`.
- External AST check:
  - `EXT AST IMPORTS: [(18, 'ast'), (19, 'itertools'), (20, 'random')]`
  - `EXT AST OPS: []`
  - `EXT AST FLOAT/COMPLEX/NAMES: [(1566, 'name:float')]` (inside `check_ast_clean` itself — zero actual float usage).
