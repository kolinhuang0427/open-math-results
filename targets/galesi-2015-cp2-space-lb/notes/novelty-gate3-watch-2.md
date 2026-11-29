# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/galesi-2015-cp2-space-lb/` (Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *CCC 2015*, LIPIcs Vol. 33, pp. 433–447, `doi:10.4230/LIPIcs.CCC.2015.433`; preliminary `ECCC TR14-138`, 2014 — Section 7 Problem 3: *"Prove a better space lower bound for $\mathrm{CP}^2$"*, double-exponentially improving Theorems 6.5, 6.6, and Corollary 6.7 to $c = \Omega(\log n)$ on $\mathrm{CT}_n$ and $\Omega(\log\log N)$ on linear-size CNFs)
- **Checked at (UTC):** `2026-11-29T05:37:26Z`–`2026-11-29T05:38:49Z`
- **Status:** **PASS** (Gate 3 novelty clear; no prior or concurrent improvement over Theorems 6.5/6.6/Corollary 6.7 or settlement of Problem 3 found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,754` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "TR14-138" "CCC.2015.433" "Galesi" "Cutting Planes" "CP^2" "inequality space"`
   - Result: `11` lines across `7/1754` files — only unrelated MILP/tumor-separation/Res(CP) abstracts, `Dugongue__MathProofs` (Galesi–Grochow–Pitassi–She sparse matrix proof bounds), `astrogirlnim__SATurday` (clique-coloring `CP*` size), and `aftd-platform` (`GaleSigmaThree.lean`); `0` hits on `TR14-138`, `CCC.2015.433`, `CP^2` space, or Galesi–Pudlák–Thapen.
   - `watch/snapshots/arxiv/arxiv_submissions.md`: `0` matches for `galesi|cp\^2|cp_2|tr14-138`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"TR14-138"` (`counts={}`), `"CCC.2015.433"` (`counts={}`), `"Galesi"` (`counts={}`), `"Cutting Planes"` (`8` open / `4` report — all unrelated `IIS-O-7258` LS simulation or geometry/NT reports), `"CP^2"` (`6` conj / `8` open / `4` outclaim / `40` report — unrelated).
   - `https://lefttosolve.com/api/problems?q=Galesi`: `total=0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py query`):**
   - Query: `cat:cs.CC AND (all:"Cutting Planes" AND all:"space")`
   - Result: `5` entries — `2001.02144v1` (de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals, FOCS 2020 length-space tradeoffs for `CP*`), `2611.28644v1` (3D polyhedral separation), and `1702.02821v2`/`1512.08554v1`/`1201.1814v1` (statistical-physics LP phase transitions); `0` pure inequality-space lower bounds for $\mathrm{CP}^2$ / $\mathrm{CP}^k$ / $\mathcal{I}_b$.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"Cutting Planes" "space"'`: `[]`.
   - `gh search code '"TR14-138"'`: `[]`.
   - `gh search code '"CCC.2015.433"'`: `[]`.
   - `gh search code '"CP^2" "Cutting Planes" "space"'`: `[]`.
5. **Crossref, OpenCitations, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - OpenCitations `doi:10.4230/LIPIcs.CCC.2015.433`: `3` records (`2102.07622`, `10.46298/lmcs-20(1:1)2024`, `10.4230/lipics.stacs.2022.24` — all Dantchev–Galesi–Ghani–Martin Stabbing Planes depth bounds, not $\mathrm{CP}^2$ space). (Crossref `404` on LIPIcs DOI as previously noted.)
   - Zenodo (`q="TR14-138" OR ("Cutting Planes" AND "Galesi")`): `0` hits.
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `Galesi` absent, `Cutting Planes` absent.
   - `search_web` for `"The Space Complexity of Cutting Planes Refutations" ("CP^2" OR "CP_2" OR "Problem 3" OR "log log log") ("Omega(log" OR "improved" OR "space lower bound")` and `("Galesi" "Pudlak" "Thapen" "Cutting Planes" "space") ("log n" OR "Problem 3" OR "bounded coefficients") 2016..2026`: returns only `TR14-138` / `CCC 2015` ($\Omega(\log\log\log n)$) and `2001.02144` size-space tradeoffs; `0` settlements of Problem 3.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Galesi–Pudlák–Thapen (`ECCC TR14-138` / `CCC 2015`, `10.4230/LIPIcs.CCC.2015.433`):** Original baseline proving $b^c \ge \sqrt{\log\log n}$ (Thm 6.5), $\Omega(\log\log\log n)$ for $\mathrm{CP}^k$ on $\mathrm{CT}_n$ (Thm 6.6), and $\Omega(\log\log\log\log N)$ on linear-size CNFs (Cor. 6.7), posing §7 Problem 3 as open.
- **de Rezende–Nordström–Vinyals (`FOCS 2016`) & de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals (`arXiv:2001.02144` / `FOCS 2020`):** Prove length-space tradeoffs ($s \log L = \Omega(n/\log^2 n)$) for $\mathrm{CP}^*$, not pure inequality-space lower bounds independent of proof length $L$ for $\mathrm{CP}^2$.
- **Dantchev–Galesi–Ghani–Martin (`STACS 2022` / `LMCS 2024`, `arXiv:2102.07622`):** Proves Stabbing Planes depth/size lower bounds, not $\mathrm{CP}^2$ inequality space.

## What Was Not Covered

- OpenAlex and Semantic Scholar live APIs returned rate-limit `429` earlier in this session (`TARGET.md` L58 already checked all 18 Semantic Scholar citers of `10.4230/LIPIcs.CCC.2015.433`, and OpenCitations, arXiv, ECCC, GitHub, and web search were checked live here). Closed-access venues and private repositories are not covered.
