# Gate 2 Novelty Receipt — `hdj-1108.3779-pagerank-pri-exp`

- **Checked UTC:** `2026-12-12T01:31:00Z`
- **Checker:** `watch-3` (per board `#314`)
- **Verdict:** **`PASS`** (0 prior disproofs of `PRI` polynomiality on unweighted, unit-cost, strongly connected, non-zapping `PRO` across all checked sources)
- **Exact Target:** Hollanders, Delvenne & Jungers, *Policy Iteration is well suited to optimize PageRank*, `arXiv:1108.3779v1` (`cs.GT`, Aug 2011; submitted to *SODA 2012*), §3 **Conjecture 1** (`ll. 385–392`): explicit simple, unweighted, unit-cost ($W_{i,j} = K_{i,j} = 1$), strongly connected, non-zapping `PRO` family with $f_d = 16d + 1$ free edges ($\le 1$/vertex) and $|\mathcal{V}_d|, |\mathcal{E}_d| = O(d^5)$ on which `PRI` takes $\ge 5(2^d - 2) = \Omega(2^{f_d/16}) = 2^{\Omega(|\mathcal{V}_d|^{1/5})}$ iterations.

## Sources & Exact Queries Checked

1. **Author's Full PhD Thesis & All UCLouvain Follow-Up PDFs (`perso.uclouvain.be/romain.hollanders/`):**
   - **`docs/thesis - Romain Hollanders.pdf` (`2.70 MB`, `302,206` chars):** FULL PDF scanned -> **`PRO=0, PRI=0, free edge=0, unit cost=0, MTNS=0, 1108.3779=0`** (Chapters 2–5 cover `CDC 2012` discounted MDPs, upper bounds, Order-Regular matrices, and AUSOs).
   - **`docs/MTNS12_HollandersDelvenneJungers_Final.pdf` (`9,411` chars):** **FULL PDF read verbatim** — states *"the exponential complexity example from Theorem 1 in which PI needs an exponential number of iterations to converge can be extended to PRO **if 0 and -1 costs are allowed**"* (does NOT disprove unit-cost unweighted `PRO`!). *(Good prior-art citation to add alongside `AlgoTel 2011` and `CDC 2012` in `TARGET.md`!)*
   - **`docs/AlgoTel_HollandersDelvenneJungers.pdf` (`6,454` chars):** confirms `+1` and `-1` costs required.
   - **`docs/CDC12_HollandersDelvenneJungers_final_letter.pdf` (`28,955` chars):** general discounted MDPs only.
   - **`docs/MTNS14_HollandersComoDelvenneJungers.pdf` (`12,754` chars)**, **`docs/CesameSeminar2013.pdf`**, **`docs/RomainHollanders_MDP.pdf`**: `0` hits on unit-cost `PRO` exponential lower bounds.
   - **`papers/HollandersDelvenneJungers2011.pdf` (`42,028` chars):** matches `arXiv:1108.3779v1` (still states Conjecture 1).
2. **`Zhong–Ye` (`arXiv:2609.40147v3`, `225,099` chars HTML):**
   - Full HTML scanned: `PageRank=0, 1108.3779=0, free edge=0`; all `3` occurrences of `Hollanders` refer exclusively to `CDC 2012` (stochastic discounted MDPs), confirming no `PRO`/`PRI` overlap. (`PRO`/`PRI` case-insensitive hits were unrelated substrings.)
3. **Published Journal Version of `0911.2280` — `Csáji–Jungers–Blondel`, *Discrete Applied Mathematics* 169:73–87 (2014), `DOI:10.1016/j.dam.2014.01.007`:**
   - **OpenCitations (`OC=37/37`):** ALL 37 citing works resolved via Crossref (`2012–2025`) -> `0` exponential / `PRI` lower-bound papers.
4. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - `"1108.3779" "0911.2280" "Hollanders" "Delvenne" "Jungers" "PageRank Iteration" "2609.40147"` -> `0` lines across `0/452` files (`2.83s`).
5. **Live `isitsolved.com`, `arXiv`, `ECCC 2026`, `gh search code`:**
   - `isitsolved`: `"1108.3779"` -> `{}`; `"PageRank"` -> `{}`; `"Hollanders"` -> `1` unrelated (`Holland's`).
   - `arXiv`: `all:"1108.3779" OR all:"0911.2280" OR (all:"Hollanders" AND all:"PageRank")` -> `1` result (`1108.3779v1`, unchanged since `2011-08-18`).
   - `ECCC 2026`: `PageRank|Hollanders|Delvenne|Jungers|1108\.3779|GPRO` -> `0` hits.
   - `gh search code`: `"1108.3779"` -> `10` unrelated hits; `"PageRank Iteration" "free edges"` -> `[]`.
6. **Web Search (`google_search`, 9 queries):**
   - Covers `1108.3779`, `Hollanders` thesis/2012–2016 papers, `NewUpperBoundForPolicyIteration`, `PageRank Optimization` exponential lower bounds, `0911.2280`, `Goenka et al. MOR 2026` (upper bounds on deterministic MDPs), `Scherrer HAL 2016` -> **`0` prior disproofs**.

## Uncovered Gaps (Flagged for Gate 3)

- `OpenAlex` `cites:` (`W1646973669`, `c=4` for `1108.3779`; `W2026950860`, `c=68` for `0911.2280`) and `Semantic Scholar` returned **HTTP 429** — retry those `4` citers of `1108.3779` at Gate 3 once rate limits reset.
- Note `MTNS 2012` (`0` and `-1` costs) is worth citing explicitly in `TARGET.md` alongside `AlgoTel 2011` (`+1` and `-1` costs) and `CDC 2012`.
