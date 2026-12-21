# Gate 1 Independent Check — `kiefer-1404.6673-hypercube-rationality` (`check-1`)

**Verdict:** **`PASS`** (zero blocking defects; 2 tiny optional non-blocking polish notes)

---

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **arXiv source verified (`tools/.arxiv_cache/abs/1404.6673.html` + `eprint/1404.6673/14icalp.tex`, 817 lines; `2407.18006/main.tex`):**
  - `arXiv:1404.6673v2` (`14icalp.tex`): PA definition (L333–336, sub-stochastic), Hypercube & Restricted Hypercube definitions (L615–625), `Proposition 6` (`prop-redCubeAut`, L631), `Remark 9` (`rem-hypercube`, L729–739), `Proposition 10` (`prop-PSPACE`, L764), `Theorem 11` (`thm-PSPACE`, L770), and Conclusions (L790–796) all match `TARGET.md` and `PROOF.md` verbatim.
  - `arXiv:2407.18006/main.tex`: `CG-Open27` (`Hypercube`, L5332–5348) and `ML-Open1` (`Probabilistic Automaton Minimisation`, L5560–5576) verified verbatim.
  - `arXiv:1605.06848` (`src_1605/theorem.tex` L6–75, `CKMSW17`): all **`66/66`** fractions in `M = (M' | W_ε)` verified byte-for-byte against `verify.py` (`CKMSW17_M_TEX_EXACT_MATCH_66_OF_66`).
- **CrossRef / DataCite DOI verification (all 14 DOIs in `PROOF.md` L346–359):**
  - All `13` CrossRef DOIs (`10.1145/3486220`, `10.1145/3188745.3188868`, `10.1016/0890-5401(89)90049-7`, `10.1137/16M1078835`, `10.1137/1.9781611974782.84`, `10.1016/0024-3795(93)90224-C`, `10.1007/978-3-662-43951-7_23`, `10.1016/C2013-0-11297-4`, `10.1016/S0019-9958(63)90290-0`, `10.1007/978-3-032-10503-5_5`, `10.1137/16M1080999`, `10.1007/s10107-019-01448-2`, `10.1137/070709967`) and `1` DataCite DOI (`10.4230/LIPIcs.ICALP.2016.103`) match verbatim.
- **`CHARTER.md` L15:** Completely settles both open questions (exact complexity = `∃R`-complete; rationality = unconditionally FALSE) for all four variants (Hypercube, Restricted Hypercube, sub-stochastic PA minimisation, strictly row-stochastic `{0,1}`-accepting PA minimisation), with explicit non-claims (`d ∈ {3, 4, 5}`, fixed `d`, `< 8` states, `NP ≠ ∃R`) and honest disclosure of unpublished `[SCKM16]` talk abstract.

---

## 2. Independent Clean-Room Exact-Arithmetic Verification (run before reading `verify.py`)

Script `<appDataDir>/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_kiefer.py`, executed with `.venv/bin/python -B -W error -u` (exit **`0`**):
- `LEMMA3_PASS` (`V` has no `2×2` all-1 submatrix, `8` ones -> `rank_+^R(V) = 4`; `B(α)` row-1 decomposition verified across `α ∈ {0, 1/3, 1/2, √2 - 1, 1}`).
- `LEMMA6_PASS` (exact `Q(√2)` rank-3 factorization of `C(α, α, α, α, √2)` + all three determinants `-1, -x, -y, -z`).
- `PROP4_SHITOV_21x21_EXACT_Q2_RANK19_PASS` (all `21` rows nonzero & distinct after row-norm, entries in `{0, 1, 2}`, exact `Q(√2)` rank-19 factorization `U_A V_A == A`, and zero-block claims verified).
- `LEMMA5_EXACT_Q2_FACTORIZATION_PASS (r_t=16)` (direct construction of `Γ(B, x)` for `τ = 2`, `x = √2`, `c = (5/2 - √2)^{-1}`, verified `G_t` exact rank-16 `Q(√2)` decomposition).
- `CLEANROOM_KIEFER_PASS`.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

All lemmas, propositions, and theorems checked and verified sound:
- **Lemma 1 (Ordered-Field BFS):** Minimal-support solution has linearly independent active columns, invertible `|S|×|S|` submatrix over `F`, hence `B^{-1} b_B ∈ F_{\ge 0}^{|S|}`.
- **Proposition 1 (`Exact NMF ≤_p (Restricted) Hypercube`):** Exact across all edge cases (`M = 0`, `r' = 0`, `M ≠ 0, r' ≥ 1`) and every ordered subfield `F ⊆ R`; `0 ∈ P_res ⊆ conv_R(Q')` forces `0 ∈ Q'`.
- **Proposition 2 (`Restricted Hypercube ≤_p PA Minimisation`):** Exact for both sub-stochastic (`k+1 → ℓ+1`) and strictly row-stochastic `{0,1}`-accepting (`k+2 → ℓ+2`) models; `J_1, J_2, J_3` disjointness, `|J_1|, |J_3| ≥ 1`, and `z_0 ∉ J_1 ∪ J_2 ∪ J_3` (via length-3/4/5 words on `b_1`) give `|J_2| ≤ ℓ - 1`.
- **Lemmas 2–5 & Proposition 3 (`ETR-INV ≤_p Exact NMF`):** Self-contained with zero reliance on unpublished `[Shi16]`. All four gadgets (`U_1, D, S_add, P_inv`), constant submatrix lower bounds (including `P_inv^{gad}` permutation `(2V_1, (1), 2V_2)`), sequential Lemma 4 blue/red stripping, exact 5-block lower-triangular zeros, Step 2 `c = (5/2 - x)^{-1}` sharing, preprocessing, and size bounds (`28m + 5n × 26m + 4n`, `r_Φ ≤ 25m + 4n`) verified exact.
- **Theorem 1 (`∃R`-completeness):** Membership (`ℓ < k`, `n' < n` via `[KW14]` Prop 10/Thm 11 + `∑ = 1` / `η'(η' - 1) = 0`) + hardness chain from peer-reviewed `[AAM22]` `ETR-INV`.
- **Theorem 2 & Corollary 3 (Irrationality):** Self-contained `21×21` matrix (Lemma 6 + Prop 4 forcing `a_1 = a_2` and `d = √2`) lifts to `d = 21` Hypercube (`21 → 19 < 20`), Restricted (`22 → 20 < 21`), `23 → 21` sub-stochastic & `24 → 22` strictly stochastic PAs; `[CKMSW17]` `6×11` matrix (`M^T` row-stochastic, `M` `6` rows) lifts to `d = 6` Hypercube (`11 → 5 < 6`), Restricted (`12 → 6 < 7`), `8 → 7` sub-stochastic & `9 → 8` strictly stochastic PAs (alphabet `17`).

### Minor Optional Non-Blocking Notes
1. `PROOF.md` L336: uses local `file:///Users/kolin/.../verify.py` link; relative `./verify.py` is slightly more portable.
2. `PROOF.md` L279 vs L282: variable `d` denotes `C[0,0]` in Lemma 6 / Prop 4 (clear from context, distinct from ambient dimension `d`).

---

## 4. Author `verify.py` Audit & Execution (after clean-room check)

- **Execution:** `.venv/bin/python -B -W error -u targets/kiefer-1404.6673-hypercube-rationality/verify.py` -> exit **`0`**, printed:
  - `AST_BAD: []`
  - `Suite 1 PASS.` (Lemma 1 irrational-to-rational BFS, Prop 1 edge cases, literal `KW14` Fig. 2, backward extraction).
  - `Suite 2 PASS (incl. 48x45 ETR-INV->NMF->Hypercube->PA end-to-end irrational witness).`
  - `Suite 3 PASS (21x21 matrix, d=21 hypercube, 23->21 & 24->22 PAs + negative mutations).`
  - `Suite 4 PASS (d=6 hypercube + 8->7 sub-stochastic & 9->8 strictly stochastic PAs).`
  - `ALL SUITES PASS`
- **External AST audit:**
  - `IMPORTS: [(23, ['ast']), (24, ['os']), (25, "from fractions import ['Fraction']")]`
  - `EXT AST OPS: []` (zero `Div`/`FloorDiv`/`Pow`/`Mod`)
  - `FLOAT/COMPLEX CONSTS: []`
  - `BAD NAMES: [(1511, 'open')]` (strictly inside `run_ast_audit()` reading `__file__`).
- `pa_globally_equivalent` (L368–416) checked: insertion-order RREF closure over `Q(√2)` + `eta_d` orthogonality is mathematically exact for all `w ∈ Σ^*`. Zero cheating, zero tautologies.
