# Gate 1 Independent Verification — `avni-fsttcs2015.365-mcg-pos-limit`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (Round 2, `#1641` — both Round-1 HOLD defects in `PROOF.md` Lemma 1 & Lemma 2(1) and the stale `2^j ε` phrase verified fixed; 0 blocking defects remain)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/avni-fsttcs2015.365-mcg-pos-limit/` contains `TARGET.md` (50 lines), `PROOF.md` (162 lines), and `verify.py` (410 lines). No `CONTESTED.md`, no `__pycache__/`.
- **OA VoR downloaded & verified (`scratch/avni15/paper.pdf`):** `LIPIcs.FSTTCS.2015.365.pdf` (15 pp., 695,079 B, CC-BY, `doi:10.4230/LIPIcs.FSTTCS.2015.365`).
- **Verbatim open question (§4.1, p. 371):**
  > *"Using a computerized simulation, we obtain that for the game with 17 players, we have $\mathrm{PoS}(G_{17}) > 1.631$. We leave open the problem of calculating the exact value the PoS tends to as the number of players increases."*
- **Game definition checked against p. 372:** `G_2` (`PoS = 4/3`), `G_3` (`PoS = 19/13`), `x_k = k!` integrality (multinomial divisibility `∏ d_s | ∏ d_s! | i! | k!`), the paper's `O_i^k` typo for `O_j^k`, `l = |{j' < i : e_{j,a} ∈ N_{j'}^k}| + 1` matching `S_i` (`j = 1`) and `S_i - S_j` (`j ≥ 2`), and `PoS(G_{17}) = 1.6316...` (p. 373) all match.

## 2. Round-1 Defects — All Resolved in Round 2 (`#1641`)

1. **`PROOF.md` Lemma 1 (Generalized Claim 8, now ll. 40–52) — FIXED:** Explicitly splits loads into `L_{r, <i}(P)` and `L_{r, >i}(P)`, notes `m > i` playing `N_m` uses every `r ∈ R_{<i} ∪ O_i` with multiplicity `c_m`, and proves exact cancellation `c_m (∑_{r ∈ R_{<i}} c_i x_r - ∑_{r' ∈ O_i} x_{r'} l_{r'}) = 0`.
2. **`PROOF.md` Lemma 2(1) (now ll. 61–74) — FIXED:** Explicitly includes `L_{e_{i,1}, >i}(P) ≥ 0`, changes `=` to `≥`, and removes the stale `2^j ε` phrase.

## 3. Verified Components (All Pass)

- **Lemma 2(1) dominance bound (after `≥` fix):** `x_{e_{j,1}} = c_j/S_j ≤ 1`, `L_{e_{j,1}}(P') ≤ S_k`, `∑_{j=2}^{i-1} (2 S_k)^j < (2 S_k)^i / (2 S_k - 1)`, `S_k/(2 S_k - 1) ≤ 2/3 < 1 ≤ S_i` (`S_k ≥ 2`). Empty sum for `i = 2` holds trivially.
- **Lemma 2(2) exact potential & unique SO:** `Φ(P) = ∑_r x_r (L_r^2 + ∑ L_{r,m}^2)/2` matches Theorem 3 (p. 370); `S_2(P[i←N_i]) - S_2(P) = ∑_{r ∈ R_{<i}} x_r c_i (c_i - l(ow(r), i)) < 0` (unaffected by `m > i`); strict minimizer `O_bar` persists for `0 < ε < ε_0(c)`.
- **§3 Recurrence (2)–(4):** Exact.
- **§4 Theorem 1 (`lim PoS(G_k) = 2 - 1/e`):** Every step verified: `a_i ≤ 2^i`, absolute convergence on `{|z| < 1/2}`, `(1 + ln(1-z))(1 + A(z)) = 1 - z`, uniqueness & simplicity of `z_0 = 1 - e^{-1} ∈ (1/2, 3/4)` in `D` (since `Re(1-z) > 0 ⇒ |Im ln(1-z)| < π/2`), residue `-e^{-2}`, Cauchy bound `|r_k| ≤ C (4/3)^k` with `γ = 4/(3β) ∈ (0, 1)`, exact asymptotics (9)–(10), ratio `1 + z_0 = 2 - 1/e`, and Remark 10 sanity check.
- **§5 Theorem 2 (`G_{180}(100, 81)`):** Certified integer floor/ceil interval arithmetic verified independently.
- **Independent clean-room verifier (`scratch/check_avni15.py`, exit `0`):**
  - Exhaustive full-profile check of Lemma 1 (incl. `m > i` playing `N_m`), Lemma 2(1)–(2), and recurrence (2)–(4) on `(1,1)`, `(1,1,1)`, `(1,1,1,1)`, `(2,1,3)`, `(1,2,1,2)`, `(3,2,1,2)`.
  - Unit `G_2 = 4/3`, `G_3 = 19/13`, `G_17` in `(1.6316, 1.6317)`, `G_100` within `10^{-10}` of `2 - 1/e`.
  - Certified bonus `G_180(100, 81)` (`B = 10^{60}`): `[1807967316147, 1807967316148] / 10^{12}`.
  - Output: `CLEAN_ROOM_AVNI15_ALL_OK`.
- **Finder's `verify.py` audit:**
  - Read all 410 lines; AST: `IMPORTS: ['fractions.Fraction', 'itertools', 'math']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: [348, 349, 376, 377]` (exact integer floor/ceil divisions in `certified_interval_geom`).
  - Execution (`.venv/bin/python -B -W error -u targets/avni-fsttcs2015.365-mcg-pos-limit/verify.py`, **exit `0`**):
    ```
    SUITE_1_OK: explicit=10 games (G_2..G_6 + 5 gen), Claim8/9/PNE/OPT/recurrence all exact
    SUITE_2_OK: G_2=4/3, G_3=19/13, 1.6316<G_17<1.6317, strictly increasing k=2..60, |G_60-(2-1/e)|<1e-11
    SUITE_3_OK: (1+ln(1-z))*(1+A(z)) == 1-z mod z^40, series & residue identities exact
    SUITE_4_OK: G_100 in [1632120558828,1632120558829]/1e12, G_100(100,81) in [1804487531954,1804487531955]/1e12, G_180(100,81) in [1807967316147,1807967316148]/1e12 (> 1.807967)
    ALL_CHECKS_PASSED
    ```

## 4. Residual for Gate 2 / Gate 3

- Independently verify no post-2015 paper or thesis (incl. Guy Avni's PhD thesis and `TCS 2017`/`TCS 2019` follow-ups) proved `lim_{k→∞} PoS(G_k) = 2 - 1/e` (or `PoS > 1.807967`).
