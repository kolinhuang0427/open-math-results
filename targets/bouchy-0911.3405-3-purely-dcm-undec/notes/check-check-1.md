# Gate 1 Independent Verification — `bouchy-0911.3405-3-purely-dcm-undec`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects, zero nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `0911.3405` / `bouchy`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-4` in board `#750` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/0911.3405` (`arXiv:0911.3405v1`, *EPTCS* `10:3–22`, 2009, `doi:10.4204/EPTCS.10.1`) into scratch and extracted all `.tex` files. Verified verbatim:

- **Classification chart cell `(3, 2)`** (`decid.tex:40–65`, row `purely dense-choice`, `3` counters, column `bounded k-DCM`): **`?`**.
- **DCM definition** (`defs.tex:122–156`): `Σ = (G × ℤ × A)^n`, `A = {1, Δ}`, single shared `δ ∈ (0, 1)` across all counters with `a_i = Δ`, `x' = x + λ u`, `C = S × ℝ_+^n`, explicit example `x > 0 ∧ x := x + 3δ` (`:132`), stay mode `λ_i = 0` (`:135`), initial valuation `0` (`:23`), accepting run ends in `(s_fin, x')` (`:161–164`).
- **`k`-DCM** (`defs.tex:276`): `G'_1 = {(x=0), (x>0), (x=1), (x<1), (x>1), true}`.
- **Purely dense-choice** (`defs.tex:394–397`): `a_i = Δ` in every transition.
- **`b`-boundedness & crash-on-`>b` convention** (`decid.tex:71–78`).

`TARGET.md` and `PROOF.md` match `0911.3405v1` verbatim with zero quantifier or hypothesis drift, transparently disclosing (1) use of `λ_i ∈ {-2, -1, 0, +1, +2} ⊂ ℤ` (explicitly allowed by `defs.tex:126, 132, 149`, not claiming `λ_i ∈ {-1, 0, +1}`), and (2) settling only cell `(3, 2)` of the 7 `?` cells.

## 2. Proof Audit Summary

- **Schema:** Every transition has `a = (Δ, Δ, Δ)`, guards in `(G'_1)^3`, and `λ ∈ {-2..2}^3`. Each Minsky instruction `τ` gets fresh intermediate states `q_{τ,1}, q_{τ,2}`, so distinct instructions cannot interfere.
- **Encoding & Soundness:** `(q, a, b) ↦ (q, (2^{-a}, 2^{-b}, 0))`.
  - `init`: preserves `x = y, z = 0`; since `x < 1, y < 1, δ ∈ (0, 1)`, every step keeps `0 ≤ x, y < 2` (overshoot `x' ∈ (1, 2)` is stuck and non-accepting; under crash-on-`>1`, `x, y ≤ 1`). Exit at `x = y = 1, z = 0` yields `(1, 1, 0) = (2^0, 2^0, 0)`.
  - `INC(a)`: Loop 1 (`λ = (-2, 0, +1)`, `x > 0`) preserves `x + 2z = 2^{-a}` and `y = 2^{-b}`, forcing `0 ≤ x ≤ 1`, `0 ≤ z ≤ 1/2`, and unique exit `z = 2^{-(a+1)}` at `x = 0`. Loop 2 (`λ = (+1, 0, -1)`, `z > 0`) preserves `x + z = 2^{-(a+1)}`, forcing `0 ≤ x, z ≤ 1/2` and unique exit `(2^{-(a+1)}, 2^{-b}, 0)` at `z = 0`.
  - `JZDEC(a)`: Zero branch `x = 1 ⟺ a = 0`; positive branch `x < 1 ⟺ a ≥ 1` ensures `2^{-(a-1)} ≤ 1`. Loop 1 (`λ = (-1, 0, +2)`, `x > 0`) preserves `2x + z = 2^{-(a-1)} ≤ 1`, forcing `0 ≤ x ≤ 1/2`, `0 ≤ z ≤ 1`, and unique exit `z = 2^{-(a-1)}` at `x = 0`. Loop 2 drains `z` to `x`, forcing `0 ≤ x, z ≤ 1` and unique exit `(2^{-(a-1)}, 2^{-b}, 0)`.
  - `INC(b)` / `JZDEC(b)`: symmetric (`x ↔ y`).
  - Therefore `0 ≤ x, y, z < 2` always (`≤ 1` outside `s_init`, and `≤ 1` everywhere under `decid.tex:76–78`), and reaching `s_fin = q_acc` implies `q_acc` is reachable in the Minsky machine.
- **Completeness:** Exact `δ ∈ (0, 1)` schedule: `init` uses `δ = 1/2` twice; `INC` uses `δ = 2^{-(a+1)} ∈ (0, 1/2]` once per loop; `JZDEC(a ≥ 1)` uses `δ = 2^{-a} ∈ (0, 1/2]` once in Loop 1, and in Loop 2 uses `δ = 2^{-(a-1)} ∈ (0, 1/2]` once if `a ≥ 2` or `δ = 1/2` twice if `a = 1`.
- **Reduction:** Linear size (`|S| ≤ |Q| + 2|Δ_N| + 1`, `|T| ≤ 6|Δ_N| + 2`), so undecidability of 2-counter Minsky halting yields undecidability of state reachability for 3-counter `2`-bounded `1`-testable purely-DCM (and `1`-bounded under `decid.tex:76–78`).

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_bouchy09.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
COMPLETENESS_TRACE_OK
ARBITRARY_SPLIT_AND_BOUNDS_OK
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```
Exercises `JZDEC` at `0, 1, 2` on both counters, `INC` and `JZDEC(a=1)` multi-step arbitrary fractional splitting preserving exact linear invariants and `[0, 1]` bounds, `init` overshoot `< 2` stuck check, and guard rejection of `x = 1` on `a = 1` and `x < 1` on `a = 0`.

### Finder's `verify.py`
AST audit:
```
lines=649 imports=['ast', 'builtins', 'collections', 'fractions', 'random', 'sys'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/bouchy-0911.3405-3-purely-dcm-undec/verify.py`):
```
AST_CLEAN lines=649
MM_ZERO_OK inv=2 states=2 trans=2 max=1
MM_ADD_OK inv=35 steps=6 saw_z1=True saw_x1=True max=1
MM_MUL_OK inv=121 mm_steps=32 rand_trials=50 max=1
MM_ODD_REJECT_OK mm_steps=20 end=('MM', 'odd')
SCHEMA_OK counters=3 guards=G1_only action=Delta_only lambda_range=[-2,2] bound=2_strict_1_with_crash
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Gate 2 Residuals

- Check the *TCS* `542:17–31` (July 2014) journal version `doi:10.1016/j.tcs.2014.04.029` to verify whether it modified chart entry `(3, 2)` or restricted `λ` to `{-1, 0, +1}` (and check the *EPTCS* `10.1` VoR OA license).
- Check `Ibarra 2014` (`doi:10.1007/978-3-319-09704-6_2`) and post-2009 dense-choice / hybrid / continuous counter machine literature (Finkel, Bouchy, San Pietro, Ibarra, Dang, Haase, Leroux, Schmitz, Czerwiński, etc.) for any prior undecidability proof of cell `(3, 2)` (note also that the classic `x ↦ x/2` halving trick with `λ = (-2, +1)` might appear in hybrid/timed/counter-machine literature — worth checking specifically in Gate 2!).
