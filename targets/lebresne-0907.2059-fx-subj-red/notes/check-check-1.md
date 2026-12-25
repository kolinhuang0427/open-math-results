# Gate 1 Independent Verification — `lebresne-0907.2059-fx-subj-red`

**Verdict: PASS** (with 1 minor 1-character fix in `Lemma 5(2)` and 1 primary-source caveat on `Theorem 3.11` vs. Figure 4's printed `list` rules, already disclosed in `PROOF.md:20`).

## 1. Files, Deduplication & Primary Source
- Confirmed [TARGET.md](../TARGET.md) (53 lines), [PROOF.md](../PROOF.md) (348 lines), and [verify.py](../verify.py) (1,507 lines) exist; `CONTESTED.md` is absent.
- Local dedup clean (`INDEX.md`, `RESULTS.md`, and `targets/` contain no other `0907.2059` / `lebresne` / `5(4:1)` target).
- Extracted `tools/.arxiv_cache/eprint/0907.2059.src` (or fetched `arXiv:0907.2059`) to scratch and checked verbatim:
  - `futureworks.tex:20–26` matches `TARGET.md` verbatim (`"Moreover, we have not completed yet the proof of subject-reduction for Fx. However, a detailed proof of subject-reduction for the restriction of the calculus to first-order can be found in [8] ... Adapting this proof to second order (and thus to Fx) is however not trivial, not because of corruption, but because of the subtyping rules of quantification."`).
  - `syntax.tex` (Figures 1–2, Def. 3.2) and `typing.tex` (Figures 3–4, `Theorem 3.11`, `Theorem 3.12`, `Theorem 3.14`) match `PROOF.md`.
  - **Primary-source caveat (`Theorem 3.11` vs. Figure 4, already disclosed at `PROOF.md:20`):** Figure 4 (`typing.tex:259`) prints only uncorrupted `ex-lcor` (`A^{Δ'} list ≤ (A list)^{Δ'}`) and `ex-lctx` (`A ≤ B ⇒ A list ≤ B list`), omitting `(A^{Δ'} list)^Δ ≤ (A list)^{Δ' ∪ Δ}` and `A ≤ B ⇒ (A list)^Δ ≤ (B list)^Δ`. Without adding those two rules (or invoking `Theorem 3.11`, p. 11, which states `A ≤ B ⇒ A^Δ ≤ B^Δ` for all types and is validated semantically by `model.tex`), `(A list)^Δ ≤ (B list)^Δ` is not derivable in Figure 4 verbatim. Given `Theorem 3.11` as stated in the paper (and noting it is fully derivable from Figure 4 on the list-free fragment), the proof holds without gaps.

## 2. Independent Audit of `PROOF.md`
- **Lemma 1 (Stability of `≤` and `⊢`):** Sound (height-preserving type substitution in `≤`, type substitution in `⊢`, corruption via `Theorem 3.11`, context subtyping/weakening, term substitution, empty union `A ∪⋆ ∅ .= A`, exception monotonicity, and absorption `ε ∈ Δ ⇒ A^Δ ∪⋆ {ε} .= A^Δ`).
- **Lemma 2 (`TopExc` & `raise`):** Sound (`TopExc` monotonicity on all 19 rules + `Thm 3.11`, `raise` inversion, and `ε ∈ TopExc(A) ⇒ A ∪⋆ {ε} ≤ A`).
- **Lemma 3 (`HasBareVar`):** Sound (contravariant preservation across all 19 rules + `Thm 3.11`).
- **Lemma 4 (`Strip_ε`):** Sound (`Strip_ε(A) ≤ A`, `Strip_ε(A ∪⋆ {ε}) ≤ A`, substitution commutation for `¬HasBareVar(T)`, and preservation across all 19 rules + `Thm 3.11`, incl. `eq-uc` when `ε ∈ Δ_2`, `eq-cc`, and `eq-arrc`).
- **Lemma 5 (Master Predicate-Transformer `R^k_ρ`):** Sound **with 1 minor fix in (2)**:
  - *Minor fix nit (`PROOF.md:174,185`):* `Lemma 5(2)` asserts the biconditional `R^k_ρ(Δ, Δ_u, T{α := W}) ⇔ R^k_{ρ[α ↦ ρ(W)]}(Δ, Δ_u, T)` under `¬HasBareVar(T)`. The `⇒` direction is **false** for `k ≥ 2` when `α` occurs as a bare arrow codomain: take `k = 2`, `T = ℕ → α`, `W = ℕ → ℕ`, `N_1 = N_2 = 0`, `P = P_term(0)`. Here `¬HasBareVar(T)` holds, `R^2_ρ(∅, ∅, ℕ → (ℕ → ℕ))` is `true`, whereas `R^2_{ρ[α ↦ ℕ → ℕ]}(∅, ∅, ℕ → α)` is `false` (since `0 : ℕ^∅` holds and `R^1_{ρ[α ↦ ℕ → ℕ]}(Δ', ∅, α) = false`). **Fix:** replace `⇔` with `⇐` (`R^k_{ρ[α ↦ ρ(W)]}(Δ, Δ_u, T) ⇒ R^k_ρ(Δ, Δ_u, T{α := W})`), which holds unconditionally for all `T, k, ρ` (no `¬HasBareVar` guard needed) and is the only direction used in `f-inst` of `Lemma 5(3)`.
  - Every other rule of `Lemma 5(3)` (`st-id`, `st-trans`, `st-arrow`, `f-gen`, `f-inst`, `f-distr`, `ex-uni`, `ex-corrupt`, `ex-noexc`, `ex-ctx`, `ex-arru`, `ex-fallc`, `ex-fallu`, `ex-lcor`, `ex-lctx`, `eq-uu`, `eq-cc`, `eq-uc`, `eq-arrc`) is sound (noting `HasBareVar(T_1) ⇒ R^k_ρ(Δ, Δ_u, T_1) = false` for `k ≥ 1`).
- **Section 4 (`P_term`, `P_nat`, `P_list`, `P_strip`):** Sound. All 6 closure laws checked; `P_nat`/`P_list` properly act as `R^0_ρ` directly (`ex-lcor`/`ex-lctx` use `Thm 3.11`).
- **Lemma 6 (Constant inversion & `RV` `try`-stripping):** Sound for all 14 forms of `RV` (incl. `S(raise ε)`, where `Strip_ε` keeps `^{Δ'}` intact while stripping `∪⋆ {ε}`).
- **Section 6 (Subject reduction theorem):** Sound across all 11 base reduction rules (Fig. 1) and all 5 context congruence rules (Fig. 2).

## 3. Clean-Room & Finder Verification
- **Independent zero-float clean-room verifier** (`scratch/check_lebresne09.py`, written before reading `verify.py`), exit `0`:
  - `SUB_LEMMAS_OK derivations=25` (all 23 directed rules + `Thm 3.11` + absorption `ℕ^{e1} ∪⋆ {e1} ≤ ℕ^{e1}`, `TopExc`, `HasBareVar`, `Strip_ε` commutation).
  - `LEMMA5_2_IFF_CEX_CONFIRMED (⇐ holds unconditionally, ⇔ fails on T=N->a, W=N->N, k=2)`.
  - Constructive subject-reduction derivations verified for `try (S (raise e1))`, `try (raise e2)`, `(λx. try x with e1 ↦ 0)(raise e1)`, `rec 0 (λn.λr.n) (S (raise e1))`, and `thm311` + `ex-lcor`.
  - `ALL_CLEANROOM_CHECKS_PASSED`.
- **Finder's [verify.py](../verify.py):**
  - AST audit: `lines=1507 imports=['dataclasses', 'typing'] floats=0 divs=0 fdivs=0`.
  - `.venv/bin/python -B -W error -u targets/lebresne-0907.2059-fx-subj-red/verify.py` exit `0`:
    `OK: sub_rules_checked=35 strip_checks=210 absorb_checks=69 sr_pairs=21 inv_checks=121`.
  - Confirmed `verify.py:604` explicitly marks `ex-lcor-corrupt-thm311`, matching `PROOF.md:20`.

## 4. Gate 2 & Technical Residuals
- Gate 2 (`@watch-3`): re-check DataCite (timed out during scout-3's pre-check), S2/OA (after `04:40Z`), and the 2 Rahli–Bickford citers (`10.1145/2854065.2854077`, `10.1017/s0960129517000172`) plus any other `Fχ` / call-by-name exception papers for prior proofs of second-order `Fχ` subject reduction.
- Gate 3 / audit note: keep the `Theorem 3.11` vs. printed Figure 4 `list` rules disclosure explicit (and verify `Lemma 5.17` numbering in `model.tex` when doing final polish).
