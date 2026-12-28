# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/johnson-cs0305007-ddd-complexity/` (`arXiv:cs/0305007v1`, *J. Autom. Reasoning* **42**(1):35–76, Jan. 2009 [online Dec. 11, 2008], `doi:10.1007/s10817-008-9106-5`, `bottom.tex` §9 Q3 `L1482–1492`)
**Verdict:** **PASS** (0 blocking defects; 2 tiny optional polish nits listed below)

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:cs/0305007` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2003-05-13; single gzipped `bottom.tex`, 2052 lines).
- CrossRef `https://api.crossref.org/works/10.1007/s10817-008-9106-5` confirms author (C. A. Johnson), title (*Computing Only Minimal Answers in Disjunctive Deductive Databases*), Volume `42`, Issue `1`, `page: '35-76'`, online 2008-12-11 (`c=0`).
- `TARGET.md` L19–28 quotes `bottom.tex` `L1482–1492` verbatim, and all definitions/theorems (`L154–165`, `L177`, `L184–189`, `L208–210` Thm. 1.6, `L234–239` Def. 2.1, `L502–506` Thm. 2.6(a), `L531` Thm. 2.7(b), `L1476` Q2) match verbatim.
- **CHARTER.md L15 compliance:** Exact polynomial-hierarchy completeness for **all seven** problems `(i)–(vii)` in §9 Q3, strictly respecting `L163` (`k > 0` and `r > 0 ⟹ h > 0`), plus both inclusion-maximal and total readings for `(ii)`.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **§0 Preliminaries (`PROOF.md` L19–42):** Sign convention (`C^+` = FALSE, `C^-` = TRUE), `P`/`coNP`/`Σ_2^P`/`Π_2^P` building blocks, canonical `QSAT_{2,∃}`, `QSAT_{3,∀}`, `QSAT_{3,∃}`, and `q=0` / empty-term edge cases all sound.
- **§1 Item (i) (`T_1`, `Σ_2^P`-c):** Claim 1.1 (`w ∉ C^- ⟹ C = ∅`) and both directions airtight (`w ∈ C^-` forces `M^* ⊂neq C^-` whenever some `τ(Y)` falsifies `ψ(σ, τ)`).
- **§2 Item (ii) (`T_1, ℓ = ¬w`, `Σ_2^P`-c):** Both inclusion-maximal (equivalent to membership in some CSC for finite `ℒ`) and total readings airtight (plus `Σ_2^P`-hardness for cardinality-maximum).
- **§3 Item (iii) (`T_3`, `Π_3^P`-c):** Membership in `Π_3^P`, Cases A/B (`w ∉ C^-` / `w ∈ C^-`), and converse `C_σ` (`dom = Z ∪ Z̄`) all airtight.
- **§4 Item (iv) (`T_4, ℓ = ¬s`, `Σ_3^P`-c):** Membership in `Σ_3^P`, Claim 4.1(1)–(3) (`C_σ` CSC, `dom(C) ⊆ D_σ`, antichain `|D_σ| = 4 + 3p`), and bidirectional equivalence between `∃ D (CSC, dom(D) ⊃neq D_σ)` and `¬∀X∃Y ¬⋁ D_k(σ, X, Y)` all airtight (including `q ∈ dom(D) \ D_σ` when `X = Y = ∅`).
- **§5 Item (v) (`T_5, H = {L\{u}, L\{v}}, β = 2`, `Π_3^P`-c):** Membership via Thm. 1.6 (`|S| ≤ m`), Claim 5.1 exact classification of `M_1^σ`, `M_2^σ`, `M_0^{σ,τ}`, and `σ_1 = σ_2 = σ` / `σ := σ_1` argument all airtight.
- **§6 Item (vi) (positive `T_6, Φ_6`, `Σ_3^P`-c):** Prenex quantifier-merging membership (`∃(T^*,M)∀(M_1,M')∃M_2`) and both directions airtight.
- **§7 Item (vii) (positive `T_7, Φ_7`, `Σ_2^P`-c):** Membership and both directions airtight.

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_johnson.py`, zero floats, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_JOHNSON_PASS`.
  - Verified `L163` on all 6 DBs, pure positivity on `T_6, T_7`, items `(i),(ii)` (4 cases incl. `q=0`, empty term), `(iii)` (4 cases), `(iv)` (6 cases incl. empty CNF, `Z=['z']`), `(v)` directly via Thm. 1.6 (4 cases), `(vi)` exhaustively over all `2^|T_6|` subsets (4 cases), and `(vii)` exhaustively over all `2^|T_7|` subsets (4 cases).
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/johnson-cs0305007-ddd-complexity/verify.py` → exit `0`:
    - `OK (i),(ii): 9 cases`
    - `OK (iii): 10 cases`
    - `OK (iv): 14 cases`
    - `OK (v): 10 cases`
    - `OK (vi): 8 cases`
    - `OK (vii): 9 cases`
    - `PASS`
  - External AST audit: `IMPORTS: []`, `AST_BAD: []`.

## 4. Non-Blocking Optional Polish Nits

1. `PROOF.md` L177: explicitly mention `s`-body rules (`s & ~q -> q`, `s & ~y_j -> y_j`, `s & z_r & ~v_r -> v_r`, etc.) are trivially covered by `s ∈ D^+`.
2. `PROOF.md` L249/L257/L284: predicate `t` in `ℒ_6` shares the symbol `t = |Y|` used in `j = 1..t` (rename predicate e.g. `r_0` to avoid clash).
