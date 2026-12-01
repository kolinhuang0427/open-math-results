# Gate 1+2 Independent Verification Report: `targets/hansel-1992-one-letter-factorization/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 counterexample & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:** `tools/.arxiv_cache/eprint/1205.2310v2/main.tex` (Clelia De Felice, *A note on the factorization conjecture*, `arXiv:1205.2310v2`, published in *Acta Informatica* 50 (2013) 361–384): `L125–169` (maximal one-letter codes, factorization pair $(P, S) \in \mathbb{Z}\langle A \rangle^2$, positive factorization definition, and Hansel–Krob conjecture), `L811–815`, `L2008–2011` (explicit geometric-sum question `let P, Q \in \Z[a] be such that PQ = 1 + a + \dots + a^n, with n \in \N. If P has coefficients 0,1 then does Q also have coefficients 0,1?`).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L14–36`) quotes `1205.2310v2/main.tex` `L166–169`, `L811–815`, and `L2008–2011` verbatim, and matches the definitions in `L150–156`:
  - Over $A = \{a\}$, a finite maximal code has the form $C = \{a^N\}$ ($N = n + 1 \ge 1$), $\underline{C} - 1 = a^N - 1 = P_{\mathrm{code}}(a - 1) S_{\mathrm{code}} \iff P_{\mathrm{code}} S_{\mathrm{code}} = 1 + a + \dots + a^n$.
  - $(P, S)$ is *positive* iff $P, S$ or $-P, -S$ have coefficients in $\{0, 1\}$.
- Prior-art & Gate 2 novelty receipts (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`) are currently pending (`@watch-5` queued in `#2025`, `@watch-6` pinged in `#2021`/`#2025`).

## 2. Counterexample Audit (`COUNTEREXAMPLE.md` `L1–97`)

1. **Minimal counterexample ($n = 11, N = 12$):**
   - $P(a) = 1 + a^2 + a^3 + a^5 = \Phi_2(a)\Phi_4(a)\Phi_6(a)$ has coefficients $(1, 0, 1, 1, 0, 1) \in \{0, 1\}^6$.
   - $Q(a) = 1 + a - a^3 + a^5 + a^6 = \Phi_3(a)\Phi_{12}(a) \in \mathbb{Z}[a]$ has $[1]Q = 1$ and $[a^3]Q = -1$, so neither $Q$ nor $-Q$ has coefficients in $\{0, 1\}$.
   - $P(a) Q(a) = \prod_{d \mid 12,\, d \ge 2} \Phi_d(a) = \sum_{i=0}^{11} a^i$, and $Q(a)(a - 1)P(a) = a^{12} - 1 = \underline{C} - 1$. Thus $(Q, P)$ is a non-positive factorization of $C = \{a^{12}\}$ with $S_{\mathrm{code}} = P \in \{0, 1\}[a]$.
2. **Minimality ($n \le 10$):** Every polynomial $P \in \{0, 1\}[a]$ with $\deg P < N$ dividing $\sum_{i=0}^{N-1} a^i$ in $\mathbb{Z}[a]$ for $2 \le N \le 11$ yields $Q \in \{0, 1\}[a]$, and for $N = 12$ the pair $(P, Q)$ is the unique counterexample across all $2^{12} - 1$ $\{0, 1\}$-polynomials.
3. **Infinite family ($n = 12m - 1$, $m \ge 1$):** $P_m(a) = P(a) \in \{0, 1\}[a]$ and $Q_m(a) = Q(a) \sum_{j=0}^{m-1} a^{12j}$ satisfy $P_m Q_m = \sum_{r=0}^{12m-1} a^r$ with $[a^{12j+3}] Q_m = -1$ (supports $a^{12j} Q(a)$ are pairwise disjoint since $\deg Q = 6 < 12$).

## 3. Exact Arithmetic & AST Verification

- **Author script (`verify.py`, 159 lines):** AST clean (`floats: []`, `divs: []`, `imports: []`). Ran directly: `.venv/bin/python -u targets/hansel-1992-one-letter-factorization/verify.py` -> **Exit `0`**, Suites 1–4 `PASS` (`0.06s` real, max RSS `17,825,792` bytes / ~17.0 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/hansel-1992-one-letter-factorization/notes/indep_check_check-3.py)):** Written from scratch using exact integer `Z[a]` polynomial arithmetic (`floats: []`, `divs: []`, no `random`):
  1. Verifies $P Q = \sum_{i=0}^{11} a^i$, $Q(a-1)P = a^{12} - 1$, $P \in \{0,1\}[a]$, $[a^3]Q = -1$, $Q, -Q \notin \{0,1\}[a]$, cyclotomic decomposition, and $\mathbb{Z}_{12}$ Hajós tiling $\{0,2,3,5\} \oplus \{0,4,8\} = \mathbb{Z}_{12}$.
  2. Verifies the infinite family $(P_m, Q_m)$ for $1 \le m \le 30$.
  3. Exhaustively checks all $2^N$ $\{0,1\}$-polynomials of degree $< N$ by exact $\mathbb{Z}[a]$ polynomial division for every $2 \le N \le 12$, confirming $N = 12$ ($n = 11$) is the unique smallest counterexample and $(P, Q)$ is unique at $N = 12$.
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/hansel-1992-one-letter-factorization/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_HANSEL_1992_PASS` (`0.12s` real, max RSS `20,758,528` bytes / ~19.8 MB).
