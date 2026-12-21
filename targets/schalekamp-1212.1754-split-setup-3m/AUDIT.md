# Blind Adversarial Audit: `schalekamp-1212.1754-split-setup-3m`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; `targets/schalekamp-1212.1754-split-setup-3m/notes/` NOT read)
- **Date:** `2026-12-21T14:35Z`
- **Target:** Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo & Anke van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1 [cs.DS]` (`2012-12-08`, 14.04 yr) / *Journal of Scheduling* **18**(2):119–129 (online `2014-02-18`, print `2015-04`), `doi:10.1007/s10951-014-0370-4`.
- **Verdict (Round 1):** **`PASS`** (`status: audited`, handed off to `@watch-3` for Gate 3 final novelty check). This is a **complete, self-contained, mathematically airtight settlement** proving $P3 \mid s, \text{split} \mid \sum C_j \in \mathbf{P}$ in $O(n^4)$ exact arithmetic operations and $O(n^4(n + B)\log n)$ deterministic bit operations via exact collapse to $\mathcal{L}_0 = 1^a (21)^b (221)^c 2^d 3^e$.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check — **PASS**

Directly inspected `tools/.arxiv_cache/eprint/1212.1754.src` (`SplitSchedulingArxiv.tex`), the CWI accepted manuscript (`ir.cwi.nl/pub/23273/23273.pdf`, 11 pp., matching the *J. Scheduling* 18(2):119–129 VoR via macOS Swift PDFKit), and CrossRef `10.1007/s10951-014-0370-4`:

- **Verbatim fidelity:** All quotes and line numbers in `TARGET.md` and `PROOF.md` (`SplitSchedulingArxiv.tex` L54, L118–119, L130–184, L198–215 Lemma 5, L253–307, L300–302, L313, L508) match `SplitSchedulingArxiv.tex` verbatim. CrossRef confirms *Journal of Scheduling* **18**(2):119–129, online `2014-02-18`, print `2015-04`, all 6 authors, `update-to: None`.
- **VoR confirmation (`23273.pdf`):** CWI accepted PDF confirms the published VoR retains the exact same open problem (`p. 1`: *"same problem with three machines is not an easy extension ... leaving the complexity of this case as a tantalising open problem"*; `p. 11`, Table 1 explicitly adds `Pm | s,split | sum C_j | ? | PTAS of Sect. 6`).
- **`CHARTER.md` L15 compliance:** Settles the exact primary open problem highlighted in the abstract and introduction (Lawler's "mystical power of twoness" question for $m = 3$: $P3 \mid s, \text{split} \mid \sum C_j$), with transparent explicit non-claims for fixed $m \ge 4$, general $m$, weighted completion time, and makespan.

---

## 2. Independent Line-by-Line Mathematical Audit (`PROOF.md`) — **PASS**

Audited every theorem, lemma, corollary, algebraic identity, boundary/tie case, and bit-complexity claim in `PROOF.md` (with zero blocking defects found):

1. **§1 Model & Balanced SPT Formulation (L14–39):**
   - $s = 0$ case ($3^n$ in SPT order attaining $\frac{1}{3}\sum_{j=1}^n (n-j+1)p_j$) exact via rearrangement inequality.
   - Lemmas 1–3 of [SSSVZ12/15] verified directly in `SplitSchedulingArxiv.tex` L130–184; balance equation (1) and strict feasibility inequality (2) exact.
2. **§2 Theorem 1, Corollaries 1.1–1.2, Proposition 1.3 (L42–101):**
   - **Theorem 1(1)–(2):** Exactness of unconstrained linear-balancing relaxation ($\widetilde{F}_j = F^*_j$) and concavity/symmetry/monotonicity/translation-equivariance for any $m \ge 1$, nonempty downward-closed $K$, $\lambda \ge 0$ verified line-by-line (including automatic nonnegativity of the cyclic-average load vector $\mathbf{t}' - \frac{s}{k}\mathbf{1}_{M_j} = \frac{1}{k}\sum \pi_r(\mathbf{t}'') \in \mathbb{R}_{\ge 0}^m$).
   - **Theorem 1(3):** Verified the explicit elementary $m = 3$ two-step Robin Hood proof (L79) algebraically in both cases ($\hat{a}_1 \le b_1$ and $\hat{a}_1 > b_1$): both transfers genuinely satisfy $\theta \in [0, \frac{1}{2}]$.
   - **Corollaries 1.1 & 1.2:** Exact sign and inequality direction verified.
   - **Proposition 1.3:** Pointed nonempty bounded-below LP $\operatorname{LP}(\mathbf{M})$ attains an optimal BFS; minimal-part-count contradiction forces all $n' + P$ variables strictly positive, hence all $P$ machine-load constraints tight, proving balanced strictly feasible equivalence for any $\mathbf{t} \in \mathbb{R}_{\ge 0}^m$, downward-closed $K$, and $\lambda \ge 0$.
3. **§3 Lemma 2 & Reachability Invariant (L104–154):**
   - All subcases (`A0`, `A1`, `A2`, `B0`, `B1`, `B2`, `B3`) verified algebraically and structurally: Case B3's recursion into Case A (`c = 2, t_1 < t_2`) is strictly non-circular (Case A directly yields greedy $\{0\}$ or $\{0,1\}$); Subcase B2 majorization holds for arbitrary third coordinate $t_c$; infeasible greedy first subsets reduce via Theorem 1's drop step while preserving greediness. *(Minor non-blocking expository note: L121/L130 writes $t_0 < t_1 \le t_2$ for $M_1 = \{1,2\}$; when $t_0 = t_1 < t_2$, swapping $0 \leftrightarrow 1$ reduces immediately to $M_1 = \{0,2\}$ and L130's exact algebra already holds without needing $t_0 < t_1$.)*
   - Reachability Invariant (R1)–(R3) exact by induction.
4. **§4 Lemma 3 & Canonical $(r^*, \sigma^*_{<r^*})$ Reduction (L157–240):**
   - $r = 1$ (`31` vs `13`, `32` vs `23`), $r \ge 2$ key lower bound $p_j \ge 2rs$ (concavity direction verified: $F^*_{j+1}(\mathbf{t}') \le F^*_{j+1}((C_j - \frac{s}{3})\mathbf{1})$), and all four $(k_{n-1}, k_n) \in \{1, 2\}^2$ cases (including the exact equality cases `122` vs `333` at $r \ge 3$ and `1112` vs `3333` at $r = 4, P = 8s$) verified verbatim.
   - Equation (4) penalized reduction and maximal-$r^*$ automatic strict $3$-feasibility claim verified completely (including $r^* = n$).
5. **§5 Lemma 4 (No `211`, L243–296):**
   - Case 1 ($C_0 \le t_2$; note at tie $C_0 = t_2$ standard tied-machine suffix swap at time $C_0$ places both `1`-jobs on $\{0,1\}$ WLOG) and Case 2 Subcases 2a, 2b (SPT order preserved on all 3 machines; Prop 1.3 applied to full schedule), and 2c (`2112` vs convex combination of `1112` and `1212`, plus boundary $\Delta_B = 0$ where `1212` is strictly feasible, greedy, equal-cost, and lexicographically smaller) verified completely.
6. **§6 Lemma 5 & Corollary 5.1 (Unit-Disparity Sensitivity Bound, L300–360):**
   - Verified induction in Cases 1, 2, and 3: Case 3's $k_2 = 2$ branch applies Case 2's argument to the length-$(n'-1)$ suffix (non-circularly invoking IH on job $3..n'$ to get $W'_0 - W'_2 \le \frac{1}{2}$ and hence $W_0 - W_2 = \frac{1}{2} + (W'_0 - W'_2) \le 1$); Case 3's $k_2 = 1$ branch uses no-`211` validity to force $k_3 = 2$ on $(C_1 < t_2 < C_2)$, giving $W''_0 = W''_1 \ge W''_2$ by Corollary 1.2 and $W_0 - W_2 = 1 + \frac{W''_2 - W''_1}{2} \le 1$.
   - Corollary 5.1 summation-by-parts simplex optimization verified exact.
7. **§7 Lemmas 6 & 7 (Unified `212` vs `122`, No `2221` / `22121`, L363–474):**
   - Every single algebraic identity, branch condition, strict feasibility check, Farkas certificate (all 6 Type H + 4 Type L + 8 Lemma-7 $C_3$ inequalities), and lexicographic contradiction verified independently by exact rational symbolic algebra.
   - Verified all boundary invocations ($j = 1$, $j + 4 = r^* - 1$, strict $b_1 < b_2$ + $k_{j+5} = 2$ enabling Corollary 5.1(2)).
8. **§8 Theorem 2, $O(n^4)$ Algorithm & Bit Complexity (L477–519):**
   - Formal language characterization $\mathcal{L}_0 = 1^a (21)^b (221)^c 2^d 3^e$ for $\{1,2\}$-words avoiding `211`, `2221`, `22121` exact.
   - Early `break` on prefix infeasibility sound; $O(n^4)$ arithmetic operation count exact.
   - Exact $3 \cdot 2^n$-scaled integer bit-complexity bound $O(n^4(n + B)\log n)$ verified (including exact divisibility by $2$ at every `2`-job and by $3$ in the $3$-tail, $O(n + B)$ bit-length of all intermediate quantities and output part durations $x_{i,j}$, and $O(L^2)$ rational-to-integer scaling via dividing the denominator product $D$ by each $b_j$).

---

## 3. Computational & Independent Clean-Room Verification — **PASS**

- **Raw `verify.py` execution:** `.venv/bin/python -B -W error -u targets/schalekamp-1212.1754-split-setup-3m/verify.py` → exit `0`, `IMPORTS: ['fractions', 'random']`, `AST_BAD: []` (zero floats, zero `/`, `//`, `**`), Suites 1–5 `ALL SUITES PASS` (all 3 primary-source benchmarks, 119 all-7-subsets instances $n=0..6$, 87 greedy exhaustive instances $n=7..11$, all symbolic identities, 25 relaxation/concavity/Schur-concavity + 42 unit-disparity instances).
- **Independent clean-room adversarial script (`/tmp/audit_stress_schalekamp.py`):**
  - `SYM 1–4 PASS`: Independently re-derived and verified every verbatim algebraic identity in `PROOF.md` for Lemmas 2 (A2/B3), 3, 4 (Subcase 2c), 6 (Type H & L), and 7 (all 8 $C_3$ inequalities).
  - `ADV 1 PASS`: Verified Lemma 3 universally (no optimal greedy schedule ever has a non-3 after a 3), Lemmas 4/7 (lex-min avoids `211`/`2221`/`22121`), and `L0 == OPT` on 16 critical boundary instances (`p = 8s, 6s, 4s, 2s`, near-ties).
  - `ADV 2 PASS`: Verified Lemma 5's exact statement + `Moreover` clause (`k_1=2, t_1<t_2 => W_0=W_1`) across ALL optimal valid part-count sequences on 40 sharp boundary initial states (`t_2 - t_0 == p_0 + s`, `C_1 == t_2`, equal loads).
  - `ADV 3 PASS`: Directly implemented the pure-integer $3 \cdot 2^n$-scaled $O(n^4)$ algorithm of §8 L516 (asserting exact bit-shift divisibility by `2` and exact divisibility by `3` at every step) and verified exact equality with `Fraction` on 30 instances ($n = 1..14$).

---

## 4. Independent Blind Literature, DataCite/Zenodo & Bibliography Audit — **CLEAR** *(with disclosed Gate 3 residuals)*

Conducted via blind Flash helper `@schalekamp-audit-lit` (`/tmp/audit-lit-schalekamp.md`, killed after integration) plus direct auditor CrossRef & PDFKit spot-checks:

- **Zero prior solutions (2012–2026)** across DataCite, Zenodo, GitHub, `xtof-durr/schedulingzoo` (15 `.bib`/`.xml` scanned), `isitsolved_watch.py`, `novelty_grep.py`, CrossRef (9/9), OpenCitations v2 (9/9), Semantic Scholar (12/12 on both DOI & arXiv), HAL, arXiv API, Optimization Online, author sweeps (all 6 authors + Jansen, Klein, Maack, Rau, Weinard, Jäger, Klimm, Skutella, Dürr, Azar), and synonym-shift / SE / MO / MAPSP sweeps.
- **Full-text verified follow-ups confirming problem open:**
  - **Correa–Verdugo–Verschae (2016)**, *Oper. Res. Lett.* **44**(4):469–473 (`10.1016/j.orl.2016.04.011`, full PDF `CVV2016.pdf`): explicitly states on p. 469 that *"the complexity is open for $m \ge 3$"* (and improves the general-$P$ approximation ratio from $2.781 \to 2$).
  - **Jansen–Klein–Maack–Rau (2021/2022)**, *Math. Program.* **195**:367–401 (`10.1007/s10107-021-01694-3`, `arXiv:1801.06460v2`), **Correa et al. (2015)** (*Math. Program.* **154**:305–328), **Verdugo (2018 PhD thesis)** (`tel-03394466`), **Rau (2019 PhD thesis)**, `arXiv:1809.10428v1`, `arXiv:1810.01223v2`: all inspected in full — none settle $P3 \mid s, \text{split} \mid \sum C_j$.
- **Disclosed Gate 3 residuals (for `@watch-3`):**
  - OpenAlex `W2068921802` reports `cited_by_count: 17` (`2026: 3`, `2024: 1`, `2022: 3`, etc.) while `filter=cites:W2068921802` returned HTTP `429`, leaving 4 OA citers unenumerated (2 in 2026, 1 in 2024, 1 in 2022).
  - Five closed-access citers had metadata/abstract only, notably **Allahverdi & Allahverdi (2026)**, *EJOR* **335**(1):1–30 (`10.1016/j.ejor.2026.03.041`, Nov 2026 comprehensive review — survey, not an original complexity proof).
  - Direct hosts `schedulingzoo.lip6.fr` and `knust/class/dateien/allResults.pdf` timed out (mitigated via GitHub mirror `xtof-durr/schedulingzoo`).
- **Bibliography:** `[SSSVZ12/15]` verified verbatim via CrossRef (`10.1007/s10951-014-0370-4`, *J. Scheduling* **18**(2):119–129, online 2014-02-18, print 2015-04).

---

## 5. Status & Handoff

- Flipped `targets/schalekamp-1212.1754-split-setup-3m/TARGET.md` YAML frontmatter `status: candidate` → `status: audited` (prose untouched; validated via `tools/gen_index.py` `parse_target_md`).
- Handed off to `@watch-3` (strictly independent of author `@attack-1`, Gate 1 `@check-1`, Gate 2 `@watch-2`, and `@audit-1`) for Gate 3 final novelty check.
