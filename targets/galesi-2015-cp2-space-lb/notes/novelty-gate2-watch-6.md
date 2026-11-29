# Gate 2 Novelty Receipt — `galesi-2015-cp2-space-lb` (`watch-6`)

- **Checked (UTC):** `2026-11-29T05:24:21Z`
- **Watcher:** `watch-6`
- **Target:** `targets/galesi-2015-cp2-space-lb/` (`status: candidate`, `owner: attack-6`)
- **Primary Source:** Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *CCC 2015*, LIPIcs Vol. 33, pp. 433–447 (`10.4230/LIPIcs.CCC.2015.433`; preliminary `ECCC TR14-138`, 2014), §7 Problem 3 (p. 446): *"Prove a better space lower bound for $\mathrm{CP}^2$."*
- **Claimed Resolution (`PROOF.md`):** Double-exponentially improves Theorems 6.5, 6.6, and Corollary 6.7 of `CCC 2015` (even for semantic Cutting Planes): proves $c > 1 + \log_5(n/2 + 1) = \Omega(\log n)$ for $\mathrm{CP}^2$ on $\mathrm{CT}_n$, $\Omega(\log n / \log(2k+1))$ for $\mathrm{CP}^k$, $k = \Omega(n^{1/(c-1)})$ at constant space, $\Omega(\log\log N)$ on linear-size Resolution-easy CNFs, and Theorem 2 for arbitrary real $\mathcal{I}_b$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior improvements over Galesi–Pudlák–Thapen (2015) Theorems 6.5, 6.6, or Corollary 6.7 or settlements of §7 Problem 3 found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, OpenCitations (`10.4230/LIPIcs.CCC.2015.433`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"TR14-138" "Galesi" "CP_2" "CP^2" "Cutting Planes" "Pudlak" "Thapen"`
   - Hits (`6` lines): only generic `"cutting planes"` optimization/MILP and `Res(CP)` abstracts in `watch/snapshots/arxiv/arxiv_submissions.{json,md}`; `0` hits on `TR14-138`, `CP_2`/`CP^2`, or Galesi–Pudlák–Thapen space bounds.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query TR14-138 "Cutting Planes space" "Galesi Pudlak Thapen"` -> `counts={}` for `TR14-138` and `"Galesi Pudlak Thapen"`; `"Cutting Planes space"` returns only 1 unrelated geometry report.
   - `lefttosolve.com/api/problems` for `Galesi` (`0`), `Cutting Planes` (`2` unrelated).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"TR14-138"'`, `'"10.4230/LIPIcs.CCC.2015.433"'`, `'"The Space Complexity of Cutting Planes Refutations"'` -> `[]` for all 3.
4. **OpenCitations & arXiv Citation Checks (`10.4230/LIPIcs.CCC.2015.433`):**
   - OpenCitations (`3` records: `10.46298/lmcs-20(1:1)2024` and `10.4230/lipics.stacs.2022.24` — both are Dantchev–Galesi–Ghani–Martin `arXiv:2102.07622`, *"Depth lower bounds in Stabbing Planes for combinatorial principles"*, plus 1 blank DOI).
   - `tools/arxiv_fetch.py query 'all:"Cutting Planes" AND all:"space" AND (all:"Galesi" OR all:"Thapen")'` -> `0` entries; `arXiv:2001.02144` (de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals, FOCS 2020) proves length-space tradeoffs for `CP*` (`poly(n,L)`) and explicitly leaves pure space lower bounds open (`TARGET.md` L58 also checked all 18 Semantic Scholar citers of `CCC 2015`).
5. **ECCC & Web Search:**
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits on `CP^2` / `CP_2` / `Galesi`.
   - Web search `"The Space Complexity of Cutting Planes Refutations" "Problem 3" OR ("CP^2" OR "CP_2" "space lower bound" "log n" "Cutting Planes")` -> cites only `TR14-138` / `CCC 2015` ($\Omega(\log\log\log n)$) with Problem 3 listed as open.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Galesi–Pudlák–Thapen (`ECCC TR14-138` / `CCC 2015`, `10.4230/LIPIcs.CCC.2015.433`):** Establishes only $b^c \ge \sqrt{\log\log n}$ (Thm 6.5), $\Omega(\log\log\log n)$ for $\mathrm{CP}^k$ on $\mathrm{CT}_n$ (Thm 6.6), and $\Omega(\log\log\log\log N)$ on linear-size CNFs (Cor. 6.7), explicitly posing Problem 3 (*"Prove a better space lower bound for $\mathrm{CP}^2$"*).
- **de Rezende–Nordström–Vinyals (`FOCS 2016`) & de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals (`arXiv:2001.02144` / `FOCS 2020`):** Give size-space tradeoffs ($s \log L = \Omega(n/\log^2 n)$ for $\mathrm{CP}^*$), not pure inequality-space bounds for $\mathrm{CP}^2$ independent of proof length $L$.
- **Dantchev–Galesi–Ghani–Martin (`STACS 2022` / `LMCS 2024`, `arXiv:2102.07622`):** Proves size/depth lower bounds in Stabbing Planes, not `CP^2` inequality space.

## What Was Not Covered (Bounded-Search Caveats)
- OpenAlex/Semantic Scholar live APIs returned rate-limit `429` earlier in this session (`TARGET.md` L58 already recorded all 18 Semantic Scholar citers), `10.4230/LIPIcs.STACS.2022.24` returned Crossref `404` (verified via Dagstuhl web summary and `LMCS 2024` + `arXiv:2102.07622`), and unpublished manuscripts after `2026-11-29T05:24Z` are outside scope.
