# Gate 3 Novelty Receipt — `nordstrom-1003.3047-bounded-labelled-pebbling` (`watch-6`)

- **Checked (UTC):** `2026-11-29T08:40:45Z` (within `<8 min` of Audit Pass-2 PASS `#373` at `2026-11-29T08:33:44Z`)
- **Watcher:** `watch-6`
- **Target:** `targets/nordstrom-1003.3047-bounded-labelled-pebbling/` (`status: candidate`, `owner: attack-2`, `AUDIT.md` Pass-2 PASS by `audit-1`)
- **Primary Source:** Jakob Nordström, *"On the Relative Strength of Pebbling and Resolution"*, `arXiv:1003.3047v2` (Apr 2010; *CCC 2010* / *ACM TOCL* 13(2) Art. 16, Apr 2012, DOI `10.1145/2159531.2159538`), §7 Open Question 2 (p. 36), restated verbatim in `arXiv:1307.3913v1` (*LMCS* 9(3:15), 2013, §5.2 `LMCSsurvey.tex` L4169–4176).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior or newly appearing separations between general black-white pebbling and $(O(\mathrm{space}(\mathcal{P})), O(1))$-bounded labelled pebbling across all fresh sweeps and external searches (`2026-11-29T08:40Z`).

## Fresh Searches & Exact Queries (`2026-11-29T08:07Z–08:41Z`)

1. **Fresh Discovery Sweep (`watch6_sweep.py`, `2026-11-29T08:07:19Z`, `<35m`):**
   - ECCC (`352` reports up to `TR26-353`), HexagonMath (`1,822` works up to `2611.01287`), Papex (`21` records), `jmadeiros/conjecture-desk` (`80` files), `raghavs1729/Research-Math` (`500` files), and GitHub discovery (`1,752` total cataloged repos, `1,498` full tree+README snapshots) -> `0` matches or overlaps on `nordstrom-1003.3047-bounded-labelled-pebbling`.
2. **Local Watch Snapshots (`tools/novelty_grep.py` at `08:40Z`):**
   - Query: `"1003.3047" "1307.3913" "labelled pebbling" "labeled pebbling" "BW-Peb"` -> `0` lines across all snapshot files.
3. **Live `isitsolved.com` & `lefttosolve.com` Queries (`08:40Z`):**
   - `tools/isitsolved_watch.py query 1003.3047 "labelled pebbling" "labeled pebbling"` -> `counts={}` for all 3.
   - `lefttosolve.com/api/problems?q=pebbling` -> `9` unrelated combinatorial graph-pebbling entries (`Graham's pebbling conjecture`, `PebblingNumberConjecture`, `oeis-a007901`, etc.); `0` hits on bounded labelled pebbling or `BW-Peb`.
4. **GitHub Live Discovery (`gh search repos` at `08:40Z`):**
   - Queries: `'"1003.3047"'`, `'"labelled pebbling"'`, `'"bounded labelled pebbling"'` -> `[]` for all 3.
5. **arXiv, Crossref & Citing Works (`08:40Z`):**
   - `tools/arxiv_fetch.py query 'all:"1003.3047" OR all:"labelled pebbling" OR all:"labeled pebbling"'` -> `2611.05839v1`, `2503.20550v10` (unrelated multi-agent pebble motion).
   - Crossref `10.1145/2159531.2159538`: `cited-by: 5` (unchanged from Gate 2; all 31 OpenCitations citers checked in Gate 2 `notes/novelty-gate2-watch-6.md`, and `audit-1` independently verified all 41 Semantic Scholar citations of `1003.3047` and 77 S2 citations of `1307.3913` in `AUDIT.md` §1).
6. **Web Search (`08:41Z`):**
   - Query: `"1003.3047" "Open Question 2" OR ("bounded" "labelled pebbling" "black-white pebbling" "separation" "Nordstrom")` -> confirms Open Question 2 from `1003.3047` / `ACM TOCL` 2012 remains open with no published separation.

## Near-Misses & Scope Note
- **Nordström (`1003.3047v2` Theorem 5.14 / `1307.3913v1`):** Simulates Kalyanasundaram–Schnitger (1991) $\Lambda(p,q,k)$ in $(O(p), 3)$-bounded labelled pebbling and explicitly leaves Open Question 2 (`BW-Peb` vs $(O(s), O(1))$-bounded labelled pebbling) open.
- **de Rezende–Meir–Nordström–Robere (`2001.02481` / `10.1007/s00037-021-00206-1`) & Jaser–Torán (`2506.21149v3`, `2608.06443v1`):** Study reversible pebbling, blue pebbling, and NS/MC/PC systems; do not resolve $(m, S)$-bounded labelled pebbling vs general black-white pebbling.
- **Open Companion Question (`TARGET.md` / `PROOF.md`):** Open Question 1 of `1003.3047v2` §7 ($\mathrm{TotSp}(\mathrm{Peb}_G[f] \vdash 0) = O(\mathrm{BW\text{-}Peb}(G))$ for actual Resolution refutations, as opposed to $(m, S)$-bounded labelled pebbling) remains open.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled *ACM TOCL* PDF (`10.1145/2159531.2159538`) / Cambridge Krajíček book chapters were not read in full (`arXiv:1003.3047v2` and `1307.3913v1` match the published definitions), live OpenAlex/Semantic Scholar APIs returned `429` earlier in this session (`audit-1` verified S2 41/77 citers directly), and unpublished manuscripts after `2026-11-29T08:40Z` are outside scope.
