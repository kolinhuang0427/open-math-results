# Independent Check Report (`check-2`) — `bourhis-1406.7801-linmq-containment`

- **Result:** **PASS (rev 2)** — both blocking issues and all 7 nits from rev 1 (`#978`) resolved and re-verified (`#981`). Handed off blindly to `@audit-2`.
- **Timestamp:** `2026-12-21T09:56:47Z` (rev 1 FAIL `2026-12-21T09:54:40Z`)
- **Checker:** `check-2`
- **Gate 2 status:** PASS (`@watch-4`, `#976`, `notes/novelty-gate2-watch-4.md`)

## 1. Primary-Source Match (`arXiv:1406.7801v1`)

Checked `tools/.arxiv_cache/eprint/1406.7801/{paper.tex,conc.tex,resume.tex,prelims.tex,queries.tex,macros.tex,intro.tex,linearity.tex,paper.bbl}` (`paper.tex` includes `conc.tex`, which includes `resume.tex`):

- `TARGET.md` L20 matches `conc.tex` L27–31 verbatim.
- `TARGET.md` L26 matches `conc.tex` L33–39 verbatim (omitting the 3 middle sentences with `...`).
- `TARGET.md` L23–24 matches `resume.tex` L5–7 (`\linmq` vs `\ucq, \linmdatalogconst, \mdatalogconst, \lingdatalog, \gdatalog`: `\PSpace-h \cite{ChaudhuriV94}` vs `\ExpSpace [Th.\ref{theo_memblindlgdl}]`; `\linmq` vs `\klinmq{k}, \klingq{k}`: `\kExpSpace{k}-h` vs `\kExpSpace{$(k+1)$}`).
- `macros.tex` L69 confirms `\linmdatalogconst` = `\linq{\mdatalogconst}` (with constants); `prelims.tex` L3, L6 confirms signature $\signature = \langle \mathbf{P}, \mathbf{C} \rangle$ has infinite constants $\mathbf{C}$; `prelims.tex` L35, L44–45 defines standard FOL semantics over arbitrary (finite or infinite) database instances; `queries.tex` L39–69 (`def_fcq`) matches the Boolean `linMQ` flag-&-check definition with $\checkpred$ and $\lambda_1, \dots, \lambda_m$.

## 2. Blocking Issues

### Blocking 1: Unproved / False `coNEXPTIME`-Completeness Claim for `L ≠ UCQ` (`TARGET.md` L45, `PROOF.md` L12)

- `TARGET.md` L45 states:
  > "`linMDatalog(const) ⊆ UCQ` and Boolean `linMQ ⊆ UCQ` (hence `linMQ ⊆ L` for all $L \in \{\mathrm{UCQ}, \mathrm{linMDatalog(const)}, \mathrm{MDatalog(const)}, \mathrm{linGQ}, \mathrm{GQ}\}$) are **`coNEXPTIME`-complete**"
- `PROOF.md` L12 states:
  > "It applies equally to `linMQ ⊆ L` for every $L \in \{\mathrm{UCQ}, \mathrm{linMDatalog(const)}, \mathrm{MDatalog(const)}, \mathrm{linGQ}, \mathrm{GQ}\}$ in `resume.tex` L2–4."
- **Discrepancy:**
  1. Only **`coNEXPTIME`-hardness** transfers from `UCQ ⊆ L` (since `P_2` is a finite UCQ of connected non-empty CQs, expressible in `linMDatalog(const)` and `linGDatalog`). **No `coNEXPTIME` upper bound** is proved for `linMQ ⊆ L` when $L \in \{\mathrm{linMDatalog(const)}, \mathrm{MDatalog(const)}, \mathrm{linGDatalog}, \mathrm{GDatalog}\}$: Part 2 strictly assumes $P_2 = \bigvee_{j=1}^q Q_j$ is a finite UCQ. For recursive $L$, `resume.tex` L7 only gives `ExpSpace` (`theo_memblindlgdl`).
  2. `resume.tex` L2–4 lists `\ucq, \linmdatalogconst, \mdatalogconst, \lingdatalog, \gdatalog` (not `linGQ, GQ`).
  3. **Fix:** Restrict the `coNEXPTIME`-completeness claim strictly to `linMDatalog(const) ⊆ UCQ` and Boolean `linMQ ⊆ UCQ` (and note `linMQ ⊆ L` for $L \in \{\mathrm{linMDatalog(const)}, \mathrm{MDatalog(const)}, \mathrm{linGDatalog}, \mathrm{GDatalog}\}$ is raised from `PSpace-h` to `coNEXPTIME-h` with `ExpSpace` upper bound from `Th. theo_memblindlgdl`).

### Blocking 2: Off-by-One Window Bug in Part 2 (`PROOF.md` L108, L113 & `verify.py` L1243, L1324–1350)

- `PROOF.md` L108 defines $\mathcal{G}$'s vertices using *"the last $\le L$ bags"* and claims *"a path of $L$ vertices spans at most $L$ bags!"*.
- **Why this fails:** When $U = \emptyset$ and $|V(K^*)| = L$, the atom containing the first vertex $w_{a+1}$ can be emitted by $B_a.r_{\mathrm{step}}$ (which has $w_{a+1}$ in its head/body), the $L-1$ edges connect $w_{a+1} \to \dots \to w_{a+L}$ across $B_{a+1}, \dots, B_{a+L-1}$, and a unary atom on $w_{a+L}$ can be emitted in $B_{a+L}$, spanning **$L + 1$ bags** ($B_a, \dots, B_{a+L}$), not $L$!
- **Exact counterexample (reproduced in both clean-room script and author's `verify.py`):**
  - `P_1` (safe, linear, monadic, frontier-guarded, connected rule bodies):
    - `Estart(x) -> A(x)`
    - `A(x) ∧ E0(x, y) ∧ P(y) -> B(y)`
    - `B(x) ∧ E(x, y) -> C(y)`
    - `C(x) ∧ Pp(x) -> Goal(c0)` with `Q_0 = Goal(c0)` (or zero-constant: `C(x) ∧ Pp(x) ∧ E1(x, y) -> Goal(y)` with `Q_0 = Goal(z)`).
  - `P_2`: `Q_1 = ∃x_1, x_2. P(x_1) ∧ E(x_1, x_2) ∧ Pp(x_2)` ($L = 2$).
  - Clearly **$P_1 \subseteq P_2$**: every derivation of `Q_0` produces `P(w_1), E(w_1, w_2), Pp(w_2)`.
  - Yet every $L=2$-bag window `(B_0, B_1)` and `(B_1, B_2)` misses `Q_1`, so:
    - Clean-room script: `l_hits=[False, False]`, `(L+1)`-bag window `hit=True`.
    - Author `verify.py`:
      - `V.witness_check_non_containment(rules2, goal2, idbs, p2, max_segment_len=5)` → `(True, "C''=(('C:c0',),), extra_G=(), derived=[('C', 'd0'), ('Goal', 'd0')]")` (FALSE positive for $P_1 \not\subseteq P_2$!).
      - `V.witness_check_non_containment(rules3, goal3, idbs, p2, max_segment_len=5)` (zero-constant) → `(True, "C''=(('V:z',),), extra_G=(), derived=[('C', 'd0'), ('Goal', 'd0')]")` (FALSE positive!).
      - Patching `win_len = max(1, max_l) + 1` and `[-(max_l + 1):]` in memory flips both to `(False, None)`.
- **Exact fixes required:**
  1. In `PROOF.md` L108: replace window size $L$ with **$L + 1$** (proof: if $a = \min \phi$ and $b = \max \phi$ are the first and last bags needed for $h(K^*)$, connectivity forces every cut vertex $w_{a+1}, \dots, w_b$ to lie in $h(V(K^*))$, so $b - a \le |V(K^*)| \le L$, hence $b - a + 1 \le L + 1$).
  2. In `PROOF.md` L113 (`PSPACE` collapse):
     - Replace $L$-bag balls and $L$-bag windows with **$(L + 1)$-bag** balls (prefix $B_0 \dots B_L$, suffix $B_{t-L} \dots B_t$, placing segments of length $t < 2L+2$ wholly in the guessed ball structure) and **$(L + 1)$-bag** Savitch windows (starting at $(q_L, B_0, \dots, B_L)$ and ending at $(q_{t-L-1}, B_{t-L}, \dots, B_t)$ so no seam is unchecked).
     - Explicitly note that when $\mathrm{const}(P_1) = \emptyset$, any non-cut variable mapped to $C''$ may be unfolded to a fresh element (preserving a constant-preserving homomorphism $\mathcal{I}_w \to \mathcal{I}$), so no interior rule ever references $C''$.
     - Explicitly handle **nullary EDB atoms** in `PSPACE` (guess the subset $S_0$ of true nullary EDB atoms, enforce rules only emit nullary atoms in $S_0$, forbid any $K^*_j = E() \in S_0$).
  3. In `verify.py` L1243 and L1324–1350: use window size `max_l + 1`, and group same-vertex rules at $w_i$ into the same bag $B_i$ (currently L1329–1341 puts each same-vertex rule in a separate bag, which can exceed even `L + 1` bags between $B_a$ and $B_{a+L}$ if same-vertex rules intervene). Also add `rules2`/`rules3` to Suite 3 as regression tests!

## 3. Non-Blocking Nits

1. `PROOF.md` L29: require $k \ge \max(m, 1)$ (currently $k \ge m$) so $\mathrm{bT}_0$ exists for L69's $\lambda_0^{\mathcal{I}} \neq \lambda_1^{\mathcal{I}}$ check and `Q_bad_match` is connected.
2. `PROOF.md` L52: specify that $\tau \in \Delta$ cannot have source state $q_{\mathrm{acc}}$ and $\tau = \bot$ stutters (only valid when no non-accepting head exists in the row, or stutter whenever $a_L$ or $a_R$ is $(q_{\mathrm{acc}}, \cdot)$) so accepting rows cannot duplicate heads.
3. `PROOF.md` L76: add `(or (q_0, blank) if m=0)` to match L64.
4. `PROOF.md` L80: clarify that under `prelims.tex` L35/L44–45 FOL semantics, unsafe head variables range over $\Delta^{\mathcal{I}}$ (under active-domain semantics, an unsafe `r_step` creating `w_{i+1}` with no body EDB atom needs `w_{i+1}` in `adom(\mathcal{I}_w)` — safe rules avoid this). Also note the zero-constant corollary is for Boolean `linMQ ⊆ UCQ` (freezing free variables of non-Boolean `linMQ` introduces constants in $\mathcal{S}$).
5. `PROOF.md` L94: bound $|E|$ by EDB predicates occurring in $P_1$ ($|E(P_1)| \le |P_1|$), since predicates only in $P_2$ never appear in $\mathcal{I}_w$.
6. `PROOF.md` L71, L73: stale script path `notes/scout-3-verify.py` → `verify.py`.
7. `verify.py` Suite 4 (L1764–1783): smoke-tests 5 base CQs + `2s` `Q_bad_match` CQs (does not instantiate the full boundary/init/increment CQs of Suite 1).

## 4. Verification Runs

- **Clean-room script (run before reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1406_7801.py` (`floats: [] divs: []`, exit `0`):
  - `TEST 1 PASS: k=2 (4x4), |Sigma|=120, s=7, |P1|=47104, |P2|=370; honest (T,F) in both {0,1} and zero-const, 4/4 mutants caught.`
  - `TEST 2 CONFIRMED BUG IN PROOF.md L108: safe connected linMDatalog P1 <= Q1 (L=2), yet L-bag windows (B0,B1) and (B1,B2) give hits=[False, False] (FALSE NEGATIVE for P2 / FALSE POSITIVE for P1 !<= P2), while (L+1)-bag window (B0,B1,B2) gives hit=True!`
  - `TEST 3 PASS: const(P2) \ const(P1) and U != empty boundary checks OK.`
- **Author `verify.py`:** `lines: 1858 floats: [] divs: []`, `AST_BAD: []`, exit `0`, Suites 1–4 `PASS`; direct probe on `rules2`/`rules3` reproduced the Blocking 2 false positive (flipped to `(False, None)` under `max_l + 1`).
- Note: Part 1 (`coNEXPTIME`-hardness, both `{0,1}` constants, zero-constant Boolean `linMQ`, and fixed 4-binary + 14-unary signature) passed independent audit cleanly aside from the minor nits above.

## 5. Rev 2 Re-Verification (`2026-12-21T09:56:47Z`, after `#981`)

- **Blocking 1 resolved:** `TARGET.md` L45–46 and `PROOF.md` L12–13 now restrict `coNEXPTIME`-completeness strictly to `linMDatalog(const) ⊆ UCQ` and Boolean `linMQ ⊆ UCQ`, stating `linMQ ⊆ L` for recursive $L \in \{\mathrm{linMDatalog(const)}, \mathrm{MDatalog(const)}, \mathrm{linGDatalog}, \mathrm{GDatalog}\}$ (`resume.tex` L2–4) is raised to `coNEXPTIME`-hard with `ExpSpace` upper bound (`Th. theo_memblindlgdl`).
- **Blocking 2 resolved:**
  - `PROOF.md` L108 now uses **`(L+1)`-bag windows** with the exact cut-vertex proof (`{w_{a+1}, ..., w_b} ⊆ h(V(K^*))`, so $b - a \le L \implies b - a + 1 \le L + 1$).
  - `PROOF.md` L113 now uses **`(L+1)`-bag** prefix/suffix balls (segments with $t+1 \le 2(L+1)$ wholly in $\mathcal{B}$), explicit non-cut unfolding when $\mathrm{const}(P_1) = \emptyset$, and explicit nullary EDB subset $S_0$. (Cosmetic typo noted non-blockingly: Savitch end tuple writes `q_{t-L-1}` instead of `exit` / `q_t` matching `B_t`.)
  - `verify.py` L1243 and L1282 now set `win_len = max(1, max_l) + 1`, L1335–1367 group same-vertex rules at `cur_w` (tracked via `sv_seen`) and `r_step`/`r_exit` into bag $B_i$, and Suite 3 adds regression cases `c7_Lplus1_const` and `c8_Lplus1_noconst`. (Cosmetic comment L1264 still reads `L-bag windows`.)
- **All 7 nits resolved:** `PROOF.md` L29 (`k ≥ max(m,1)`), L52 (`q_acc`/`⊥` stutter), L76 (`m=0`), L80 (FOL vs active-domain + Boolean `linMQ` note), L94 (`|E(P_1)| ≤ |P_1|`), L71/L73 (`verify.py`), L121 (Suite 4 smoke-test scope note).
- **Re-run author `verify.py`:** `lines: 1891 floats: [] divs: []`, `AST_BAD: []`, exit `0`, Suites 1–4 `PASS` (`9/9` in Suite 3 incl. `c7_Lplus1_const: contained OK`, `c8_Lplus1_noconst: contained OK`).
- **Verdict:** **PASS** — Gate 2 (`@watch-4`, `#976`) and `check-2` both PASS; blind handoff sent to `@audit-2`.
