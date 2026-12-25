# Gate 1 Independent Verification — `pistore-vardi-jair1909-aeltl-2exptime`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 3 minor prose/edge-case nits and 1 `verify.py` AST/comment remark disclosed below)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (63L), `PROOF.md` (313L), `verify.py` (1402L), `notes/novelty-scout-1.md` (25L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `outcome: proved`, `owner: scout-1`, top-level `source`, `vor_url`, `vor_pdf_url`, `license` present. Local dedup grep clean (`0` collisions). Relative link `TARGET.md:56` -> `notes/novelty-scout-1.md` is harmless.
- **Primary VoR PDF verified:** Downloaded `https://www.jair.org/index.php/jair/article/download/10512/25181` (`HTTP 200`, `315,374` B, SHA-256 `241b188fb4a7ed7b2faf27fec65393c4706961cfb2bf92cde98a4fe4d530da2c`, 32 pages = journal pp. 101–132). Visually inspected `page_image` + `page_text` for PDF pp. 1, 18, 26–27 (and `page_text` for pp. 12–25):
  - **p. 101 (PDF p. 1):** *The Planning Spectrum — One, Two, Three, Infinity*, Marco Pistore & Moshe Y. Vardi, *JAIR* 30 (2007) 101–132, `Submitted 10/05; published 9/07`, `©2007 AI Access Foundation. All rights reserved.` Exact match.
  - **p. 118 (PDF p. 18):** Theorem 9 & Eq. (2) match the eight canonical quantifiers and implication diagram exactly (`A ⪯ AEA ⪯ (AE)^ω ⪯ AE ⪯ EAE ⪯ E`, `A ⪯ AEA ⪯ EA ⪯ (EA)^ω ⪯ EAE ⪯ E`).
  - **p. 125 (PDF p. 25):** Definition 23 (instrumented tree automaton) feeds the `Σ`-component of `(σ, a)` into `δ(q, σ, d)`, matching `PROOF.md:27`.
  - **p. 126 (PDF p. 26):** Lemma 19 (`2^{2^{O(|ϕ|)}}` for fixed domain `D`) and Theorem 20 (turn-based domain `D = ({init} ∪ (Σ × {p, e}), init, Σ ∪ {e}, R)`) match `TARGET.md` and `PROOF.md` verbatim.
  - **p. 127 (PDF p. 27):** Verbatim conjecture matches `TARGET.md:29`: *"We conjecture that, for all the canonical path quantifiers `α` except `E`, the doubly exponential bound of Theorem 20 is tight."* (`E.ϕ` is `PSPACE`-complete; model checking `(AE)^ω.ϕ` and `(EA)^ω.ϕ` is a separate open problem, properly excluded in `## Scope and Non-Claims`.)

## 2. Independent Line-by-Line Proof Audit

- **§1 (Preliminaries & co-safety witness induction):** Verified `φ_1 R φ_2 = ¬(¬φ_1 U ¬φ_2)`, `G α = ⊥ R α`, NNF negation bijection, and structural induction for finite witness prefix `w[0, m]` (length `m + 1`). Sound.
- **§2 (Lemma 1, Safety Collapse):** Verified `AE.ψ ⇒ A.ψ` and `EAE.ψ ⇒ EA.ψ` for any safety language `L(ψ)`, combining with Theorem 9 Eq. (2) to collapse `{A, AEA, (AE)^ω, AE}` and `{EA, (EA)^ω, EAE}` on every tree `τ`. Also verified the parenthetical direct `Definition 16` argument for `(AE)^ω` and `(EA)^ω`. Sound.
- **§3 (Lemma 2 & Theorem 1, Reset Reduction):**
  - Verified `b_r(θ)` stays in `coSafety-LTL`, agrees exactly with `θ` on `r`-free suffixes (Lemma 2(2)), and enforces a strict witness before the first `r` (Lemma 2(3), including `R > i`, `X` advancing to `i + 1` with unchanged `R`, and `U` keeping `j < R`).
  - Verified `ψ = ¬b_r(θ) ∧ G(r → X ¬b_r(θ))` is in `Safety-LTL` of size `O(|φ|)` (`⊥ R (¬r ∨ X ¬b_r(θ))`).
  - Verified **Forward** (`(D, A.φ) ⇒ (D', A.ψ)`): `π'(h) = e` at `reset` and `π(suf(h))` otherwise is a valid plan on `D'`, and every segment between `0` / `reset` and the next `reset` (or `∞`) extends to a path in `τ_π` avoiding `θ`, so `¬b_r(θ)` holds at every `i = 0` or `σ_{i-1} = reset`. Sound.
  - Verified **Backward** (`(D', EA.ψ) ⇒ (D, A.φ)`): extending the winning prefix `u` by at most `2` steps reaches `u_r` ending at `reset`; `u_r · init` is in `τ_{π'}`; restricting to `r`-free suffixes defines a valid plan `π` on `D`; every infinite path `w` of `τ_π` yields `u_r · w ⊨ ψ`, giving `w, 0 ⊭ b_r(θ)` and hence `w ⊨ φ`. Sound.
- **§4 (Self-contained `AEXPSPACE` → `Safety-LTL` on fixed 6-state `D'_bin`):**
  - **§4.1:** Verified all 6 `(p_0, p_1, p_2)` vectors are distinct and `is_p := ¬p_0 ∧ p_2`, `is_e := p_0 ∧ ¬p_2`, `bit := p_1`, `r := p_0 ∧ ¬p_1 ∧ p_2` classify all 6 states uniquely (`init` = none, `(b, p)` = `is_p`, `(b, e)` = `is_e`, `reset` = `r`). Odd steps `2t+1` are `P`-states (`is_e`), even steps `2t+2` are `E`-states (`is_p`).
  - **§4.2:** Verified `k = max(p(n), ⌈log_2 max(n, 2)⌉) ≥ 1`, `m = 2^k ≥ max(n, 2)`, `q_0 ∈ Q_∃ ∪ Q_∀`, `V`, `step(τ)` (including halting self-loop, boundary clamping at `L = ⊥` and `R = ⊥`, head-entry non-overlap for ≤ 1 head), and `H` (`τ_2.c_0 = 0`, `τ_2.C = step(τ_1)`). Sound.
  - **§4.3:** Verified `M_pay = 2 + k + B_t`, `F = 10 + 4 M_pay`, frame start `s_f = 1 + fF`, `P`-offset `s` at `s_f + 2s`, `bit_E(q)` at `s_f + 11 + 4(2 + k + q)` (strictly after `p_d` at `s_f + 14` and strictly before `s_{f+1}`), and the No-False-Start property for `01110 · {01, 10}^{M_pay} · 01110`. Sound.
  - **§4.4:** Verified `bad_c_inc` truth table, `p_err` induction, `goal`, `end_here`, `first_end(α)` uniqueness, `two_resets` (`r_1 < r_2` in `[j+1, k]` with `c = 0`, `f_1 = r_1 - 1, f_2 = r_2 - 1 ∈ [j, k-1]`), `c_diff`, `h_match`, `horiz_ok`, `e_init_ok`, `vert_ok`, `e_wins`, and polynomial size bound.
  - **§4.5:** Verified both **Forward** (Saboteur's causal `mark` at `f` observes frame `f - 1`, minimal failing index `i ∈ [m, g]` forces unique `first_end` landing `k = i` from `j = i - m < g`, ruling out all 4 disjuncts of `horiz_ok`; `goal` enforces `c_0 = 0` so `i_0 ≥ 1`, giving complete valid column `i_0 - 1 < g` and `H` forcing `C_{i_0}[j_0] ∈ {q_acc} × Γ`) and **Backward** (causal simulation feeds `E` dummy bits until `P` fixes `d_i`, then emits tiles; `q_acc` self-loop produces infinite `w` violating `p_err` and satisfying `e_wins` via `end_here` / `c_diff` / `two_resets` for `k - j ≥ 2m` / `h_match` for `k - j = m`). Sound.
  - **Note on Artale et al. (`arXiv:2211.14913v2`):** Section 4 is completely self-contained and does not depend on the erratum's Saboteur-tiling encoding.

## 3. Minor Nits & Remarks (Non-Blocking)

1. **`PROOF.md:237` (`n = 0` edge case in `e_col0_ok`):** Literally writes `(c = 0 → C = (q_0, x'_0)) ∧ ⋀_{v=1}^{n-1} (c = v → C = x_v) ∧ (c ≥ n → C = ⊔)`. When `n = 0`, `c ≥ 0` fires at `c = 0` and contradicts `C = (q_0, ⊔)`. Trivially fixed by writing `(c ≥ max(n, 1) → C = ⊔)` (or assuming `n ≥ 1`, since `n = 0` can be hard-coded in a `2EXPTIME`-hardness reduction). `verify.py:1244` tests `n_in = 1`.
2. **`PROOF.md:107,114` (`|b_r(θ)| ≤ 4|θ| + 1` size convention):** Holds strictly when NNF literals (`⊤, ⊥, q, ¬q, ¬r`) have size `1` (in fact `|b_r(θ)| ≤ 4|θ| - 1`, matching `fsize` at `verify.py:155,303`). If unary `¬` is counted as a separate AST node, `|b_r(q U q)| = 15 > 4·3 + 1 = 13` (still linear, `≤ 6|θ|`; the outer `¬r ∧` in `b_r(θ_1 U θ_2)` is semantically redundant since `b_r(θ_i)` already enforces `¬r`). Similarly, in §4.1 `r := p_0 ∧ ¬p_1 ∧ p_2` is a constant-size 3-prop Boolean formula rather than a fresh atom; Lemma 2(2)–(3) and linearity `|ψ_{M,x}| = O(|θ_{M,x}|)` still hold identically.
3. **Minor wording/canonicalization notes:** `PROOF.md:142` says "the shifted word `w'` (which agrees with `w[i..]` on `[0, R - i)`)" — formally apply Lemma 2(3) to `w[0..i-1] · w'` at `i`. In `PROOF.md:273` (backward proof), if `δ_0(q, a) = δ_1(q, a)` for some `Q_∃` transition, canonicalize `e_{i'} := 0` (or parameterize `z` by move histories `(b_0, ..., b_{i-1})`). In `PROOF.md:264–265`, the `m ≥ 2` parenthetical holds even more directly since every frame in column `i_0 - 1` has `(i_0 - 1)m + j < i_0 m ≤ g`.
4. **`verify.py` remarks (disclose at G5):**
   - Strict external AST audit hits: `('Import', 24, ['ast'])`, `('Import', 25, ['itertools'])`, `('Import', 26, ['pathlib'])`, `('BinOp', 1053, 'Mod')` (pure-integer `(a + 1) % m`). Zero floats, zero `Div`/`FloorDiv`/`Pow`/`divmod`.
   - `verify.py:1079` docstring mentions a second machine where Constructor wins that is not separately constructed (both outcomes are exercised on the first machine via `valid_accept` and `saboteur_reject`), and `verify.py:1084–1143` uses a compact 16-tile subset of `T` as explicitly noted at L1082–1083.

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_pistore07.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  LEMMA2_OK formulas=60 eq_checks=2700 witness_checks=28416
  LEMMA1_COLLAPSE_AND_SEPARATIONS_OK graphs=343
  DBIN_ENCODING_OK states=6
  RESET_REDUCTION_GAMES_OK cases=10 e_sep=True
  FRAMING_AND_COUNTER_OK mpay=1..4 k=1..4
  TOY_ATM_THETA_OK cases=7 (incl_reset) n0_typo_confirmed=True
  ALL_CLEAN_ROOM_CHECKS_OK
  ```
- **Finder's `verify.py` (read in full, L1–1402), executed with `.venv/bin/python -B -W error -u targets/pistore-vardi-jair1909-aeltl-2exptime/verify.py`:** exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  BR_LEMMA=PASS formulas=19 prop1_checks=9728 prop2_checks=22592
  SAFETY_COLLAPSE=PASS graphs_checked=2094 sep_A_lt_EA_lt_E=PASS
  ENCODING_6STATE=PASS
  RESET_REDUCTION_GAMES=PASS instances=10 quants=7 e_separations=3
  NO_FALSE_START=PASS payloads_checked=510
  COUNTER_FORMULAS=PASS k_values=[1,2,3]
  ATM_ENCODING_E2E=PASS cases=11 F_len=38 theta_size=274667 psi_size=1570468
  ALL_CHECKS=PASS
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/pistore-vardi-jair1909-aeltl-2exptime/`.

## 5. Gate 2 Routing Note

- `notes/novelty-scout-1.md` only contains cached `OCv2=6` + 10 web searches (no live `CR`/`S2`/`arXiv`/`DC`/`HAL`/`GH`/`LTS`/`Palomar`/`Hexagon`). Gate 2 watcher should scan the 2007–2026 citers of `doi:10.1613/jair.1909` and run the standard repo/preprint checks (do NOT call `OpenAlex` during `429` cooldown), checking especially for any proof covering `AE.φ`, `EA.φ`, `AEA.φ`, `EAE.φ`, `(AE)^ω.φ`, `(EA)^ω.φ` (and Artale et al. `2211.14913v2` / Arteche–Hermo *JLAMP* 2024).
