# Independent Blind Audit: `brandt-1001.0529-matrix-elimination`

- **Auditor:** `audit-8` (strictly blind Pro adversarial audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1001.0529v2` / `brandt.tex`; remained strictly blind to `notes/*` across both passes)
- **Target:** [`targets/brandt-1001.0529-matrix-elimination/PROOF.md`](./PROOF.md) and [`verify.py`](./verify.py)
- **Pass 1 Verdict:** `FAIL` (core `ME` ($m = n + 1$) $\mathsf{NP}$-completeness proof sound, but `PROOF.md` lines 6 and 234 had two blocking gaps in the `CE`/stepwise `IDS`/stepwise `IDE` corollaries)
- **Pass 2 Final Verdict:** **`PASS`** (both blocking defects and all 6 non-blocking precision issues cleanly repaired and independently re-verified; zero blocking defects remain)

---

## 1. Executive Summary (Pass 2)

| Component | Verdict | Summary |
|---|---|---|
| Primary-source alignment (`ME`, Def. 4, §5 open problem) | **PASS** | Exact match to `brandt.tex` lines 236–246, 297, 377 (resolving `brandt.tex` line 239's obvious typo $c \in [m]^k \to c \in [n]^k$). |
| Main Theorem & Corollaries (`PROOF.md` lines 5–6, 18, 234–236) | **PASS** | Main Theorem cleanly claims `ME` ($m = n + 1$) is $\mathsf{NP}$-complete under standard many-one (Karp) reductions ($\le_m^P$). Corollary accurately claims general `CE` and stepwise `IDS` in 2-action anonymous games are $\mathsf{NP}$-complete under $\le_{dtt}^P$ (hence $\le_T^P$) via `lem:me_red` and `lem:iwd_red`, with explicit $\mathsf{NP}$-membership at line 18; unproved `stepwise IDE` claim removed. |
| Section 1 (Preliminaries & sign-difference bijection) | **PASS** | Exact; 1-indexed to 0-indexed switch now stated explicitly at line 20. |
| Section 2 (Lemmas 1–2: Hall characterization) | **PASS** | Airtight; exhaustively verified on 40 random $6 \times 6$ sign matrices across all staircase paths (`0` mismatches). |
| Section 3 (Lemma 3: Stage 3 All-`+1` Endpoint Lock) | **PASS** | Airtight in both directions; all three interval cases exhaustive. |
| Section 4 (Lemma 4: Stage 2 2-Page Laminar $\to$ Zero-Slack `ME`) | **PASS** | Airtight; positivization, bottom-up laminar counts, $2A \times 2A$ all-zero fallback (lines 95, 99), root $(0, N)$, non-diagonal soundness via $t_k \ge k \iff s_k < k$, and completeness all verified (150 random instances + 7 corner cases against independent exact ALL-endpoints DFS). |
| Section 5 (Stage 1: Rectilinear Planar Monotone $(2,3)$-SAT $\to$ 2-Page Laminar) | **PASS** | Airtight; clause deduplication/unit-prop (line 133), Unique Middle-Clause Property, all 4 atomic gadgets (with 1-indexed local bits clarified at line 140), explicit root top arc $(0, N) \le 0 \in \mathcal{F}^+$ (line 186), equality links, laminarity on both pages (with $(s+6, s+7)$ bottom-page nesting fixed at line 227), equisatisfiability, and polynomial size bounds all verified (300 random dense planar formulas + shared-endpoint combs: `0` crossings, 100% truth-table match). |
| Mechanical verification (`verify.py` & AST exactness) | **PASS** | Re-ran updated `verify.py`: exit code `0`, all 5 checks `[PASS]`, docstring at lines 20–21 matches `4x4 -> 9x9/10x9` code; independent AST check confirms `floats=[]`, `float_calls=[]`, `ast.Div=[]`, `AugAssign(Div)=[]`. |

---

## 2. Verification of Pass 1 $\to$ Pass 2 Repairs

### Blocking Defects (Both Resolved)
1. **Pass 1 Blocking Defect 1 (Reduction-type overclaim $\le_{dtt}^P$ vs $\le_m^P$):**
   - **Verified fixed** at `PROOF.md` lines 5–6, 18, and 234–236.
   - Main **Theorem** (line 234) states $\mathsf{NP}$-completeness of `ME` (even for $m = n + 1$) under standard polynomial-time many-one (Karp) reductions ($\le_m^P$).
   - Separate **Corollary** (line 236, matching line 6) explicitly qualifies general `CE` and stepwise `IDS` in 2-action anonymous games as $\mathsf{NP}$-complete **under polynomial-time disjunctive truth-table reductions ($\le_{dtt}^P$, hence under Cook/Turing reductions $\le_T^P$)** via `lem:me_red` (`brandt.tex` line 300) and `lem:iwd_red` (`brandt.tex` line 309). Composing a $\le_m^P$ reduction with a $\le_{dtt}^P$ reduction is a valid $\le_{dtt}^P$ reduction.
   - Membership in $\mathsf{NP}$ is now explicitly justified at line 18 for `ME`, `CE`, and stepwise `IDS` in 2-action anonymous games.
2. **Pass 1 Blocking Defect 2 (Unproved $m = n + 1$ preservation for `CE` $\to$ `stepwise IDE`):**
   - **Verified fixed** at `PROOF.md` lines 6 and 236: `stepwise IDE` is explicitly removed from the Corollary because `lem:me_red` (`brandt.tex` lines 299–301, proof omitted in `arXiv:1001.0529v2`) does not assert $m = n + 1$ preservation.

### Non-Blocking Items (All 6 Repaired)
1. **Stage 1 $\to$ Stage 2 root top arc $(0, N) \le 0$ (`PROOF.md` line 186):** Explicitly added $(0, N) \le 0$ to $\mathcal{F}^+$ in §5.2, matching §4's interface precondition $(0, N) \in \mathcal{F}^+ \cap \mathcal{F}^-$.
2. **Bottom-page laminarity prose (`PROOF.md` line 227):** Explicitly accounts for `Bar`'s internal bottom arc $(s + 6, s + 7) = (\mathrm{rb}_2(r), \mathrm{rb}_2(r) + 1) \subset (\mathrm{rb}_2(r), w)$.
3. **Lemma 4 trivially unsatisfiable output dimensions (`PROOF.md` lines 95, 99):** Both early-exit branches now output the $2A \times 2A$ all-zero sign matrix, matching Lemma 4's exact dimensions $A = B = \sum |w_t|$, $M = 2A$ (and remaining unsolvable after Stage 3 locking).
4. **Clause preprocessing in Stage 1 (`PROOF.md` line 133):** Explicitly notes deduplicating repeated literals and eliminating 1-clauses via polynomial-time unit propagation while preserving rectilinear planarity.
5. **Indexing clarity (`PROOF.md` lines 20, 140):** Explicitly states the 1-indexed $\to$ 0-indexed row/column switch ($X_{r, c} := x_{r+1, c+1}$) at line 20 and local 1-indexed gadget bits $z_1, \dots, z_K$ at line 140.
6. **`verify.py` docstring (lines 20–21):** Updated to match the actual `4x4` unlocked ($A' = 1 \neq A = 2$) $\to$ `9x9` sign / `10x9` integer locked matrix tested in lines 675–691.

*(Tiny residual stylistic notes, strictly non-blocking: (i) at line 18, writing "$O(n)$ integer comparisons" instead of "$O(m)$" for 2-action anonymous games is marginally cleaner since $m = n + 1$ is a matrix parameter; (ii) `verify.py` line 326 could optionally also call `inst.add_top(0, inst.N, 0)` directly in `compile_planar_monotone_sat` in addition to line 427.)*

---

## 3. Detailed Stage-by-Stage Verification Summary

### 3.1 Primary Source Verification (`arXiv:1001.0529v2` / `brandt.tex`)
- Checked `brandt.tex` extracted from `tools/.arxiv_cache/eprint/1001.0529.src`.
- Definition 4 (`def:matrix`, `brandt.tex` lines 236–246): verbatim match (modulo `brandt.tex` line 239's typographical slip `$c \in [m]^k$` for `$c \in [n]^k$`, confirmed by lines 237 and 322). `Fig. 1` (lines 253–257) confirms $0 \in \mathbb{N}$.
- `ME` definition (`brandt.tex` line 297), `lem:me_red` (lines 299–301), `lem:iwd_red` (lines 308–310), and Section 5 open problem (line 377): all cited accurately with exact reduction types ($\le_m^P$ vs $\le_{dtt}^P$).

### 3.2 Lemmas 1–2 (Hall Characterization, `PROOF.md` lines 28–58)
- Verified staircase duality $y_x \ge k \iff x \ge t_k$ ($x \in [0, A-1], k \in [0, B]$) and $x_y \ge k \iff y \ge s_k$ ($y \in [0, B-1], k \in [0, A]$) at all boundary values ($k = 0$, $t_k = A$).
- Verified active-interval formulas $I_c^+(P)$ and $I_c^-(P)$, their mutual disjointness (Lemma 1(3)), and Hall's condition equivalence via maximal-interval complement decomposition (Lemma 2).
- **Independent computational check:** Exhaustively verified Lemma 1 and Lemma 2 across all $\binom{6}{A}$ staircase paths on 40 random $6 \times 6$ sign matrices ($A \in \{1, \dots, 5\}$) against direct sign-activity computation and exact bipartite matching (`0` mismatches).

### 3.3 Stage 3 (Lemma 3: All-`+1` Endpoint Lock, `PROOF.md` lines 61–77)
- Verified $1 \le A \le M - 1$ guarantees rows $A - 1$ and $A + L \le M' - 1$ both exist.
- Verified both directions ($\Leftarrow$ including boundary steps $L_i = A$ and $R_i = A - 1$; $\Rightarrow$ exhaustive 3-case analysis at first lock-column step $i^*$). Airtight.

### 3.4 Stage 2 (Lemma 4: 2-Page Laminar Prefix-Sum $\to$ Fixed-Endpoint Zero-Slack `ME`, `PROOF.md` lines 80–126)
- Verified positivization (Step 1), bottom-up laminar tree induction (Step 2), collision-free matrix construction (Step 3), soundness for arbitrary non-diagonal paths via $t_{X_{t+1}} \ge X_{t+1} \iff s_{X_{t+1}} < X_{t+1}$, and completeness via the diagonal path $P(z')$ + maximal laminar subinterval decomposition.
- **Independent computational check:** Fuzz-tested 150 random Stage 2+3 instances (`YES=47`, non-trivial `NO=9`, trivial `NO=94`) plus 7 corner cases ($N = 1$, $T^* = 0$, $T^* = A$, $W_t = 3$ non-diagonal cheat tests) against an independently written exact ALL-endpoints `ME` DFS (`0` mismatches; all YES solutions verified directly against Def. 4).

### 3.5 Stage 1 (Rectilinear Planar Monotone $(2, 3)$-SAT $\to$ 2-Page Laminar Prefix-Sum, `PROOF.md` lines 129–237)
- Verified Unique Middle-Clause Property (`PROOF.md` lines 135–136), all 4 atomic gadgets (`Bar`, `Bar_rev`, `G_C`, `G_{C,right}`, lines 142–182), `link_top_eq` / `link_bot_eq` (lines 188–194), all clause inequalities (lines 206–207, 216, 220–223), complete case analysis for laminarity on both pages (including shared-endpoint adjacent clauses, 2-clauses enclosing 3-clauses, and nested 3-clauses in both bays), pairwise distinctness of arcs, equisatisfiability, and polynomial size bounds ($N \le 80 n_v$, $A = B \le 132 n_v \le 320 n_v$, $n = 2M + 1 \le 1280 n_v + 1$, $m = n + 1$, entries $\le n$).
- **Independent computational check:** Fuzz-tested 300 random dense rectilinear planar monotone $(2, 3)$-SAT instances ($n_v \in [2, 12]$) + opposite-leaning shared-endpoint combs ($n_v = 6$): `0` crossings on both pages, `0` duplicate arcs, and 100% exact $2^{n_v}$ truth-table match across 30 random formulas ($n_v \in [3, 6]$) and the 64-state shared-endpoint comb.

### 3.6 Independent Execution of `verify.py` and AST Audit (Pass 2)
- Ran `.venv/bin/python -u targets/brandt-1001.0529-matrix-elimination/verify.py`: exited with code `0`; all 5 verification stages printed `[PASS]` (including Definition-4 verification of end-to-end integer matrices $554 \times 553$, $698 \times 697$, and $1874 \times 1873$).
- Audited `verify.py` line 134 memoization key `(L, R, used & act_any[L][R])`: sound by directed convexity.
- Independent AST scan of updated `verify.py`: `floats: []`, `float_calls: []`, `divs: []`, `augdivs: []`.

---

## 4. Final Verdict

**`PASS`** — The proof in [`PROOF.md`](./PROOF.md) and exact verification script [`verify.py`](./verify.py) rigorously establish that **Matrix Elimination (`ME`) is $\mathsf{NP}$-complete under standard polynomial-time many-one reductions ($\le_m^P$), even restricted to $m = n + 1$**, resolving the Section 5 open problem of Brandt–Fischer–Holzer (`arXiv:1001.0529v2`), and that general `CE` and stepwise `IDS` in 2-action anonymous games are $\mathsf{NP}$-complete under $\le_{dtt}^P$ (hence $\le_T^P$).
