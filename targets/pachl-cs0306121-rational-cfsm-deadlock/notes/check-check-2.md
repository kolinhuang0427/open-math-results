# Gate 1 Independent Check — `check-2`

- **Target:** `targets/pachl-cs0306121-rational-cfsm-deadlock/`
- **Checked UTC:** `2026-12-22T19:44:26Z`
- **Round:** R1
- **Verdict:** **PASS** (primary source verbatim, proof airtight, clean-room exact check `PASS`, author `verify.py` exit `0` `VERIFY_AST_CLEAN` `PASS`)

## 1. Primary-Source Match, Novelty & `CHARTER.md` Compliance

Verified directly against extracted `tools/.arxiv_cache/eprint/cs_0306121.src` (`ReachabilityCFSM.tex`, 3716 lines):
- `Section 3` (`L566–L588`, directed graphs allowing parallel edges, CFSM protocols, nondeterministic `T_j \subseteq K_j \times \Sigma_j \times K_j`, non-SR machines allowed; `L620–L622` send/receive states; `L668–L684` receive/send transitions).
- `Section 4` (`L736–L740`, deadlocked global state and deadlock-free protocol).
- `Section 8` (`L1994–L2006`, Definition 8.2: rational channel property & recognizable channel property).
- `Section 9` (`L2631–L2635`, Problem 9.2 `\label{res-9-2}`: `"Is there an algorithm to decide whether an arbitrary CFSM protocol with the rational channel property is deadlock-free?"`; `L2650–L2659`, Definition 9.3: consistency).
- All verbatim quotes in `TARGET.md` and `PROOF.md` match `ReachabilityCFSM.tex`.
- `tools/isitsolved_watch.py query --no-fail`: `cs/0306121` (`{}`), `0306121` (`{}`), `Pachl` (`{}`), `CFSM` (`{}`), `deadlock` (`{}`), `CS-82-12` (4 unrelated reports), `communicating finite state` (unrelated), `rational channel` (1 unrelated report) → clear.
- `CHARTER.md` L15 / L48: full exact-statement settlement (`NO — UNDECIDABLE`, $\Pi^0_1$-complete), including the Section 5 remark eliminating parallel edges via 1-symbol FIFO relay nodes.

## 2. Mathematical Audit of `PROOF.md`

- **Section 1 ($\Pi^0_1$ upper bound):** Sound.
- **Section 2 (Reduction from binary PCP, $u_i, v_i \in \{a,b\}^+$):** Disjoint alphabets, valid `Sigma_j` edge directions, exact receive states (`{q_end}` in $F_1$, `{r_wait, r_dead}` in $F_0$), no incoming edges to `r_wait`, no return to `q_0` in Phase 1, unique `-g` entry to `q_end`, every state in $K_1^{\mathrm{ph1}}$ has an outgoing send. Sound.
- **Lemma 1 (Phase 1 rational relations $R_q, R_{\mathrm{end}}$):** All three disjoint branches match verbatim (Branch 1: $R_{\mathcal{I}}\cdot\{(\$_\alpha,\$_\beta)\}$; Branch 2: $R_{\neq}\cdot\{(\$_\alpha,\$_\beta)\}$; Branch 3: $(\Sigma_\alpha^*\times\Sigma_\beta^*)\cup(\Sigma_\alpha^*\$_\alpha\times\Sigma_\beta^*)\cup(\Sigma_\alpha^*\times\Sigma_\beta^*\$_\beta)$). Sound.
- **Lemma 2 ($r_{\mathrm{wait}}$ exact relations) & Lemma 3 (entry to $r_{\mathrm{dead}}/r_{\mathrm{win}}$ iff PCP has a solution):** Sound.
- **Case A (PCP YES):** Deadlock `((q_end, r_dead), C^0)` reached (globally blocked); flooding run reaches every `(q, s_0, (x, y, g^p, f^n, h^t))` for all `q \in K_1` and all `s_0 \in K_0 \setminus \{r_{\mathrm{wait}}\}` (incl. `r_dead`, `r_win`, `r_0`, `r_a`, `r_b`, `r_$`), yielding rational full product $M$. Sound.
- **Case B (PCP NO):** `r_dead, r_win, q_flood` unreachable; deadlock-free (and no globally blocked state); $R_{\mathcal{I}} \subseteq R_{\neq}$; exact left-quotients $R_a, R_b$ and $\mathcal{L}(q_{\mathrm{end}}, r_\$) = \{\lambda\}\times(\Sigma_\beta^*\cup\Sigma_\beta^+\$_\beta)\times T$; consistency (Pachl Def. 9.3) holds across all transitions of $F_0, F_1$. Sound.
- **Section 5 (Simple directed graph remark):** Relay split preserves deadlock-freedom and rationality (via automaton phase-splitting of `(x_2 c_alpha x_1, y_2 c_beta y_1) \in R` and recognizable unary splits). Sound.

*(Tiny non-blocking prose/docstring nits: `PROOF.md` L108 says `"R_{\neq} \cdot \{(\$_\alpha, \$_\beta)\} is explicitly rational:"` before displaying `R_{\neq} = ...`; `verify.py` L13–14 mentions Lemma 2 `r_wait` check in the YES bullet, whereas it executes inside `check_no_instance` at L384–392.)*

## 3. Verification Runs

- **Clean-room script (written & run BEFORE reading `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_pachl_0306.py`
  - External AST check: `AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Output: `CLEANROOM_PACHL_0306_PASS case_a=2 case_b_bfs=(1201,1201) branch2_branch3_quotients=ok`
  - Verified 2 PCP YES instances (`[("a","ab"),("ba","a")]` & `[("ab","ab")]` deadlock + flooding across all `s_0 != r_wait`), 2 PCP NO instances (`[("a","ab"),("ba","bb")]` & `[("ab","a"),("b","ba")]`, `1201` BFS states each), exact Branch 2 (`|u|,|v| <= 3`), exact Branch 3 (`|a|,|b| <= 3`), and exact `R_c`, `r_c -> r_0`, `\$_\alpha^{-1} R_end` identities (`|x|,|y| <= 3`).
- **Author's `verify.py` (read & run AFTER clean-room):**
  - External AST check: `VERIFY_AST_CLEAN` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `pow`).
  - Run: `.venv/bin/python -B -W error -u targets/pachl-cs0306121-rational-cfsm-deadlock/verify.py` → exit `0`:
    - `NO-instance PASS: checked_pairs=1600, bfs_states=2431, deadlocks=0, blocked=0`
    - `YES-instance PASS: checked_pairs=1600, deadlock_verified=True, globally_blocked=True, flood_checks=486`
    - `Simple-graph relay split PASS (YES deadlock + NO bounded invariant)`
    - `PASS`
