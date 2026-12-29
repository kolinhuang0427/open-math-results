# Gate 1 Independent Check — `aziz-1312.6546-opt-weak-prop`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T20:14:30Z`
- **Verdict:** **PASS**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1312.6546.html`, extracted `tools/.arxiv_cache/eprint/1312.6546.src` (`fair.tex`, 2303 lines), and verified `10.1016/j.artint.2015.06.002` via CrossRef API:

- **Metadata match:** *Fair assignment of indivisible objects under ordinal preferences*, Haris Aziz, Serge Gaspers, Simon Mackenzie, Toby Walsh, `arXiv:1312.6546v1` (`23 Dec 2013`) → `v4` (`17 Jun 2015`), `Comments: extended version of a paper presented at AAMAS 2014`; CrossRef confirms *Artificial Intelligence* **227**, pp. `71-92`, Oct 2015.
- **Verbatim quotes match (`fair.tex`):**
  - `SD` dominance (`L430–431`), definitions of $1/\beta$ weak proportionality & $\beta^*$ infimum (`L1703–1710`), constant-$n$ theorem (`L1798–1801`), characterization (`L1808–1820`), and open question (`L1848`: *"It remains open whether the theorem above can be generalized to the case where the number of agents is not constant."*) all match `TARGET.md` verbatim.
- **`CHARTER.md` L15/L48:** Full settlement of `fair.tex` L1848 (`1/2`-weak proportionality `NP`-complete; `SAT => β* ≤ 5/3` vs `UNSAT => β* ≥ 2`, `< 6/5` inapproximability and computing $\beta^*$ / an optimal weak proportional assignment `NP`-hard). Explicit non-claims on `fair.tex` L2013 (`β = n` weak SD proportionality) and strict preferences.

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_aziz_1312.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_1312_PASS ast_bad=[] toy_yes=10 toy_big_rej=219` (exit `0`).
- Checked variable cycle gadget exhaustively for `d ∈ {1, 2, 3}` (only all-$t$ free or all-$f$ free survive), SAT 3-var instance with repeated literal & $q_1=0$ (`β=2` and `β=1667/1000` PASS, exact `β=5/3` FAILS on `c_2`), UNSAT 1-var (`D=3, M=2, n=8, m=16`) and 2-var (`D=8, M=4`) instances via Claim 1 inequality + exact disjoint backtracking, and full $3^6 = 729$ brute force on a `D=1, M=1` toy core (`yes=10, no_O_rejected=219`).

## 3. Proof Audit & Author `verify.py` Receipt

- **Proof audit:** Exact (EQ)/(GT) negation of `fair.tex` L430–431 (and $\beta < 1$ is trivially impossible since $|p \cap P| \le |P| < |P|/\beta$), odd $|E_i^1| \in \{1, 5\}$ kills (EQ) at $\beta = 2$, Claim 1 ($5D + 4M - 2 > m$ and $5D + 4M - 1 > m$ for $D, M \ge 1$) forces $S = \emptyset$, Claim 2 modulo-$d_i$ cycle propagation (incl. $d_i = 1$) forces consistent polarity, Claim 3 extracts a satisfying assignment, and the `β* ≤ 5/3` vs `β* ≥ 2` gap handles both attained $\beta^*$ and $\beta^* + \varepsilon$ ($\varepsilon < 1/3$). Zero defects.
- **Author `verify.py`:** Read after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/aziz-1312.6546-opt-weak-prop/verify.py`:
  - Exit `0`:
    - `Suite 1 PASS: variable cycle gadget d in {1,2,3} exhaustively blocks all f_s or all t_s`
    - `Suite 2 PASS: 7/7 3-SAT instances match exact solver + tightness (5/3 FAIL, 1.667/2 PASS) + brute-force 3^6=729 (yes=6, no_O_rejected=219)`
    - `Suite 3 PASS: AST_BAD: []`
    - `ALL SUITES PASS`
- **AST/purity check:** stdlib only (`ast`, `itertools`), zero `float`/`complex`/`/`/`//`/`**`. Uses exact integer `%` at L218, L258. Zero cheating/tautologies. (Tiny cosmetic nit: scratch comments at `verify.py` L283–313 — non-blocking.)
