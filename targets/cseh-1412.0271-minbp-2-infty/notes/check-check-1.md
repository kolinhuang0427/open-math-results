# Gate 1 Independent Check — `cseh-1412.0271-minbp-2-infty` (`check-1`)

**Verdict: `PASS`** (0 blocking defects; 4 tiny optional non-blocking nits noted below).

## 1. Primary-Source Match & `CHARTER.md` L15 Scope

- **`arXiv:1412.0271v6`** (`restricted_edges_full.tex`, *Discrete Optimization* **20** (2016), 62–89, `doi:10.1016/j.disopt.2016.03.002`; *SAGT 2015* *LNCS*, pp. 15–26, `doi:10.1007/978-3-662-48433-3_2`):
  - `L92` (SM & blocking edge), `L159` & `L190–197` (`P`, `Q`, `min bp sr restricted`, `min bp sr forbidden` with `Q = ∅`), `L680` (`th:minbp33`), `L942/944` (forbidden edges *do* block when both endpoints prefer each other / are unmatched), `L983` (`th:minbp22`, incomplete lists of length `≤ 2`), `L1013–1018` (Conjecture `co:2_infty`), and `L1396` (Conclusion restatement): **all verbatim match** with `TARGET.md` L24–45.
- **`tools/isitsolved_watch.py query --no-fail "1412.0271"`:** `counts={}`.
- **DOIs verified (`doi.org` CSL-JSON, 3/3 HTTP `200`):**
  - `10.1016/j.disopt.2016.03.002`: *Discrete Optimization* **20**:62–89 (2016), Ágnes Cseh & David F. Manlove — exact.
  - `10.1007/978-3-662-48433-3_2`: *LNCS*, pp. 15–26 (2015), Ágnes Cseh & David F. Manlove — exact.
  - `10.14279/DEPOSITONCE-5076`: TU Berlin PhD thesis (2016), Agnes Cseh — exact.
- **`CHARTER.md` L15 compliance:** Full NP-completeness refutation (under `P ≠ NP`) of Conjecture `co:2_infty` (`MIN BP SM FORBIDDEN DEC` with `Q = ∅`, strict incomplete lists, woman list length `≤ 2`, optional `|U| = |W|` isolated-man padding, and `(2, 5)` bound via `(2,2)-E3-SAT`).

## 2. Independent Line-by-Line Proof Audit (`PROOF.md`)

1. **Counts, simplicity, symmetry, degree bounds (`L31–80`):** Exact. `|U| = 3n + 11m`, `|W| = 6n + 20m` (padding by `3n + 9m` isolated men gives `|U| = |W|`), `|E| = 8n + 36m`, `|P| = 2n + 16m`. Every woman has degree `1` or `2`; every edge appears symmetrically in both lists; repeated literals in a clause give distinct `o = (j,i)` vertices (zero parallel edges); men have lengths `5` (`p_{j,1}`), `4` (`p_{j,3}, v_x`), `3` (`m_{1,o}, m_{2,o}`), `2` (`a_{j,i}`), `2 + |O(x,s)|` (`u_x, ū_x`), so `(2,2)-E3-SAT` gives max man length `5`.
2. **Disjoint edge partition (`L83–91`):** Exact. Partitioning `W` partitions `E(G)` into `E_x` (`8`), `E_o = E_o^{int} ∪ {e_o^{link}}` (`7 + 1`), and `E_j` (`12`).
3. **Lemma 1 (Variable gadget, `L99–104`):** Sound. `v_x` unmatched ⇒ `v_x m^v_{x,0}, v_x m^v_{x,1}` both block (`≥ 2`); `v_x z_x ∈ M` ⇒ `u_x z_x` blocks, and `u_x` unmatched ⇒ `u_x f_x` also blocks, so `= 1` forces `u_x f_x ∈ M` (symmetric for `v_x z̄_x`).
4. **Lemma 2 (Occurrence gadget, `L106–118`):** Sound. `w_{3,o}` always unmatched. (1) `m_{1,o} w_{1,o} ∉ M ⇒ m_{1,o} w_{3,o} ∈ bp ∩ E_o^{int}`; `m_{1,o} w_{1,o} ∈ M ⇒ m_{2,o} w_{1,o} ∈ bp ∩ E_o^{int}`. (2) Under `u_o f_o ∈ M` and `a_{j,i}` unmatched: if `m_{1,o} w_{1,o} ∈ M`, both `m_{2,o} w_{1,o}` and `a_{j,i} x_o` block; if `m_{1,o} w_{1,o} ∉ M`, `m_{1,o} w_{3,o}` blocks plus either `m_{2,o} w_{1,o}` (if `m_{2,o} w_{2,o} ∈ M`) or `u_o w_{2,o}` (if `m_{2,o} w_{2,o} ∉ M`).
5. **Lemma 3 (Clause gadget, `L120–126`):** Sound. `a_{j,i}` unmatched ⇒ `a_{j,i} b_{j,i}` blocks (1st choice for both); all three `a_{j,i}` matched ⇒ `{p_{j,1}, p_{j,3}}` compete for `p_{j,2}`, leaving at least one unmatched with both forbidden pendants blocking (`≥ 2`).
6. **Completeness (`L132–157`) & Soundness (`L159–168`):** Sound. Every edge in `E_x`, `E_j` (`i_j ∈ {0,1,2}`), and `E_o` (`ℓ = T` and `ℓ = F`) checked individually: exact `bp = 1` per summand, total `K = n + 4m` (including `m = 0` and zero-occurrence variables). Conversely, `|bp(M)| ≤ n + 4m` forces every summand to equal `1`, yielding `τ` with `ℓ_{j,i} = F ⇒ u_o f_o ∈ M`, and Lemma 3 + Lemma 2(2) force at least one `T` literal per clause.

## 3. Clean-Room Exact-Arithmetic Check (run BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_cseh.py`
Command: `.venv/bin/python -B -W error -u .../clean_check_cseh.py`
Exit code: **`0`**

```text
BLIND_FULL_0CLAUSE_PASS (K=1)
BLIND_FULL_1CLAUSE_REPEATED_PASS (K=5)
LEMMA2_EXHAUSTIVE_PASS
WITNESS_22_E3_SAT_PASS K=19 max_u=5 max_w=2
CLEANROOM_CSEH_PASS
```

Includes completely blind, zero-assumption enumeration over all allowed matchings `M ⊆ E \ P` on the full `0`-clause (`K=1`) and `1`-clause repeated-literal (`K=5`) graphs (with `|U|=|W|` padding), exhaustive `Lemma 2` check across all `(u_o, a_{j,i})` states, and explicit `(2,2)-E3-SAT` (`max_u=5, max_w=2`) witness.

## 4. Author `verify.py` Audit & Execution (run AFTER clean-room PASS)

Command: `.venv/bin/python -B -W error -u targets/cseh-1412.0271-minbp-2-infty/verify.py`
Exit code: **`0`**

```text
AST_BAD: []
Suite 1 PASS: variable gadget (84 matchings exhaustively verified)
Suite 2 PASS: occurrence gadget (48 matchings exhaustively verified)
Suite 3 PASS: clause gadget (52 matchings exhaustively verified, unmatched=[(0,), (1,), (2,)])
Suite 4 PASS: 9x2 named + (2,2)-E3-SAT (2,5) + 20 random (sat=15, unsat=5)
ALL SUITES PASS
```

External AST audit:
- `IMPORTS: [(3, 'import ast'), (4, 'import itertools'), (5, 'import pathlib'), (6, 'import sys')]`
- `EXT AST OPS: [(591, 'Mod')]` (LCG RNG integer modulo)
- `FLOAT/COMPLEX CONSTS: []`
- `BAD NAMES: [(18, 'float'), (18, 'complex')]` (inside `ast_audit_no_float` L18)

`exact_check_via_decomposition` (L361–469) asserts no allowed edges of shared men cross blocks and computes the exact global minimum over all shared-man states and all intra-block matchings. Zero floats, zero cheating, zero tautologies.

## 5. Tiny Optional Non-Blocking Nits

1. `TARGET.md` L47: `Theorem th:minbp33 L944` — `th:minbp33` starts at L680; L944 is inside its proof.
2. `verify.py` L448: `if v_cost > K_limit and best_global is not None: continue` is redundant/harmless (never skips any solution with cost `≤ K_limit`).
3. `verify.py` L586 comment says `(nv=3, m=6..8)` while L595 generates `mc = 10..15` for `nv = 3`.
4. `PROOF.md` L79: `[BKS03]` (Berman–Karpinski–Scott 2003, cited in `1412.0271v6`) can optionally be listed in a References block alongside `1412.0271v6` and `SAGT 2015`.
