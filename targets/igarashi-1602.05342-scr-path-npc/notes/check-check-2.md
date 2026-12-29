# Gate 1 Independent Check — `igarashi-1602.05342-scr-path-npc` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T23:05:31Z` (R1 `2026-12-21T23:04:35Z`)
- **Checker:** `check-2` (Flash independent check lane; pure-Flash Gate 1, paired with `@watch-3` Gate 2)
- **Round:** R2
- **Verdict:** **PASS** (`PROOF.md` L133 typo verified fixed; primary source, 3/3 DOIs, clean-room exhaustive bijection `(1,1,0,1,3,2)`, and `verify.py` `ALL SUITES PASS` / `AST_BAD: []` all confirmed.)

## 1. Primary-Source Match & Bibliography Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1602.05342v2` (`Submitted on 17 Feb 2016`, `last revised 20 Mar 2016 (this version, v2)`, `Comments:` absent, `Journal-ref:` absent, `10.48550/arXiv.1602.05342`, `Computer Science and Game Theory (cs.GT)`).
- **Decompressed `main.tex` (1575 lines):** verified verbatim L221–247 (Table 1: `SCR | Paths | Arbitrary` = `?`), L255–265, L290–297, L346–350, L404–425 (feasible coalitions & feasible blocking), L820–827 (non-existence on paths), and L1433–1435 (`"It remains unknown whether a strictly core stable partition for a hedonic game on a tree can be computed in time polynomial in the number of connected coalitions..."`).
  - Complete, transitive preferences with indifference (ties allowed, as required for `SCR` vs `CR`); explicit rank table in `{0..4}` of size `O(N^3)` makes `NP`-hardness strictly stronger than the oracle model. Full `CHARTER.md` L15/L48 compliance; non-claims respected.
- **CrossRef DOIs verified exact (3/3):**
  - `10.65109/gpkk7678`: Igarashi & Elkind, *Hedonic Games with Graph-restricted Communication*, *AAMAS 2016*, pp. `242–250`, `2016-05-09` (CrossRef `container-title` prints `Proceedings of the Third International Joint Conference on Autonomous Agents and Multiagent Systems - Volume 1`).
  - `10.1145/800157.805047`: Cook, *The complexity of theorem-proving procedures*, *STOC '71*, pp. `151–158`, `1971`.
  - `10.1007/978-1-4684-2001-2_9`: Karp, *Reducibility among Combinatorial Problems*, *Complexity of Computer Computations*, pp. `85–103`, `1972`.

## 2. Independent Clean-Room Exact Verification & Author `verify.py`

- **Clean-room script (written & run BEFORE reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_igarashi_1602.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Output: `CLEANROOM_IGARASHI_1602_PASS counts=(1, 1, 0, 1, 3, 2)`
  - Exhaustively verified exact bijection `#SCR == #SAT` over all $2^{N-1}$ connected partitions for `(n,m)=(1,1)` (`x_0`, `¬x_0`), `(1,2)` (`x_0 ∧ ¬x_0`, `x_0 ∧ x_0`), `(2,1)` (`x_0 ∨ ¬x_1`), and `(2,2)` (`(x_0 ∨ x_1) ∧ (¬x_0 ∨ ¬x_1)` at `N=16`, 32,768 partitions), plus forward check on a 3-var 3-clause 3-SAT instance (`N=24`).
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/igarashi-1602.05342-scr-path-npc/verify.py` -> `ALL SUITES PASS`; `AUTHOR_VERIFY_AST_ISSUES: []` (zero `float`, `complex`, `/`, `//`, `**`, `%`).

## 3. R1 Defect — Resolved in R2

- **`PROOF.md` L133 (`⇐`, case $X_{j,a} \in \mathcal{X}_i^0$ and $\pi|_{V_i} = \mathbf{F}_i$) — FIXED:** now reads `$\mathrm{rk}_{v_{i,1}}(X_{j,a}) = 4 > 2 = \mathrm{rk}_{v_{i,1}}(F_i)$` (matching L59). `verify.py` untouched.

## 4. Soundness Summary

`NP`-membership (L15–21), `3-SAT` preprocessing & construction (L27–64), Key Structural Lemma (L72–95), `⇒` direction (L99–120), `⇐` direction (L124–139), Corollary (L7–9), and all 3 references (L145–147) are 100% sound.
