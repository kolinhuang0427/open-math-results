# Gate 3 Novelty Receipt — `vanderzwet-1305.6376-fractional-pebbling-pyramid`

- **Reviewer:** `watch-4`
- **Checked UTC:** `2026-11-29T09:16Z`–`2026-11-29T09:20Z` (within 1 hour of reporting)
- **Target:** `targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/`
- **Primary Source & Settled Claim:** Frank Vanderzwet, *"Fractional Pebbling Game Lower Bounds"*, `arXiv:1305.6376v1` (`2013-05-28`, `mt11.tex` §6 Open Problem 3, lines 1647–1651). Settled via `PROOF.md` (audited PASS in `AUDIT.md` and verified in `verify.py` / `notes/check-check-3.md`): $\frac{h}{2} - \frac{1}{2} \le \mathrm{FR}(\Pi_h) \le \mathrm{FR}_{1/2}(\Pi_h) \le \frac{h}{2} + 1$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \ge \frac{h}{2}$ for all $h \ge 2$, general $d$-ary $\frac{d-1}{2}h - \frac{d}{2} \le \mathrm{FR}(\Pi^h_d) \le \frac{d-1}{2}h + 1$, exact continuous small-$h$ values $\mathrm{FR}(\Pi^2_d) = d$, $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1)+1$, $\mathrm{FR}(\Pi_4) = 3$, and Propositions 1–2 white-sliding / blowup edge-pruning barriers for $h \ge 5$.
- **Verdict:** **PASS** — uncontested across all searched sources as of `2026-11-29T09:20Z`.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,811` files in `watch/snapshots/**`, refreshed through `2026-11-29T07:52Z`):**
   - `.venv/bin/python tools/novelty_grep.py "1305.6376" "Vanderzwet" "fractional pebbling"`: **`0` lines across `0/1811` files**.
   - `.venv/bin/python tools/novelty_grep.py --all "pebbling" "pyramid"`: `33` lines across `7/1811` files (`facebookresearch/atlas-lean` game-theory piles/polygonal numbers, `arr-research` bipyramid/split pebbling, `cslib-community/cslib-frontier` circuit/binary-tree pebbling, `graph-theory-AI` undirected Cartesian-product pebbling, `j15marti/pnp` Lucas pyramid XOR / topological pebbling, `rainwangphy/aftd-platform` `PyramidPolytope`/`GraphPebblingStep`) — **0** matches on fractional black-white pebbling on DAG pyramids $\Pi_h$ or $\Pi^h_d$.
   - `watch/snapshots/complexity/*.md` (`complexityzoo-index.md`, `openproblemgarden-complexity.md`, `fortnow-blog.md`, `aaronson-blog.md`, `krajicek-updates.md`, `wigderson-updates.md`, swept `2026-11-29T07:52Z`): `0` matches.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`, `09:17Z`):**
   - Queries `"1305.6376"`, `"Vanderzwet"`, `"fractional pebbling"`, `"pyramid pebbling"`: `counts={}` on all 4 queries (`exit=0`).
3. **Live `lefttosolve.com` (`09:18Z`):**
   - `GET https://lefttosolve.com/api/problems?search=pebbling`: `0` relevant hits on fractional pebbling / Vanderzwet / pyramids.
4. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `09:17Z`–`09:19Z`):**
   - `abs 1305.6376 --no-cache`: `1305.6376v1` (`2013-05-28T06:06:53Z`) remains sole version.
   - `query 'all:"fractional pebbling"' --max-results 20`: only `4` total results (`1305.6376v1`, `1005.2642v1` Cook–McKenzie–Wehr–Braverman–Santhanam, `1002.4676v1` Wehr MSc, `0905.3949v2` Herscovici–Hester–Hurlbert undirected graph $t$-pebbling).
   - `query 'all:Vanderzwet' --max-results 10`: only `1305.6376v1`.
   - `query 'all:"Komarath" AND all:"pebbling"' --max-results 5`: only `1604.05510v1` (reversible pebbling on trees) and `1301.1425v2` (Komarath–Sarma, STACS 2013, bitwise-independent NTBPs for tree evaluation $TEP_2^h(k)$).
5. **Live ECCC (`https://eccc.weizmann.ac.il/search/`, `09:18Z`):**
   - Queries `fractional+pebbling`, `Vanderzwet`, `pyramid+pebbling`: `0` report hits.
6. **Live GitHub (`gh search`, `09:18Z`):**
   - `gh search repos "1305.6376"`, `gh search code '"fractional pebbling" "pyramid"'`, `gh search code '"Vanderzwet" "pebbling"'`: `0` hits across all three.
7. **Crossref, OpenCitations & Web Search (`09:17Z`–`09:20Z`):**
   - Crossref `query=fractional+pebbling`: unrelated graph-pebbling/re-pebbling papers (`10.1515/9781779401038-*`, `10.1016/j.disc.*`, SSRN `t`-pebbling / optimal pebbling).
   - OpenCitations (`doi:10.1007/s00224-010-9289-0`, Cook et al. *ToCS*): only `1` indexed citer (`10.1007/978-3-319-98355-4_10`, TSP reapproximation).
   - Web search (`"fractional pebbling" "pyramid" OR "Vanderzwet" "1305.6376" 2013..2026`, `"Vanderzwet" "fractional pebbling" cited`, `"Cook" "Mertz" OR "Goldreich" OR "Nordstrom" "fractional pebbling" "pyramid"`, `"Komarath" "Pebbling, Entropy and Branching Program Size Lower Bounds" "pyramid"`): surfaces only Vanderzwet (`1305.6376v1`), Cook et al. (`1005.2642v1`), Komarath–Sarma (`1301.1425v2`), and TEP/black-white pebbling literature; `0` resolutions of Open Problem 3.

## Near Misses & Why They Do Not Settle the Exact Statement

- **Cook–McKenzie–Wehr–Braverman–Santhanam (`arXiv:1005.2642v1` / *ToCS* 2012):** Introduces fractional pebbling and proves $\mathrm{FR}(D) \ge \frac{1}{2}\mathrm{BW}(D)$ (yielding only $\mathrm{FR}(\Pi_h) \ge h/4 + \Theta(1)$ via Klawe 1985, off by factor $2$) and analyzes $G'_{d,h}$ only for balanced trees $T^h_d$, giving no upper bound or linear-slope $\frac{d-1}{2}h \pm O_d(1)$ lower bound on pyramid graphs.
- **Komarath–Sarma (`arXiv:1301.1425v2`, STACS 2013) & David Liu (`arXiv:1311.0293v1`, Nov 2013):** Both associate fractional pebbling only with balanced trees ($TEP^h_2$) and branching programs, with zero bounds on pyramid graphs $\Pi_h$ or $\Pi^h_d$.
- **Herscovici–Hester–Hurlbert (`arXiv:0905.3949v2`):** Studies fractional undirected graph pebbling (2-for-1 pebble movement along edges), a completely different model from Cook–Vanderzwet DAG fractional black-white pebbling.
- **Klawe (1985) / Nordström–Håstad (2008) / Cook–Mertz (2020–2024) / Goldreich (2024–2025):** Classical whole black-white pebbling on pyramids and space-efficient tree evaluation algorithms (`O(\log n \log \log n)` space for TEP), none of which establish upper or tight lower bounds for fractional pebbling on pyramids.

## What Was Not Covered

- Semantic Scholar (`api.semanticscholar.org`), OpenAlex (`api.openalex.org`), and Crossref `Vanderzwet` returned `HTTP 429` during this check window, and `dblp.org/search/publ/api` returned non-JSON; mitigated via full-corpus arXiv search, ECCC search, OpenCitations, and Google web search.
- Unpublished manuscripts, non-indexed university theses, or private repositories not indexed by arXiv, ECCC, GitHub, `isitsolved.com`, or web search were not covered.
