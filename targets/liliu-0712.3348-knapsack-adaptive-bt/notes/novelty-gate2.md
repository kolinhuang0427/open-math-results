# Gate 2 Novelty Receipt — `liliu-0712.3348-knapsack-adaptive-bt`

- **Checked UTC:** `2026-12-12T02:43:35Z–02:45:30Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found improving adaptive BT / pBT lower bounds for Simple Knapsack beyond `Ω(2^{(0.694-ε)n}/√n)` exact (`0712.3348v2` / *TCS* 2010) or `Ω((1/ε)^{0.420})` `(1-ε)`-approximation (`cs/0606064` / TAMC 2007), or proving `2^{(1-o(1))n}` semi-revocable lower bounds.
- **Metadata correction note (do NOT edit `TARGET.md`):** Crossref confirms `W2057373223` (`DOI:10.1016/j.tcs.2009.12.004`, March 2010, 5 citations) is ***Theoretical Computer Science***, not *J. Comb. Optim.*. Also ABBIIMP journal version is *computational complexity* 2011 (`DOI:10.1007/s00037-011-0028-y`, 15 CR / 17 S2 citations); CCC 2005 is `DOI:10.1109/ccc.2005.32` (12 CR citations); TAMC 2007 is `DOI:10.1007/978-3-540-72504-6_57`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0712.3348"`, `"cs/0606064"`, `"0606064"`, `"ABBIIMP"`, `"adaptive BT"`, `"Simple Knapsack"`, `"backtracking"`, `"0.694"`, `"0.420"`.
   - Result: 0 relevant hits (only unrelated `NonbacktrackingKemeny`, `RegexCorrectness`, `Backtracking.lean`, `0.420` table entry in `posed-active.md`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0712.3348"`, `"cs/0606064"`, `"Simple Knapsack"`, `"adaptive BT"`, `"Knapsack"`, `"backtracking"`.
   - Result: 0 relevant hits (`IIS-O-5392` *"Exponential Algorithms for Knapsack"* is open/unsettled, unrelated to pBT width lower bounds; knot/pinch reports unrelated).
3. **GitHub Live Search (`gh search code`):**
   - Queries: `"0712.3348"`, `"0606064" "knapsack"`, `"adaptive BT" "knapsack"`, `"semi-revocable" "knapsack"`, `"0.694" "knapsack" "backtracking"`.
   - Result: 0 relevant hits (only `arxiv_meta` / `ProfPedia` / `SmartSHAP` listings of `0712.3348`, `toulbar2` BTD-HBFS, Fibonacci `2^{0.694n}`).
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"knapsack" AND (all:"adaptive BT" OR all:"pBT" OR all:"backtracking model")` -> only `0712.3348v2` and `cs/0606064v1`.
   - `all:"knapsack" AND all:"Alekhnovich" AND all:"Borodin"` -> 0 results.
5. **Citation Tracking:**
   - **OpenAlex:** `W2949373543` (`0712.3348`) `cited_by_count=0`; `W2057373223` (*TCS* 2010) `cited_by_count=5`; `W1891730074` (TAMC 2007) `cited_by_count=3`. (Subsequent OA citer list fetch returned HTTP 429; Gate 1 receipt logged all 5 citers of `W2057373223`: 3 metaheuristics, 1 hybrid DP, 1 counting exact SAT.)
   - **Crossref:** `10.1007/s00037-011-0028-y` (15 cites), `10.1109/ccc.2005.32` (12 cites), `10.1016/j.tcs.2009.12.004` (5 cites), `10.1145/3789281.3789291` (Oct 2026 ACM *Algorithms* textbook/chapter, 0 cites).
   - **Semantic Scholar:** `ARXIV:cs/0606064` (2 cites: `0712.3348` and Zhou–Sun–Wang 2014 counting exact SAT). `DOI:10.1007/s00037-011-0028-y` (17 cites — all 17 titles screened). `ARXIV:0712.3348` and S2 search returned HTTP 429.
6. **Web Search (`google_search`, 20 queries across 4 batches):**
   - Covered `0712.3348`, `cs/0606064`, `ABBIIMP` (`TR09-038`, *CC* 2011, CCC 2005), `semi-revocable knapsack`, `0.694`/`0.6942`/`0.438`, `pBT knapsack`, `Borodin pBT`, `Buresh-Oppenheim Davis Impagliazzo`, `Bompadre`, `Jukna`, `IIS-O-5392`, and the 4 closest S2 citers of ABBIIMP11.

## Near Misses Reviewed

- **Jukna (2014/2015), *"Limitations of Incremental Dynamic Programming"*:** Studies incremental DP / dynamic branching programs; proves `Ω(nK log K)` wires for exact Knapsack and `n/ε` to `n^3/ε` subproblems for `(1+ε)`-approximation. Different model (not adaptive pBT width vs `n` or `1/ε`).
- **Buresh-Oppenheim, Davis & Impagliazzo (2011), *"A Stronger Model of Dynamic Programming Algorithms"* & Davis–Impagliazzo (2009), *"The Power of Free Branching..."*:** Generalize pBT to pBP (memoization); no improved Simple Knapsack width lower bound `> 2^{0.694n}` or `(1/ε)^{>0.420}` found in snippets.
- **Drucker, Nederlof & Santhanam (*ESA 2016*), *"Exponential Time Paradigms Through the Polynomial Time Lens"*:** Parameterized complexity separation between branching and DP / disjunctive DP / parity compression; does not prove adaptive pBT Knapsack lower bounds.
- **Upadhyay et al. (*IEEE CICT 2025*), *"Efficient Pruning in Subset Sum Backtracking Using Residual Sum Checks"*:** Practical pruning heuristic (worst case still `2^n`), not a complexity lower bound.
- **Angelopoulos / Borodin / Boyar et al. (`1608.03182`, `1910.00868`):** Priority algorithms with width/advice; survey ABBIIMP05 without improving Simple Knapsack adaptive pBT lower bounds.

## Uncovered Gaps

- OpenAlex citer listing and Semantic Scholar `ARXIV:0712.3348` / search returned HTTP 429 during this run; all 17 S2 citers of `10.1007/s00037-011-0028-y` were fetched and screened, while `10.1109/ccc.2005.32` returned null/empty in S2.
- Full body text of *TCS* 2010 (`10.1016/j.tcs.2009.12.004`), Davis–Impagliazzo (2009), and `10.1145/3789281.3789291` (Oct 2026 *Algorithms* chapter) were not directly inspected.
- X/Twitter and non-English / unindexed preprints not directly browsed.
