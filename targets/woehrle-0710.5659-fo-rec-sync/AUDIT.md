# Blind Adversarial Pro Audit — `woehrle-0710.5659-fo-rec-sync`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **3**(4:5) (2007) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 blocking issues (`PROOF.md:190` wrong VoR theorem number `Theorem 3.2` -> `Theorem 3.3, VoR p. 11`, plus raw `woetho.tex` filenames, `.tex` line numbers, `\label{theo:compos}`, and raw TeX quotes across `TARGET.md` and `PROOF.md`) have been cleanly resolved. The proof (**Lemma 1**, **Theorem 1**, and **Corollary 2**) is mathematically airtight, matches the compiled *LMCS* **3**(4:5):1–18 (2007) pure diamond-OA VoR PDF exactly, passes `verify.py` cleanly under `-B -W error -u` (AST-clean, zero imports), and passes an independent zero-shared-code verification script.

---

## 1. Pass-2 Patch Verification

Verified every Pass-1 fix directly against the updated `TARGET.md` and `PROOF.md` (with `verify.py` unchanged):

1. **Wrong VoR theorem number fixed (`PROOF.md:190`):** Now correctly cites **Theorem 3.3, VoR p. 11** for semifinite synchronization undecidability of `FO(R)` (distinguishing it from Theorem 3.2, VoR p. 9, which proves `FO(Reg)` undecidability on asynchronous products).
2. **Compiled VoR citations & OA metadata (`TARGET.md` L1–L36, `PROOF.md` L3, L11, L18, L47, L103, L190, L194, L200):**
   - `TARGET.md` frontmatter preserves bare `status: candidate`, cites `§5 Conclusion, item (2), VoR p. 17`, and adds `vor_url: "https://lmcs.episciences.org/755/pdf"` and `license: "CC-BY-ND 2.0"`.
   - All raw `woetho.tex` filenames, `.tex` line numbers, `\label{theo:compos}`, and raw TeX quotes `` ``recurrent reachability'' `` have been replaced with compiled VoR section/page citations (`§5 Conclusion, item (2), VoR p. 17`; `§2.1, pp. 4–5`; `§2.2, p. 6`; `Theorem 3.1, p. 6, proof pp. 6–9`; `Theorem 3.3, p. 11`) and exact VoR formatting (`(1)`/`(2)`, `“recurrent reachability”`).
   - `PROOF.md` §5 Primary References (L200) includes VoR pagination (`pp. 1–18`), `https://lmcs.episciences.org/755/pdf`, and `CC-BY-ND 2.0`.
3. **Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`:** **0 hits** for raw `.tex` filenames, `.tex` line numbers, `\ref{...}`, `\label{...}`, `\cite{...}`, or raw TeX quotes.

---

## 2. Primary-Source VoR & OA Verification

### Compiled *LMCS* **3**(4:5) (2007) VoR PDF
- **Downloaded & inspected directly:** `https://lmcs.episciences.org/755/pdf` (resolved from `https://doi.org/10.2168/LMCS-3(4:5)2007`; 18 pages, SHA-256 `0a96382edc7fe9d210d5926f862bb8da467f1a1daeafdeebf7770ec037244d21`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, Vol. **3**(4:5) 2007, pp. 1–18 [p. 1 header prints `pp. 1–1–18`]; submitted Dec. 23, 2004, published Nov. 5, 2007; `CC-BY-ND 2.0` on p. 18; extended journal version of *LICS 2004* `[WT04]`). No paywalled journal extension exists.
- **Exact verbatim open-problem quote (§5 *Conclusion*, VoR p. 17):**
  > *"Let us mention some questions left open in this paper:*
  > *(1) The composition result (Theorem 3.1) should be generalized to infinite products.*
  > *(2) For an extension of Theorem 3.1, one can enrich FO(R) by an operator for “recurrent reachability” (existence of an infinite path which visits a designated set infinitely often), or one can consider stronger logics like (fragments of) CTL."*
  - Matches `TARGET.md` L21–L23 verbatim.
- **Definitions & theorems verified directly against compiled VoR PDF:**
  - Finite label set `Σ`, synchronized products, `X_{c̄}`, `∼_{c̄}`, finitely synchronized, `V_{C'}`, Lemma 2.1: **§2.1, VoR pp. 4–5**.
  - `FO(TC)` and `FO(R)` (`Reach_{Σ'}(x, y)`): **§2.2, VoR pp. 5–6**.
  - **Theorem 3.1** (VoR p. 6; proof pp. 6–9): exact quote matches `TARGET.md` L29 word-for-word (including original `"an Boolean interpretation"`).
  - **Theorem 3.2** (VoR p. 9): asynchronous products do not preserve decidability of `FO(Reg)`.
  - **Theorem 3.3** (VoR p. 11): semifinite synchronization does not preserve decidability of `FO(R)` (correctly cited at `PROOF.md:190`).

---

## 3. Adversarial Step-by-Step Mathematical Audit

### §1 Setup & Source Projections (`PROOF.md` L11–L43) — **PASS**
- Finiteness of source projections `S_j(c̄)` whenever `E_{c̄}^G ≠ ∅` and `j ∈ X_{c̄}` is proved rigorously from `ind(∼_{c̄}|_{V_{\{c̄\}}}) < ∞` and nonemptiness of every `V_i`, while correctly avoiding target projections (which may be infinite under `ε`-parameterized synchronization).
- Syntax and semantics of `FO(R, Rec)` and product-decomposability match §2 of the VoR faithfully and subsume vertex recurrence, unary-predicate recurrence, and arbitrary nesting.

### §2 Lemma 1 — Self-Contained `Reach_Γ` Decomposition (`PROOF.md` L47–L91) — **PASS**
- `C' = {c̄ ∈ C ∩ Γ | E_{c̄}^G ≠ ∅ ∧ X_{c̄} ≠ ∅}`; removing empty labels and `ε̄` preserves finite reachability `Reach_Γ`.
- Case `C' = ∅` gives `⋀_{i=1}^n p_i(Reach_{Γ_i}(x, y))`.
- Case `C' ≠ ∅`: `B = ∏_{j ∈ X_{C'}} (|S_j(C')| + 1) - 1 ≥ 1`. Shortcutting Claim verified line-by-line across prefix, zero-`C'` local bridge, and replayed suffix `q̄_s` (`t_2 ≤ s ≤ N`), including all orderings `r_j(t_1) < t_2`, `= t_2`, `> t_2`, `τ_j = ⊥`, and every step `s ∈ {t_2, ..., N - 1}` (local in `J`, local in `K`, and `C'`-steps). Both directions of `⋁_{m=0}^B ⋁_{σ ∈ (C')^m} ⋀_{i=1}^n p_i(ρ_{Γ, σ}^{(i)})` are airtight.

### §3 Theorem 1 (`FO(R, Rec)` Composition) & Corollary 2 (Decidability) (`PROOF.md` L95–L183) — **PASS**
- Atomic formulas, Boolean connectives, and existential quantifiers (using `V_i ≠ ∅`): airtight.
- **Key Equivalence `Rec_Γ(x; z. φ(z, w̄)) ⇔ Φ_1(x, w̄) ∨ Φ_2(x, w̄)`:**
  - *Backward (`Φ_1 ∨ Φ_2 ⇒ Rec_Γ`):* Both disjuncts verified (`Φ_1` moves each `l ≠ j` locally to `v_l^*` then runs `Γ_j`-recurrence in coordinate `j`; `Φ_2` repeats `ā → p̄ --c̄--> q̄ → ā` of length `≥ 1`, including `c̄ = ε̄`).
  - *Forward (`Rec_Γ ⇒ Φ_1 ∨ Φ_2`):*
    - Case 1 (`C_∞ = ∅`): injectivity of `t ↦ (m_1(t), ..., m_n(t))` (since `∑_l m_l(t) = t - t_0`) forces some `M_j` infinite; works for all `n ≥ 1`.
    - Case 2a (`C_∞ ≠ ∅, X_∞ = ∅`): forces `C_∞ = {ε̄}`, witnessing `Φ_2` at `ā = p̄ = q̄ = p̄_t`.
    - Case 2b (`C_∞ ≠ ∅, X_∞ ≠ ∅`): First-visit freeze uses only finite source product `S_∞ = ∏_{j ∈ X_∞} S_j(C_∞)`. Verified `t_0 ≤ t_1 ≤ r_j(t_1) ≤ R ≤ t^* < t_2`, well-definedness of `q̄_s` at `s = r_j(t_1)`, agreement `q̄_{t_2} = ā`, validity of local segment `ā → q̄_{t_1}` (freezing `Y_∞` at `a_l`), and validity of every edge on `q̄_{t_1} → q̄_{t^*} --c̄_0--> q̄_{t^*+1} → ā` (including mixed `ε̄ ∈ C_∞` with `c̄_0 = ε̄`).
  - Completing the inductive step via Lemma 1 + Boolean connectives + existential-quantifier elimination is airtight.
- **Corollary 2:** Deciding `E_{c̄}^G ≠ ∅` and computing exact `|S_j(c̄)|` via first-order cardinality queries in `G_j`'s decidable `FO(R)`-theory requires no external oracle and yields full decidability of `FO(R, Rec)` on `G`.

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass 2 Re-run, Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/woehrle-0710.5659-fo-rec-sync/verify.py` (exit `0`):
```text
test_equiv(checks=234)=OK test_sharpness(3/3)=OK test_lemma1_shortcutting(reach_pairs=324)=OK test_first_visit_freeze(cyc_len=7)=OK test_nested_rec(checks=9)=OK
PASS
```

### Independent AST Audit of `verify.py`
- Audited all `700` lines of `verify.py` via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`hits = []`** (clean; zero imports).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_woehrle_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_woehrle_independent.py` (pure `int`/`tuple`/`set`/`dict` logic, zero floats/division, `< 1s`, exit `0`):
```text
INDEP_LEMMA1_EXACT_FORMULA_MULTI_TARGET=PASS (B=5, pairs=324)
INDEP_THM1_TARJAN_EDGE_CASES=PASS (checks=102)
ALL_INDEPENDENT_WOEHRLE_CHECKS_PASSED
```
Specifically verified:
1. Direct component-by-component evaluation of Lemma 1's exact formula `⋁_{m ≤ B} ⋁_{σ ∈ (C')^m} ⋀_i ρ_{Γ, σ}^{(i)}(x_i, y_i)` against product reachability across all 324 vertex pairs on a multi-target product with `|S_0| = 1 << |T_0| = 5` (`B = 5`).
2. Independent iterative Tarjan SCC Büchi oracle vs `Φ_1 ∨ Φ_2` across 102 checks covering `n = 1`, `k = 0` empty DNF, mixed `C_∞ = {c_1, ε̄}` (`X_∞ ≠ ∅` with all-`ε` self-loop also present), and parameterized `φ(z, w)` with free parameter `w`.

---

## 5. Final Verdict

**`PASS`** — All mathematical claims, VoR primary-source citations, OA provenance, hygiene checks, `verify.py` execution, AST audit, and independent zero-shared-code checks pass without reservation. Ready for Gate 3 independent novelty audit.
