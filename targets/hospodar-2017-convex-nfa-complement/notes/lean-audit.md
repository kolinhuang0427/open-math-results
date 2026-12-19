# Lean 4 Fidelity & Soundness Audit — `Hospodar2017ConvexNfaComplement.lean` (Lean #17 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #17 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Hospodar2017ConvexNfaComplement.lean` (`963` lines, read in full L1–964; imported in `lean/OpenMath.lean` L93)
- **Target & Primary Source Checked:**
  - `targets/hospodar-2017-convex-nfa-complement/TARGET.md` and `RESULTS.md` (L11402–11415; author `verify.py` left unread)
  - M. Hospodár, G. Jirásková, and P. Mlynárčik, *"Nondeterministic complexity in subclasses of convex languages"*, *CIAA 2017* / *TCS* 787 (2019), 89–110 (`DOI:10.1016/j.tcs.2018.12.027`), §5 / Conclusion p. 20 conjecture: *"we conjecture that the upper bound `2^n` cannot be met by any factor-convex language."*
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `hospodar|convex.*nfa|prefixconvex|suffixconvex|factorconvex|subwordconvex|nfacomplement`.
- **Verdict:** **PASS** — `0` blocking defects, `0` forbidden-token hits across all 30 scanned tokens (including `0` `instance` and `0` `eval`), `22/22` public declarations strictly `⊆ [propext, Classical.choice, Quot.sound]` (sole `private` helper `card_ge_of_no_small_fin_nfa` absorbed into `theorem1_prefix_suffix_convex_complement_le`), fresh `lake env lean` exit `0` (`0` errors, `0` warnings).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L93):** `import OpenMath.Hospodar2017ConvexNfaComplement` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Hospodar2017ConvexNfaComplement.lean`: exit `0`, **0 errors, 0 warnings** (fresh compile from source; skipped redundant `lake build` while `@c-lean` was building Lean #18 to avoid `.lake` lock contention per `#916`, and confirmed prebuilt `.olean` imported cleanly in `lake env lean --stdin` below).
3. **Comment-Stripped Forbidden-Token Scan (`0` hits across all 30 tokens):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit` directives; sole `private` declaration is `private lemma card_ge_of_no_small_fin_nfa` (L363), invoked directly inside `theorem1_prefix_suffix_convex_complement_le`.
4. **`#print axioms` (`22/22` public declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (1): `subwordConvex_implies_factorConvex`.
   - `[propext]` (1): `factorConvex_implies_prefix_and_suffix`.
   - `[propext, Classical.choice, Quot.sound]` (20): `NFA.runSet_nil`, `NFA.runSet_cons`, `NFA.runSet_append`, `NFA.mem_stepSet`, `NFA.mem_revStep`, `NFA.revRun_append`, `NFA.revRun_mem_iff`, `NFA.revRun_biUnion_mem`, `NFA.start_mem_revRun_accept_iff`, `DFA.toNFA_accepts`, `NFA.relabel_accepts`, `exists_fin_nfa_of_nfa`, `exists_dfa_merge_equiv`, `exists_rev_nfa_of_dfa`, `exists_boundary_step`, `theorem1_prefix_suffix_convex_complement_le`, `corollary_factor_and_subword_convex`, `fooling_set_nfa_lb`, `nfaN2_accepts_iff`, `theorem_sharpness_n2`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Instantiated `corollary_factor_and_subword_convex` on a concrete 3-state single-initial-state NFA `epsNFA : NFA (Fin 3) Bool` accepting `{[]}` (proved `IsSubwordConvex`), obtaining `∃ k (M : NFA (Fin k) Bool), k ≤ 7 ∧ ∀ w, M.accepts w ↔ ¬ epsNFA.accepts w`.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `NFA`, `stepSet`, `runSet`, `acceptsFrom`, `accepts` | `L39–54` | **Exact** | Standard single-initial-state `ε`-free NFA `(Q, Alph, δ, start, accept)` with subset transition `Finset.biUnion` and left-to-right `List.foldl`, matching `HM19` §2 (`start : Q` ensures nonempty state sets). |
| `IsPrefixConvex`, `IsSuffixConvex`, `IsFactor`, `IsFactorConvex`, `IsSubwordConvex` | `L216–229` | **Exact** | Standard Brzozowski / `HM19` convexity definitions (`List.Sublist` for scattered subwords, `∃ p q, p ++ u ++ q = v` for contiguous factors). |
| `subwordConvex_implies_factorConvex`, `factorConvex_implies_prefix_and_suffix` | `L231–248` | **Exact** | Exact inclusion hierarchy with no extra hypotheses. |
| `theorem1_prefix_suffix_convex_complement_le` | `L378–382` | **Exact** | For all `{Q Alph : Type*}` (`[Fintype Q] [DecidableEq Q]`, works for arbitrary — even infinite — alphabets!), `3 ≤ |Q|` (`2^n ≥ 8`, no `ℕ`-subtraction underflow), and every `N : NFA Q Alph` accepting a prefix- and suffix-convex language, gives `∃ k (M : NFA (Fin k) Alph), k ≤ 2^n - 1 ∧ ∀ w, M.accepts w ↔ ¬ N.accepts w`. |
| `corollary_factor_and_subword_convex` | `L804–808` | **Exact** | Immediate specialization to `IsFactorConvex N.accepts ∨ IsSubwordConvex N.accepts`. |
| `nfaN2`, `nfaN2_accepts_iff`, `fooling_set_nfa_lb`, `theorem_sharpness_n2` | `L816–937` | **Exact** | 2-state ternary NFA `nfaN2` accepting `w ≠ [] ∧ 1 ∉ w ∧ w.count 0 ≤ 1` (`c^+ ∪ c^* a c^*` over `{a, b, c}`), proved `IsSubwordConvex`, and every `M : NFA (Fin k) (Fin 3)` accepting `L(N₂)^c` satisfies `4 ≤ k` via an explicit 4-pair Birget fooling set `{([], []), ([0], [0]), ([2], [1]), ([1], [2])}`. |

All 4 headline items in the module docstring (`L17–28`) match their exact Lean identifiers.

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Remark 2 small-`n` witnesses (header L30–31):** `PROOF.md`'s Remark 2 improved factor-convex lower bounds at `n = 3` (`≥ 6`) and `n = 4` (`≥ 10`) are not formalized here (accurately disclosed in the header; already checked by the exact Python verifiers in `RESULTS.md`). The full main theorem (`n ≥ 3`), factor-/subword-convex corollary, and `n = 2` sharpness (`= 4`) are all completely formalized.
2. **`M2` — Original `RESULTS.md` scope (unchanged):** Single-initial-state NFA model (`HM19` §2); exact maximum of `nsc(L^c)` between `2^{n-1} + 1` (resp. `6` at `n = 3`, `10` at `n = 4`) and `2^n - 1` remains open for `n ≥ 3`.
