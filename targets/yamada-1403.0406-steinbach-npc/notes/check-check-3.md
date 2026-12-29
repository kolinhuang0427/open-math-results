# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/yamada-1403.0406-steinbach-npc/` (`arXiv:1403.0406v2`, *FLOPS 2014* LNCS 8475:319–335, `doi:10.1007/978-3-319-07151-0_20`; *TPLP* **16**(2):163–188, 2016 [online 2015-06-08], `doi:10.1017/S1471068415000083`; `paper.tex` `L331–400, L448–456, L2093–2098`)
**Verdict:** **PASS** (0 blocking defects; 3 tiny optional polish nits listed below)

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:1403.0406` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2014-03-03, `v2` 2015-03-21; `jref`: *Theory and Practice of Logic Programming* 16 (2016) 163–188).
- CrossRef confirms both DOIs: `10.1017/s1471068415000083` (`volume: '16'`, `issue: '2'`, `page: '163-188'`, published 2015-06-08, `c=3`) and `10.1007/978-3-319-07151-0_20` (`page: '319-335'`, 2014, `c=2`).
- `TARGET.md` L27–29 quotes `paper.tex` `L2093–2098` verbatim, and `TARGET.md` L31–35 matches `Def. \ref{def:Steinbach}` (`L374–400`) and `Thm. \ref{thm:Steinbach}` (`L448–456`, including footnote `L452–455` on Steinbach 1990 `w(+) = 0`).
- **CHARTER.md L15 compliance:** Full refutation of the conjecture `>_S orientability ∈ P` (modulo `P ≠ NP`) across all standard parameterizations (single minimal AC symbol `+`, `w(+) = 0` or unrestricted, partial or total precedence, `w_0 = 1` or unrestricted, ground and general orientability), plus full `NP`-membership proof.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **Part 1 (`NP` membership, `PROOF.md` L20–46):** Airtight. Precedence extension preserves AC-minimality and unique top zero-weight unary symbol; monotonicity `s >_S t ⟹ s ≫_S t` holds by structural induction on syntax-tree size; `=_AC` canonicalization is poly-time; guessed `(≫, flag, P, tags)` with strict size decrease guarantees acyclicity and soundness of `EQ_2`/`EQ_3`; `EQ_3` multiset cancellation modulo `=_AC` is sound and complete; LP feasibility over `ℚ` clears denominators by `L ≥ 1` to yield an integer `(Lw, Lw_0)`.
- **Part 2 (`R_φ`, `PROOF.md` L50–96):** Valid linear-size ground reduction (`2n + 7` symbols, `11 + 9n + m` rules, single AC symbol `+`, single constant `d`), degenerate cases `m = 0` and empty clause handled cleanly.
- **Part 3 Forward (`PROOF.md` L102–126):** Verified every single rule `(B1)–(B11)`, `(V1_j)–(V9_j)`, `(C_i)` against the witness `w(H)=w(L)=1, w(M)=2, w(D)=3, w(E)=1, w(d)=w_0≥1, w(+)=w_+≥0`, `{w(p_j),w(p̄_j)}={3,1}`, and `H > M > p_1 > p̄_1 > ... > D > E > d > L > +`. All 100% valid.
- **Part 3 Converse (`PROOF.md` L128–160):** Verified every step:
  1. `(B1),(B2)` force `w(H) = w(L)` and `H > L`.
  2. `(B3)–(B7),(V1_j),(V2_j)` force `H > M,D,E,p_j,p̄_j` and `M > D,E`, hence admissibility forces positive weights on `M,D,E,L,H,p_j,p̄_j`.
  3. `(B8)–(B10)` force `w(D)+w(E)=2w(M)` and `w(D)≥w(E)`; `w(D)=w(E)=w(M)` breaks `(B11)` since `M > D, E` and `D, E, M` are distinct non-AC symbols. Hence `w(D) > w(M) > w(E)`.
  4. `(V3_j)–(V6_j)` force `w(p_j)+w(p̄_j)=w(D)+w(E)` and `w(p_j),w(p̄_j)≤w(D)`; both `< w(D)` breaks `(V9_j)` since no element of `{p_j(d),p̄_j(d)}` dominates `D(d)`. Hence `{w(p_j),w(p̄_j)}={w(D),w(E)}`.
  5. `(C_i)` forces at least one literal of weight `w(D)` per clause (`w(D) > w(E)`), yielding a satisfying assignment `α`.

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_yamada.py`, zero floats, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_YAMADA_PASS`.
  - Forward witness checked on 4 CNF formulas (unit, 2-SAT, 3-SAT with repeated literal & 4-clause) across `(w_+, w_0) ∈ {0, 2} × {1, 3}`.
  - Converse failures checked on `(B11)` (`w(D)=w(E)=w(M)=2`), `(V9)` (`w(p1)=w(pb1)=2 < 3`), and all-dichotomy weights for UNSAT 2-SAT (`w_+∈{0,1}`, `w_E∈{1,2}`, `w_M∈[w_E+1..3]`).
  - Minimal partial-order precedence (only forced pairs from `B2–B7, V1–V2, V7–V8`) verified directly on `n=1`.
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/yamada-1403.0406-steinbach-npc/verify.py` → exit `0`:
    - `SUITE 1 PASS: 9 named/edge CNF cases (5 SAT verified across all 4 (w0,w+) modes)`
    - `SUITE 2 PASS: base_exhaustive(valid=4, equal_DE_refuted=4); var_pairs=[(1, 3), (3, 1)] (exact {(1,3),(3,1)})`
    - `SUITE 3 PASS: 60 random CNF instances (sat=30, unsat=30) + partial->total monotonicity check`
    - `ALL SUITES PASS`
  - External AST audit: `IMPORTS: [('itertools', 8), ('random', 9)]`, `AST_BAD: []`.

## 4. Non-Blocking Optional Polish Nits

1. `PROOF.md` L24: `"|s| + |t|"` means syntax-tree size `size(s) + size(t)` (matching `L40`), not term weight.
2. `PROOF.md` L11 / L44: for the fixed `w_0 = 1` variant, `NP` membership follows from integer linear programming being in `NP` rather than denominator clearing by `L`.
3. `PROOF.md` L88–89: rules `(V7_j),(V8_j)` are valid and harmless though unused in the converse (omitting them even yields `11 + 7n + m` rules); `verify.py` L271/L280–282 has a few unused local variables (`base_syms`, `base_un`, `base_prec`).
