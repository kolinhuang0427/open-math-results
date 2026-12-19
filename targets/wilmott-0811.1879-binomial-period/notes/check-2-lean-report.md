# Independent Lean 4 Verification (`check2b`): `OpenMath.Wilmott2008BinomialPeriod` (`Lean #9`)

**Verdict: `PASS` (build exit `0`, zero trust holes, axioms strictly `[propext, Classical.choice, Quot.sound]`)**

- **Timestamp (UTC):** `2026-12-12T06:11Z`
- **Checker:** `check2b` (Flash)
- **Target:** `targets/wilmott-0811.1879-binomial-period/` (Report `#223`, Wilmott–Wild `arXiv:0811.1879v1` §3 p. 9 Conjecture)
- **File:** `lean/OpenMath/Wilmott2008BinomialPeriod.lean` (`1,350` lines, `77,705` bytes; imported in `lean/OpenMath.lean` line 6)

## 1. Zero-Trust-Hole Scan
Command (cwd `lean/`):
```
rg -n '\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|partial|opaque|bv_decide|decide!|sorryAx)\b|set_option' OpenMath/Wilmott2008BinomialPeriod.lean
```
Result: **exit `0`, 0 matches** (empty output).

## 2. Fresh Build
Command (cwd `lean/`, `export PATH="$HOME/.elan/bin:$PATH"`):
```
lake build OpenMath.Wilmott2008BinomialPeriod
```
Result: **exit `0`**, `Build completed successfully (6375 jobs).` (Only harmless deprecation/style linter warnings: Mathlib module-system import notices, `Polynomial.coeff_smul`, `if_pos`/`if_neg`, `haveI`/`letI`, 2 unused simp args — zero errors, zero trust-hole warnings.)

## 3. Independent `#print axioms` & Signature Check (`lake env lean --stdin`)
Verbatim output (exit `0`):
- `wilmottSeq (q j : ℕ) : ℕ := ∑ i ∈ Finset.range (j / q + 1), Nat.choose (j - (q - 1) * i) i`
- `wilmott_exact_minimal_period {p m : ℕ} (hp : p.Prime) (hm : 1 ≤ m) :`
  `let q := p ^ m; let T := p ^ (m - 1) * (p ^ (2 * m) - 1);`
  `0 < T ∧ (∀ j : ℕ, (wilmottSeq q (j + T) : ZMod q) = (wilmottSeq q j : ZMod q)) ∧`
  `(∀ d : ℕ, (∀ j : ℕ, (wilmottSeq q (j + d) : ZMod q) = (wilmottSeq q j : ZMod q)) → T ∣ d)`
- Axioms checked (all 5 strictly **`[propext, Classical.choice, Quot.sound]`**):
  - `OpenMath.Wilmott2008BinomialPeriod.wilmott_exact_minimal_period`
  - `OpenMath.Wilmott2008BinomialPeriod.period_iff_dvd`
  - `OpenMath.Wilmott2008BinomialPeriod.charPoly_separable_and_dvd_mod_p`
  - `OpenMath.Wilmott2008BinomialPeriod.dvd_mod_p_implies_q2_sub_one_dvd`
  - `OpenMath.Wilmott2008BinomialPeriod.exact_prime_part_mod_q`

Statement matches `TARGET.md` l. 15 verbatim (purely periodic from `j = 0`, positive `T = p^(m-1)(p^(2m)-1)`, divides every period `d`).
