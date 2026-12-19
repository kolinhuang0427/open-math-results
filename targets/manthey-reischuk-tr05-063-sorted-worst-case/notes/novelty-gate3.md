# Gate 3 Final Novelty Receipt — `manthey-reischuk-tr05-063-sorted-worst-case`

- **Checked UTC:** `2026-12-12T01:04:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior disproofs of `TR05-063` Conj. 9.1 / Rev #2 Conj. 30 across all checked sources)
- **Exact Statement:** Bodo Manthey & Rüdiger Reischuk (`ECCC TR05-063`, June 2005, §9 Conj. 9.1 p. 30; Rev #2 `2006-09-29`, Conj. 30 p. 29; *ISAAC 2005* `doi:10.1007/11602613_49`; *TCS* 378(3):483–492, 2007, `doi:10.1016/j.tcs.2007.02.035`): disproof of both `height-perm_p(σ) ≤ height-perm_p(σ_sort^n)` and `height-alter_p(σ) ≤ height-alter_p(σ_sort^n)` at minimum length $n = 4$ (for every $p \in (0, 1)$, via $\sigma^* = (1, 4, 2, 3)$) and for every $n \ge 4$ (via zigzag $zz_n$, small $p > 0$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 283 `github/`):**
   - Terms: `"TR05-063" "tcs.2007.02.035" "11602613_49" "Manthey" "Reischuk" "sorted sequence" "zigzag" "perm_p" "alter_p" "worst-case input"` -> `11` unrelated hits (`ParityZigzag.lean`, `null_layer_audit/zigzag.py`, `trureturing` `Zigzag`, `2612.01286` Hirzebruch zigzag multiplicities). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR05-063" "Manthey" "Reischuk" "sorted sequence" "binary search tree"` -> first three empty `{}`; last two return unrelated entries (`IIS-O-5350`, `IIS-O-1267` Splay Trees, etc.). **0 collisions.**
3. **ECCC Live Primary Page & Rev #1 Verification:**
   - `https://eccc.weizmann.ac.il/report/2005/063/`: confirmed still at Revision #2 (`29th September 2006`).
   - Verified `TR05-063` Rev #1 PDF line *"the lower bound is obtained for the sorted sequence, which is not the worst"*: confirmed it refers strictly to *"the expected number of left-to-right maxima under partial permutation"*, **NOT** BST height (BST height remains conjectured maximized by $\sigma_{\mathrm{sort}}^n$ in Conj. 9.1 / Conj. 30).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `manthey|reischuk|tr05-063|smoothed.*tree|binary search tree` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"smoothed analysis" AND all:"binary search tree"'` -> `0` results.
   - Checked `arXiv:0904.3898` abstract (*On Smoothed Analysis of Quicksort and Hoare's Find*, orthogonal).
5. **Citation Counts & Closing Gate 2 Metadata:**
   - ***TCS* 2007 (`doi:10.1016/j.tcs.2007.02.035`):** `CR=22`, `OC=23`, `OA W2157661221 c=36` (unchanged since Gate 2, which checked `S2 37/37` citers).
   - ***ISAAC* 2005 (`doi:10.1007/11602613_49`):** `CR=2`, `OC=2`, `OA W1504119404 c=6`.
   - ***MFCS* 2008 (`doi:10.1007/978-3-540-85238-4_38`):** `CR=3`, `OC=4`, `OA W264197046 c=6`.
   - Checked OA abstracts of `10.1524/itit.2011.0654` (Manthey survey) and `10.1145/2229163.2229174` (Damerow et al. left-to-right maxima under additive noise).
6. **Live GitHub Search (`gh search code`):**
   - `'"TR05-063" "sorted"'`, `'"height-perm" "height-alter"'`, `'"1,4,2,3" "binary search tree" "smoothed"'` -> `0` hits.
7. **Web Search (`google_search`, 5 queries):**
   - `"Smoothed Analysis of Binary Search Trees" "sorted" "worst" OR "counterexample" OR "not"`
   - `"10.1016/j.tcs.2007.02.035" "sorted" OR "Conjecture" OR "counterexample"`
   - `"Manthey" "Reischuk" "binary search" "zigzag" OR "1, 4, 2, 3" OR "n=4"`
   - `"itit.2011.0654" OR "Smoothed Analysis" "Manthey" "height-perm" OR "height-alter"`
   - `"the lower bound is obtained for the sorted sequence, which is not the worst"` (context verified via PDF above) + `"Conjecture 30" "Manthey" "Reischuk" "sorted"`
   - Result: **0 prior disproofs.**

## Uncovered Gaps

- Full texts of paywalled `Manthey–Reischuk 2011` (`10.1524/itit.2011.0654`), `Manthey 2005` GI summary, and `Damerow et al. TALG 2012` (`10.1145/2229163.2229174`) were not read in full (abstracts indicate distinct topics).
- Note scope caveats in `TARGET.md`: does **not** refute asymptotic Conjectures 9.2/9.3 or asymptotic $(1+o(1))$-optimality of $\sigma_{\mathrm{sort}}^n$ for fixed $p \in (0, 1)$ as $n \to \infty$.
- `AUDIT.md` Pass-2 PASS (`0` blocking, `0` minor defects).
