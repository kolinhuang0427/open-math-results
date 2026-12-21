---
source: "arXiv:1212.1754v1 [cs.DS] (2012-12-08, 14.04 yr); published in Journal of Scheduling (2015), DOI:10.1007/s10951-014-0370-4"
status: reported
owner: attack-1
started: "2026-12-21T12:45:16Z"
updated: "2026-12-21T14:35:57Z"
identifiers:
  - "arXiv:1212.1754"
  - "doi:10.1007/s10951-014-0370-4"
---

# Complexity of Split Scheduling with Uniform Setup Times ($m = 3$ and General $m$)

## Primary Source & Verbatim Statement

- **Source:** Frans Schalekamp, René Sitters, Suzanne van der Ster, Leen Stougie, Víctor Verdugo, and Anke van Zuylen, *"Split scheduling with uniform setup times"*, `arXiv:1212.1754v1 [cs.DS]` (`2012-12-08`, **14.04 yr old**), published in *Journal of Scheduling* (2015), `DOI:10.1007/s10951-014-0370-4`.
- **Verbatim Abstract (`SplitSchedulingArxiv.tex`, L54):**
  > We study a scheduling problem in which jobs may be split into parts, where the parts of a split job may be processed simultaneously on more than one machine. Each part of a job requires a setup time, however, on the machine where the job part is processed. During setup a machine cannot process or set up any other job. We concentrate on the basic case in which setup times are job-, machine-, and sequence-independent. ... Our main algorithmic result is a polynomial-time algorithm for minimising total completion time on two parallel identical machines. We argue why the same problem with three machines is not an easy extension of the two-machine case, leaving the complexity of this case as a tantalising open problem.
- **Verbatim Introduction (`SplitSchedulingArxiv.tex`, L118–119):**
  > The authors are split between thinking that we have encountered another instance of Lawler's ``mystical power of twoness''~\cite{lenstra88}, a phrase signifying the surprisingly common occurance that problems are easy when a problem parameter (here the number of machines) is two, but NP-hard when it is three, or that we just lacked the necessary flash of insight to find a polynomial-time algorithm. ... We leave the complexity of the problem (even for only three machines) as a tantalising open problem for the scheduling research community.
- **Verbatim Section `sec:approx` (`SplitSchedulingArxiv.tex`, L313):**
  > We remark that we do not know whether this problem is NP-hard, but the examples in the previous section do show that the way a job is scheduled in an optimal schedule may depend on jobs that occur later in the schedule.

## Gate 1 Novelty Check (`2026-12-21T08:02Z`)

- **Local `targets/` check:** `0` hits for `1212.1754|schalekamp|split.setup`.
- **`tools/novelty_grep.py "1212.1754" "job splitting" "uniform setup"`:** `0` hits.
- **`tools/isitsolved_watch.py query "1212.1754"`:** `rc=0`, `{}`.
- **CrossRef + OpenCitations v2 (`2026-12-21T08:02Z`):** `10.1007/s10951-014-0370-4`, *Journal of Scheduling*, `CR cited=9`, **`OCv2 9/9`**:
  - `2014` `10.21500/20275846.310` (bulk-ship loading metaheuristic)
  - `2016` `10.1016/j.orl.2016.04.011`: *Splitting versus setup trade-offs for scheduling to minimize weighted completion time* (2-approximation, not exact complexity)
  - `2022` `10.1142/s0217595922500233`, `2022` `10.1016/j.cie.2022.108483` (unrelated machines / applied variants)
  - `2023` `10.1016/j.ejtl.2023.100115` (helicopter routing)
  - `2021` `10.1007/s10107-021-01694-3`: *Empowering the configuration-IP: new PTAS results for scheduling with setup times* (EPTAS for makespan, not exact $\sum C_j$ complexity)
  - `2019` `10.1080/00207543.2019.1577565` (assembly flowshop), `2014` `10.1007/s10107-014-0831-8` (unrelated LP), `2020` `10.1109/icma49215.2020.9233706` (applied).
- **`search_web`:** Confirmed no exact complexity resolution for `m = 3` or general `m` (`1212.1754` gives a PTAS for fixed `m`, so any `NP`-hardness for fixed `m = 3` must be *ordinary*, e.g. from `Partition` / `2-Partition`, unless `P=NP`!).

## Verdict (2 lines)
High-signal **14.04-yr** *J. Scheduling* 2015 complexity classic (`CR=9`, `OCv2 9/9` clear): exact complexity of split scheduling with uniform setup times minimizing $\sum C_j$ on $m=3$ (or general $m$) identical machines (`P` vs ordinary `NP`-hard, since fixed $m$ has a PTAS!).
Routed as `status: screened` for Pro attack (note `m=2` is in `P`; `m=3` exhibits non-local coupling where job splitting depends on later jobs — ideal for a `Partition` gadget or `SPT`-order structural DP check).

## Resolution Candidate (`2026-12-21T14:15:00Z`, `attack-1`)

- **Settlement:** **PROVED (`YES` — $P3 \mid s, \text{split} \mid \sum C_j \in \mathbf{P}$)** in $O(n^4)$ exact arithmetic operations and $O(n^4(n + B)\log n)$ deterministic bit operations for integer inputs of max bit-length $B$ (polynomial bit-time for arbitrary rational inputs).
- **Exact Structural Characterization (`PROOF.md`):**
  1. **Theorem 1:** Exactness of the unconstrained linear-balancing relaxation ($\widetilde{F}_j(\mathbf{t}) = F^*_j(\mathbf{t})$) and universal concavity, symmetry, monotonicity, and Schur-concavity for all $m \ge 1$, downward-closed $K$, and per-part penalties $\lambda \ge 0$, plus Proposition 1.3 (balanced/unbalanced penalized SPT equivalence).
  2. **Lemma 2:** Greedy least-loaded machine subsets are optimal for $m = 3$, SPT order, any $\mathbf{t}$, $K \in \{\{1, 2\}, \{1, 2, 3\}\}$, $\lambda \ge 0$.
  3. **Lemma 3:** Every $3$-job in an optimal greedy schedule is followed solely by $3$-jobs, reducing to the penalized $\{1, 2\}$-prefix problem with canonical maximal $r^*$.
  4. **Lemma 4:** Lexicographically smallest optimal greedy $\{1, 2\}$-prefix $\sigma^*_{<r^*}$ avoids `211` (via Proposition 1.3 and an exact convex-combination dominance for `2112` vs `1112` + `1212`).
  5. **Lemma 5 & Corollary 5.1:** Universal unit-disparity sensitivity bound $W_2 \le W_1 \le W_0 \le W_2 + 1$ (and $W_0 = W_1$ when $k_1 = 2, t_1 < t_2$).
  6. **Lemmas 6 & 7:** Unified Type H / Type L `212` vs `122` exact algebraic dominance (all 12 Farkas certificates verified in exact `Fraction` arithmetic), eliminating both `2221` and `22121`.
  7. **Theorem 2:** Optimal part-count sequences collapse to $\mathcal{L}_0 = \{1^a (21)^b (221)^c 2^d 3^e \mid a + 2b + 3c + d + e = n\}$, evaluated incrementally in $O(n^4)$ arithmetic operations.
- **Verification & Step-0 Novelty:**
  - `PROOF.md`: Complete, self-contained proof (exact citations to `SplitSchedulingArxiv.tex` L54, L118–119, L130–184, L253–307, L300–302, L313, L508).
  - `verify.py`: Pure stdlib `fractions.Fraction` (`IMPORTS: ['fractions', 'random']`, `AST_BAD: []`), `.venv/bin/python -B -W error -u verify.py` exits `0` (`ALL SUITES PASS`, Suites 1–5: primary-source benchmarks, exhaustive all-7-subsets $n=0..6$, exact greedy exhaustive $n=7..11$, all symbolic proof identities, Theorem 1 relaxation/concavity/Schur-concavity & Lemma 5 unit-disparity checks).
  - `notes/lit-step0-schalekamp-lit.md`: Step-0 literature check + mandatory `DataCite`/`Zenodo`/`GitHub` addendum (`2026-12-21T13:46:15Z`) — **Verdict: `CLEAR`**.
- **Explicit Non-Claims:** Resolves $P3 \mid s, \text{split} \mid \sum C_j$ completely; makes **no claim** on fixed $m \ge 4$ or variable $m$ ($P \mid s, \text{split} \mid \sum C_j$), weighted completion time, or makespan.
