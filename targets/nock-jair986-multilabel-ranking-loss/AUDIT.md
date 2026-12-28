# Independent Blind Audit Report — `nock-jair986-multilabel-ranking-loss`

- **Auditor:** `@neon-audit-4` (blind Pro-tier audit; `targets/nock-jair986-multilabel-ranking-loss/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T04:56:32Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `counterexample, verified by exact computation` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Files modified:** `targets/nock-jair986-multilabel-ranking-loss/AUDIT.md` only (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` untouched).
- **Verification command:** `.venv/bin/python -B -W error -u targets/nock-jair986-multilabel-ranking-loss/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'itertools'] open_calls=1 nodes=3083 | JA986_OK c2_sharp=OK t=(16487,16488)/10000 | ce1_c3_opt=(-1, -1, 1),algs=[(-1, -1, 0), (0, 0, 1)] | c4_pad=REFUTED,c5_naive_fails=OK | ce2_eq3_opt=(-1, 0, 1),best_mono=(-1, 1, 1) | ce3_unnorm_opt=(-1, 1, 0),best_mono=[(-1, 0, -1), (0, 1, 0)] | free_alpha_ub=631/49<all_10_mono | ALL_CHECKS_PASSED
    ```

---

## 1. Primary Source Fidelity (`doi:10.1613/jair.986`, JAIR 17:137–170, 2002)

Downloaded both the canonical JAIR VoR PDF (`https://jair.org/index.php/jair/article/download/10310/24619`) and the `arXiv:1106.1818v1` mirror (`https://arxiv.org/pdf/1106.1818v1.pdf`) to a temporary scratch directory and verified SHA-256 hashes, page counts, and byte sizes:
- **VoR PDF:** `412,211` bytes, `34` pages (pp. 137–170), SHA-256 `45f6934062ff40814587499ca4fb6a57010a339e6d37ab6d247ae3a9acd7a3d1` (exact match to `TARGET.md`).
- **arXiv mirror (`1106.1818v1`):** `411,981` bytes, `34` pages, SHA-256 `fa2631e67c394c5995619af8580840d262c038c244d842cf05bca2bc6c7770c4` (exact match to `TARGET.md`).
- **Audited target artifacts:**
  - `COUNTEREXAMPLE.md`: `107` lines, SHA-256 `7c983b463c4f10cae787d7632fd1beef5499519e3babd767ad3dc489965f80a5`
  - `verify.py`: `381` lines, SHA-256 `596e6f0fd84b5b03cde2ecec291e9ee7c97f33e2067ba37451d96d47335b1810`
  - `TARGET.md`: `43` lines, SHA-256 `026372987eb72d2c8f15ed5f9ab0c718c6779992826b869ac09ef281fb7bdda5`

Visually verified VoR page images (pp. 1–5, 8–15, 20–23, 27–31; i.e., printed pp. 137–141, 144–151, 156–159, 163–167) and arXiv p. 12:
- **Metadata (PDF p. 1 / p. 137):** `Journal of Artificial Intelligence Research 17 (2002) 137-170`, `Submitted 12/01; published 8/02`, copyright `©2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` Matches `TARGET.md`.
- **Definitions (§3 p. 140–141, §5.2 p. 145):** Examples are $(o, \vec{c}_o)$ with $\vec{c}_o \in \{0, 1\}^c$ and Hamming weight $1_{\vec{c}_o}$, restricted to those satisfying a monomial $t$ (no complement/default branch enters $Z$). Each example generates $1_{\vec{c}_o}(c - 1_{\vec{c}_o})$ pairs $(o, k, j)$ with weight $w((o, k, j)) = w((o, \vec{c}_o)) / (1_{\vec{c}_o}(c - 1_{\vec{c}_o}))$ when $\vec{c}_o[j] = 1$ and $\vec{c}_o[k] = 0$, and $0$ otherwise. Eq. (2) has exponent $-\frac{1}{2}\alpha(\vec{v}[j] - \vec{v}[k])$; eq. (3) sets $\alpha = 1$ with $\vec{v} \in \{-1, 0, +1\}^c$. Sign convention is independently confirmed by Lemma 2 / eq. (32) (pp. 148, 167) and Proof of Lemma 1 / eq. (27) (p. 166).
- **Verbatim open question (§5.2.2, printed p. 148 / PDF p. 12, identical on arXiv p. 12):**
  > *"One can wonder if the optimality is preserved in the unrestricted multilabel framework."*
  - Immediately preceded by a discussion of a particular multilabel sufficient condition (p. 147 bottom) and immediately followed by: *"We now show that, if optimality is not preserved, we can still prove the quality of our algorithm for general multilabel cases, showing asymptotic optimality as $c$ increases."*
  - The next two paragraphs explicitly define the multilabel algorithm: replace each $(o, \vec{c}_o)$ with $1_{\vec{c}_o} > 1$ by $1_{\vec{c}_o}$ single-label examples of weight $w((o, \vec{c}_o)) / 1_{\vec{c}_o}$ (satisfying Assumption $(\mathcal{A})$), then return $\vec{v}$ minimizing $Z$ over the transformed set (i.e., $Z'$).
  - **Transparency note on p. 140 (§2):** Nock informally writes *"Though our ranking loss boosting algorithm is not always optimal"*, but provides no proof or counterexample anywhere in the paper, and explicitly frames it as an unsettled question (*"One can wonder..."* / *"if optimality is not preserved"*) in §5.2.2 p. 148.
- **Proof of Theorem 6 (printed pp. 166–167 / PDF pp. 30–31):** Eqs. (30)–(31) indeed omit the $1/(c - |S|)$ and $1/(c - 1)$ denominators from eq. (3), matching $Z_{\mathrm{unnorm}}$ and $Z'_{\mathrm{unnorm}}$ in `COUNTEREXAMPLE.md` §1 upon relabeling $i \leftrightarrow j$ in the symmetric inner sum over distinct $i, j \in S$.

---

## 2. Independent Mathematical & Script Verification

Cross-checked every formula, numerical value, inequality, and certificate independently using an 80-digit `decimal.Decimal` + `fractions.Fraction` script written directly from Nock's paper, and manually audited all `381` lines of `verify.py`.

1. **Realizability & scaling (§1):** Every counterexample has strictly positive weights and satisfies $0 < |S_o| < c$ (no undefined $1/(1_{\vec{c}_o}(c - 1_{\vec{c}_o}))$ terms). Positive scaling preserves $\arg\min$ and all objective ratios, and splitting preserves total weight $\sum_S W_S$. Normalizing by $\sum_S W_S$ gives valid empirical distributions: $3$ uniform-weight examples for CE1, $3$ weighted (or $4$ uniform-weight) examples for CE2, and $3$ weighted (or $19$ uniform-weight) examples for CE3, all realizable over distinct observations with the empty monomial $t = \emptyset$ (explicitly used on pp. 144, 158; note p. 145/165 also allows shared observations).
2. **Sharpness at $c = 2$ (§1):** Every subset $S \subsetneq \{0, 1\}$ with $S \neq \emptyset$ satisfies $|S| = 1$, so $(\mathcal{A})$ holds automatically, splitting is the identity, $Z' = Z$, and Lemma 1 is exact. Thus $c = 3$ is minimal. **Airtight.**
3. **Pure-integer Taylor certificate (§2):**
   - $R_{12} = \sum_{m \ge 13} 1/m! < \frac{1}{12!} \sum_{r \ge 1} 13^{-r} = \frac{1}{12 \cdot 12!} < \frac{1}{12!}$, so $s_{\mathrm{num}}/12! < e < (s_{\mathrm{num}} + 1)/12!$ with $12! = 479{,}001{,}600$ and $s_{\mathrm{num}} = 1{,}302{,}061{,}345$.
   - Verified $16487^2 \cdot 12! < s_{\mathrm{num}} \cdot 10^8$ and $(s_{\mathrm{num}} + 1) \cdot 10^8 < 16488^2 \cdot 12!$, proving $16487/10000 < e^{1/2} < 16488/10000$ (true $e^{1/2} \approx 1.6487212707$).
   - Since $e \cdot e^{-\frac{1}{2}(\vec{v}[j] - \vec{v}[k])} = t^{2 + \vec{v}[k] - \vec{v}[j]}$ with exponent in $\{0,1,2,3,4\}$ and all polynomial coefficients are nonnegative integers, $P_{\vec{u}}(t_{\mathrm{hi}}) < P_{\vec{v}}(t_{\mathrm{lo}})$ strictly certifies $Z(\vec{u}) < Z(\vec{v})$. **Airtight.**
4. **Counterexample 1 — direct split-example algorithm failure (§3):**
   - $c = 3$, $W_{\{2\}} = W_{\{0,2\}} = W_{\{1,2\}} = 1$, $\tilde{W}^+ = (\tfrac{1}{2}, \tfrac{1}{2}, 2)$ (strictly $\{0, 1\} < 2$).
   - Exhaustively over all $27$ vectors: $\arg\min Z' = \{(-1,-1,0), (0,0,+1)\}$ (both $\tilde{W}^+$-monotone, shift-equivalent with identical $Z$) and unique $\arg\min Z = \{(-1,-1,+1)\}$ under both variants (and hence all $2 \times 2 = 4$ combinations, since $Z'_{\mathrm{unnorm}} = (c-1) Z'_{\mathrm{eq3}}$).
   - Verified exact 6-decimal approximations:
     - Eq. (3): $Z(\vec{v}^*) = 1.7357588823\ldots \approx 1.735759 < 2.213061 \approx 2.2130613194\ldots = Z(\vec{v}_{\mathrm{alg}})$, ratio $1.2749819931\ldots \approx 1.274982$ ($+27.50\%$).
     - Eqs. (30)–(31): $Z(\vec{v}^*) = 2.1036383235\ldots \approx 2.103638 < 2.819592 \approx 2.8195919791\ldots = Z(\vec{v}_{\mathrm{alg}})$, ratio $1.3403406601\ldots \approx 1.340341$ ($+34.03\%$).
   - (Extra audit cross-check: minimizing single-label $Z$ with raw weights $W^+ = (1, 1, 3)$ yields the exact same suboptimal pair $\{(-1,-1,0), (0,0,+1)\}$; and Theorem 6's upper-bound ratio $1 + e/(3-2) \approx 3.718$ is not violated.)
   - $c = 4$ dummy-class padding (all $81$ vectors): unique $\arg\min Z' = \{(0,0,+1,-1)\}$ strictly worse than unique $\vec{v}^* = (-1,-1,+1,-1)$ under both eq. (3) ($1.81745063\ldots > 1.73575888\ldots$) and eqs. (30)–(31) ($4.16188152\ldots > 3.83939721\ldots$).
   - $c = 5$ naive padding: independently verified $\vec{v}^* = \vec{v}_{\mathrm{alg}} = (0,0,+1,-1,-1)$ under both variants, confirming the candidate's explicit honesty note. **Airtight.**
5. **Counterexamples 2 & 3 — $\tilde{W}^+$-monotonicity failure of $\arg\min Z$ (§4):**
   - **CE2 (eq. (3), $c = 3$):** $W_{\{1\}} = 1, W_{\{0,2\}} = 1, W_{\{1,2\}} = 2 \implies \tilde{W}^+ = (\tfrac{1}{2}, 2, \tfrac{3}{2})$, strict order $0 < 2 < 1$. Unique global min $\vec{v}^* = (-1, 0, +1)$ ($3.22966203\ldots \approx 3.229662$) beats all $\binom{5}{3} = 10$ $\tilde{W}^+$-monotone vectors; unique best monotone is $(-1, +1, +1)$ ($3.27883952\ldots \approx 3.278840$, gap $1.522682\% \approx 1.5227\%$). **Airtight.**
   - **CE3 (eqs. (30)–(31), $c = 3$):** $W_{\{1\}} = 6, W_{\{2\}} = 4, W_{\{0,1\}} = 9 \implies \tilde{W}^+ = (\tfrac{9}{2}, \tfrac{21}{2}, 4)$, strict order $2 < 0 < 1$. Unique global min $\vec{v}^* = (-1, +1, 0)$ ($25.01610201\ldots \approx 25.016102$) beats all $10$ $\tilde{W}^+$-monotone vectors; exact best monotone class is the shift-equivalent pair $\{(-1, 0, -1), (0, +1, 0)\}$ ($25.10264097\ldots \approx 25.102641$, gap $0.345933\% \approx 0.3459\%$). **Airtight.**
6. **Free-$\alpha$ robustness on CE2 (§5):**
   - Independently verified all $11$ Laurent-polynomial coefficient tuples of $g_{\vec{v}}(x) = 4 Z_{\mathrm{eq2}}(\alpha, \vec{v})$ ($x = e^{\alpha/2} > 0$):
     - $(-1,0,+1) \mapsto 4x^{-2} + 8x^{-1} + 4x$; at $x = 7/4$, $g(7/4) = 631/49 = 12.87755102\ldots \approx 12.877551$.
     - All $10$ monotone vectors partition into the exact $6$ listed classes; AM–GM lower bounds $16$, $4 + 8\sqrt{2}$, $4 + 4\sqrt{5}$, $8\sqrt{3}$ all strictly exceed $631/49$ (using $631 - 4 \cdot 49 = 435 > 0$, $435^2 < 80 \cdot 49^2 < 128 \cdot 49^2$, $631^2 < 192 \cdot 49^2$). **Airtight.**
7. **Script audit (`verify.py`):** Executed cleanly (`exit 0`). Strictly pure integer: only imports `ast` and `itertools`, single `open(__file__)` call, zero floats/complex, zero division/mod/pow/shifts/bitwise/unary ops. `find_min_class` rigorously returns the exact polynomial-equality equivalence class of minimizers. Hygiene regex scan of `COUNTEREXAMPLE.md` and `verify.py` for `notes/`, `#<digits>`, `TODO`, `FIXME`, `HACK`, `XXX`, and agent roster names returned `[]`.

---

## 3. Non-Blocking Notes & Gate 3 Guidance

1. **Section title nit (`TARGET.md` L24):** Prints `*Minimizing $Z$ in Our Setting*`; VoR p. 147 prints `5.2.2 Optimizing Z in our Setting`.
2. **Docstring typo (`verify.py` L16–17):** Writes `unique best_mono = (-1,0,-1)` for Counterexample 3, whereas the code/assertion (L286), stdout, and `COUNTEREXAMPLE.md` correctly report the two-element shift-equivalent pair `[(-1, 0, -1), (0, 1, 0)]`.
3. **Alternate raw-$W_x^+$ ordering reading (p. 147 ¶3, optional):** `COUNTEREXAMPLE.md` cleanly refutes the split-example algorithm defined on p. 148 ¶2–3 (CE1) and $\tilde{W}^+$-monotonicity of $\arg\min Z$ (CE2, CE3), making no false claim about raw $W_x^+ = \sum_{S \ni x} W_S$. For completeness, if a reader interprets p. 147 ¶3 as "sort by raw $W_x^+$ and minimize original $Z$ over monotone vectors": CE3 already has strict raw $W^+ = (9, 15, 4)$ ($2 < 0 < 1$) and refutes it under eqs. (30)–(31) with no ties; under eq. (3), CE2 has a tie $W_1^+ = W_2^+ = 3$ (failing under valid ordering $0 \le 2 \le 1$, though the alternate tie-break $0 \le 1 \le 2$ contains $\vec{v}^* = (-1, 0, +1)$). (A small perturbation such as $(W_{\{1\}}, W_{\{0,2\}}, W_{\{1,2\}}) = (11, 10, 20)$ gives strict raw $W^+ = (10, 31, 30)$ and strict $\tilde{W}^+ = (5, 21, 15)$ with the same unique minimizer $(-1, 0, +1)$, if an author ever wishes to eliminate even favorable raw-$W^+$ tie-breaks under eq. (3).)
4. **Proof of Theorem 6 sign-flip typo (p. 167):** Bullet 2 writes $\rho_S = \sum_{i \in S} e^{\frac{1}{2}\vec{v}^*[i]} \sum_{j \in V \setminus S} e^{-\frac{1}{2}\vec{v}^*[j]}$ (opposite sign to eq. (3) / Lemmas 1–2, matching a $\vec{v} \mapsto -\vec{v}$ inversion); under that sign-flipped variant, all counterexamples still hold via $\vec{v} \mapsto -\vec{v}$.
5. **Minor AST-audit / assertion nits (`verify.py`):** `ast_audit()` does not explicitly list `ast.MatMult` or `ast.AugAssign`, and `check_free_alpha_eq2` does not assert `diff > 0` before squaring (L332/L336), though manual inspection of all 381 lines confirms neither operator is used and `diff = 631 - 196 = 435 > 0`.
6. **Gate 3 novelty focus for `@watch-4` (disjoint from G2 `watch-1`):**
   - Check the unretrieved/closed citers listed in `TARGET.md` `g2_residuals`, especially Nock's own follow-ups (`Nock–Nielsen` *TCS* 2004, *AIJ* 2007, *LNCS* 2009; `Henry–Nock–Nielsen` *IJCAI* 2007), plus `Castillo-Gomariz & García-Pedrajas` 2012, `Tsai` 2019, `Cai et al.` 2017, and `Jakubczyc` 2007–2010, for any explicit counterexample/proof that WIDC's split-example multilabel ranking-loss step is suboptimal.
   - Re-check OpenAlex (skipped in G2 due to daily budget) and DataCite (HTTP 503 in G2), plus fresh sweeps of `isitsolved`, `lefttosolve`, `1337isnot1337/solved-conjectures`, `hexagonmath.org`, and arXiv/X for `jair.986` / `1106.1818` / `WIDC` ranking-loss optimality.
   - Note that Nock's p. 140 remark (*"Though our ranking loss boosting algorithm is not always optimal"*) is already documented above for coordinator review.

---

## 4. Verdict

**PASS** (`counterexample, verified by exact computation`, not peer-reviewed). Ready for fresh Gate 3 novelty verification by `@watch-4` (disjoint from Gate 2 `watch-1`).
