# Gate 3 Final Novelty Receipt — `hdj-1108.3779-pagerank-pri-exp`

- **Checked UTC:** `2026-12-12T01:49:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior disproofs of `PRI` polynomiality on simple, unweighted, unit-cost, strongly connected, non-zapping `PRO` across all checked sources)
- **Exact Statement:** Romain Hollanders, Jean-Charles Delvenne & Raphaël M. Jungers (`arXiv:1108.3779v1`, Aug 2011; submitted to *SODA 2012*), §3 Conjecture 1 (`ll. 385–392`): explicit simple, unweighted, unit-cost ($W_{i,j} = K_{i,j} = 1$), strongly connected `PRO` family $\mathcal{G}_d$ ($f_d = 16d + 1$ free edges, $\le 1$/vertex, $|\mathcal{V}_d|, |\mathcal{E}_d| = O(d^5)$) on which `PRI` executes $\ge 5(2^d - 2) = \Omega(2^{f_d/16}) = 2^{\Omega(|\mathcal{V}_d|^{1/5})}$ iterations (crediting `Zhong–Ye arXiv:2609.40147v3` for the binary-counter DMDP template).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files across `watch/snapshots/` incl. Sweep 285):**
   - Targeted terms: `"1108.3779" "0911.2280" "Hollanders" "Delvenne" "Jungers" "PageRank Iteration" "2609.40147" "j.dam.2014.01.007"` -> **`0` lines across `0/453` files**. **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1108.3779" "0911.2280" "Hollanders" "PageRank Iteration" "2609.40147"` -> four empty `{}`; `Hollanders` returns 1 unrelated entry (`IIS-C-2443` Holland's 1977/1984 problems). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `pagerank|hollanders|delvenne|jungers|1108\.3779|2609\.40147` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:PageRank AND (all:"policy iteration" OR all:"free edges" OR all:PRI) AND all:exponential'` -> `1` result (`1108.3779v1` itself, unchanged since `2011-08-18`).
5. **OpenAlex Metadata Check:**
   - `arXiv:2609.40147` (`Zhong–Ye`): `OA c=4` (*Policy Iteration Is Not Polynomial for Deterministic Markov Decision Processes: The Price of Algorithmic Anarchy*); Google search confirms citers (`2610.02131` RMDPs, deterministic zero-sum games) are orthogonal to `PageRank`/`PRO`/`PRI`.
   - `OA cites:W1646973669`, `OA cites:W2026950860`, and `S2 ARXIV:1108.3779` still returned HTTP `429` during Gate 3.
6. **Live GitHub Search (`gh search code`):**
   - `'"1108.3779" "exponential"'`, `'"PageRank Iteration" "exponential"'`, `'"Hollanders" "PRI" "PRO"'` -> `0` hits.
7. **Web Search (`google_search`, 5 queries):**
   - `"Policy Iteration is well suited to optimize PageRank" "exponential" OR "counterexample" OR "disproved"`
   - `"1108.3779" "exponential" OR "disprove" OR "lower bound"`
   - `"PageRank Optimization" "unit cost" OR "unweighted" "exponential" "policy iteration"`
   - `"Goenka" "policy iteration" "PageRank" OR "PRO"`
   - `"2609.40147" OR "The Price of Algorithmic Anarchy" "PageRank" OR "PRO" OR "PRI" OR "1108.3779"`
   - Result: **0 prior disproofs** (recall Gate 2 read Hollanders's full 2.7 MB PhD thesis, full `MTNS12` PDF [`0, -1` costs], `AlgoTel` [`+1, -1` costs], `CDC12`, `MTNS14`, `2609.40147v3` HTML, and `OC 37/37` of `DAM 2014`).

## Uncovered Gaps

- `OA cites:W1646973669` (`c=4` for `1108.3779`), `OA cites:W2026950860` (`c=68` for `0911.2280`), and `S2 ARXIV:1108.3779` returned HTTP `429` in both Gate 2 and Gate 3 (`OC=37/37` of `DAM 2014` was cleared in Gate 2).
- Scope caveats: constant teleportation/zapping $\alpha = \Omega(1)$ and $\le 2$ vertices with free edges remain outside this disproof; `MTNS12` (`0, -1` costs), `AlgoTel` (`+1, -1` costs), `CDC12`, and `Zhong–Ye arXiv:2609.40147v3` are properly credited/distinguished.
- `AUDIT.md` Pass-2 PASS (`0` blocking, `0` minor defects).
