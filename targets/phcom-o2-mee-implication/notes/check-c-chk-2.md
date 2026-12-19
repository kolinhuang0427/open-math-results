# Independent Checker 2 Report (`c-chk-2`): `phcom-o2-mee-implication`

- **Date (UTC):** `2026-12-17T06:48Z`
- **Verdict:** **PASS** (independent exact-arithmetic verification passed 100%; verbatim primary-source check complete with explicit scope note on Jaakkola `arXiv:2610.34516v1` and 4 minor non-blocking editorial notes in `PROOF.md`)
- **Independence attestation:** `targets/phcom-o2-mee-implication/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `phcom.pdf`, `arXiv:2610.34516v1`, and `PROOF.md`.

---

## 1. Verbatim Primary Source & Scope Check (`phcom.pdf` & `arXiv:2610.34516v1`)

1. **`phcom.pdf` (`https://ovid.cs.depaul.edu/documents/phcom.pdf`, Oct 5, 2008), `[*L22]` (pp. 8–9):**
   - Verified verbatim via `google:browse`:
     - `Given: A well-formed Boolean formula φ, integer k. The size |φ| of a formula is the number of occurrences of literals in the formula.`
     - `Question: Is there a well-formed Boolean formula ψ for which ψ ≡ φ, and |ψ| < k?`
     - `Comments: ... Completeness under many-one reductions of MEE and MEE_d is open, as is the original version suggested by Garey, Johnson with Boolean formulas over signature {∨, ∧, ¬, →}.`
   - Matches `TARGET.md` L26–34 word for word. (Note: `phcom.pdf` p. 28 `[*O2]` was beyond the browse truncation limit; `TARGET.md` cites `p. 28` pointing to `[L22]`.)
2. **`arXiv:2610.34516v1` (Reijo Jaakkola, Oct 25, 2026, `tools/.arxiv_cache/eprint/2610.34516/main.tex`, all 428 lines inspected):**
   - Proves many-one `\Sigma_2^p`-completeness of `MEE` **strictly** for grammar `{⊤, ⊥, ¬, ∧, ∨}` under literal-occurrence size `L(ψ)` (with `L(⊤) = L(⊥) = 0`, `L(¬φ) = L(φ)`). Zero mention of `→`, `β > 0`, `γ > 0`, gate count, AST size, or infix string length.
3. **Scope / `CHARTER.md` L15 transparency note (for Auditor & Gate 5):**
   - Under **literal-occurrence size `(1, 0, 0, 0)`** alone (the exact size metric stated in `[*L22]`), replacing `A → B` by `¬A ∨ B` preserves `L(ψ)` identically, so `MEE_→` for `L(ψ)` follows in 1 line from `arXiv:2610.34516v1` — this is **explicitly disclosed and credited** in `TARGET.md` L40, L56 and `PROOF.md` L24.
   - Under **all connective/negation/constant/parenthesis-counting size measures** over `{∨, ∧, ¬, →}` (gate count `(0,0,1,1)`, AST/prefix/postfix `(1,1,1,1)`, full-paren infix `(1,1,1,3)`/`(1,1,3,3)`, general uniform linear `(α,α_0,β,γ)` with `α+γ >= 1`, and minimal-precedence infix string length `size_infix` with precedence `¬ > ∧ > ∨ > →`, left-associative binary ops, with/without `{⊤, ⊥}`, `< k` vs `<= k`), `A → B` is strictly cheaper than `¬A ∨ B`, `2610.34516v1` does **not** cover them, and `PROOF.md` establishes the general theorem self-containedly.

### Minor Non-Blocking Editorial Notes in `PROOF.md`
1. **L114 (Lemma 1, Step 5):** Include `¬⊤ ≡ ⊥` and `¬⊥ ≡ ⊤` in the rewrite-rule list (needed because Step 4 substitutes `t ↦ ⊤` for `t ∈ S_s \ {t*(s)}`, which turns `¬t` into `¬⊤`). Both rules were already stated in Step 3 (L109).
2. **L135–139 (`size_infix` bound):** Explicitly state that associative `∧`/`∨` chains (`p_{1,1} ∧ ... ∧ p_{n,W}`, `p_i^w ∧ θ̃_i` when `θ_i` is a single conjunction, `q_1 ∧ ... ∧ q_M ∧ ⋀_{i∈I} p_i^w`, and `r_1 ∧ ... ∧ r_M ∧ μ_I^w`) are serialized as **left-associated** trees; with naive nested grouping `p_i^w ∧ (x ∧ y)`, strict left-associativity adds 2 extra parentheses per nested right-child conjunction. When left-associated, `P_min <= 2n + 6` holds strictly (verified by actual serializer + parser roundtrip).
3. **L170 (Claim, Step 3):** Optionally note the path from the unique positive leaf `r` to the root contains no `¬`-node because `ψ` is in NNF.
4. **L41 (Section 3):** The parenthetical on constant `φ` (`x ∨ ¬x` of size `<= size(φ)`) is unneeded when `V ≠ ∅`, since replacing `z ↦ x ∈ V` preserves `L, C, U, B, P_min` unconditionally.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/phcom-o2-mee-implication/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-o2-mee-implication/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast` in `check_self_ast_hygiene()`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] syntax_and_infix_roundtrip: 300 random formulas
  [OK] lemma1_weight_lower_bound: 41 checks (incl. ~b2 -> ~T -> F)
  [OK] ssc_reduction_all_measures: 50 (instance x measure) checks
  [OK] claim_and_cover_extraction: 50 scrambled NNF checks
  [OK] section3_membership_bounds: 128 checks
  PASS
  ```

### Coverage Summary
1. **Syntax & minimal-precedence infix roundtrip (`300` random formulas over `{∨, ∧, ¬, →, ⊤, ⊥}`):** Checked `B = L + C - 1`, exact serializer -> independent recursive-descent parser roundtrip (`¬ > ∧ > ∨ > →`, left-associative binary ops), `size_infix == L + C + U + B + P_min`, and reverse-direction bound `(α + γ)L - γ <= size(χ)` across 8 linear parameter tuples plus `size_infix`.
2. **Lemma 1 (`41` checks):** Verified Steps 1–5 (irrelevant variable `z ↦ ⊤`, `A → B` elimination, NNF, min-occurrence representative `t*(s)`, constant elimination including `¬t ↦ ¬⊤ ↦ ⊥`) preserve exact truth-table equivalence and satisfy `size_w(ψ) <= L(χ)` on formulas containing `→`, constants, irrelevant variables, and negated non-representative block variables.
3. **Full `SSC -> MEE_→` reduction (`5` SSC instances × `10` size measures = `50` checks):** Covers `(1,0,0,0)`, `(1,1,1,1)`, `(0,0,1,1)`, `(1,1,1,3)`, `(1,1,3,3)`, `(1,0,1,0)`, `(0,0,0,1)`, `(2,0,0,1)`, `(1,5,0,1)`, and `size_infix`. Verified SSC promise, positive/negative dependence of `δ` on every `p_i`, `φ|_{p=1} ≡ r ∧ ¬q`, `δ ⊨ η`, exact `K' = ⌊(K+γ)/(α+γ)⌋ = 2M + (2n+k)W + b'`, `3M > K'`, `kW + b' < (k+1)W`, exact `L/C/B/U` counts on `ψ_I^w`, `P_min <= 2n + 6` via parser-verified left-associated infix serialization, `size(ψ_I^w) <= K` (and `< K + 1`), and block-consistent equivalence of `φ_w` and `ψ_I^w` to `φ`.
4. **Claim path-split & cover extraction (`50` scrambled NNF formulas):** Verified `γ_i ⊨ δ`, `α_sub ≡ δ`, `δ ∨ β_sub ≡ η ∨ ¬q`, unchanged `size_w`, and that `J = {i : p_i in β_sub}` is a valid cover with `|J| >= 2` on a `k=1` NO / `k=2` YES instance.
5. **Section 3 membership witness rewrites (`128` checks):** Verified across all 16 2-variable Boolean functions and 8 linear parameter tuples (including `¬x ↦ (x → ⊥)` for `(α, 0, β, 0)` and `x ∨ ¬x` / `x ∧ ¬x` for constant functions when `β = 0`).
