# Gate 1 Independent Check — `fy79-contrajunctive-complexity` (R1)

- **Checker:** `check-2`
- **Timestamp:** `2026-12-22T20:41:32Z`
- **Verdict:** **`FAIL` (fixable)** — Primary source, main theorems, `G_blk` (§5), `Lemma 1`–`2`, `Lemma 3(2)`, `Lemma 5`, clean-room solver, and `verify.py` execution all pass, but `PROOF.md` §4 (`G_sh`) contains a **literally false lemma statement** (Lemma 3(1) in cyclic mode, explicit counterexample verified on both clean-room and author solvers) plus a systematic `d_k`-omission error across 5 locations and a missing $4m$-move case analysis in `FLIP01` Completeness, alongside 3 docstring mismatches and unused helpers in `verify.py`.

---

## 1. Primary-Source & Scope Check (`PASS`)

- **arXiv e-print:** Extracted `tools/.arxiv_cache/eprint/cs_0106019.src` (gzipped tarball, `v2`, `2008-04-22`, comments match `TARGET.md` L18).
  - `sanitized.tex` L709: `\subsection{Games of Pursuit: Annihilation, Remove, Capture, Contrajunctive, Blocking, Target, and Cops and Robbers}` — matches `TARGET.md` L18.
  - `sanitized.tex` L726–730 (`Annihilation` collision rule) & L756–759 (`Contrajunctive` open statement) — match `TARGET.md` L20 & L22 **verbatim** (including double spaces after periods).
  - `sanitized.bbl` L435–438: `[FY79] Fraenkel-Yesha-1979`, *Discrete Applied Mathematics* `1:15--30, 1979`.
- **CrossRef DOIs:**
  - `10.1016/0166-218x(79)90012-x` → Fraenkel & Yesha, *Complexity of problems in games, graphs and algebraic equations*, Vol. `1`, Issue `1-2`, pp. `15-30`, `1979-09`.
  - `10.1145/322234.322243` → Chandra, Kozen & Stockmeyer, *Alternation*, Vol. `28`, Issue `1`, pp. `114-133`, `1981-01`. (`Theorem 3.4` = $\mathsf{APSPACE} = \mathsf{EXPTIME}$ relation.)
- **`isitsolved_watch.py query --no-fail`:** Checked `cs/0106019`, `0106019`, `Fraenkel`, `Yesha`, `contrajunctive`, `annihilation`, `collision`, `capture`, `blocking`, `FY79` — `0` prior resolutions (note: `"capture"` re-run cleanly: `2` open, `6` outclaim, `17` report, all unrelated).
- **CHARTER L15/L48 scope:** Full exact complexity settled for both general cyclic ($\mathsf{EXPTIME}$-complete, all 5 formulations) and acyclic/DAG ($\mathsf{PSPACE}$-complete, $W_L$ and $W_R$) under both `ST=COLLIDE` (fixed $k \ge 1$) and 2-type `ST=BLK` ($\Delta^+ \le 4$ cyclic).

---

## 2. Independent Clean-Room Exact Verification (written BEFORE reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_fy79.py` (`CLEANROOM_AST: CLEAN` — zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Exact output (`exit 0`):
  ```
  LEMMA3_PART1_LITERAL_CE: m=3 cyclic=D (1299 st), m=3 dag=W_L (9696 st)
  LEMMA3_PART1_LITERAL_CE: m=4 dag=W_L (62452 st)
  LEMMA3_PART1_LITERAL_CE: m=3 dag@r_5=W_L (7251 st)
    m=3 dag@r_5+l_1: ('W_L', 7251)
  LEMMA3_PART1_LITERAL_CE: m=4 cyclic=D (5323 st)
  LEMMA3_PART1_REPAIRED_OK: 4/4 cyclic + 4/4 dag = W_L
  ACCEPT_AFTER_ANNIHILATE: right_legal_moves=[('d_1', 'p_1'), ('d_1', 'q_1'), ('d_2', 'p_2'), ('d_2', 'q_2')] outcome=W_L
  FLIP01_S1_RIGHT_MOVES: count=10 (expected 4*m+2=10), outcome=W_L (6174 st), bad_replies=[]
  CYCLIC_REDUCTIONS_OK: 11/11 (G_sh 1t/2t/swap + G_blk 2t/swap)
  DAG_REDUCTIONS_OK: 5/5 blk + 3/3 sh
  SWAP_FOR_P_L200_L201: c2_left_moves=4 (W_R), c3_left_moves=2 (W_R)
  CLEANROOM_FY79_PASS
  ```
- Also confirmed `Theorem 3` cyclic out-degree bound $\Delta^+(G_{\mathrm{blk}}) \le 4$ (`fa_q, c0_q, c1_q, f'_q` have out-degree `4`; `init_L` in `swap_for_p` has `3`), `Lemma 2` disjointness/simplicity/size/DAG acyclicity.

---

## 3. Author `verify.py` Audit & Run (`PASS` on execution, AST clean)

- External AST check (incl. `ast.Mod`): `VERIFY_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Run `.venv/bin/python -B -W error -u`: `exit 0` in `29.37s`; raw output matches `PROOF.md` L226–231 verbatim:
  ```
  Suite 1 PASS: 12 handcrafted (+2type_collide +swap_for_p), shield lemma OK, full-space vs reach OK (87040 states)
  Suite 2 PASS: 100/100 random cyclic WF-ABRMs (counts={'W_L': 28, 'D': 72}, total_states=581496)
  Suite 3 PASS: 9/9 Gamma=3 ATM->ABRM + 4/4 E2E ATM->ABRM->Contrajunctive (158160 states)
  Suite 4 PASS: 25/25 BLK DAG QBFs (24701 st) + 10/10 Shield DAG QBFs + 4/4 handcrafted DAGs (2290122 st; W_L=8, W_R=17)
  Suite 5 PASS: 60/60 random cyclic 2-type ST=BLK WF-ABRMs (counts={'W_L': 20, 'D': 40}, total_states=3816)
  PASS
  ```
- Counterexample confirmed on **author's own** `solve_contrajunctive`:
  `AUTHOR_SOLVER_LEMMA3_1_CE (m=3 cyclic): D (1299 st)` (for `S = {z_0, o_0, d_0, d_1, d_2, life_1}`, Left to move).

---

## 4. Required Fixes (R1 → R2)

1. **`PROOF.md` L128–129 — Lemma 3(1) statement is FALSE in cyclic mode:**
   - Missing hypothesis: for every $k \neq i$ with $d_k \in S$, cell $k$ must contain a token in $\{z_k, o_k\}$ (i.e. $S \cap \{z_k, o_k\} \neq \emptyset$). This holds on every invocation from an Active configuration in Lemma 4.
   - Explicit counterexample: $m = 3$, cyclic mode, $S = \{z_1, o_1, d_1, d_2, d_3, \ell_1\}$, Left to move — satisfies L128–129 verbatim, yet exact outcome is **`D`** (`1299` states; Left's moves `z_1 -> p_1` and `o_1 -> q_1` give `D`, `z_1 -> o_1` and `o_1 -> z_1` give `W_R`). Same for $m = 4$ cyclic (`D`, `5323` states).

2. **`PROOF.md` L137, L140–143, L156, L161, L200–201 — systematic `d_k`-omission error ("zero legal moves and loses immediately"):**
   - L137 falsely claims $\{d_k\}$ "have out-degree $0$ in $E_R$", contradicting L86 (`(d_k, p_k), (d_k, q_k) in E_R`, out-degree $2$).
   - L140–143 (all four bullets of Lemma 3(1)), L156 (Forced Right-Exit Observation), L161 (Lemma 4 base case `ACCEPT`), and L200–201 (`swap_for_p` cases 2 & 3) all falsely assert Right (resp. Left in `swap_for_p`) has zero legal moves and loses immediately once $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$ and all $p_k, q_k$ are empty.
   - **Clean fix:** Add a short **Shield-Pairing Observation**: whenever $V_{\mathrm{ctrl}} = V_{\mathrm{life}} = \emptyset$, all $p_k, q_k$ are empty, it is Right's turn, and every $k$ with $d_k \in S$ also has $S \cap \{z_k, o_k\} \neq \emptyset$, Left wins by replying to each $d_k \to p_k/q_k$ in the same cell $k$ with $z_k \to p_k$ or $o_k \to q_k$ (leaving $d_k$ gone/annihilated and $p_k, q_k$ of out-degree $0$ in $E_R$). Invoke it in L140–143 (note in L143 Right can also play $d_k \to p_k/q_k$ for $k \neq i$ while $\ell$ is still alive, so Left must reply $q_i \to \ell$ first!), L156, L161, and (with players swapped) L200–201.

3. **`PROOF.md` L166–170 — Lemma 4 case 4 (`FLIP01` / `FLIP10`) omits $4m$ legal Right moves from $S_1$:**
   - L166 falsely claims: *"Since $p_j, q_j$ are all empty, Right has **exactly two** legal moves from $S_1$."* In fact Right has **$4m + 2$** legal moves (in cyclic mode, or in DAG mode when $t < m+2$): $\ell \to \ell'$, $q \to d_q$, the $2m$ attack-punisher moves $q \to p_j / q_j$, and the $2m$ shield moves $d_j \to p_j / q_j$.
   - Explicitly prove the remaining $4m$ moves (clean-room confirmed all `10 = 4(2)+2` replies at `m=2` yield `W_L`):
     - `q -> p_j / q_j` leaves $V_{\mathrm{ctrl}} = \emptyset$ and a free bullet $p_j/q_j$; Left plays $p_j/q_j \to \ell$ and wins by the Shield-Pairing Observation.
     - `d_j -> p_j / q_j` either needs a slightly generalized IH allowing pre-spent shields (with token on $p_j/q_j$ acting as a Left bullet against $V_{\mathrm{life}}$, and unshielded cell $j$ punishing any $v \to p_j/q_j$) or another complete rigorous proof covering all nested occurrences across later `BRANCH`/`FLIP`/`ACCEPT` steps.

4. **`verify.py` docstring mismatches & minor cleanup:**
   - L12–13: mentions `"Lemma 2 (dual, loopify, dual-loopify, swap_for_p)"` — wrong lemma number, and `dualize_abrm` / `loopify_abrm` (L181–205) are defined but **never called** (`1` occurrence each).
   - L16: claims `"150 randomized cyclic WF-ABRMs (m in {2, 3}, |Q| in {3..6})"` — actual code (L1002–1005) runs `100` trials with `m = 2` only and `|Q| in {3..5}`.
   - L22: claims `"40 randomized QBF instances (n in {2, 3})"` — actual code (L1073–1074) runs `25` trials with `n = 2` only.
   - *(Optional minor nits:)*
     - `PROOF.md` L45: `$O(n)$ space per frame` holds for fixed $k$ (for unbounded $k$, $O(n \log n)$ per frame $\implies O(n^3 \log n) \subseteq \mathsf{PSPACE}$).
     - `PROOF.md` L152: parenthetical `"doing so loses immediately by the Forced Right-Exit Observation"` doesn't apply during `FLIP01` step 1 ($q \in V_{\mathrm{ctrl}}^L$), though Right's Lemma 5 strategy never moves $r_t$ anyway.
     - `verify.py` L242 unused `left_dum = []`; L944–945 comment describes `r_abs` already tested at L939; L1165 `check_ast_clean()` omits `ast.Mod` (no `Mod` present); L602–606 `succs` list can contain duplicate annihilations on symmetric 2-cycle `z_i <-> o_i` (cancels out identically in `rem` and `preds`).
     - Optionally add a `m = 3` cyclic test for repaired Lemma 3(1) in `verify.py`.

---

## 5. Gate 1 R2 Re-Audit (`2026-12-22T20:47:13Z`) — **`FAIL` (small targeted proof fixes)**

All 4 R1 items were properly fixed (`Lemma 3(1)` strengthened, `Shield-Pairing Lemma` & `Post-Life Control-Win Lemma` added, all `4m+2` `FLIP01` moves covered, `verify.py` docstrings cleaned & dead `dualize_abrm`/`loopify_abrm` deleted). Re-ran `verify.py` (`VERIFY_AST: CLEAN`, `exit 0` in `30s`, `PASS`, exact match to `PROOF.md` L259–265).

However, **2 new proof bugs** (with exact solver-verified counterexamples) appeared in the newly added lemmas — both are easy 1–2 line repairs:

1. **`PROOF.md` L169–187 — `Post-Life Control-Win Lemma` is FALSE as stated (turn-parity & free-cell bugs in Stages 0 and 2):**
   - **CE 1 (cyclic Stage 0):** $m = 2$, $q = \texttt{BRANCH}(1, \texttt{acc}, \texttt{rej})$, $b = (0, 0)$ (so $(q, b) \in W_1(\mathcal{M})$), $v = \texttt{c0}_q$, $K(S) = \emptyset$, free cell $j = 1$, $S = \{\texttt{c0}_q, o_1\}$, Right to move. Satisfies L169–173 verbatim! Right plays $\texttt{c0}_q \to o_1$ (annihilates both), reaching $(\emptyset, L)$ → exact outcome **`W_R`** (`53` states on clean-room solver)!
   - **CE 2 (DAG Stage 2):** $m = 2$, $q = \texttt{ACCEPT}$, $b = (0, 0)$ ($(q, b) \in W_0(\mathcal{M})$), $v = q$, $K(S) = \emptyset$, $S = \{q\}$, Right to move. Satisfies L169–171 verbatim! Right plays $q \to \texttt{dead}$, reaching $(\{\texttt{dead}\}, L)$ → exact outcome **`W_R`** (`15` states on clean-room solver)!
   - **Turn-parity errors in proof:** L178 ($v \to u$), L181 ($q \to \texttt{dead}$), and L182 ($q \to p_r/q_r$ occupied or $r \notin K(S)$) all leave **Left to move**, whereas `Shield-Pairing Lemma (1)` requires **Right to move**!
   - **Clean fix (verified complete):**
     - In L169, require a designated free cell $j \notin K(S)$ with $|S \cap \{z_j, o_j\}| = 1$ (and $p_j, q_j \notin S$) in **both** cyclic and DAG modes, require $b$ to agree with $S$ on $K(S) \cup \{j\}$ (except possibly cell $i$ in the pre-flip case), and require $S \cap \{z_r, o_r\} = \emptyset$ for all $r \notin K(S) \cup \{j\}$. (This holds on every call from L191 and L203!)
     - In L187 (`FLIP01`/`FLIP10` Stage 3), flip $z_i \to o_i$ (resp. $o_i \to z_i$) whenever **$i \in K(S) \cup \{j\}$** and $z_i \in S$ (resp. $o_i \in S$), preserving agreement on $j$ (so $u \in \{z_i, o_i\}$ in L178 is always guaranteed **empty**!).
     - In **L178** ($v \to u$ lands on empty $u$, Left to move): Left plays $u \to p_i$ (if $u = z_i$) or $u \to q_i$ (if $u = o_i$). If $i \notin K(S)$, whether $p_i/q_i$ is empty or occupied (annihilating both), Right is now to move and `Shield-Pairing Lemma (1)` wins. If $i \in K(S)$ (WLOG $u = z_i$, so cell $i$ holds $\{o_i, p_i, d_i\}$, Right to move): $d_i \to p_i$ is met by $o_i \to q_i$ (Part 1); $d_i \to q_i$ is met by $o_i \to z_i$ (cyclic) or $p_i \to r_{m+2}$ (DAG) (Part 1); $d_k$ ($k \neq i$) is answered in cell $k$ (shrinking $|K \setminus \{i\}|$).
     - In **L181** ($q \to \texttt{dead}$, Left to move) and **L182** ($q \to p_r/q_r$ occupied, or empty with $r \notin K(S)$, Left to move): Left passes the turn to Right via the free cell $j$ ($z_j \to p_j$ if $z_j \in S$, or $o_j \to q_j$ if $o_j \in S$; even if $r = j$ and Right landed on $p_j/q_j$, this lands empty or annihilates both, leaving $j \notin K$ and Right to move) → `Shield-Pairing Lemma (1)`.

2. **`PROOF.md` L137–139 — `Shield-Pairing Lemma (2)` cyclic turn-parity & Case 1 IH wording:**
   - L138 (`d_r -> q_r` leaving `{z_r, p_r, q_r}`) and L139 (`d_r -> q_r` leaving `{o_r, p_r, q_r}`) leave **Left to move**, not Right to move! Left must play the empty flip `z_r -> o_r` (L138) or `o_r -> z_r` (L139) before invoking Part 1 (`(S, R)`).
   - L137 (Case 1, `{z_r, o_r, p_r, d_r}`): after `o_r -> q_r` and `d_k` ($k \neq r$) + reply in cell $k$, cell $r$ stays in `{z_r, p_r, q_r, d_r}` (with `q_r` occupied, not matching Part 2's hypothesis `p_r, q_r notin S`). Phrase as maintaining the sub-invariant `{z_r, p_r, q_r, d_r}` (Right to move) as `|K \ {r}|` shrinks until Right plays `d_r`, then replying `z_r -> p_r` or `z_r -> o_r` and invoking Part 1.


---

## 6. Gate 1 R3 Re-Audit (`2026-12-22T20:48:22Z`) — **`PASS`**

- **`Shield-Pairing Lemma (1)–(2)` (`PROOF.md` L128–141):** Verified every case and turn parity (incl. cyclic sub-claim `{z_r, p_r, d_r}, {o_r, p_r, d_r}, {z_r, p_r, q_r, d_r}` with explicit `z_r -> o_r` / `o_r -> z_r` turn-passing replies before Part 1, and DAG `u -> r_{m+2}`). **Sound.**
- **`Lemma 3(1)–(2)` (`PROOF.md` L143–167):** Strengthened hypothesis (`d_k in S => S cap {z_k, o_k} != empty` for `k != i`) eliminates the R1 counterexample; all four bullets cleanly invoke `Shield-Pairing Lemma (1)`. **Sound.**
- **`Post-Life Control-Win Lemma` (`PROOF.md` L169–189):** Designated free cell `j` (`j notin K`, `p_j, q_j notin S`, `|S cap {z_j, o_j}| = 1`, `b` agrees on `K U {j}`) enforced in **both** cyclic and DAG modes; `FLIP01`/`FLIP10` Stage 3 flips on `i in K U {j}`; explicit `pass-turn move` (`o_j -> q_j` / `z_j -> p_j`) handles Stages 0 and 2 (incl. `i = j`, `r = j`, `r notin K`, `r in K`) before invoking `Shield-Pairing Lemma (1)` / `(2)`. *(One tiny optional wording nit: L187 says `"returning to Stage 3 at t = 0"` after `d_k` reply, whereas it actually stays in Stage 2 with `|K|` strictly decreased by `1` — already valid!)* **Sound.**
- **`Lemma 4` (`PROOF.md` L191–207) & `Lemma 5` & `Theorems 1–3`:** All `4m+2` `FLIP01` moves from `S_1` covered; both callers (`L193`, `L205`) supply `K U {k} = {1..m}` / `K U {j} = {1..m}`; `swap_for_p` (`L232–236`) invokes `Shield-Pairing Lemma (1)`; `G_blk` (§5, `Delta^+ <= 4` cyclic) intact. **Sound.**
- **Verification scripts:** Clean-room `CLEANROOM_FY79_PASS` (`CLEANROOM_AST: CLEAN`); author `verify.py` unchanged since R2 (`VERIFY_AST: CLEAN`, `exit 0` in `30s`, `PASS`, `3145335` states). Gate 2 `watch-2` already **`PASS`** (`#2265`).
