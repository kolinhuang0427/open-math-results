# Independent Verification Report (`check-2`) — `buss-johannsen-2017-prop10-s-linear`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or `notes/probe_s_lrpd.py`)
- **UTC:** `2026-12-13T01:14Z`
- **Verdict:** **PASS** (100% airtight Lean-4-ready proof; exact verbatim match to `linres.pdf` Prop. 10 & Def. 9; zero-float independent compilation + strict s-linear checking green across all cases; 0 blocking defects, 2 tiny optional clarity remarks)

## 1. Verbatim Statement Fidelity Check

Primary source downloaded and inspected directly (`https://mathweb.ucsd.edu/~sbuss/ResearchWeb/LinearResolution/linres.pdf` via `pdftotext`):
- **Definition 9 (`Γ^{*y}`) & Proposition 10 (pp. 6–7):** exact match with `TARGET.md` L19–25 (*"It is open whether Proposition 10 can be improved to give a polynomial size s-linear resolution refutation."*).
- **Strict s-linear backarc check:** every backarc emitted satisfies `Q_{i+1} = Q_i \ {p_t} ⊊ Q_i` (strictly stronger than `Q_{i+1} ⊆ Q_i`).
- **Scope boundary:** transparently notes plain s-linear vs general resolution (equivalently restriction closure of s-linear resolution, Corollary 1) remains open.

## 2. Independent Zero-Float / Zero-`Div` Verification

Script: `targets/buss-johannsen-2017-prop10-s-linear/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/buss-johannsen-2017-prop10-s-linear/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `frozenset` arithmetic only; independently implements Lemmas 1–4 + Theorem 1 and verifies every single emitted step against the strict s-linear definition.

- **Worked example (`PROOF.md` §5):** **PASS**.
- **Genuinely non-regular double-pivot derivation + `Y ≠ ∅` Subcase 2B:** **PASS**.
- **60 random general resolution refutations + 80 random non-empty derivations (51 with `Y ≠ ∅`):** all compiled within `n^3 + 5n^2 + n + 1` (refutations) / `2n^3 + 9n^2 + 4n + 1` (non-empty) and passed strict s-linear verification: **PASS**.
- **Equisatisfiability `Γ ↔ Γ^{*y}` (30 random CNFs):** **PASS**.

## 3. Notes for Blind Auditor (2 Tiny Optional Clarity Remarks)

1. **`PROOF.md` L172 (`Subcase 2A`):** when `C_base ≠ ⊥` and `a_drop ∈ D_t`, `a_drop` lands in `E_t = R \ S_tgt ⊆ D_t \ Y` and is cleanly eliminated by `(ā_drop ∨ y)` — works verbatim.
2. **`PROOF.md` L208 (leaf replay):** since `p_t ∉ Y` (Lemma 2(3)), `C_{f_t} ∩ Y ⊆ C_{f_t} \ {p̄_t} ⊆ M^{(t)}_to` directly (even cleaner than invoking `C_k ∩ Y`).
3. Confirm `Lemma 1` termination (`L88`): `n_0` and `|Γ_0|` never increase, and at every non-terminating pass either `n_0` strictly drops or `n_0` is unchanged and at least one non-witness leaf `D ≠ D_b` is replaced by `D_b ∈ Γ_0` and pruned, strictly dropping `|Γ_0|`.
