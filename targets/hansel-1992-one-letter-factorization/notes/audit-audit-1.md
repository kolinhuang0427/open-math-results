# Gate 3 Blind Pro Adversarial Audit (`audit-1`) — `targets/hansel-1992-one-letter-factorization/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-11-30`
- **Target:** `targets/hansel-1992-one-letter-factorization/` (34-year-old open problem from D. Krob & G. Hansel, *Bull. EATCS* **48**, 1992, pp. 412–424; quoted verbatim in Clelia De Felice, *"A note on the factorization conjecture"*, `arXiv:1205.2310v2` / *Acta Informatica* **50**(7):381–402, 2013)
- **Verdict:** **PASS** (`0` blocking defects; `1` tiny optional remark + paywalled/offline VoR disclosure to carry into `RESULTS.md`)

---

## 1. Blind Audit Methodology

I read the primary source `tools/.arxiv_cache/eprint/1205.2310v2/main.tex` (`L1–300`, `L375–425`, `L495–535`, `L780–860`, `L940–975`, `L1980–2070`, `L2169–2185`), `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/watch-5-prior-art.md`, and `notes/novelty-gate2-watch-6.md`, performed independent web prior-art checks on the counterexample polynomials and Hansel–Krob (1992), and completed a full algebraic audit **before** reading `notes/check-check-3.md` and `notes/indep_check_check-3.py`. Afterward, I read both `check-3` artifacts, executed both `verify.py` and `notes/indep_check_check-3.py` directly, and ran an independent external AST purity audit on both scripts.

---

## 2. Primary-Source, Model & Prior-Art Verification (`1205.2310v2/main.tex`)

Checked verbatim against `tools/.arxiv_cache/eprint/1205.2310v2/main.tex` (updated 2013-10-13 with explicit *Acta Informatica* DOI `10.1007/s00236-013-0187-1` at `L2054`):

- **Exact definitions (`L150–160`, `L397–407`):** For any finite maximal code $C$ over $A$, a *factorization* for $C$ is a pair $(P, S) \in \mathbb{Z}\langle A \rangle^2$ with $\underline{C} - 1 = P(\underline{A} - 1)S$, and $(P, S)$ is *positive* iff $P, S$ or $-P, -S$ have coefficients in $\{0, 1\}$. Over a one-letter alphabet $A = \{a\}$, a finite maximal code has the form $C = \{a^N\}$ ($N = n + 1 \ge 1$), so $\underline{C} - 1 = a^N - 1 = P_{\mathrm{code}}(a - 1) S_{\mathrm{code}} \iff P_{\mathrm{code}} S_{\mathrm{code}} = 1 + a + \dots + a^n$.
- **Verbatim open-problem statements:** Verified word-for-word at Section 1 (`Introduction`, `L166–169`), Section 4 (`Main results`, Remark `L811–815`), and Section 9 (`Conclusions`, `L2008–2011`: *"let $P, Q \in \mathbb{Z}[a]$ be such that $PQ = 1 + a + \ldots + a^n$, with $n \in \mathbb{N}$. If $P$ has coefficients $0,1$ then does $Q$ also have coefficients $0,1$?"*). Zero hidden side-conditions (note `Theorem \ref{P(a)}` at `L505–512` applies only after `L408` restricts to the two-letter alphabet $A = \{a, b\}$, where the $b$-term $P b S$ forces sign agreement; over $A = \{a\}$ there is no letter $b$).
- **Prior art:** Confirmed `watch-5`, `watch-6`, and independent `search_web` checks: zero prior refutations of Hansel–Krob (1992) or appearances of the $(1 + a^2 + a^3 + a^5)(1 + a - a^3 + a^5 + a^6) = \sum_{i=0}^{11} a^i$ counterexample across 1992–Nov 2026 (while "unfair 0-1 polynomial" / Krasner–Ranulac literature requires *both* factors to be nonnegative).

---

## 3. Mathematical Audit (`COUNTEREXAMPLE.md`, `L1–97`)

1. **Explicit minimal counterexample ($n = 11$, $N = 12$, `L14–53`):**
   - $P(a) = 1 + a^2 + a^3 + a^5 = (1 + a^2)(1 + a^3) = \Phi_2(a)\Phi_4(a)\Phi_6(a)$ has coefficient vector $(1, 0, 1, 1, 0, 1) \in \{0, 1\}^6$.
   - $Q(a) = 1 + a - a^3 + a^5 + a^6 = (1 + a + a^2)(1 - a^2 + a^4) = \Phi_3(a)\Phi_{12}(a) \in \mathbb{Z}[a]$ satisfies $[a^0]Q = +1$ and $[a^3]Q = -1$, so neither $Q$ nor $-Q$ has coefficients in $\{0, 1\}$.
   - Direct expansion (checked term-by-term across degrees $0..11$) and cyclotomic product $\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12} = (a^{12}-1)/(a-1)$ confirm $P(a)Q(a) = \sum_{i=0}^{11} a^i$ and $Q(a)(a - 1)P(a) = a^{12} - 1 = \underline{C} - 1$ for $C = \{a^{12}\}$. Thus $(Q, P)$ is a non-positive factorization of $C = \{a^{12}\}$ with $S_{\mathrm{code}} = P \in \{0, 1\}[a]$. **Airtight.**
2. **Structural explanation (`L57–60`):** Non-Krasner Hajós tiling $\{0, 2, 3, 5\} \oplus \{0, 4, 8\} = \mathbb{Z}_{12}$ gives $P(a)(1 + a^4 + a^8) - \sum_{i=0}^{11} a^i = a(a^{12} - 1)$, explaining algebraically why $P \mid (a^{12}-1)/(a-1)$ while Krasner–Ranulac (1937) forces $Q$ to have a negative coefficient. **Exact.**
3. **Proposition 1 — Minimality ($n \le 10$, `L65–67`):** Independently confirmed both algebraically and exhaustively:
   - Every $N \in \{1, \dots, 11\}$ is either a prime power $p^k$ ($1, 2, 3, 4, 5, 7, 8, 9, 11$, where every cyclotomic subset product has disjoint base-$p$ digit supports and $\{0, 1\}$ coefficients) or $2p$ ($6, 10$, where $\Phi_{2p}$ has a negative coefficient, $\Phi_2\Phi_p$ has coefficient $2 \notin \{0, 1\}$, and every remaining $\{0, 1\}$ divisor has a $\{0, 1\}$ cofactor).
   - At $N = 12$ ($n = 11$), $(P, Q)$ is the unique counterexample across all $2^{11} = 2048$ $\{0, 1\}$-candidates with $P(0) = 1$. **Airtight.**
4. **Proposition 2 — Infinite family ($n = 12m - 1$, $m \ge 1$, `L69–81`):** $P_m(a) = P(a) \in \{0, 1\}[a]$ and $Q_m(a) = Q(a) \sum_{j=0}^{m-1} a^{12j}$ satisfy $P_m Q_m = (\sum_{i=0}^{11} a^i)(\sum_{j=0}^{m-1} a^{12j}) = \sum_{r=0}^{12m-1} a^r$, and $\deg Q = 6 < 12$ guarantees pairwise-disjoint summand supports with $[a^{12j+3}]Q_m = -1$ for all $0 \le j < m$. **Airtight.**

---

## 4. Direct Execution & AST Purity

Executed both verification scripts directly via `.venv/bin/python -u -B`:

1. **`targets/hansel-1992-one-letter-factorization/verify.py` (`159` lines):**
   - `exit 0`, Suites 1–4 `PASS`, `PASS`.
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
2. **`targets/hansel-1992-one-letter-factorization/notes/indep_check_check-3.py` (`165` lines):**
   - `exit 0`, `INDEP_CHECK_3_HANSEL_1992_PASS`.
   - Independent AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[76]` (exact integer `coeff // lead_d` guarded by `coeff % lead_d == 0`), `float_calls=[]`, `rands=[]`.

---

## 5. Non-Blocking Notes & Disclosures

Zero blocking defects.

1. **Bibliographic check (`TARGET.md` `L2, L9`):** Confirmed `TARGET.md` `L2, L9` already record the exact Crossref pagination *Acta Informatica* **50** (2013) `381–402` and `main.tex` (no `TARGET.md` pagination fix needed; note `watch-5`'s note mentioning `361–384` / `paper.tex` is already current in `TARGET.md`).
2. **Tiny optional note (`COUNTEREXAMPLE.md` `L65`):** Proposition 1 states $1 \le n \le 10$ ($2 \le N \le 11$); note $n = 0$ ($N = 1$) also holds trivially since $PQ = 1 \implies P = Q = 1$.
3. **Offline / paywalled VoR disclosure (for `RESULTS.md`):** Carry forward `watch-5`/`watch-6`'s disclosure that *Bull. EATCS* **48** (1992) pp. 412–424 print proceedings and the paywalled Springer *Acta Informatica* **50**(7):381–402 (2013, `doi:10.1007/s00236-013-0187-1`) VoR PDF were not opened directly; verified verbatim via post-publication `arXiv:1205.2310v2` `main.tex` (updated 2013-10-13) and Crossref/S2/OC/OA metadata.

---

## Final Verdict

**PASS.** The refutation of Hansel and Krob's 34-year-old one-letter factorization question (`n = 11`, `N = 12` minimal counterexample + infinite family `n = 12m - 1`) is completely elementary, airtight, faithful to `arXiv:1205.2310v2`, novel across 1992–Nov 2026, and verified by independent zero-float test suites.
