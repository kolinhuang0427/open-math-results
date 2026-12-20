# Independent Check Report (`check-1`) — `werner-math0512131-logconcavity-d7`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T18:07Z`
- **Verdict:** **PASS** (primary-source match, CHARTER.md L15 compliance, clean-room exact-arithmetic check, proof review, and author `verify.py` audit all PASS; minor cosmetic nits listed below)

## 1. Primary-Source Statement Match & CHARTER.md L15

Independently fetched `arXiv:math/0512131v1` via `.venv/bin/python tools/arxiv_fetch.py eprint math/0512131v1 --extract` and `abs math/0512131v1`:
- **Cached source:** `/Users/kolin/Documents/open-math/tools/.arxiv_cache/eprint/math_0512131v1/unimodality.tex` (489 lines), `/Users/kolin/Documents/open-math/tools/.arxiv_cache/abs/math_0512131v1.html`.
- **Metadata match:** Axel Werner (TU Berlin), *"Unimodality and convexity of $f$-vectors of polytopes"*, `arXiv:math/0512131v1`, submitted `6 Dec 2005` (`17:54:41 UTC`), sole version, 9 pages, `math.CO`, MSC `52B05`, no `journal_ref`. Matches `TARGET.md`.
- **Verbatim definitions (`unimodality.tex` L65–72):** Matches `TARGET.md` L29–39 character-for-character (`\convexity`, `\logconvexity` = $f_k^2 \ge f_{k-1} f_{k+1}$ for all $k \in \{1,\dots,d-2\}$, `\unimodality`, `\barany`).
- **Verbatim conjecture (`unimodality.tex` L346–348):**
  ```latex
  \begin{conjecture}
    \logconvexity\ holds for $d$-polytopes of dimension $d \leq 7$.
  \end{conjecture}
  ```
  Matches `TARGET.md` L41–46 character-for-character. Note Werner's term "logarithmic convexity" (`\logconvexity`) is the inequality $f_k^2 \ge f_{k-1} f_{k+1}$ (standardly called log-concavity); `PROOF.md` and `TARGET.md` use Werner's exact inequality verbatim.
- **Section references:** `Definition` & `Proposition prop:f-consum` (`L282–312`), `Proposition prop:logconv7` (`L314–321`), `Table tab:summary` (`L331–343`), unnumbered `Conjecture` (`L346–348`). All match.
- **CHARTER.md L15 compliance:** **PASS.** The conjecture is a universal statement over all convex $d$-polytopes with $d \le 7$. Constructing an explicit convex $6$-polytope $P_6$ (and also an explicit convex $7$-polytope $P_7$, plus infinite families in both dimensions) violating $f_1^2 \ge f_0 f_2$ completely refutes the exact conjecture. `TARGET.md` accurately discloses that $d = 5$ `(L)` and $d = 6, 7$ `(U)` remain open.

## 2. Clean-Room Exact-Arithmetic Check (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check.py` (exact Python `int` + `fractions.Fraction`, zero floating-point) directly from the definitions in `unimodality.tex` and `PROOF.md`:

1. **Exact moment-curve orientation determinants vs. Gale's evenness criterion:** Using exact Bareiss integer determinants on $\gamma(t) = (t, t^2, \dots, t^d)$ for $t = 1, \dots, n$, confirmed Gale's evenness criterion yields the **exact same facet set** for $C_6(7..10)$ and $C_7(8..11)$, every ridge lies in exactly 2 facets, and full face-lattice enumeration matches Dehn–Sommerville $h$-vector counts and Lemma 3 closed formulas:
   - $C_6(10)$: $50$ facets, $f = (10, 45, 120, 185, 150, 50)$.
   - $C_7(11)$: $70$ facets, $f = (11, 55, 165, 315, 371, 245, 70)$.
   - Also verified Gale facet counts for $C_6(11)$, $C_6(12)$, $C_7(12)$ and Lemma 3 identities (including the 5-case partition sum in Lemma 3(1)) against Dehn–Sommerville for $m = 7..100$ ($d=6$) and $m = 8..100$ ($d=7$).
2. **Exhaustive 3-neighborliness polynomial certificate (Lemma 2):** Verified exact integer coefficients of $h(t) = \prod_{a \in A}(t - a)^2$ for **all** $k = 1, 2, 3$ subsets $A$ of $C_6(33)$ ($f_0=33, f_1=528, f_2=5456$) and $C_7(34)$ ($f_0=34, f_1=561, f_2=5984$).
3. **Counterexamples $P_6$ and $P_7$:**
   - $P_6 = C_6(33) \# C_6(10)^\Delta$: $f = (82, 678, 5641, 14013, 13443, 4475)$, Euler $= 0$, $f_1^2 - f_0 f_2 = 459684 - 462562 = -2878 < 0$, unimodal = `True`.
   - $P_7 = C_7(34) \# C_7(11)^\Delta$: $f = (103, 806, 6355, 22940, 37635, 28475, 8130)$, Euler $= 2$, $f_1^2 - f_0 f_2 = 649636 - 654565 = -4929 < 0$, unimodal = `True`.
4. **Infinite families & Section 4 algebraic inequalities:**
   - $d = 6$, $C_6(m^2) \# C_6(m)^\Delta$: verified negative deficit for all $m = 11..100$; confirmed every Section 4(1) inequality for $m \ge 19$ including shifted Taylor positivity of $361\bigl((m-1)(m^2-2) - \frac{340}{361} m^3\bigr) = 722 + 8303 u + 836 u^2 + 21 u^3$ ($u = m - 19 \ge 0$).
   - $d = 7$, $C_7(m^2) \# C_7(m)^\Delta$: verified negative deficit for all $m = 12..100$; confirmed every Section 4(2) inequality for $m \ge 25$ including shifted Taylor positivity of $7(m^4 - 3m^2 + 2) - 6m^4 = 377514 + 61450 u + 3729 u^2 + 100 u^3 + u^4$ ($u = m - 25 \ge 0$).
   - $d = 5$ sanity check ($m = 6..29, n = 6..199$): minimum $f_k^2 - f_{k-1} f_{k+1} = 460 > 0$ (consistent with `TARGET.md` non-claim).
5. **Result:** `CLEAN-ROOM CHECK: PASS` (exit code 0).

## 3. Manual Proof Review (`PROOF.md`)

- **Lemma 1 (connected sum realization & $f$-vector):** Checked Step 1 (simple vertex truncation) and Step 2 (projective map $\psi(x', x_d) = (x'/(1+x_d/t), x_d/(1+x_d/t))$, facet inequality transform $a_j^T x' + (b_j + c_j/t)x_d \le c_j$, vertical scaling $S_\varepsilon(x', x_d) = (x', \varepsilon x_d)$, halfspace equality $R = \operatorname{conv}(Q' \cup P_\varepsilon) = Q' \cup P_\varepsilon$, exact facet and face classification). Completely airtight for $d \ge 3$.
- **Lemma 2 (3-neighborliness of $C_d(n)$ for $d \ge 6$):** Degree $2k \le 6 \le d$, affine independence via Vandermonde, exact supporting hyperplane characterization. Airtight.
- **Lemma 3 (Gale-evenness facet counts of $C_6(m)$ and $C_7(m)$):** Verified all 5 disjoint cases for $d=6$ ($m \ge 7$) and reversal-symmetry case split for $d=7$ ($m \ge 8$); bijections with disjoint adjacent pairs are exact, Pascal sums match, facet–ridge double counting matches.
- **Section 4 (infinite families):** Every inequality and constant verified exact for all $m \ge 19$ ($d=6$) and $m \ge 25$ ($d=7$); deficit asymptotics $-\Theta(m^9)$ accurate.

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python targets/werner-math0512131-logconcavity-d7/verify.py`: exit code `0`, prints `ALL 4 SUITES PASSED`.
- Code inspection: zero imports, zero floating-point operations, zero `/` or `**` (only exact `//` after `assert num % den == 0` in `comb_int`). No tautologies or cheating. Suites 1–3 genuinely enumerate Gale-even facets / compute Dehn–Sommerville $f$-vectors and check exact arithmetic & bounds.

## 5. Minor Non-Blocking Cosmetic Nits

1. `TARGET.md` YAML header has `status: claimed` instead of `status: candidate` (per `CHARTER.md` L121).
2. `TARGET.md` L16/L27 cites `unimodality.tex L65–73` for the quoted definitions; the `\end{itemize}` closes at `L72` (`L73` is the implication sentence `Clearly each property implies the next one...`).
3. `verify.py` L27 has an unused local variable `s = set(subset)` in `is_gale_even`.
4. `verify.py` Suite 4 checks `h(t)` on 3 sample triples for `n=33,34` (exhaustive checking of all $k=1,2,3$ subsets of $C_6(33)$ and $C_7(34)$ was additionally performed in `check-1`'s clean-room script).
