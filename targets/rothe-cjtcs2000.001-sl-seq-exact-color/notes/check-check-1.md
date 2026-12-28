# Gate 1 Independent Verification — `rothe-cjtcs2000.001-sl-seq-exact-color`

**Verdict: PASS** (zero blocking defects; 2 tiny non-blocking wording nits noted below)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (48 lines), `PROOF.md` (215 lines), `verify.py` (607 lines), and `notes/novelty-gate2-watch-1.md`; no `CONTESTED.md`.
- Distinct heuristic (`SL-SEQ`, dynamic smallest-last, `r = 1`) from earlier `DD-SEQ` targets (`rothe-cjtcs2000.001-dd-seq-exact-color` and `rothe-cjtcs2000.001-dd-seq-approx-theta2p`); zero duplicate hits in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source: `cj00-01.pdf` (`18` PDF pp., numbered pp. 1–16 + `i–ii` front matter, `doi:10.4086/cjtcs.2000.001`). Verbatim open question (numbered p. 14 / PDF p. 16), `SL-SEQ` definition (p. 4 / PDF p. 6), and Rothe's `D_{u, s}` gadget (Lemma 2, p. 6 / PDF p. 8) verified against the PDF.

## 2. Line-by-Line Proof Audit

- **Section 3.1 (Membership `∈ P^{NP}_{||}`):** Sound. `2n` parallel `NP` queries recover `χ(G)` and `sl(G)`; accept iff `sl(G) = χ(G)`. Empty graph handled.
- **Lemma 1 (Disjoint union for `SL-SEQ`):** Sound (`sl(G_1 ⊔ G_2) = max(sl(G_1), sl(G_2))` via degree-comparing backward deletion merge).
- **Lemma 2 (`K_{A, B}` coloring invariance):** Sound. Under every ordering of `A ∪ B`, `SEQ` colors `A` all `1` and `B` all `2` (or vice versa).
- **Lemma 3 (Wagner's characterization):** Sound (inherited from verified sibling `rothe-cjtcs2000.001-dd-seq-exact-color`, Gate 1 PASS `#1055`).
- **Lemma 4 (Structured chromatic-gap 3-SAT gadget with tautological clause `C_1 = (z_1 ∨ ¬z_1 ∨ z_1)`):** Sound. Simple graph even on repeated literals; `χ(G_φ) = 3 ⇔ φ ∈ SAT` (and `χ ≤ 4`); SAT ordering stays in `{p, p+1, p+2}` across all `(ℓ_1, ℓ_2) ∈ {0, 1}^2` and `(w_1, ℓ_3) ∈ {(0,0),(0,1),(1,0)}`; UNSAT ordering stays in `{p, p+1, p+2, c}` (for any `c ≥ p + 3`) across all `(ℓ_1, ℓ_2) ∈ {0, 1}^2` and `(w_1, ℓ_3) ∈ {0, 1, 3} × {0, 1}` and forces `w_{1,1} ↦ c` on `C_1`.
- **Helper Claim (`D_{u, s}` complete deletion):** Sound (`s > N ≥ deg_out(u) ≥ 1`; alternating pair deletion stays `≤ s` and strictly below `deg(u)` at every step, leaving `u` at degree `≤ N < s`; Phase 5 standalone `D_{p, s_0}` ends at `(1, 1)` where all three vertices have degree `2`). Tiny `r`/`q` swap wording nit noted below.
- **Gadget 1 (`A_0^{good}`):** Sound. Uniform scales `s_4 = C, s_3 = 10C, s_2 = 100C, s_1 = 1000C, s_0 = 10^4 C` (`C = N + 10`, polynomial `O(N^2)` total vertices). Exact `χ(A_0^{good}) = χ(A_0) + 2`; valid 5-phase `SL` deletion order `δ_A`; Phase 2 UNSAT indices trigger reserved colors `c_j = 3d + 2 + (j - s_A)` on `w_{1,1}` sequentially, yielding `sl(A_0^{good}) = χ(A_0) + 2`.
- **Gadget 2 (`B_0^{bad}`):** Sound. `C_6 = K_{3,3} - M` with `H_1, H_2, H_3` at scales `r_3 = 10^4 C, r_2 = 10^8 C, r_1 = 10^{12} C`.
  - Exact `χ(B_0^{bad}) = χ(B_0) + 2` (coloring `a_p → 1, b_p → 2, L_p → 3, R_p → 1`, core `{3..χ(B_0)+2}`, `D_{u, s_g} → {1, 2, 3} \ {c(u)}`).
  - Lower bound `sl(B_0^{bad}) ≥ χ(B_0) + 3`: strict scale separation forces deletion order `B_0`, then `H_3 ∪ {a_3, b_3}`, then `H_2 ∪ {a_2, b_2}`, then `H_1 ∪ {a_1, b_1}`. In reverse, Lemma 2 forces `c(a_1) = c(b_1) = c_1 ∈ {1, 2}`, then `c(a_2), c(b_2) ≠ c_1`, forcing a 3rd color on `V(C_6)` (either `c(a_2) ≠ c(b_2)` or `c(a_3) ∉ {c_1, c_2}`), blocking `≥ 3` colors on the entire core of `B_0`.
  - Upper bound `sl(B_0^{bad}) ≤ χ(B_0) + 3`: verified exact deletion schedule for `H_p ∪ {a_p, b_p}` (`p = 3, 2, 1`, `e_p = p - 1`), coloring `a_1, b_1 → 2`, `a_2, b_2 → 1`, `a_3, b_3 → 3`, and core of `B_0` in `{4..χ(B_0)+3}` identically to `A_0^{good}` shifted by `+1`.
- **Final graph `G = A_0^{good} ⊔ B_0^{bad}`:** By Lemma 1, `sl(G) = χ(G) ⇔ χ(A_0) = χ(B_0) + 1 ⇔ t` is odd `⇔ x ∈ L`.

## 3. Clean-Room Zero-Float Verification

Wrote and ran independent verifier `scratch/check_rothe00_sl.py` **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, 17s):
- `LEMMA2_KAB_OK`: exhaustive all-permutation check on `K_{1,1}, K_{2,2}, K_{3,2}, K_{4,2}`.
- `LEMMA4_OK`: exhaustive SAT & UNSAT Gate 1 / Gate 2 checks across 4 shifted palettes `(p, c) ∈ {(1,4), (3,6), (6,9), (9,15)}`.
- `HELPER_DUS_AND_HP_OK`: exact `(r, q)` / `(r, l)` min-degree tracks for `D_{u, s}` (`s = 2..10, deg_out = 1..5`) and `H_p` (`p = 1..3, r_p = 5..12`).
- `END_TO_END_D2_OK t=0..4`: full explicit graph construction (ALL `D_{u, s_g}`, `D_{p, s_0}`, `D_{q, s_0}`, `H_1, H_2, H_3` attached simultaneously!) with bucket-queue global min-degree `SL` validation at every single vertex deletion step and exact `SEQ` coloring count confirming `sl(A_0^{good}) = χ(A_0) + 2`, `sl(B_0^{bad}) = χ(B_0) + 3`, and `sl(G) = χ(G) ⇔ t` odd.
- `CLEANROOM_ROTHE00_SL_ALL_OK`.

## 4. Audit of Finder's `verify.py`

- AST check: `lines=607`, `imports=['ast', 'itertools', 'pathlib']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
- Executed `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-exact-color/verify.py` (exit `0`):
  `AST_CLEAN_OK`, `LEMMA1_DISJOINT_UNION_OK`, `LEMMA2_KAB_INVARIANCE_OK K42=720 K32=120`, `LEMMA4_CLAUSE_GADGET_OK`, `HELPER_D_US_AND_HP_SCHEDULES_OK`, `EXPLICIT_SL_PROXIES_OK A=4 B=5`, `END_TO_END_WAGNER_D2_OK t=0..4`, `ALL_CHECKS_PASSED`.
- Read in full (lines 1–607); matches `PROOF.md`.

## 5. Non-Blocking Nits

1. **`PROOF.md:91,94` (`r`/`q` swap wording in Helper Claim):** Deleting an odd vertex first from `(q, q)` leaves `(r, q) = (q - 1, q)` (i.e., `q = r + 1`, not `r = q + 1`), where `deg(d_even) = r + 1 = q < s` and `deg(u) ≥ 2r + 2 > r + 1`. (Both `verify.py` and `check_rothe00_sl.py` verify the exact trace.)
2. **`PROOF.md:112`:** Writes `2s + 2, 2s + 4, ..., 2d` instead of `2s_A + 2, 2s_A + 4, ..., 2d` (equal in both parity cases `t = 2s` and `t = 2s + 1`).

## 6. Residuals

- Gate 2 (`watch-1`, `#1129`) **PASS**; Gate 3 residuals carried from `notes/novelty-gate2-watch-1.md` (`OCv2=1/1` GRRW'10 Ch. 7 paywalled book, `CR=200` blank title, `S2 404/429`, `OA` `$0` until `2026-12-25T04:40Z`).
