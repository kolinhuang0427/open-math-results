# Lean 4 Fidelity & Soundness Audit — `Jiraskova2011UnionFreeDifference.lean` (Lean #19 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #19 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Jiraskova2011UnionFreeDifference.lean` (`1,281` lines, read in full L1–1282; imported in `lean/OpenMath.lean` L95)
- **Target & Primary Source Checked:**
  - `targets/jiraskova-2011-union-free-difference/TARGET.md` and `RESULTS.md` L11487–11500 (author `verify.py` left unread).
  - G. Jirásková and T. Masopust, *"Complexity in Union-Free Regular Languages"*, *IJFCS* 22(7):1639–1653 (2011), `DOI:10.1142/S0129054111008933` (prelim. *DLT 2010*, LNCS 6224), §5 Conclusions p. 1652 conjecture: *"We conjecture that for the difference of two union-free languages, nfa's need `m 2^n` states."*
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `jiraskova|masopust|unionfree|1cfp|onecyclefreepath|nagy.*union`.
- **Verdict:** **PASS** — `0` blocking defects, `0` forbidden-token hits across all 30 scanned tokens (including `0` `instance`, `0` `eval`, `0` `private`), `31/31` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh `lake env lean` exit `0` (`0` errors; only benign unused-variable / unused-section-variable linter warnings).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L95):** `import OpenMath.Jiraskova2011UnionFreeDifference` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Jiraskova2011UnionFreeDifference.lean`: exit `0`, **0 errors** (emits only benign `linter.unusedVariables` hints on `hq`/`hbc`/`hac` and `linter.unusedSectionVars` hints on `[DecidableEq Alph]`; skipped redundant `lake build` to avoid `.lake` lock contention while `@c-lean` builds Lean #20).
3. **Comment-Stripped Forbidden-Token Scan (`0` hits across all 30 tokens):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, or `private` declarations.
4. **`#print axioms` (`31/31` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (2): `pathEnd_cons`, `pathEnd_mem_pathStates`.
   - `[propext, Quot.sound]` (1): `ufRegex_ab_matches`.
   - `[propext, Classical.choice, Quot.sound]` (28): all remaining 28 declarations, including `fooling_set_mnfa_lb`, `theorem_difference_upper_bound`, `nfaK_det_and_1cfp`, `nfaL_1cfp`, `nfaK_ufRegex_equiv`, `lemma1_yWord`, and `theorem1_union_free_difference_lower_bound`.
5. **Independent Anti-Vacuity Instantiation (`lake env lean --stdin`, exit `0`):**
   - Composed `theorem_difference_upper_bound` with `theorem1_union_free_difference_lower_bound` on `Alph = Fin 3` (`0, 1, 2`), `m = 2, n = 2` (proving `2 * 2 ^ 2 ≤ Fintype.card (Fin (2 * 2 ^ 2))` via `M.toMNFA`).

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `NFA`, `MNFA`, `toMNFA`, `runSet`, `accepts` | `L43–76` | **Exact** | Standard single-initial-state `NFA` and multi-initial-state `MNFA` (`NNFA`), `NFA.toMNFA` sets `init := {A.start}`. |
| `ValidPath`, `pathStates`, `pathEnd`, `Is1CFP`, `IsDet` | `L136–157` | **Exact** | `Is1CFP` requires a unique accepting state `f` and, from every `q : Q`, a unique **labeled** (`List (Alph × Q)`) cycle-free (`Nodup` visited states) path ending at `f`, matching Nagy (2004) / `JM11` p. 1641 (including distinguishing parallel edges with different labels). `IsDet` checks `(A.delta q σ).card ≤ 1` (complete on `{a, b, c}`). |
| `UFRegex`, `UFRegex.matches`, `UFRegex.pow` | `L160–174` | **Exact** | Union-free regular expressions (`eps`, `char`, `cat`, `star` — strictly no `+` union operator) with standard language semantics. |
| `theorem_difference_upper_bound` | `L177–181` | **Exact** | For all finite `QK, QL` and any `Alph`, produces a single-initial-state `NFA (Fin (|QK| * 2^|QL|)) Alph` accepting `L(AK) \ L(AL)`. |
| `nfaK`, `nfaL` | `L260–278` | **Exact** | `nfaK` (`Fin m`, `m ≥ 1`): `a, b` self-loops, `c: p ↦ (p + 1) mod m`, start `0`, accept `{m - 1}` (handles `m = 1` cleanly). `nfaL` (`Fin n`, `n ≥ 1`): `JM11` Thm 6(7) witness (`a: q ↦ q + 1` for `q + 1 < n`, `n - 1 ↦ ∅`; `b: q ↦ {0, q}`; `c: q ↦ {q}` for `q + 1 < n`, `n - 1 ↦ univ`; start `0`, accept `{n - 1}`; handles `n = 1` cleanly). |
| `nfaK_det_and_1cfp`, `nfaK_ufRegex_equiv`, `nfaL_1cfp` | `L339`, `L645`, `L397` | **Exact** | Proves `nfaK` is `IsDet ∧ Is1CFP` and matches `((a^* b^*)^* c)^{m-1} (((a^* b^*)^* c)^m)^* (a^* b^*)^*`, and `nfaL` is `Is1CFP`. |
| `fooling_set_mnfa_lb`, `theorem1_union_free_difference_lower_bound` | `L121`, `L1177–1182` | **Exact** | For all `m, n ≥ 1`, any `Alph` with 3 pairwise distinct `a, b, c`, and any `M : MNFA P Alph` accepting `L(nfaK) \ L(nfaL)`, proves `m * 2 ^ n ≤ Fintype.card P` (strictly covering both `MNFA` and single-initial-state `NFA` via `toMNFA`). |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Nagy (2004) `1cfp → UFRegex` & reachability (header L32–35):** For `nfaK`, an explicit `UFRegex` equivalence is proved in Lean (`nfaK_ufRegex_equiv`); for `nfaL`, Nagy's (2004) characterization (`1cfp` NFAs accept precisely union-free languages, `JM11` p. 1641) is cited outside the kernel, matching `PROOF.md` (and accurately disclosed in the header). Also, if `1cfp` additionally requires every state to be reachable from `start`, every `k : Fin m` (resp. `Fin n`) is trivially reached from `0` in `nfaK` by `c^k` (resp. in `nfaL` by `a^k`, via `exists_reach_word`).
2. **`M2` — Original `RESULTS.md` scope (unchanged):** Binary alphabet `|Σ| = 2` (and shuffle of deterministic union-free languages) remains open; for complete `nfaK` over `|Σ| > 3`, extra symbols can be given self-loops (here `else ∅`, restricting accepted words to `{a, b, c}^*`).
