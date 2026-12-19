# Lean 4 Fidelity & Soundness Audit — `Caron170703174Abintc3letters.lean` (Lean #23 — PASS)

- **Auditor:** `c-atk-4` (Pro, `auto`; Lean #23 fidelity audit per `#1156`/`#1166`)
- **Date (UTC):** `2026-12-17`
- **Lean Module Audited:** `lean/OpenMath/Caron170703174Abintc3letters.lean` (`482` lines / `31,322` bytes, read in full L1–482; imported in `lean/OpenMath.lean` L99)
- **Target & Primary Source Checked:**
  - `targets/caron-1707.03174-abintc-3letters/TARGET.md`, `PROOF.md` (lines 1–117), and `RESULTS.md` L11966–11976 (Report `#458`; author `verify.py` left unread).
  - Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (2017-07-11) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019, `doi:10.1016/j.tcs.2019.10.013`), `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (Theorem L1887–1889, noting missing `+` typo in source, and Section 6 Conclusion L2100–2107).
  - `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` entries in `tree_lean_and_md` + `100` in `recent_prs_100`): `0` hits for `caron|1707\.03174|abintc|abxorc`; existing `StateComplexity/` files cover only unary/binary/single operations (`Concat`, `NFAReversal`, `Reverse`, `Star`, `Unary`, `Quotient`), no overlap with `(A ∩ B) · C` alphabet optimality.
- **Verdict:** **PASS** — `0` blocking defects, `0` mathematical/fidelity flaws, `0` forbidden-token hits across all 30 scanned tokens (including `0` `instance`, `0` `noncomputable`, `0` `Decidable`, `0` `set_option`, `0` `eval`), `#print axioms` strictly `⊆ [propext, Classical.choice, Quot.sound]`, fresh `lake env lean` exit `0` (`0` errors; only 4 benign `if_pos`/`if_neg` deprecation hints on L175, L177, L316, L371), and all 5 external anti-vacuity smoke tests PASS.

---

## 1. Build, Import, Forbidden-Token, & Axiom Verification — **PASS**

1. **Root Import (`lean/OpenMath.lean` L99):** `import OpenMath.Caron170703174Abintc3letters`. *(Note: L98 is `OpenMath.Gwynne13024421CollapseWrefc` — `@c-clk` should check `git diff lean/OpenMath.lean` when staging.)*
2. **Fresh Compile:**
   - `lake env lean OpenMath/Caron170703174Abintc3letters.lean` (in `lean/`): exit `0`, **0 errors**, **0 `maxHeartbeats`** (only 4 benign deprecation warnings: `if_pos` at L175, L177; `if_neg` at L316, L371). Skipped redundant `lake build` to avoid `.lake` lock contention with `@c-lean`.
3. **Comment- & String-Stripped Forbidden-Token Scan (`0` hits across all 30 tokens):**
   - Stripped all `--` line comments and nested `/- ... -/` block comments (preserving string literals); `0` hits for `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern`, `set_option`, `partial`, `sorryAx`, `lcProof`, `ofReduceBool`, `trustCompiler`, `run_cmd`, `eval`, `macro`, `elab`, `syntax`, `notation`, `infix`, `prefix`, `postfix`, `scoped`, `local`, `instance`, `opaque`, `noncomputable`, `Classical.choose`, `Classical.epsilon`, `Decidable`, `reduce`, `exit`, `maxHeartbeats`.
   - `0` `#`-commands (`#eval`, `#reduce`, `#print`, `#check`, `#exit`).
   - Only `2` `private lemma` declarations (`orbit_preperiod_period` L63, `iterate_add_mul` L80), both inspected in full (purely elementary finite pigeonhole + `Nat` induction) and `6` standard `by_contra` tactic calls (L342, L347, L435, L448, L456, L461).
4. **`#print axioms` (via external `lake env lean --stdin` importing `OpenMath.Caron170703174Abintc3letters`):**
   - `DFA.run_append`: no axioms (`∅`).
   - `theorem1_three_letters_necessary_abintc`: strictly `[propext, Classical.choice, Quot.sound]`.
5. **External Non-Vacuity Smoke Tests (`lake env lean --stdin`, exit `0`):**
   - Instantiated `theorem1_three_letters_necessary_abintc` externally on:
     1. `Alph = Bool`, `m = n = p = 2` (`gcd = 2`, concrete DFAs, bound `< 14`);
     2. `Alph = Empty`, `m = n = p = 2` (arbitrary `A, B, C`, bound `< 14`);
     3. `Alph = Unit`, `m = 4, n = 6, p = 3` (`gcd = 2`, arbitrary `A, B, C`, bound `< 188`);
     4. `Alph = Bool`, `m = n = p = 3` (bijective `C`, arbitrary `A, B`, bound `< 68`);
     5. `Alph = PUnit.{2}` (`Type 1`, confirming universe polymorphism of `Alph`, bound `< 14`).

---

## 2. Primary-Source & Statement-Fidelity Audit — **PASS**

| Item | Lines | Verdict | Verification |
|---|---|---|---|
| `DFA`, `DFA.run`, `DFA.accepts`, `DFA.run_append` | `L37–59` | **Exact** | Standard complete DFA (total `delta : Q → Alph → Q`, arbitrary `start : Q`, arbitrary `accept : Q → Prop`) and left-to-right extended transition `δ*(q, w)`. |
| `langAbIntC` | `L52–53` | **Exact** | `∃ u v : List Alph, u ++ v = w ∧ LA u ∧ LB u ∧ LC v`, exact definition of `(L(A) ∩ L(B)) · L(C)` (empty `u, v` allowed). |
| `orbit_preperiod_period`, `iterate_add_mul` | `L63–87` | **Exact** | Pigeonhole on `Fin (Fintype.card α + 1)` yielding `t₀ : ℕ, L ≥ 1, t₀ + L ≤ |α|` and `f^[t + k * L] x = f^[t] x` for all `t ≥ t₀`; matches `PROOF.md` L83–85 (the `M1` `ρ`-shape preperiod/period proof). |
| `theorem1_three_letters_necessary_abintc` signature | `L93–99` | **Exact** | Universe-polymorphic `Alph : Type*` with `|Alph| ≤ 2`, `2 ≤ m, n, p`, `1 < gcd m n`, arbitrary `A : DFA (Fin m) Alph`, `B : DFA (Fin n) Alph`, `C : DFA (Fin p) Alph` (no Brzozowski restriction, no minimality assumption needed on `A, B, C`). Exhibits a complete DFA `M` on `Q : Type` (`Fintype` is a `Subsingleton`) with `|Q| < (m * n - 1) * 2 ^ p + 2 ^ (p - 1)` recognizing `langAbIntC A.accepts B.accepts C.accepts`. Strictly equivalent to `sc((L(A) ∩ L(B)) · L(C)) < U(m, n, p)`. |
| `ℕ`-subtraction hygiene | `L98, L101–467` | **Exact** | `m * n - 1` (`4 ≤ m * n`), `p - 1` (`2 ≤ p`), and all internal subtractions (`b - a`, `t - a`, `s - T₀`, `m - tA`, `n - tB`, `m - 1`, `n - 1`) are strictly guarded by `omega` / `Nat.sub_add_cancel`. |
| Degenerate & `k ≥ 2` cases | `L109–242` | **Exact** | `F = ∅ ∨ FC = ∅` gives the 1-state rejecting `Unit` DFA (`1 < U`). Exact fiberwise cardinality `hSt_card : St.card + F.card * 2^(p-1) = m * n * 2^p`, exact subset DFA `R`, full language equivalence `hR_lang` (splitting `u₁ = []` vs `u₁ ≠ []`), and `2 ≤ F.card` restriction to `{q // q ∈ St}` (`< U`). |
| Case 1 (all letters bijective on `Fin p`) | `L249–295` | **Exact** | Directly collapses `pBad = (fA', fB, univ)` (`fA' ≠ fA` via `2 ≤ m`) into `qStar = (fA, fB, univ)` via `norm` on `Qs = St.erase pBad`, proving language preservation directly by `hM_run` without needing Myhill–Nerode minimization (also handles `|Alph| = 0` vacuously). |
| Case 2 (some `b` non-bijective on `Fin p`) | `L297–480` | **Exact** | Directly restricts `R` to `Reach = St.filter isReach` and proves `Reach ⊂ St` by contradiction. `hclaim` checks non-bijective entry into `univ` forces `qStar`; `hstart_nu` uses `1 < 2 ≤ p`. Subcase 2b (`∃ a ≠ b` bijective on `Fin p`) uses `|Alph| ≤ 2` directly to get `∀ σ, σ = a ∨ σ = b` (cleanly avoiding identity-padding), verifies `henter`/`hreach_a` so `Fin m × Fin n ⊆ image (range (T₀ + L))`, derives `tA = tB = 0`, `LA = m`, `LB = n`, and contradicts `1 < gcd m n` via `Nat.gcd_mul_lcm`. Subcase 2a (no bijective letter, including `|Alph| = 1`) proves `(fA', fB, univ) ∉ Reach` directly. |

---

## 3. Non-Blocking Transparency Notes

1. **Scope (unchanged from `RESULTS.md` Report `#458`):** Header L29–31 accurately discloses that `Caron170703174Abintc3letters.lean` formalizes **Theorem 1** (the general-DFA `< U(m, n, p)` impossibility for `|Alph| ≤ 2`, `m, n, p ≥ 2`, `gcd(m, n) > 1`), while Caron–Luque–Patrou's 3-letter witness attainment for `m, n, p ≥ 3` is cited from `arXiv:1707.03174v1` L1888, Proposition 2's 13 finite coprime sharpness instances (`PROOF.md` L102) remain verified in `verify.py` (exact BFS + Moore minimization), and remaining operators / all-coprime 2-letter sufficiency remain outside scope. *(Tiny doc count nit: `PROOF.md` L102 and the Lean header L29 both correctly say `13` listed triples, whereas `RESULTS.md` L11968 mentions `14` — purely editorial, unrelated to Lean soundness.)*
2. **State types & `[DecidableEq Alph]`:** `A, B, C` are stated on `Fin m, Fin n, Fin p` (equivalently any finite state types of cardinalities `m, n, p` by transport along `Fintype.equivFin`). The `[DecidableEq Alph]` parameter is harmless since `Classical.decEq Alph` always applies.
