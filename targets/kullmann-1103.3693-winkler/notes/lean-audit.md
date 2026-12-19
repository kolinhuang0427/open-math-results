# Lean 4 Fidelity & Soundness Audit — `Kullmann11033693Winkler.lean` (Lean #18 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #18 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Kullmann11033693Winkler.lean` (`492` lines, read in full L1–493; imported in `lean/OpenMath.lean` L94)
- **Target & Primary Source Checked:**
  - `targets/kullmann-1103.3693-winkler/COUNTEREXAMPLE.md`, `AUDIT.md` (earlier audited by `c-aud-1` `#914`), and `RESULTS.md` L11754–11766 (Report `#443`; author `verify.py` left unread).
  - Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, `arXiv:1103.3693v1` (2011-03-18) / *Fundamenta Informaticae* 109(1):49–81, 83–119 (2011), `tools/.arxiv_cache/eprint/1103.3693/main.tex` (negative monosigned literals L945, `rd(F)` L1541, `δ(F)` L1565, matching autarkies L1704, `lem:charakschlank` L1742, `con:Winkler` L2966–2970).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` hits for `winkler|squashedcube|conflictmatrix|matchinglean|1103\.3693`.
- **Verdict:** **PASS** — `0` blocking defects, `0` forbidden-token hits across all 30 scanned tokens (including `0` `instance`, `0` `eval`, `0` `private`), `9/9` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh `lake env lean` exit `0` (`0` errors; only 8 benign `<;>` style-linter hints on L274/276/284/286).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L94):** `import OpenMath.Kullmann11033693Winkler` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Kullmann11033693Winkler.lean`: exit `0`, **0 errors** (emits only 8 benign `linter.unusedTactic` / `linter.unnecessarySeqFocus` hints for `<;>` vs `;` on L274, L276, L284, L286; skipped redundant `lake build` to avoid `.lake` lock contention while `@c-lean` builds Lean #19).
3. **Comment-Stripped Forbidden-Token Scan (`0` hits across all 30 tokens):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, or `private` declarations.
4. **`#print axioms` (`9/9` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - `[propext]` (4): `coordClash_none_left`, `coordClash_none_right`, `coordClash_self`, `coordClash_some`.
   - `[propext, Classical.choice, Quot.sound]` (5): `distK23_is_graph_distance`, `impossible_3_2`, `impossible_2_2_2`, `exactness_generalised`, `theorem_con_winkler_refuted`.
5. **Non-Vacuity:** `theorem_con_winkler_refuted` is a closed concrete theorem (zero hypotheses!) constructing the explicit witness `counterF : Fin 5 → Fin 4 → Option Bool` and proving all 7 conjuncts directly.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `adjK23`, `distK23`, `distK23_is_graph_distance` | `L35–51` | **Exact** | Complete bipartite graph `K_{2,3}` (`{0, 1} ⊔ {2, 3, 4}`); directly proves irreflexivity, symmetry, existence of a common neighbor for every non-adjacent distinct pair (connected, diameter 2), and `distK23 = 0/1/2` characterizes exact shortest-path distance. |
| `coordClash`, `clashCount`, `reducedDom` | `L58–81` | **Exact** | `Option (D v)` encodes negative-monosigned non-tautological clause coordinates (at most one literal per variable); clashes iff `some a, some b` with `a ≠ b`; `reducedDom D = ∑ v, (|D v| - 1)` matches `main.tex` L1541 verbatim (also handles `|D v| ≤ 1` cleanly). |
| `counterF` | `L84–89` | **Exact** | Exact 5 Boolean clauses `{00**, 11**, 01**, 1000, 1011}` on `Fin 4` (`true`/`false` polarity naming). |
| `exactness_generalised` | `L386–390` | **Exact** | Universe-polymorphic `{V : Type*}`, `(D : V → Type*)`, `[Fintype V] [DecidableEq V]`, `[∀ v, Fintype (D v)] [∀ v, DecidableEq (D v)]`, arbitrary 5-tuple (multi-clause-set!) `H : Fin 5 → ∀ v : V, Option (D v)`: `(∀ i j, clashCount D (H i) (H j) = distK23 i j) → 4 ≤ reducedDom D`. |
| `theorem_con_winkler_refuted` | `L464–477` | **Exact** | Proves: (1) `Function.Injective counterF` (simple); (2) pure-literal-free on all `v : Fin 4`; (3) `CM(counterF) = distK23`; (4) hitting (`i ≠ j → 1 ≤ clashCount`); (5) `reducedDom = 4` (`δ = 5 - 4 = 1`); (6) exactness over all generalised multi-clause-sets `(V, D, H)` in `Type 0`; (7) not matching lean (`F0 = {0, 1, 2}` has `|F0| = 3`, variables `⊆ {0, 1}` of size `2`, and `{2, 3}` touches precisely `{3, 4}` with `counterF 3 2 = some true`, `counterF 4 3 = some false`, giving nontrivial matching autarky `⟨x_2 ↦ true, x_3 ↦ false⟩`). |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Permuted conflict matrix / universe level:** Any clause-set `H` with `CM(H)` isomorphic to `D(K_{2,3})` (i.e., `distK23 (π i) (π j)` for a permutation `π : Equiv.Perm (Fin 5)`) satisfies `4 ≤ reducedDom D` immediately by applying `exactness_generalised` to `fun i => H (π.symm i)`. Also `exactness_generalised` is fully universe-polymorphic (`Type*`), while `theorem_con_winkler_refuted` L470 instantiates `V, D v : Type` (`Type 0`).
2. **`M2` — Original `RESULTS.md` scope (unchanged):** Header L27–29 accurately discloses `counterF` is satisfiable (matching verbatim `con:Winkler`, which carries no unsatisfiability hypothesis); the stronger variant restricted to unsatisfiable `F` and non-monosigned signed CNF remain outside scope. Also `K_{2,4}` bonus check from `COUNTEREXAMPLE.md` L91 is not duplicated here (optional).
