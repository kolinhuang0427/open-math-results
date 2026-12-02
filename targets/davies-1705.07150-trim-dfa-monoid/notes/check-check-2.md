# Independent Gate 1 + Gate 2 Check (`check-2`): `davies-1705.07150-trim-dfa-monoid`

**Verdict:** **PASS**

## Gate 1: Primary-Source & Novelty Audit

1. **Primary source fidelity (`tools/.arxiv_cache/eprint/1705.07150v2/reversal-new.tex`):**
   - Verified verbatim against `reversal-new.tex`:
     - Section 2 (`L62–63`: *reachable* and *trim* DFAO; `L95, L105`: composition order; `L41`: Hopcroft–Ullman reference).
     - Section 3 (`L218–236`: $U_{\ell, m}$ definition and Holzer–König 2004 Theorem 8 citation; `L246–273`: $V_2^1 \dots V_6^2$ explicit generators; `L282–293`: Theorem `thm:kn` and the $m_2(n)$ reduction gap; `Table tb:kn` `L297–311`: $m_2(n) = 4, 24, 176, 2110, 32262, 610871$ for $n = 2..7$).
     - Section 5 (`L673–675`: Open Problem 3 verbatim).
2. **Novelty & prior-art checks (`TARGET.md` Gate 1 section & `notes/scout-9-screen.md`):**
   - Ran `.venv/bin/python tools/isitsolved_watch.py query "1705.07150"` (returns only `IIS-C-2896` covering Open Problem 5), `.venv/bin/python tools/novelty_grep.py "1705.07150" ...` (no overlap on Open Problem 3), `ls targets/` (only Open Problem 1 and Open Problem 5 targets), and inspected `watch/snapshots/discovered/LandBoat0610__binary-dfao-reversal.json` and `LandBoat0610__dfao_reversal.json` (both address Open Problem 1 only).
   - `TARGET.md` also documents Sylvie Davies' 2019 PhD thesis (`hdl:10012/15203`, Ch. 6 `L1459–1463`, Conclusions `L1826–1827`) keeping the reduction gap open and *CIAA 2018* LNCS **10952** paywall disclosure.

## Gate 2: Line-by-Line Mathematical Proof Audit (`PROOF.md` `L1–121`)

- **Definitions & Conventions (`PROOF.md L3–12`):** Right-action convention $q \cdot m = m(q)$ matches `reversal-new.tex L95, L105`. Handles both Davies' accessibility definition (`L63`) and strict Hopcroft–Ullman trimness (accessible from $q_0$ and co-accessible to proper nonempty $F \subsetneq Q$ for $n \ge 2$).
- **Lemma 1 (`PROOF.md L17–44`):**
  - **Case 1 (inaccessible):** $|R(i)| \le n-1$ gives $|M| \le (n-1)^n$.
  - **Case 2 (non-co-accessible):** Since $\mathrm{id}_Q \in M$ and $M$ is closed under composition, reachability graph $G_M$ is reflexive/transitive; $t = 1$ sink SCC implies co-accessibility to $F = S_1$ ($S_1 \subsetneq Q$) or $F = \{1\}$ ($S_1 = Q, n \ge 2$), forcing $t \ge 2$ disjoint sink SCCs $S_1, S_2$ with $|M| \le a^a b^b n^{n-a-b}$. Discrete convexity of $\phi(x) = x \ln(x/n)$ via Bernoulli's inequality (`x^4 + x^3 + x + 1 > x^4`) and boundary checks at $(1, n-1)$ and $(1, 1)$ (`(n/(n-1))^n < 9/2 < 9 <= n^2` for $n \ge 3$, exact $1 = 1^2$ for $n=2$) are completely sound.
- **Lemma 2 (`PROOF.md L50–56`):** $n=1$ trivial (`id_1`); $n=2..6$ verified via exact BFS closure on $V_2^1, V_3^1, V_4^1, V_5^1, V_6^2$ (`4, 24, 176, 2110, 32262 > (n-1)^n`), strongly connected and trim under both conventions.
- **Section 4 & Lemma 3 (`PROOF.md L59–111`):**
  - Explicit $(\ell, m)$ formula gives $2 \le \ell < m$, $\gcd(\ell, m) = 1$, $m \ge 4$ for all $n \ge 7$ (and $\ell \ge 5, m > n/2$ for $n \ge 14$), so Holzer–König 2004 Theorem 8 guarantees $U_{\ell, m}$ is $2$-generated without relying on Krawetz's parity-sensitive explicit generator formula.
  - Bounds $|E_1| \le E_{1,\mathrm{ub}}(n, \ell, m)$ and $|E_2| \le E_{2,\mathrm{ub}}(n)$ (`R_4` inclusion-exclusion) are exact.
  - For $n = 7..13$, direct integer inequality `E1_ub + E2_ub + (n-1)^n < n^n` holds.
  - For $n \ge 14$, every analytic estimate (`(1-x) <= e^{-x}`, `n^{1-\ell} < 1/196`, `\binom{n}{2}(2/n)^\ell < 16/14^3`, `(1-3/n)^m < e^{-3/2}`, and lower bounds on `j=1, 3` in `E2_ub/n^n` via `\ln(1-x) >= -x - x^2/(2(1-x))`) is sound and sums strictly below `0.90 < 1` (`< 0.8998`).
- **Blocking defects found:** `0`.

## Independent & Target Verification Execution

1. **Blind independent verification (`notes/indep_check_check-2.py`):**
   - Written from `PROOF.md` and `1705.07150v2` TeX definitions before reading `verify.py`.
   - Command: `.venv/bin/python -u targets/davies-1705.07150-trim-dfa-monoid/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED.`), `0.45s` real, `23,805,952` bytes (`~22.7 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
   - Verified: discrete convexity & `(a,b)` triangle bounds (`n=2..30`); exact BFS closure & dual trimness of $V_2^1..V_6^2$; coprime $(\ell, m)$ checks (`n=7..300`), exact $E_1$ count on $(3,4)$, and exact `E1_ub + E2_ub + (n-1)^n < n^n` for `n=7..50`; and degree-`20/21` pure-integer Taylor cross-multiplication proving the `n >= 14` bound `< 0.8998 < 0.90 < 1`.
2. **Target script verification (`verify.py`):**
   - Read in full (`L1–155`).
   - Command: `.venv/bin/python -u targets/davies-1705.07150-trim-dfa-monoid/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`: Suites `0–3`), `8.18s` real, `163,266,560` bytes (`~155.7 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[62, 64, 66, 108, 137, 137] float_calls=[] random=[]`.
