# Gate 1 Independent Check — `rudolph-1412.4485-gbts-recognizable`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T04:17:29Z` (R1) / `2026-12-22T04:18:46Z` (R2)
- **Verdict:** **`PASS` (R2 — R1 false semi-oblivious remark removed and moved to Non-claims; main Theorem 1 for oblivious `gbts`, Lemmas 1–4, L15 scope, 2/2 DOIs, clean-room, and `verify.py` are 100.0% SOUND)**

## 1. Primary-Source Statement & DOI Check
- **Sources fetched:** `tools/arxiv_fetch.py abs` + extracted `1412.4485.src` (`sec-preliminaries.tex`, `sec-gbts.tex`, `sec-conclusion.tex`) and `2307.08481.src` (`conclusion.tex`).
- **Verbatim quotes verified:**
  - `1412.4485v1` `sec-conclusion.tex` L18–19: exact match (*"It remains an open question whether `gbts` is recognizable. We conjecture that the answer is yes."*).
  - `2307.08481v2` `conclusion.tex` L5: exact match (*"In particular, we aim to investigate if a rule set's membership in `gbts` or `wgbts` is decidable. For `gbts`, this has been widely conjectured, but never formally established."*).
  - Oblivious rule application (`sec-preliminaries.tex` L53, L66–68), `def-greedy` (`sec-gbts.tex` L19–21), `def-dt` (`sec-gbts.tex` L47–55), `def-gbts` (`sec-gbts.tex` L137–139): exact matches.
- **CHARTER.md L15 compliance (main Theorem 1):** **FULL MATCH** for oblivious `gbts` (the exact definition of `arXiv:1412.4485v1`), covering arbitrary finite arities, constants, arity-0 predicates, empty bodies/heads, and repeated frontier variables.
- **DOIs verified via CrossRef (2/2 HTTP `200`):**
  - `10.1007/978-3-031-43619-2_26`: *JELIA 2023*, LNCS, pp. 369–384 (`2023`), Tim S. Lyon, Sebastian Rudolph. **OK.**
  - `10.1090/s0002-9947-1969-0246760-1`: *Trans. AMS* **141**:1–35 (`1969`), Michael O. Rabin. **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Lemma 1 (Critical-instance reduction, oblivious):** `D_0 = {a} ∪ C_R`, `h` maps `C_R → C_R`, `T_0 \ C_R → a`, `N → N`. Exact for oblivious chase (incl. constants outside `C_R`, predicates outside `Σ`, arity-0, empty body/head). **Airtight.**
- **Lemma 2 (Pairwise bag separation):** Maximal-depth creation bag `B_{m(w_1)}` + connectedness of rooted subtrees `T_z` ⇒ `T_{w_1} ∩ T_{w_2} = ∅` and `y_1 ≠ y_2`. **Airtight.**
- **Lemma 3 (3-copy canonical greedy chase `P^*`):**
  - `(⇐)`: finite `K^*_t`, stage-order extraction gives greedy derivation `S` with `vars(A_j) ∪ D_0 = terms(v_{j+1})`, appending `(R^*, π^*)` is non-greedy. **Airtight.**
  - `(⇒)`: `c = 1` reserved solely for `r_1`, `c = 2` solely for `r_2`, `c = 3` for all other bags ⇒ `g(r_1) ≠ g(r_2)` and `γ^{-1}(γ(w_i)) = {w_i}` even if `g` merges two other `c = 3` bags; `terms(v) = γ(terms(B_i))` exact; connectedness yields `r_2 ∈ T_{w_1} ∩ T_{w_2}` contradiction. **Airtight.**
- **Lemma 4 (MSO axiomatization in `S_k S` & Theorem 1):**
  - `Creates`/`SlotEq`/`SameBag_2` exact (checked `z = w` base case, determinism of `Reuse`, mutual exclusivity w/ `Fresh`).
  - `BodySat`/`ArgMatch` exact (incl. root vs non-root, constants, repeated frontier vars, empty body/head).
  - `(A1)–(A4)`: monotonicity of `ExistsBody(X, ...)` in `X` ensures `(A4)` uniquely characterizes `P^*` without requiring `ValidChild` on arbitrary quantified `X`.
  - Rabin's Tree Theorem (`S_k S` interprets in `S_2 S`) decides `Θ_R`. **Airtight.**
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_rudolph_1412.py` (self-AST-checked, zero float/div/pow/mod).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_rudolph_1412.py` → exit `0`:
    `CLEANROOM_RUDOLPH_1412_PASS semi_obliv_ce=(c1_nodes=6,c3_wit=True) sep=(None,True) eng=True wfg=None const_ar0=None`
- **Author `verify.py`:**
  - External AST audit: `EXTERNAL_AST_BAD: []`.
  - Run: `.venv/bin/python -B -W error -u targets/rudolph-1412.4485-gbts-recognizable/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS`.

## 3. R1 Defect Verified Closed in R2
1. **FALSE semi-oblivious `gbts` claim (`TARGET.md` L27 & `PROOF.md` L182):** Removed from both files; `TARGET.md` L33 now explicitly lists semi-oblivious `gbts` (where identifying `a_1, a_2` into `a` breaks Lemma 1) as a non-claim; `verify.py` L628 comment updated to `# 1-copy (no duplicate oblivious firing) MUST miss it!`. **CLOSED.**
   - *(R1 counterexample preserved for reference: `R_0: p(x) → ∃u q(x, u)`, `R_1: q(x_1, z_1) ∧ q(x_2, z_2) ∧ d(x_1, x_2) → r(z_1, z_2)` from `{p(a_1), p(a_2), d(a_1, a_2)}` vs `F_crit` with `c=1`.)*
2. **R2 re-run:** `.venv/bin/python -B -W error -u targets/rudolph-1412.4485-gbts-recognizable/verify.py` → exit `0`, `AST_BAD: []`, `curated=6 sep_1vs3=PASS`, `non_greedy_folded=71`, `extracted_non_greedy=3`, `ALL SUITES PASS`.
