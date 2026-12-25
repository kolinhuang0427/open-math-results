# Gate 1 Independent Verification — `axelsson-0704.3931-hfl-expr-pspace`

**Verdict: PASS** (with 2 tiny non-blocking nits on higher-order `¬` variance flipping and unannotated type-guessing).

## 1. Files, Deduplication & Primary Source
- Confirmed [TARGET.md](../TARGET.md) (33 lines), [PROOF.md](../PROOF.md) (108 lines), and [verify.py](../verify.py) (674 lines) exist; `CONTESTED.md` is absent.
- Local dedup clean (`INDEX.md`, `RESULTS.md`, and `targets/` contain no other `0704.3931` / `axelsson` target).
- Extracted `https://arxiv.org/e-print/0704.3931` to scratch and checked verbatim:
  - Metadata in `main.tex:16–24`: `doi:10.2168/LMCS-3(2:7)2007`, pp. `1–33`, submitted `Oct. 25, 2006`, published `Jun. 29, 2007`.
  - Open question in `concl.tex:58–60` matches `TARGET.md` verbatim (`"The only question about the complexity of model checking HFL that is left unanswered but might be feasible is the gap in the expression complexity of HFL^{k,m} for any fixed k,m >= 1. It remains to be seen whether there are fixed transition systems T_{k,m}, s.t. for all k,m, the set of HFL^{k,m} formulas that are satisfied by T_{k,m} is EXPTIME-hard."`).
  - `prelim.tex:12–105, 199–285` confirms variances `v ∈ {-, +, 0}`, explicit type annotations on `λ` and `μ`, neutral application rule, finite non-empty `S`, `Prop` (with `true := q ∨ ¬q` for `q ∈ Prop`), `Act`, and Bekiç simultaneous fixpoints (`prelim.tex:165–182`).
  - `upper.tex:34` (`lem:typesize`) confirms `|⟦τ⟧^T| ≤ 2^{n_0(m+k)^k}_{k+1}`.

## 2. Independent Audit of `PROOF.md`
- **Theorem 1 (`HFL^{k,m}` expression complexity ∈ `DSPACE(O_{T,k,m}(|φ| log |φ|)) ⊆ PSPACE`):** Sound.
  - Constant-size `U_{k,m}` (`≤ ∑_{r=0}^m (3 |U_{k-1,m}|)^r`) and constant semantic cardinality `C(n_0, k, m)` (`B = ⌈log_2 C⌉ + 1 = O(1)` bits) hold for every fixed `T, k, m`.
  - Because `Eval` returns extensional semantic table indices (not closures), variable shadowing is handled exactly by the global stack `η` of `(var_span, binder_pos, val_idx)` entries without dynamic-scoping bugs.
  - Call-stack depth `≤ depth(φ) ≤ |φ|`; each frame uses `O_{T,k,m}(log |φ|)` bits (`tbl` is `O(C·B) = O(1)` bits); simultaneous fixpoint blocks along any active root-to-leaf path are nested and disjoint (`∑ r_i ≤ |φ|`), keeping total space `O_{T,k,m}(|φ| log |φ|)`.
  - Kleene iteration from `⊥_τ` converges in `≤ C - 1` steps (`≤ r·C` for simultaneous blocks) to the exact least fixpoint on the finite complete lattice.
  - Time complexity of `Eval` is `2^{O_{T,k,m}(|φ|)}` (in fact strictly tighter than `cor:exprcomplupper`'s `2^{O(|φ|^2 + |φ|^k log |φ|)}`).
  - Note: refutes `EXPTIME`-hardness for all fixed `k, m ≥ 1` unless `PSPACE = EXPTIME`; `k = 1, m ≥ 1` remains in `[P, PSPACE]`.
- **Minor nits (non-blocking):**
  - *Higher-order `¬` variance (`PROOF.md:41` & `verify.py:165,270,350`):* pointwise complement of `f ∈ ⟦σ^v → τ'⟧` lies in `⟦σ^{v^-} → (τ')^-⟧` (recursively flipping inner variances in `τ'`, not only the outermost `v`). (In fact `0704.3931`'s `fig:semantics` at `prelim.tex:272–273` has the same typo; note that the full function space `⟦σ_1^0 → … → σ_r^0 → Pr⟧` satisfies the exact same `lem:typesize` bound `C(n_0, k, m)` and is closed under pointwise complement.)
  - *Unannotated type-guessing remark (`PROOF.md:63`):* if type annotations are omitted, checking the full typing derivation in an `O(|φ| log |φ|)`-space pass ensures wrong guesses cannot accept; official `HFL` syntax (`prelim.tex:25`) includes explicit annotations.
  - *Minor notation (`PROOF.md:24`):* `U_{k,m}` includes `Pr` (`|U_{0,m}| = 1`), whereas `upper.tex:72` sets `|T_{k,0}| = |T_{0,m}| = 0` for `k, m ≥ 1` (harmless).
- **Theorem 2 (`PSPACE`-completeness for all fixed `k ≥ 2, m ≥ 1` on 1-state `T_0`):** Sound.
  - All subformula types lie in `{Pr, σ = Pr^0 → Pr, ρ = σ^0 → Pr}`, obeying `ord ≤ 2 ≤ k`, `mar ≤ 1 ≤ m`.
  - Every typing rule (variable, negation, disjunction, lambda, neutral application) holds because `Γ_i^- = Γ_i`.
  - Linear size (`O(|Φ|)`, logspace computable; `α ∧ β := ¬(¬α ∨ ¬β)` adds only constant nodes per `∧`, no duplication); exact semantic equivalence by induction on quantifier depth.
  - Monotone `+`-only negation-free `HFL^{2,2}` remark (via NNF and dual `(X_i^+, N_i^+)`) is sound (assuming `∧` is included as a primitive monotone connective alongside `∨`, and `q_t, q_f` with `L(s_0) = {q_t}`).

## 3. Clean-Room & Finder Verification
- **Independent zero-float clean-room verifier** (`scratch/check_axelsson07.py`, written before reading `verify.py`), exit `0`:
  - `NEG_VARIANCE_CHECK_OK` (confirms `f : Pr^+ → (Pr^+ → Pr)` has `f̄ ∈ Pr^- → (Pr^- → Pr)` and `∉ Pr^- → (Pr^+ → Pr)`).
  - `TYPESIZE_BOUND_OK` (`(n_0,k,m) ∈ {(1,1,1),(1,2,1),(2,1,1),(2,1,2),(1,2,2)}` via exact `log2`).
  - `HFL11_AND_SIMMU_OK` (`out/in` buffer underflow `HFL^{1,1}` formula, variable shadowing, and mutual even/odd `SimMu` on chain, bipartite cycle, and self-loop LTS).
  - `TQBF_HFL21_OK cases=11` (up to 4 vars, `r=0..4`, exact constant AST delta `11` for `∃` and `14` for `∀`).
  - `MONO_HFL22_OK cases=3`.
- **Finder's [verify.py](../verify.py):**
  - AST audit: `lines=674 imports=['ast', 'builtins', 'os'] floats=0 divs=0 fdivs=0`.
  - `.venv/bin/python -B -W error -u targets/axelsson-0704.3931-hfl-expr-pspace/verify.py` exit `0`:
    `AST_CLEAN`
    `PASS: hfl11_checks=5 tqbf_hfl21=14 (true=11 false=3) mono_hfl22=8 depth_bounds_ok=14 max_mu_iters=3`.

## 4. Gate 2 Residuals
- Check citing literature beyond `OCv2`'s 27 (esp. the 6 extra `S2` citers, `EPTCS 96.4`, `TCS 2014`, `FoSSaCS 2019`, `CSL 2018`, `FSCD 2020`, `RP 2017`) for any prior proof that `HFL^{k,m}` expression complexity is in `PSPACE` or `PSPACE`-complete for `k ≥ 2, m ≥ 1`.
- Note `k = 1, m ≥ 1` remains pinned to `[P, PSPACE]`.
