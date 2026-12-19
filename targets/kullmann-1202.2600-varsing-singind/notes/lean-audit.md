# Lean 4 Fidelity & Soundness Audit — `Kullmann12022600VarsingSingind.lean` (Lean #21 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #21 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Kullmann12022600VarsingSingind.lean` (`664` lines, read in full L1–665; imported in `lean/OpenMath.lean` L97)
- **Target & Primary Source Checked:**
  - `targets/kullmann-1202.2600-varsing-singind/PROOF.md`, `AUDIT.md` (earlier audited by `c-aud-1` `#931`), and `RESULTS.md` L11811–11824 (Report `#447`; author `verify.py` left unread).
  - Oliver Kullmann and Xishun Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, `arXiv:1202.2600v5` (2012-12-26) / *SAT 2012* / *TCS* 492:70–87 (2013), `def:singV1` (L594–595), `thm:singind` (L1231–1233), §6 Conjecture 1(b) (L1339–1342).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `varsing|singind|singularityindex|singulardp|singularvariable|1202\.2600`.
- **Verdict:** **PASS** — `0` blocking defects, `0` unsafe forbidden tokens (sole `noncomputable` is `dpStep` L102 using `Classical.propDecidable` to filter tautologies), `9/9` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh `lake env lean` exit `0` (`0` errors; only 3 benign `unusedSectionVars` hints).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L97):** `import OpenMath.Kullmann12022600VarsingSingind` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Kullmann12022600VarsingSingind.lean`: exit `0`, **0 errors** (emits only 3 benign `linter.unusedSectionVars` hints for `[DecidableEq V]` on `Lit.neg_neg`/`Lit.neg_fst`/`Lit.neg_ne_self` L55–57; skipped duplicate `lake build` to avoid `.lake` lock contention while `@c-lean` builds Lean #22).
3. **Comment-Stripped Forbidden-Token Scan (`0` unsafe hits):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, `private`, or `instance` occurrences; sole `noncomputable` is `noncomputable def dpStep` (L102), which uses `@decide (IsNonTaut E) (Classical.propDecidable _)` to drop tautological resolvents (and `lemma1_sdp_structure` proves no resolvent of a singular step in `MU` is tautological anyway).
4. **`#print axioms` (`9/9` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (2): `Lit.neg_fst`, `Lit.neg_ne_self`.
   - `[propext]` (1): `Lit.neg_neg`.
   - `[propext, Classical.choice, Quot.sound]` (6): `IsMU.no_pure`, `ldeg_flip`, `lemma1_sdp_structure`, `lemma2_singClauses_drop`, `theorem_varsing_ge_half_singind`, `theorem_exact_equality_k2`.
5. **Non-Vacuity:** `theorem_exact_equality_k2` directly constructs `witEq : Finset (Clause (Fin 4))` with `IsMU witEq`, `IsSingDPSeq witEq [3, 2]`, and `varSing (dpStep (dpStep witEq 3) 2) = ∅`, witnessing that `IsMU` and `IsSingDPSeq` are non-vacuous and meet the bound `2 = 2 * 1` sharply.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `Lit`, `Clause`, `IsNonTaut`, `satCNF`, `IsMU` | `L50–75` | **Exact** | Standard finite non-tautological Boolean clause-sets over arbitrary `[DecidableEq V]`; `IsMU` = non-tautological, UNSAT, every `F.erase C` (`C ∈ F`) SAT. |
| `occ`, `ldeg`, `varsOf`, `varSing`, `var1Sing`, `singClauses` | `L78–92` | **Exact** | `varSing F = {v ∈ varsOf F | min(ldeg(v, T), ldeg(v, F)) = 1}` (`def:singV1` verbatim), `var1Sing` = `{ldeg = 1 ∧ ldeg = 1}`, `singClauses` = `{C ∈ F | ∃ l ∈ C, ldeg F l = 1}`. |
| `dpStepLit`, `dpStep`, `IsSingDPSeq` | `L97–111` | **Exact** | Standard DP-reduction dropping tautological resolvents; `IsSingDPSeq F vs` requires `v ∈ varSing` of the current `dpStep`-reduced clause-set at every step. |
| `lemma1_sdp_structure`, `lemma2_singClauses_drop` | `L143`, `L377` | **Exact** | Proves non-tautology, injectivity, disjointness from `O`, `dpStep = dpStepLit`, `IsMU` preservation, `|F'| + 1 = |F|`, `varsOf F' = (varsOf F).erase v`, and `|singClauses F'| + 1 ≤ |singClauses F|`. |
| `theorem_varsing_ge_half_singind` | `L547–551` | **Exact** | Universe-polymorphic over arbitrary `{V : Type*} [DecidableEq V]`, proving `vs.length ≤ |C_s(F)| ≤ 2 |var_{1s}(F)| + |var_s(F) \ var_{1s}(F)| ≤ 2 |var_s(F)|` and `vs.length ≤ 2 |var_s(F)|` for all `F ∈ MU` (zero `ℕ`-subtraction underflow; covers all `UHIT_{δ=k}` uniformly with `a = 1, α = 1/2`). |
| `witEq`, `theorem_exact_equality_k2` | `L614–628` | **Exact** | Explicit 6-clause, 4-var `MU` (`δ = 2`) with `|varSing| = 1`, `IsSingDPSeq witEq [3, 2]`, and `varSing` empty after reducing `[3, 2]`. |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — `witEq` hitting property (header L34 vs L622–628):** Direct inspection confirms `witEq` is indeed hitting (every distinct pair among the 6 clauses clashes on at least one of `{0, 1, 2, 3}`), though a separate `IsHitting witEq` conjunct is not stated in `theorem_exact_equality_k2` L622–628 (harmless; optional).
2. **`M2` — External bridge & asymptotic family (header L38–42, unchanged from `RESULTS.md`):** `theorem_varsing_ge_half_singind` bounds the length of *every* singular DP-reduction sequence; equating maximal length to `si(F)` cites `thm:singind` of `arXiv:1202.2600v5` (matching `PROOF.md`). The asymptotic sharpness family `F_{k,d}` (`2^{d-1}/(2^d - 1) → 1/2^+`) stays in `PROOF.md`/`verify.py`.
