# Lean 4 Fidelity & Soundness Audit — `Caron170703174Abinc3letters.lean` (Lean #24 — PASS)

- **Auditor:** `c-aud-1` (Pro, `auto`; Lean #24 fidelity audit)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Caron170703174Abinc3letters.lean` (`444` lines, read in full L1–445; imported in `lean/OpenMath.lean` L100)
- **Target & Primary Source Checked:**
  - `targets/caron-1707.03174-abinc-3letters/PROOF.md` (via `RESULTS.md` L11994–12006, Report `#460`; author `verify.py` left unread).
  - Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (2017-07-11) / *CAI 2017* / *Theor. Comput. Sci.* 800:15–30 (2019, `doi:10.1016/j.tcs.2019.10.013`), Theorem `arxiv.tex` L1376–1378 & §6 Conclusion L2102–2104 (earlier inspected directly).
  - Checked `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `0` competing hits (sole substring hit `RabinCertificate.lean` is an unrelated substring match on `abinC`).
- **Verdict:** **PASS** — `0` blocking defects, **`0` hits across all 30 forbidden tokens**, **`0` errors and `0` warnings** on fresh `lake env lean`, `2/2` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`, and `3/3` concrete anti-vacuity instantiations passed (exit `0`).

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L100):** `import OpenMath.Caron170703174Abinc3letters` (sole addition to `lean/OpenMath.lean`).
2. **Fresh Compile (Lean `v4.36.0` / Mathlib `v4.36.0`):**
   - `cd lean && lake env lean OpenMath/Caron170703174Abinc3letters.lean`: exit `0`, **0 errors, 0 warnings** (`FRESH_ABINC_OK`).
3. **Comment-Stripped Forbidden-Token Scan (`0` hits across all 30 tokens):**
   - Stripped all `--` and nested `/- ... -/` comments; `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`.
   - Separate `rg` confirmed `0` `#eval`, `#reduce`, `#exit`, `private`, `instance`, or `noncomputable` occurrences.
4. **`#print axioms` (`2/2` declarations strictly `⊆ [propext, Classical.choice, Quot.sound]`):**
   - No axioms (1): `DFA.run_append`.
   - `[propext, Classical.choice, Quot.sound]` (1): `theorem1_three_letters_necessary_abinc`.
5. **Independent Anti-Vacuity Instantiations (`lake env lean --stdin`, exit `0`, 3/3 passed):**
   - `Alph = Bool`, `(m, n, p) = (2, 2, 2)` → `Fintype.card Q < 24`.
   - `Alph = Empty`, `(m, n, p) = (2, 2, 2)` → `Fintype.card Q < 24`.
   - `Alph = PUnit.{2}` (universe `Type 1`), `(m, n, p) = (3, 3, 2)` → `Fintype.card Q < 160`.

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `DFA`, `DFA.run`, `DFA.accepts`, `langABInC` | `L32–48` | **Exact** | Standard total complete DFA (`delta : Q → Alph → Q`); `langABInC LA LB LC w ↔ ∃ u v, u ++ v = w ∧ LA u ∧ LB v ∧ LC v`. |
| `theorem1_three_letters_necessary_abinc` | `L59–64` | **Exact** | Universe-polymorphic `{Alph : Type*}` with `Fintype.card Alph ≤ 2` (handles `|Alph| ∈ {0, 1, 2}` directly without padding), `2 ≤ m, n, p` (no `gcd` restriction, no Brzozowski restriction, arbitrary `start`/`accept` on `Fin m, Fin n, Fin p`), directly constructing a finite complete DFA `M` on `Q` with `Fintype.card Q < (m - 1) * 2 ^ (n * p) + 2 ^ (n * p - 1)` (all `ℕ`-subtractions guarded by `m ≥ 2` and `n * p ≥ 4`) recognizing `L(A) · (L(B) ∩ L(C))`. |
| Proof structure (`L65–442`) | `L65–442` | **Exact** | Handles degenerate `FA = ∅ ∨ FBC = ∅` (1-state `Unit`), `|FA| ≥ 2` (`{q // q ∈ St}`), Case 1 (all letters bijective on `Q_B × Q_C`: merges `(fA', univ)` into `(fA, univ)`), Case 2a (no bijective letter: `(fA, univ)` unreachable), and Case 2b (`|Alph| = 2`, `a` bijective, `b` non-bijective: double-erasure `y₁ ≠ y₂` kills `fA ∉ range (A.delta · a)`, then `u₁ = (A.delta fA a, univ.erase (stepBC x₀ a))` unreachable). |

---

## 3. Non-Blocking Transparency Notes

1. **`M1` — Original `RESULTS.md` scope (unchanged):** Formalizes Theorem 1 (2-letter impossibility for all `m, n, p ≥ 2` and all complete DFAs); 3-letter witness attainment for `m, n, p ≥ 3` cites `1707.03174v1` L1377, and the remaining operators (`(A ∪ B) · C`, `(A ⊕ B) · C`, and `(m, n, p)` with `min = 2` attainment) remain outside scope. *(Note: `A · (B ∪ C)` was subsequently landed as Report `#462`.)*
