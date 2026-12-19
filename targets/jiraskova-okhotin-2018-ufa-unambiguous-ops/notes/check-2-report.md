# Independent Verification Report (`check-2`) — `jiraskova-okhotin-2018-ufa-unambiguous-ops`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-12T23:04Z` (Pass 2)
- **Verdict:** **PASS** (Pass-1 L63 & L87 fixes verified directly in `PROOF.md`; exact verbatim match to `hal-01905641v1`; zero-float verification green across all checks, 0 blocking defects)

## 1. Verbatim Statement Fidelity Check

Primary source inspected directly: `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (`hal-01905641v1`, 26 Oct 2018):
- **NFA/UFA model (L140–143):** `A = (Σ, Q, Q_0, δ, F)` with `Q_0 ⊆ Q`, `δ : Q × Σ → 2^Q`, ε-free, possibly incomplete — exact match to `TARGET.md` L34 & `PROOF.md` L5.
- **Table 1 (L640–709):** UFA upper bounds `≤ m + n` (disjoint union), `≤ m + n` (unambiguous concat), `≤ n + 1` (unambiguous star) — exact match to `TARGET.md` L29–32 & `PROOF.md` L6–8.
- **Section 6 (L717–721):** *"however, it remains to establish matching lower bounds."* — exact word-for-word match to `TARGET.md` L27.
- Note: `hal2018.txt` allows multiple initial states (`Q_0 ⊆ Q`) and incomplete transitions; all 4 witness languages are even trim single-initial-state incomplete DFAs, and all 3 resulting UFAs are trim. (Adding a note that `Q_0 ⊆ Q` is used for the disjoint-union upper bound is good; complete-DFA input witnesses are a separate/stronger question, not asked by `hal-01905641v1`.)

## 2. Independent Zero-Float Verification

Script: `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `Fraction` / integer arithmetic only.

- **Pass-1 issues — RESOLVED (verified in `PROOF.md` L63 & L87):**
  - `PROOF.md` L63 previously set `Q_0 := Q_{0,A} ∪ Q_{0,B}` when `ε ∈ K` (ambiguous: `runs(ε) = 2, runs("b") = 2` on `(K_1, L_1)`). Now fixed to `Q_0 := Q_{0,A}` always, with `F := F_A ∪ F_B` if `ε ∈ L` else `F_B`, and jump transitions `(q, σ, q')` for `q ∈ F_A, σ ∈ Σ, q' ∈ δ_B(Q_{0,B}, σ)`. Verified exact across all 4 `(ε ∈ K, ε ∈ L)` combinations up to length 8!
  - `PROOF.md` L87 now accurately notes that for `n = 1` and nonempty `S`, `S^*` is not unambiguously starred (leaving only `∅, {ε}`, both with `L^* = {ε}` and `usc = 1 < 2`). Verified over all 16 1-state binary NFAs (13 valid configs).
- **All lower bounds & Hankel proofs — 100% PASS:**
  - **Disjoint union (`80` pairs, `m, n = 1..9`, `max(m,n) ≥ 2`):** `A, B, U` trim, `A, B` incomplete DFAs, `|U| = m + n`, exact run count matches `K_m ⊔ L_n` (len≤8 for `m, n ≤ 4`), exact block matrix `[I_m, *; 0, I_n]`, `det = 1`, `rank_ℚ = m + n`. `m = n = 1` exception verified over all 16 1-state binary NFAs (every nonempty language contains `ε`).
  - **Unambiguous concatenation (`81` pairs, `m, n = 1..9`):** `A, B, C` (with fixed `Q_0 = Q_{0,A}`) trim, `A, B` incomplete DFAs, `|C| = m + n`, exact factorization count `≤ 1` and matches `C` (len≤8 for `m, n ≤ 4`), exact block matrix `[I_m, *; 0, I_n]`, `det = 1`, `rank_ℚ = m + n`.
  - **Unambiguous Kleene star (`n = 2..12`):** `A_n, S` trim, `A_n` incomplete DFA, `|S| = n + 1`, exact base language `a(b^{n-1}a)^*` and star factorization count `≤ 1` matching `S` (len≤8 for `n ≤ 6`), `L_n` Hankel = `I_n`, `L_n^*` Hankel rows match `PROOF.md` L103–106 with `|det| = 1`, `rank_ℚ = n + 1`.
