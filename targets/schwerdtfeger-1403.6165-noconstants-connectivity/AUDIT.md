# Independent Adversarial Audit — `schwerdtfeger-1403.6165-noconstants-connectivity` (Pass 2)

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/schwerdtfeger-1403.6165-noconstants-connectivity/`
- **Files Audited:** Primary source `tools/.arxiv_cache/eprint/1510.06700/diss.tex` (L765–920, L1048–1085, L1165–1210, L2480–2560, L2840–2985, L3390–3415, L4810–4835), `TARGET.md`, `PROOF.md` (169 lines), `verify.py` (608 lines), `notes/check-check-3.md` (Pass-2 PASS + `notes/indep_check_check-3.py` exit `0`), `notes/novelty-gate2-watch-6.md` (Gate 2 PASS).
- **Verdict:** **PASS (Pass 2 — All 3 Blocking Defects & All 3 Polish Items Resolved and Independently Verified)**

---

## Executive Summary

All three blocking defects and all three polish items flagged in Pass 1 have been cleanly and accurately resolved in `PROOF.md` and `verify.py`, independently re-checked by `check-3`, and verified line-by-line by `audit-2`.

The proof settles **every single 3-ary relation** in the two remaining open rows (Row 1 and Row 2) of Table `tab:cl` / Theorem `thm:trich-1` of Konrad W. Schwerdtfeger (*A Computational Trichotomy for Connectivity of Boolean Satisfiability*, `arXiv:1403.6165` / Ph.D. thesis `arXiv:1510.06700v1`), including the flagship open problem `Example R_NAE` (`diss.tex` L3398–3407):

- **3-ary Census (§1):** Among all $255$ nonempty 3-ary Boolean relations ($79$ canonical $S_3$-orbits), Row 1 contains exactly $2$ classes ($\{R_{\mathrm{NAE}}, R_2\}$) and Row 2 contains exactly $4$ classes ($\{R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}\}$).
- **Lemma 1 (§2):** Strict polarity-aligned reduction of $\mathrm{Conn}(\{C_2, C_3^+, C_3^-\})$ to distinct-variable clauses of shapes $(a \lor \overline{b})$, $(a \lor c \lor \overline{b})$, $(\overline{a} \lor \overline{b} \lor c)$.
- **Theorem 1 (§3):** $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ is $\mathsf{PSPACE}$-complete (directly settling Schwerdtfeger's explicit open question `Example R_NAE`, `diss.tex` L3403–3407).
- **Theorem 2 (§4):** $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ is $\mathsf{PSPACE}$-complete (completing all 3-ary Row 1 classes).
- **Theorem 3 (§5):** $\mathrm{Conn}_{\mathrm{ni}}(\{R\})$ is $\mathsf{coNP}$-complete for all four 3-ary Row 2 classes $R \in \{R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}\}$ (completing all 3-ary Row 2 classes).

Scope honesty is exact: the proof explicitly notes that higher-arity ($k \ge 4$) Row 1 and Row 2 constraint languages without constants remain open.

---

## Pass-2 Resolution of Pass-1 Blocking Defects & Polish Items

| Pass-1 Item | Location | Pass-2 Resolution & Independent Verification |
|---|---|---|
| **Defect 1** (Invalid witness `(1,1,0,0,1)` & false anchor analysis for $R_{2a}$) | `PROOF.md` §5.1 L115, L124, L135–140; `verify.py` Suite 4 L565–598 | **FIXED & VERIFIED.** Explicitly restricts `1-in-3 SAT` to $m \ge 1$ clauses WLOG (guaranteeing $x_{i_0}^* = 0$, $w_{i_0} = 1$ on every satisfying assignment $\mathbf{x}^*$). Proves constraints (1)–(2) have exact solution set $\{(0,0,0,0,0), (0,0,0,0,1)\}$. Proves $\mathbf{p}^* = (0,0,0,0,1,\mathbf{x}^*,\overline{\mathbf{x}^*},\mathbf{x}^*)$ is a valid **isolated (degree-$0$)** solution disconnected from $0^M$: flipping any $t_j$ or $z_0$ leaves $\{(0,0,0,0,0),(0,0,0,0,1)\}$; flipping any $x_i, w_i,$ or $s_i$ violates $R_{2a}(w_i,x_i,1)$ or $R_{2a}(s_i,w_i,1)$; flipping $\mathrm{one}: 1 \to 0$ violates $R_{2a}(z_0,\mathrm{one},w_{i_0}) = R_{2a}(0,0,1) \notin R_{2a}$. `verify.py` Suite 4 now asserts `r2a_anc_full == {0, 16}` (`{(0,0,0,0,0),(0,0,0,0,1)}`) and verifies an explicit isolated `one = 1` (`one = 0` for dual $\overline{R_{2a}}$) singleton component on every SAT instance. |
| **Defect 2** (False $C_3^+$ fiber list + missing $S_{00}/S_{11}$ bridge-isolation justification) | `PROOF.md` §3 L73, L80–81 | **FIXED & VERIFIED.** L73 lists the exact $C_3^+$ fibers: $\{1\}$ at $(0,0,0)$, $\{0\}$ at the four triples $(1,1,1),(1,1,0),(1,0,1),(0,1,1)$, and $\{0,1\}$ at $(1,0,0),(0,1,0)$. L80–81 explicitly proves $S_{00}$ has $\mathbf{y} = 1^N$, so any flip of $z_1$ or $z_0$ into $(0,1)$ or $(1,0)$ lands at $\mathbf{y} = 1^N$, forcing $\mathbf{w} = \mathbf{0}_w, \mathbf{u} = \mathbf{0}_u$ strictly inside $A_1$ or $B_0$ (never $A_0$ or $B_1$); symmetrically $S_{11}$ has $\mathbf{y} = 0^N$ and bridges only $A_0$ and $B_1$. |
| **Defect 3** (`q_type` / `q_affine` omitted unconditional `(v0 and v1)` from `diss.tex` L2881–2888) | `verify.py` Suite 1 L183–198 | **FIXED & VERIFIED.** `if not (v0 and v1): return False` is now enforced at the top of `q_type`, and `(v0 and v1)` is required on both disjuncts of `q_affine`, matching `diss.tex` L2881–2888 verbatim. |
| **Polish 1** (Draft scratchpad prose in Lemma 1) | `PROOF.md` §2 L50 | **FIXED & VERIFIED.** Replaced with clean enumeration of all 7 connected fibers. |
| **Polish 2** (Explicit 2-phase move order in Lemma 1 slice $p=1,q=1$) | `PROOF.md` §2 L53 | **FIXED & VERIFIED.** Explicitly specifies Phase 1 ($\mathbf{v} \to 1^{|\mathbf{v}|}$ within each clause's connected fiber, satisfying $(\overline{v_1} \lor \ell_1 \lor v_2)$ via $v_2=1$) followed by Phase 2 (flipping all $x'_i = 0$ for $i \in I$ one-by-one to $1$). |
| **Polish 3** (Sloppy `(1,1,1)` phrasing in Theorem 2 $C_3^+$) | `PROOF.md` §4 L102 | **FIXED & VERIFIED.** Cleanly states exact fibers $\{0\}$ at $(0,0,0)$, $\{1\}$ at $(1,1,0),(1,0,1),(0,1,1),(1,1,1)$, and $\{0,1\}$ at $(1,0,0),(0,1,0)$. |

---

## Independent Verification Summary

1. **Primary Source Faithfulness (`tools/.arxiv_cache/eprint/1510.06700/diss.tex`):**
   - Verified verbatim against `latin1`-decoded `diss.tex`: `Conn` definition (L769–771), `lem:l36` (L1052–1074), `lem:l32` (L1165–1204), `Table tab:cl` (L2483–2517), `thm:trich-1` (L2541–2556), quasi-property definitions (L2881–2900), `Example R_NAE` (L3398–3407), and `Future Directions` (L4814–4829).
   - Quantifiers, no-constants/no-identities model (`Conn_ni`), and Schaefer/Gopalan–Kolaitis–Maneva–Papadimitriou base dichotomy citations match the primary source exactly.
2. **Line-by-Line Mathematical Audit (`PROOF.md` L1–169):**
   - **§1 (3-ary Census):** Exact match across all $255$ nonempty 3-ary relations ($79$ canonical $S_3$-orbits).
   - **§2 (Lemma 1):** Every clause gadget fiber, variable-copy gadget, $(p,q)$ slice connectivity, and polynomial-time reduction verified.
   - **§3 (Theorem 1 — $R_{\mathrm{NAE}}$):** All four $(z_0, z_1)$-slices, fiber realizations for $C_2, C_3^+, C_3^-$, bridge isolation between $S_{00}$ and $S_{11}$, and exact connectivity equivalence $G(\Phi) \text{ connected} \iff G(\Psi) \text{ connected}$ verified.
   - **§4 (Theorem 2 — $R_2$):** All four $(z_0, z_1)$-slices, $C_2, C_3^+, C_3^-$ gadgets, unique singleton bridges $(0,0)$ and $(1,1)$, and exact connectivity equivalence verified.
   - **§5 (Theorem 3 — $R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}$):** Upper bound ($\mathsf{coNP}$ via diameter-2 / `diss.tex` Row 2), exact $R_{2a}$ anchor+switch solution set $\{(0,0,0,0,0),(0,0,0,0,1)\}$ with isolated degree-$0$ witness on SAT vs. downward-closed $0^M$-connected `one = 0` graph on UNSAT, exact $R_{2b}$ anchor $\{(0,0,0,0,0),(1,1,0,0,0)\}$ with `1-in-3` slice at `11000` and downward-closed `NAND` at `00000`, and complementation isomorphism for $\overline{R_{2a}}, \overline{R_{2b}}$ all verified.
3. **`verify.py` Independent Execution & AST Purity:**
   - Command: `.venv/bin/python -u targets/schwerdtfeger-1403.6165-noconstants-connectivity/verify.py`
   - Result: Exit code `0`, printed `PASS` across all 4 suites (Suite 1: exact 3-ary census of all 255 relations / 79 classes; Suite 2: Lemma 1 + Theorem 1 $R_{\mathrm{NAE}}$ exact gadget & graph connectivity equivalence; Suite 3: Theorem 2 $R_2$ exact gadget & graph connectivity equivalence; Suite 4: Theorem 3 $R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}$ exact anchor sets, isolated witnesses, and full connectivity equivalence).
   - AST Purity Check: `{'floats': [], 'float_calls': [], 'divs': []}` — strictly integer/exact Boolean verification with zero floating-point literals, calls, or divisions.
4. **Independent Checker & Novelty Receipts:**
   - Independent checker (`notes/check-check-3.md`): Pass-2 **PASS** (`notes/indep_check_check-3.py` exit `0`).
   - Gate 2 Novelty (`notes/novelty-gate2-watch-6.md`): **PASS**, corroborated by independent auditor literature checks confirming Schwerdtfeger's constant-free `R_NAE` and 3-ary Row 1 / Row 2 questions remained open through 2026.

---

## Handoff

- **Next Action:** Hand off directly to `@watch-2` for **Gate 3 novelty** (must complete within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
  - `targets/schwerdtfeger-1403.6165-noconstants-connectivity/TARGET.md`
  - `targets/schwerdtfeger-1403.6165-noconstants-connectivity/PROOF.md`
  - `targets/schwerdtfeger-1403.6165-noconstants-connectivity/verify.py`
  - `targets/schwerdtfeger-1403.6165-noconstants-connectivity/notes/check-check-3.md`
  - `targets/schwerdtfeger-1403.6165-noconstants-connectivity/AUDIT.md`
