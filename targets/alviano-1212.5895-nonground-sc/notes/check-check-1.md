# Gate 1 Independent Check — `alviano-1212.5895-nonground-sc` (`check-1`)

**Verdict:** **R2 PASS** (R1 FAIL fixable `#1660` -> all 3 blocking slips, all 4 nits, and `verify.py` L13–17 docstring applied by `scout-3` at `#1662` and verified below)

### R2 Verification (`#1662`)
- `PROOF.md` L44: `2^m >= max(n, 2)`, `V` halts within `<= 2^m` steps, total `<= 3·2^m << 32·2^m - 1` (also ensures `m >= 1`) — PASS.
- `PROOF.md` L61: `n = 0` edge case noted (`(q_0, ⊔)` + `val(t) >= 1`) — PASS.
- `PROOF.md` L91: `main.tex` line reference updated to `L1062–1118` — PASS.
- `PROOF.md` L105–110: defines `J^*_ext := F_Y ∪ {p̄ : p ∈ Y, p, p̄ ∉ F_Y}` and uses `O[J^*_ext]` in L106 & L109 (redundant `w ∈ F'` dropped in L109) — PASS.
- `PROOF.md` L111–116: 5 exhaustive disjoint `X`-total cases including `v ∈ F', F_Y ≠ ∅ -> O[J]` (L113) and explicit `J`-extension in L115–116 — PASS.
- `PROOF.md` L143–148 (`P_Φ`): `F' ⊆ M[I, J], F' ⊈ O[I], w ∉ F'`, `F' ⊆ M'[I, J], w ∈ F'`, explicit `{x, x̄}/{y, ȳ}/{u, w}` in L146, clean partition check in L148 — PASS.
- `TARGET.md` L15: updated to `cs.LO; cs.CC` — PASS.
- `verify.py` L13–17: docstring matches executed suites (`AST_PARSE_OK`, code untouched since R1 `ALL SUITES PASS`).

---

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **arXiv source verified (`tools/arxiv_fetch.py` -> `tools/.arxiv_cache/abs/1212.5895v1.html` + `eprint/1212.5895/main.tex`, 1696 lines):**
  - `arXiv:1212.5895v1`, Title: *Complexity of super-coherence problems in ASP*, Submitted `24 Dec 2012`, Subjects: `Logic in Computer Science (cs.LO); Computational Complexity (cs.CC)`, `Comments:` empty.
  - Verbatim conjecture quote at `main.tex` L284–286 matches `TARGET.md` L17 word-for-word.
  - `def:phi_program` at `main.tex` L766–810 matches `PROOF.md` L122–126; `def:norm_phi_program` at `main.tex` L1133–1164 matches `PROOF.md` L91 (the `AFW14` unguarded gap on `F = {y}` is real, and `main.tex` L1098 also has the `J^* = F ∩ (Y ∪ Ȳ)` slip noted below).
- **CrossRef DOI verification (all 3 references in `PROOF.md` L157–159):**
  - `10.1017/S147106841300001X`: *Theory and Practice of Logic Programming* **14**(3):`339-361` (online `2013-08-09`, print `2014`) — match.
  - `10.1145/261124.261126`: *ACM Transactions on Database Systems* **22**(3):`364-418` (`1997-09`) — match.
  - `10.1016/S0168-0072(98)00057-8`: *Annals of Pure and Applied Logic* **97**(1–3):`231-260` (`1999-03`) — match.
- **`CHARTER.md` L15:** Both conjectures settled in full (`co-NEXP^{NP}`-complete for normal, `co-NEXP^{Σ_2^P}`-complete for disjunctive, function-free non-propositional ASP over $U_P$ and $F \subseteq \mathrm{HB}(P)$, matching the cited `[EGM97, GLV99]` setting).

---

## 2. Independent Clean-Room Exact-Arithmetic Verification (run before reading `verify.py`)

Script `<appDataDir>/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_alviano.py`, run with `.venv/bin/python -B -W error -u` (exit **`0`**):
- `NORMAL_ALL_16_QBF_GUARDED_PASS (16 x 128 fact sets)`
- `AFW14_UNGUARDED_GAP_CONFIRMED (phi=yb&(x|xb), F={y})`
- `PROOF_L106_O_FY_BUG_CONFIRMED & L111_MISSING_CASE_CONFIRMED`
- `NORMAL_FIXED_PARTITION_512_OF_512_PASS (incl. L109 O[F_Y] fix)`
- `DISJ_ALL_256_QBF_PASS (true=49 x 512 F', false=207)`
- `SUCC_L_PATTERNS_PASS (L=1..6)`
- `UNIFY_COL_TRIPLES_PASS (K=2..5)`
- `INIT_ROW_GE_N_PATTERNS_PASS (m=1..4)`
- `POS_ARITY_NORMAL_PASS (6 QBFs x 1024 fact sets)`
- `CLEANROOM_ALVIANO_PASS`
- Plus standalone disjunctive positive-arity check (`u(0)<->u(1)`, `v(0)<->v(1)`, `w(0)<->w(1)`): `DISJ_POS_ARITY_CLEANROOM_PASS`.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

### Blocking Proof Fixes (3 real slips; core theorem & reduction are sound)
1. **`PROOF.md` L106 & L109 (`O[F_Y]` bug, inherited from `AFW14` `main.tex` L1098):**
   When $F_Y$ is not $Y$-total, $O[F_Y]$ is not in the $O[J^*]$ family (L96) and is **not** an answer set: rule (3) derives both $p$ and $\overline{p}$ for every untouched $p \in Y$ (confirmed in clean-room: `F' = {v, w}` gives `O[∅]` NOT an AS; `F' = {v, y_1, bad}` on $Y = \{y_1, y_2\}$ gives `O[{y_1}]` NOT an AS).
   - **Fix:** Replace `O[F_Y]` in L106 and L109 with `O[J^*]` where $J^* := F_Y \cup \{\overline{p} : p \in Y,\; p, \overline{p} \notin F_Y\}$ (equals $F_Y$ on every touched variable, picks one polarity on untouched variables; note also in L109 `"or w ∈ F'"` is redundant since non-contradictory with $v \in F'$ implies $w \notin F'$ and thus $F_Y \ne \emptyset$).
2. **`PROOF.md` L111–115 (missing case in `N'_Φ` partition):**
   Non-contradictory, $X$-total $F'$ with $\mathrm{bad} \notin F'$, $v \in F'$, and $F_Y \ne \emptyset$ (e.g., $F' = \{x, v, y\}$) matches none of L112–115.
   - **Fix:** Add a 5th bullet: *"If $v \in F'$ and $F_Y \ne \emptyset$: pick any $J \subseteq Y$ with $F_Y \subseteq J \cup \overline{Y \setminus J}$ and set $M := O[J]$ (rule (3) derives $w$ from $F_Y \ne \emptyset$, rule (4) derives $X \cup \overline{X}$ from $v, w$, and rule (3) derives $J \cup \overline{Y \setminus J}$ from $w$, so $\mathrm{lfp} = O[J]$)."* Also state explicitly in L114–115 to pick any $J \subseteq Y$ extending $F_Y$ when $v \notin F'$ and $(F_Y \ne \emptyset \text{ or } w \in F')$. *(Verified on all `512/512` fact sets for $Y = \{y_1, y_2\}$.)*
3. **`PROOF.md` L44 (`2^K - 2^{K-1}` step-bound arithmetic slip):**
   With $K = m + 5$ ($2^K = 32 \cdot 2^m$), starting at column `00001 0^m` ($2^m$) and running for $2^K - 2^{K-1} = 16 \cdot 2^m$ steps lets the head reach column $17 \cdot 2^m$; returning left to $\vec{c}_1 = 1$ takes $17 \cdot 2^m - 1$ steps, totaling $33 \cdot 2^m - 1 > 32 \cdot 2^m - 1 = 2^K - 1$.
   - **Fix:** Enlarge $p$ by a constant so that $2^m \ge \max(n, 2)$ and $V$ halts within $2^m$ steps (total $\le 3 \cdot 2^m \ll 32 \cdot 2^m - 1$; also guarantees $m \ge 1$ for L70 and L151).

### Minor Wording / Metadata Nits (please fold into the same edit)
4. **`PROOF.md` L143–147 (`P_Φ` case split):** `O[I] ⊊ F' ⊆ M[I, J]` misses non-contradictory $F'$ that do not contain $O[I]$ (e.g., $\{v\}$, $\{y, w\}$, $\{y\}$); state `F' ⊆ M[I, J]` with `F' ⊈ O[I]` (and $w \notin F'$) for Case 2, `F' ⊆ M'[I, J]` with $w \in F'$ for Case 3, and in L145 clarify "contradictory pair" means $\{x, \overline{x}\}$ or $\{y, \overline{y}\}$ (since $M[I, J], M'[I, J]$ contain $Z \cup \overline{Z}$).
5. **`TARGET.md` L15:** `cs.LO` -> `cs.LO; cs.CC` (matching `1212.5895v1.html`).
6. **`PROOF.md` L91:** `L1055–1095` -> `L1062–1118` (`Suppose that \Phi is true` block in `main.tex`).
7. **`PROOF.md` L61 (optional):** assume $n \ge 1$ (or note for $n = 0$ cell `00001 0^m` holds `(q_0, \sqcup)`).

### Verified Sound
- Section 1 (Membership), Lemma 1 (both `co-NEXP^{NP}` and `co-NEXP^{Σ_2^P}` quantifier normal forms, disjoint query witnesses, negation), Section 3 (`succ_L` patterns, `c`-unification, prefix patterns, Cook–Levin schemas and polarities — CNF violation -> `v` for Case 1, DNF violation -> `w ∨ u` for Case 2), `N'_Φ` `Φ_x`-false direction & `bad` guard, `P_Φ` models & `Φ_x`-false direction, and positive-arity `p(0) <-> p(1)` reduction (L151).

---

## 4. Author `verify.py` Audit & Execution (after clean-room check)

- **Execution:** `.venv/bin/python -B -W error -u targets/alviano-1212.5895-nonground-sc/verify.py` -> exit **`0`** (11s), printed:
  - Suite 1: `PASS: exact succ_L and (c_L, c, c_R) verified for L = 1..4.`
  - Suite 2: `PASS: exact t >= n prefix patterns verified for all m=1..4 and all n.`
  - Suite 3: `Normal m=1 (y=x TRUE, ~y(0) TRUE, conflict FALSE -> F=[('ox', (0,)), ('ox', (1,))]; all 2048 F each)`, `ALL 16 2-var normal QBFs (512 F each) + unguarded regression F={y(0)}`, `Normal positive-arity v,w,bad (1024 F each)`, `ALL 256 3-var disjunctive QBFs (512 F each) + exact P^d_x grounding (51 rules)`.
  - Suite 4: `PASS: exact 2x3 tableau constraints match TM simulation (4 inputs + corruptions).`
  - Final line: `ALL SUITES PASS`.
- **External AST audit:** `IMPORTS: [(25, ['itertools'])]`, `EXT AST OPS: []`, `FLOAT/COMPLEX CONSTS: []`, `BAD NAMES: []`.
- **Minor non-blocking `verify.py` note:** Docstring L17 says `AND the positive-arity u/v/w variant!` for disjunctive `(b)`, though `suite_3_super_coherence()` only invokes `pos_arity=True` on normal (L505–535) and calls `build_disj_nonground(..., pos_arity=False)` at L579.
