# Gate 1 Independent Verification — `waldmann-rta2010.357-poly-srs-no-poly-matrix`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (1 tiny off-by-1 intermediate-prose typo in `COUNTEREXAMPLE.md:62,66`, non-blocking)
- **Target:** `targets/waldmann-rta2010.357-poly-srs-no-poly-matrix/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `scratch/RTA.2010.357.pdf` (16 pp., VoR PDF fetched from Dagstuhl), Johannes Waldmann, *Polynomially Bounded Matrix Interpretations*, *RTA 2010*, *LIPIcs* **6**:357–372, `doi:10.4230/LIPIcs.RTA.2010.357`, p. 16 `Creative Commons Attribution Non-Commercial No Derivative Works 3.0 License` (`CC-BY-NC-ND 3.0`).

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `waldmann` / `RTA.2010.357` / `poly-matrix` target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `RTA.2010.357.pdf`: §10 p. 370 (PDF p. 14) open question quote, §2 pp. 358–360 monotone matrix interpretation definitions (`(M_i)_{1,1} ≥ 1`, `[l] > [r]`, weighted automaton `μ(c)`), and Prop. 6.2 (p. 364) all match `TARGET.md` and `COUNTEREXAMPLE.md`. Explicit non-claims for match-bounded SRSs, `z001`, `z086`, and `ℚ`-weighted automata are cleanly stated.

## 2. Independent Hand Audit of `COUNTEREXAMPLE.md`
- **§2 Construction (`S^*`):** 10 symbols, 15 rules, pairwise distinct LHSs, single marker per rule, exact `a`-count and delimiter preservation.
- **§3 Lemma 1:** Round `k` (`0 ≤ k ≤ m-1`) takes `2(n+k)+3` steps; final round `k = m` takes `2(n+m)+3` steps (see nit on `L62,L66`); total `(m+1)(2n+m+3)` steps and chained total `n(n+1)(8n+7)/6` are exact.
- **§4 Theorem 2 (`dc_{S^*}(N) ≤ 95 N^3`):** Chunk decomposition across `X, Y`, invariants 1–4 (`S ≤ A_0 + 1 ≤ L + 1`, incl. `a`s after `b`s in `z`, `K ≥ 2`, `d_L = ε`, `d_R = ε`), epoch `b`-count monotonicity (rules 13–14 emit `b` strictly right of `M`), groups (a)–(e), and sum `18L^3 + 57L^2 + 17L + 3 ≤ 95L^3` are all completely airtight.
- **§5 Lemma 3 & Theorem 4:** Trim state set `Q_trim` (and `v_⊥` / transpose variants), identity `(⋆)`, Claim that every nontrivial SCC is a simple directed cycle of edge weight `1` (both edge weight `≥ 2` and outdegree `≥ 2` via `t = t_1 t_2` yield `≥ 2^k` exponential growth), weight-preserving injection `φ` with unique recovery of `t^*` (incl. `t^* = m`), `p = lcm{|C|}`, and contradiction at `n = m + p + 1` are all completely airtight.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_waldmann10.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `INVARIANTS_OK`
  - `LEMMA1_OK pairs=36`
  - `THM2_BOUNDS_OK checked=2336 max_by_len={1: 3, 2: 13, 3: 44}`
  - `LEMMA3_PUMPING_OK m=7 p=6`
  - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/waldmann-rta2010.357-poly-srs-no-poly-matrix/verify.py`, read in full, 407 lines):
  - AST audit: `lines=407 imports=['ast', 'itertools', 'math', 'pathlib', 'random'] floats=[] float_calls=[380] divs=[] fdivs=0` (line 380 is the string comparison inside `audit_ast()` itself — zero actual float calls or literals)
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `PASS key_deriv_pairs=55 max_n=10 exhaustive_words=11110 max_by_len={1: 0, 2: 2, 3: 4, 4: 13} adv=24 XRaaaaabbaaaY=338 rand_chunks=2000 rand_max_steps=88 multi_words=300 pumping_m=10 pumping_p=6 pumping_lhs=118654 pumping_rhs=573293 ast=clean`

## 4. Non-Blocking Nits
1. `COUNTEREXAMPLE.md:62`: `(in n + m + 1 steps)` → `(in n + m steps)` (`m + 1 + (n - m - 1) + m = n + m`).
2. `COUNTEREXAMPLE.md:66`: `(n + m + 1) + 1 + (n + m + 1) + 1 = 2(n + m) + 3` → `(n + m) + 1 + (n + m + 1) + 1 = 2(n + m) + 3` (final expression `2(n+m)+3` and all downstream formulas are exact).
3. `verify.py:374-381`: `audit_ast()` checks `float` only (not `complex`), though external AST audit verified both clean.

## 5. Gate 2 Residual (`watch-1`)
- Paywalled citer `10.1007/s10817-021-09603-1` (Lucas 2021, *JAR*) and `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z` flagged for Gate 2 / Gate 3.
