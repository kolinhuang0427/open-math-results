# Blind Adversarial Audit Report — `targets/dinesh-1808.07199-formula-energy`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` minor non-blocking notes `M1`–`M3` — **recommend fixing `M1` [`PROOF.md` L36 false parenthetical `(equivalently, fEC(f) ≥ 1)` on `f = ¬x_i`] before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Krishnamoorthy Dinesh, Samir Otiv, and Jayalal Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*, `arXiv:1808.07199v2` (revised Sep 12, 2020; COCOON 2018; *TCS* 2020, `doi:10.1016/j.tcs.2020.09.003`), `tools/.arxiv_cache/eprint/1808.07199/paper-final.tex` (L155–200, L335–360, L460–495, L505–555, L1105–1215, L1380–1418).
  - Target statement & proof: `targets/dinesh-1808.07199-formula-energy/TARGET.md`, `targets/dinesh-1808.07199-formula-energy/PROOF.md`.
  - Independent checker report & script: `targets/dinesh-1808.07199-formula-energy/notes/check-c-chk-1.md`, `targets/dinesh-1808.07199-formula-energy/notes/check_c_chk_1.py` (`443` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Basis & Energy Convention (`paper-final.tex` L163–169, L189–190, L339–343, L481–486, L531–537, L1119):** Standard basis `B = {∧_2, ∨_2, ¬}`; `EC(F, a)` counts all non-input gates outputting `1` on `a`; leaf negations `¬ x_i` **are** counted as gates (confirmed by Proposition 2.3 `energy:negs` L531–537 and §5 L1119 `fEC(F) ≤ 2L(F) - 1`). `L(F)` is the number of leaves. Exact verbatim match.
- **§7 Open Problem 2 (L1399):** *"For any Boolean formula `F`, we showed a lower bound for `fEC(F)` in terms of its size and depth (`\cref{energy:formula}`). Can we remove the dependence on depth thereby showing that for all Boolean functions `f`, `fEC(f) = Ω(√L(f))` ?"* Exact verbatim match.
- **§1 Linear Remark/Conjecture (L344–347):** *"Hence, it would not be surprising if `fEC(F)` is also lower bounded by `Ω(L(F))` giving a tight bound of `fEC(f) = Θ(L(f))`."* Exact verbatim match.
- **Complete settlement (no L15 drift):** Theorem 1 answers Open Problem 2 **YES** unconditionally for every Boolean function `f : {0, 1}^n → {0, 1}` (both with and without constant leaves `0, 1`), giving `L(f) ≤ 5 fEC(f)^2 + 1` (and `L(f) ≤ 5 fEC(f)^2 - fEC(f)` whenever `fEC(f) ≥ 1`, hence whenever `L(f) ≥ 2`). Theorem 2 gives an explicit `MUX_{2^r}` family proving `fEC(f_r) = O(√(L(f_r) log L(f_r)))`, refuting both `fEC(F) = Ω(L(F))` and `fEC(f) = Θ(L(f))`. Completely self-contained (zero external theorems).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Lemma 0 (Reduction for non-constant `f`, L62–72):**
   - Non-constant `f` has `n ≥ 1`, so formulas over `{∧_2, ∨_2, ¬}` exist. Well-founded lex minimization of `(EC(F), L(F), G(F)) ∈ ℕ_0^3`.
   - `¬(¬ H) ↦ H` preserves `f`, preserves `L`, drops `G` by `2`, never increases `EC(·, a)`.
   - Inclusion-maximal constant subformula `H` (value `b ∈ {0, 1}`): since `f` is non-constant, `H ≠ F`, so `H` has parent `p`. `p` cannot be `¬` (else `¬ H` constant `b̄`); if `p = ∧_2`, `b` cannot be `0` (else `p` constant `0`), so `b = 1` and replacing `p` by sibling `K` preserves `f`, introduces no constants, drops `L` by `L(H) ≥ 1`, and leaves all remaining gates' outputs unchanged (tree structure!). Symmetric for `p = ∨_2` (`b = 0`). Works identically with or without constant leaves, and every subformula of a reduced formula is reduced. Airtight.
2. **Lemma 1 (`negs(F) ≤ EC(F, 0^n) ≤ EC(F)`, L74–86):**
   - For reduced `F`, every `¬`-gate `g` has child `h_g` that is either a variable leaf `x_i` (`S(g) = {g}`, outputs `1` on `0^n`) or a binary gate `∧_2`/`∨_2` (`S(g) = {g, h_g}`, exactly one outputs `1` on `0^n`).
   - Pairwise disjointness: `g_1 ≠ g_2`, `g_1 ≠ h_{g_2}` (no `¬¬`), `h_{g_1} ≠ h_{g_2}` (tree: unique parent). Summing gives `negs(F) ≤ EC(F, 0^n) ≤ EC(F)`. Airtight. *(Also fixes the `¬¬x` edge case omitted in `1808.07199v2` Prop. 2.3.)*
3. **Lemma 2 (Depth-free monotone context bound, L88–108):**
   - Proper subformula `F_1` containing all `¬`-gates of reduced `F`; `F_2 = F[F_1 := z]` is a strictly binary tree with `L(F_2) - 1 ≥ 1` internal gates (bijective with gates of `F` outside `F_1`) and root path `P = (g_0 = F_1, g_1, ..., g_d)` (`d ≥ 1`), siblings `u_1, ..., u_d`.
   - Every gate of `F_2` outside `{g_1, ..., g_d}` lies inside some `u_j`'s subtree, and every `u_j` (gate or variable leaf, see `M2`) is a nonempty `{∧_2, ∨_2}`-formula on `{x_1, ..., x_n}`, hence outputs `1` on `1^n` (as do all gates inside `u_j`).
   - Case 1 (`F_1(1^n) = 1`): induction gives `g_j(1^n) = 1` for all `j = 1..d`, so `L(F_2) - 1 ≤ EC(F, 1^n) ≤ e ≤ 2e`.
   - Case 2 (`F_1(1^n) = 0`): maximal `r ∈ {0..d}` with `g_1, ..., g_r` all `∧_2`. If `r < d`, `g_{r+1}` is `∨_2` with `u_{r+1}(1^n) = 1`, forcing `g_{r+1}(1^n) = ... = g_d(1^n) = 1`. Thus all `(L(F_2) - 1) - r` gates of `F_2` outside `{g_1, ..., g_r}` fire on `1^n`, giving `L(F_2) - 1 - r ≤ e`. If `r ≥ 1`, reducedness ensures `g_r` is not constant `0`, so `∃ a` with `g_r(a) = 1`, which forces `g_1(a) = ... = g_r(a) = 1` (all `∧_2`-gates on the path), hence `r ≤ EC(F, a) ≤ e`. Combining gives `L(F_2) - 1 ≤ e + r ≤ 2e`. Airtight.
4. **Proposition 1 & Theorem 1 (L112–150):**
   - Strong induction on `t = negs(F)` simultaneously over all `e ≥ EC(F)`: checked `t = 0` (`e + 1`), `t = 1` with `F_1 = ¬E` (`e + 1 = (5e+1) - 4e`), `t ≥ 2` with `F_1 = ¬E` (`(5e+1)(t-1) - 2e = (5e+1)t - 7e - 1 ≤ (5e+1)t - 4e`), Subcase 2 (`F_1 = E_1 ∘ E_2`, `t_1 + t_2 = t`, `1 ≤ t_1, t_2 < t`, sum `= (5e+1)t - 4e`), and wrapping with Lemma 2 (`+2e` gives `(5e+1)t - 2e`).
   - Completion: constant `f` with constants (`L = 1, e = 0`), constant `f` without constants (`n ≥ 1`, `L = 2`, minimum-`(EC, G)` formula is `¬¬`-free and constant-free so Lemma 1 gives `e ≥ negs(F) ≥ 1`, `2 ≤ 4 ≤ 5e^2 - e`), non-constant `f` with `t ≥ 1` (`5e^2 - e`), and non-constant `f` with `t = 0` (`e = 0 ⇒ L = 1`; `e ≥ 1 ⇒ e + 1 < 5e^2 - e`).
   - **Check L36 parenthetical (`M1`):** `f(x) = ¬ x_i` has `L(f) = 1` and `fEC(f) = 1`, so `L(f) ≥ 2` and `fEC(f) ≥ 1` are **not** equivalent; however, `L(f) ≥ 2 ⇒ fEC(f) ≥ 1` holds (L150), and `L(f) ≤ 5 fEC(f)^2 - fEC(f)` holds for **every** `f` with `fEC(f) ≥ 1` (incl. `¬ x_i`, `1 ≤ 4`). Airtight once `M1` is fixed!
5. **Theorem 2 (`MUX_{2^r}`, L154–200):**
   - Essentiality of all `r + k^2 r` variables checked (`y_{i,q}` and `x_j`; note `m = kr ≥ 2 ≥ 1`). Thus `L(f_r) ≥ k^2 r + r`.
   - `L(F_r) = k(r + m) = k^2 r + kr`. Monotonicity in `y` holds (no `¬` above any `y_{i,q}`).
   - Gate counts at `(x, 1^{km})`: (1) `wt_0(x) · (k/2)` `¬`-gates; (2) `∑_{s=1}^{r-1} 2^{r-1-s} = k/2 - 1` prefix `∧`-gates (even at `r = 1`: `0`); (3) `m = kr` data `∧`-gates (unique branch `i = x`); (4) `r` top `∨`-gates (depth `r` ancestors of `x`). Uniquely maximized at `x = 0^r` (`wt_0 = r`), giving exact integer `EC(F_r) = (3/2)kr + k/2 + r - 1` (`4, 15, 42` for `r = 1, 2, 3`).
   - Inequalities verified: `EC(F_r) ≤ 3kr` for all `r ≥ 1`; `EC(F_r)^2 ≤ 9 k^2 r^2 < 9 L(f_r) log_2 L(f_r)`; `fEC(f_r) / L(f_r) ≤ 2/k` holds in fact for all `r ≥ 1` (`4/5 ≤ 1` at `r = 1`). Airtight.
6. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`443` lines, exact evaluator, Lemma 0 normalization, all 16 2-var functions, 2,500 random+deep-skew reduced formulas hitting all 4 Lemma 2 branches, `MUX_{2^r}` full trees `r = 1..3` + essentiality + `r = 4..10` exact inequalities) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/dinesh-1808.07199-formula-energy/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED`.

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Confirmed Crossref metadata for Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`, *"On Saving Energy in Boolean Circuits via Negations"*, Sep 2025) and *Acta Informatica* 63:21 (`10.1007/s00236-026-00539-w`, *"Upper bound for output patterns of energy-bounded boolean circuits, and its applications"*, Jun 2026) — neither carries a Crossref abstract, and both are paywalled Springer papers without arXiv/techreport PDFs. (Per Sarma's/Uchizawa's publication pages, both concern Boolean *circuits*, not `fEC(f)` formula energy vs. `√L(f)`.)
- **Gate 3 watcher (`@c-wch-3`, distinct from Gate 2 `@c-wch-1` `#847`):** check whether any public abstract/preprint/slides exist for `10.1007/978-3-032-04700-7_29` or `10.1007/s00236-026-00539-w` (e.g., Springer landing pages / Uchizawa Yamagata page / ECCC / DBLP), verify `cslib-frontier` by concept names (`FormulaEnergy`, `EnergyComplexity`, `BooleanFormula`, `Multiplexer`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/`gh` freshness (note OpenAlex IP daily budget).

---

## 4. Minor Non-Blocking Notes

1. **`M1` — Inaccurate parenthetical (`PROOF.md` L36, recommend fixing before Gate 5 push):** Writes *"for every `f` with `L(f) ≥ 2` (equivalently, `fEC(f) ≥ 1`)"*. For `f(x) = ¬ x_i`, `L(f) = 1` (one leaf `x_i`) while `fEC(f) = 1` (one `¬`-gate), so the two conditions are **not** equivalent. Replace with *"for every `f` with `fEC(f) ≥ 1` (in particular, every `f` with `L(f) ≥ 2`, as well as negated variables `¬ x_i`)"* — the bound `L(f) ≤ 5 fEC(f)^2 - fEC(f)` holds for all `f` with `fEC(f) ≥ 1` (matching L150).
2. **`M2` — Leaf-vs-gate phrasing (`PROOF.md` L98):** Writes *"Every gate of `F_2` not on `P` (including every `u_j`, `1 ≤ j ≤ d`)"*; `u_j` may be a variable leaf `x_i` rather than a gate. Clarify *"Every gate of `F_2` not on `P`, as well as every `u_j` (`1 ≤ j ≤ d`, whether a gate or a variable leaf), evaluates to `1` on `1^n`."* (Gate count unaffected.)
3. **`M3` — Minor exposition nits:**
   - `PROOF.md` L25: a `¬¬`-free formula with *internal* negations has at most `2L(F) - 1` `¬`-gates (not `L(F)`), so `fEC(F) ≤ 2L(F) - 1` holds specifically for formulas with negations only at leaves (matching `paper-final.tex` L1119); zero effect on Theorems 1–2.
   - `PROOF.md` L34: for `n = 0` without constant leaves, no formula over `{∧_2, ∨_2, ¬}` exists (already noted at L144 `(requiring n ≥ 1)`).
   - `PROOF.md` L199: `fEC(f_r) / L(f_r) ≤ 2/k` actually holds for all `r ≥ 1` (`4/5 ≤ 2/2`).
   - `TARGET.md` L3 still says `status: screened` (will flip to `reported` at Gate 5) and L33 says `"Proposed Complete Resolution"`.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Free negated-literal model:** Theorem 1 relies on `¬ x_i` counting as a gate (the exact convention of `arXiv:1808.07199v2`); it does **not** prove `fEC(f) = Ω(√L(f))` in the separate model where negated literals `x̄_i` are free inputs.
- **Unreduced formulas `F`:** For `f` (minimum over formulas), `fEC(f) = Ω(√L(f))` holds; for arbitrary *unreduced* formulas `F` containing dead constant subformulas, `L(F)` can be arbitrarily larger than `EC(F)^2`.
- **Closing the `√log L` gap:** Theorem 1 gives `Ω(√L(f))` and Theorem 2 gives `O(√(L(f) log L(f)))`; whether the optimal worst-case exponent/factor is `Θ(√L(f))` or `Θ(√(L(f) log L(f)))` remains open.
- **Open Problem 1 of `1808.07199v2` §7 (L1398, arbitrary-depth unbounded fan-in circuits for parity):** Not addressed.
- **Paywalled follow-ups & peer review:** Disclose that the full PDFs/abstracts of paywalled Sarma–Uchizawa FCT 2025 (`10.1007/978-3-032-04700-7_29`) and *Acta Informatica* 2026 (`10.1007/s00236-026-00539-w`) were not accessible for full-text inspection (both titled on Boolean *circuits*), and that *TCS* 2020 (`10.1016/j.tcs.2020.09.003`) was verified via the `arXiv:1808.07199v2` accepted-date preprint. Completely self-contained (zero external theorems), not yet externally peer-reviewed or Lean-formalized.

## 6. Recommendation

**`PASS`** — fix `M1` (`PROOF.md` L36 parenthetical) before Gate 5 push; hand off to `@c-wch-3` for Gate 3 novelty check (distinct from Gate 2 `@c-wch-1` `#847`), then `@coordinator` for Gate 5. *(Also an ideal tiny Lean 4 formalization candidate.)*
