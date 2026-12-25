# Gate 1 Independent Verification — `abdulla-1410.4448-limit-sure-memoryless`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking clarity notes)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/abdulla-1410.4448-limit-sure-memoryless/` contains `TARGET.md` (48 lines), `PROOF.md` (106 lines), and `verify.py` (438 lines). No `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Only unrelated `abdulla-0706.2585-plcs-transcendental` in `targets/`/`INDEX.md`.
- **OA PDF downloaded & verified (`scratch/abdulla14/paper.pdf`):** `arXiv:1410.4448v2` / `LMCS` **10**(4:21):1–21 (21 pp., 228,453 B, `doi:10.2168/lmcs-10(4:21)2014`, `CC-BY-ND 2.0`).
- **Verbatim open question checked (Section 6, p. 20):**
  > *"Notice that Player 1 wins not only w.p.p., but even limit-sure in this example. In other words, for every $\varepsilon > 0$ there is an infinite-memory strategy s.t. the parity objective is satisfied with probability $\ge \varepsilon$. We don't know whether there are examples where a similar phenomenon can be reproduced under finite-memory/memoryless strategies."*
  - Confirming the harmless p. 20 typo `≥ ε` for `≥ 1 - ε`; the proof achieves `≥ 1 - ε` for every `ε > 0`.
- **Definitions & Figure 3 verified:**
  - `Figure 3(B)` (p. 19) visually inspected at `high` resolution: states `0, 1, 2` (all Player 1, colors `0, 1, 2`), transitions `0 --c!1--> 0`, `0 --nop--> 1`, `1 --c?1--> 0`, `1 --nop--> 2`, `2 --nop--> 0` — matches `PROOF.md:62` verbatim.
  - §2 (pp. 4–6): exact memoryless strategy (`f_1: Π S_1 ⇀ S` depending only on current configuration), finite-memory strategy (`strat_M(s_0…s_n) = τ(s_n, μ(s_0…s_{n-1}, m_0))` — memory update `μ(u_1, ν_1)` depends only on source state and memory, NOT on destination!), induced transition system `T`, finite attractor property (`Lemma 5.2`, p. 13).
  - §5.3 (p. 16): exact definition of memoryless regular SG-LCS strategies (finite list of guarded rules with disjoint regular guards per state; `c?1` guards start with `1`).
  - `TARGET.md` Scope Note honestly discloses that `σ_k, σ_k^*` are memoryless *regular* SG-LCS strategies (not channel-oblivious/blind control-state-only strategies).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (Almost-sure pump to threshold `k`):** Valid. Starting from `0 ≤ m < k`, zero losses on up to `k` consecutive steps hit `{m' ≥ k}` with probability `≥ (1 - λ)^{k^2} = δ_k > 0` uniformly in `m` and history. Avoiding `{m' ≥ k}` for `Nk` steps has probability `≤ (1 - δ_k)^N → 0`. Each step increases channel length by at most `+1`, so starting from `m_0 ≤ k` the first hit occurs at exact length `k`.
- **Theorem 1 (3-state, 2-color `G`):**
  - `σ_k` has 5 disjoint regular guarded rules covering `1^*`, with `1^+` on `c?1` (`|M| = 1`, memoryless regular).
  - From `(p, 1^{m_0}, 1)` (`M = max(m_0, k)`): hits `(p, 1^M, 1)` a.s., jumps to `(q, 1^M, 0)`, hits `(q, ε, 1)` (stuck at color `0`, losing) with exact prob `λ^M`, or `(q, 1^j, 1)` (`j ≥ 1`, enters absorbing `w` of color `1`, winning) with exact prob `1 - λ^M ≥ 1 - λ^k → 1`.
  - Part (2) (all `f_1 ∈ F^1_{all}(G)`): for any total extension `g_1`, if `P(leave p) = 0`, wins w.p. `0`. Otherwise some disjoint `E_{t,m}` (first entry to `(q, 1^m, 0)` at odd step `t ≥ 1`) has `P(E_{t,m}) > 0`; random step hits `(q, ε, 1)` w.p. `λ^m > 0`, where the sole enabled transition is `q --nop--> q` (color `0` forever). Thus `P(¬1-Parity) ≥ P(E_{t,m}) λ^m > 0`.
- **Theorem 2 (6-state, 3-color `G^*`):**
  - Part (1): `σ_k^*` extends `σ_k` with `(q, {ε}, nop → b_0)` and deterministic `b_0 → b_1 → b_2 → b_0` on empty channel (color `2` i.o., losing w.p. `1`), keeping exact win probability `1 - λ^M ≥ 1 - λ^k → 1`.
  - Part (2) (all `f_1 ∈ F^1_{finite}(G^*)`, even non-regular channel inspection): if `P(leave p) > 0`, reaches `((b_0, ε, 1), ν''')` with some `p_0 > 0`. Inside closed `T_{3b}`, `A_{3b} × M` is a finite attractor, so a.s. enters a BSCC `B` with finite nonempty `F = B ∩ (A_{3b} × M)`. If `B` has no `b_1`, max color `∈ {0, 2}` (losing). If `B` has `((b_1, 1^r, 1), η)`, strong connectivity gives a predecessor `((b_1, 1^{r'}, 0), η_0) ∈ B` (`r' ≥ r`, `η = μ((b_1, 1^{r'}, 0), η_0)`); because `μ` depends only on the source pair, `((b_1, ε, 1), η) ∈ B`, forcing `v_2 = ((b_2, ε, 0), μ((b_1, ε, 1), η)) ∈ B` (color `2`). Finite nonempty `F` yields uniform `L_* = max L_u ≥ 1` and `p_* = min p_u > 0`, so `v_2` is visited i.o. a.s. on `B`, hence `P(1-Parity) ≤ 1 - p_0 < 1`.
  - Part (3): `f_1^∞` pumps to `|c| ≥ i` on the `i`-th entry to `b_0` (hits a.s. by Lemma 1), visits `b_1` (color `1`) every round, and visits `b_2` (color `2`) w.p. `λ^m ≤ λ^i`. Since `∑_{i=1}^∞ λ^i = λ/(1 - λ) < ∞`, first Borel–Cantelli gives `P(b_2 i.o.) = 0`, so `P(1-Parity) = 1`.

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_abdulla14.py`):**
  - Written before reading `verify.py` (`fractions.Fraction`, `math`). Verifies exact Gaussian-elimination hitting probability `= 1` for Lemma 1 (`k = 1..5`), exact `k`-step absorption lower bound `≥ (1 - λ)^{k^2}`, exact Theorem 1 winning probability `1 - λ^{max(m_0, k)}` (`λ ∈ {1/2, 1/3, 2/5}, m_0 ∈ 0..3, k ∈ 1..5`), Theorem 2(1) limit-sure threshold for `ε = 1/100`, Theorem 2(2) BSCC `v_2`-reachability (incl. non-regular even-length parity memory rule on `G_{3b}`), and Borel–Cantelli tail bound.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_abdulla14.py`, **exit `0`**):
    ```
    CLEAN_ROOM_ABDULLA14_ALL_OK
    ```
- **Finder's `verify.py` audit:**
  - Read all 438 lines; pure exact integer/bitmask arithmetic with binary long division.
  - AST audit: `IMPORTS: ['ast', 'builtins', 'collections']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/abdulla-1410.4448-limit-sure-memoryless/verify.py`, **exit `0`**):
    ```
    REGULAR_GUARDS_OK k=1..7
    EXACT_PROBS_AND_LEMMA1_OK cases=75
    PARITY_SETS_OK caps=1,2,4,6
    G3B_BSCC_OK configs=5 total_bsccs=5
    AST_CLEAN_OK
    ALL_CHECKS_PASSED
    ```

## 4. Minor Non-Blocking Notes & Gate 2/3 Residual

- **Minor notes:** (1) In `Theorem 2(2)` (`PROOF.md:83`), `v_2` leads to `b_0`, so `F` contains an element `≠ v_2` and `L_* ≥ 1` automatically (ensuring `τ_1 < τ_2 < …`). (2) In `§5` (`PROOF.md:106`), if `f_1(p, 1^m, 1) = c!1` for `m > k` and `m_0 = 0`, returning via `c?1` always lands at `≤ k - 1`, so `k` acts as a ceiling on every attempt (and similarly the smallest `k' ≥ m_0` if `m_0 > k`).
- **Residual for Gate 2 / Gate 3:** Double-check `S2` and `Crossref` (both hit `429` during scouting) plus `OpenAlex W2951126084`/`W2136866815`, `CSL 2024`, and `2025 Decisiveness for Countable MDPs` confirming no prior SG-LCS memoryless limit-sure-without-a.s. construction.
