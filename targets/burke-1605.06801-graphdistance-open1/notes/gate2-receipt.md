# Gate 2 Novelty Receipt — `targets/burke-1605.06801-graphdistance-open1`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T06:42:00Z` (searches executed `2026-12-17T06:40:30Z–06:41:34Z`)
- **Target statement:** Burke, Heubach, Huggan, and Huntemann, *"Keeping Your Distance is Hard"*, `arXiv:1605.06801v2` (Feb 8, 2019) / *Games of No Chance 6* (MSRI Publ. 71, Cambridge Univ. Press, May 2025, pp. 433–446, `doi:10.1017/9781009565486.019`), §7 Open Problem 1 / Open Problem 7.1: complete complexity classification of `GraphDistance(D, S)` for all fixed finite sets `D, S ⊆ Z_{>=1}` (`P` if `D = S = ∅`; `PSPACE`-complete if `D ∪ S ≠ ∅`).
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing campaign claims, or formalizations found settling the full finite-`(D, S)` classification of `GraphDistance(D, S)`. (One unindexed undergraduate talk title near miss documented below.)

## Sources Queried & Exact Queries

1. **Local repo & watch snapshots (`tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "GraphDistance" "1605.06801" "Huntemann" "Huggan" "Heubach"` → **0 lines across 0/944 files**.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"GraphDistance"` (`{}`), `"1605.06801"` (`{}`), `"distance games"` (`outclaim=2, report=7`, all unrelated: Banzhaf voting, spanning tree embeddings, Monopoly/backgammon parking, Erdős #336).

3. **`lefttosolve.com` live API:**
   - `GET /api/problems?q=GraphDistance` → `total=0`.
   - `GET /api/problems?q=1605.06801` → `total=12` (unrelated ID/substring hits like `arxiv-2105.06801`).
   - `GET /api/problems?q=Keeping Your Distance` → `total=1800` (keyword-only unrelated hits).

4. **Crossref & OpenCitations v2:**
   - Crossref lookup `"Keeping your distance is hard Burke"` → `doi:10.1017/9781009565486.019` (May 31, 2025), `is-referenced-by-count: 0`.
   - OpenCitations v2 `doi:10.1017/9781009565486.019` → **0 citations**.
   - OpenCitations v2 `doi:10.48550/arXiv.1605.06801` → **0 citations**.

5. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1605.06801,1908.10182` → latest versions `1605.06801v2` (`2019-02-08`) and `1908.10182v1` (`2019-08-27`, *"Game Values of Strong Placement Games"*, game values not PSPACE-completeness).
   - `all:"GraphDistance"` → 0 hits.
   - `all:"1605.06801"` → 0 hits.
   - `all:"distance games" AND all:"PSPACE"` → 1 hit (`1605.06801v2` itself).
   - `all:"distance game" AND all:"PSPACE"` → 1 hit (`1605.06801v2` itself).
   - `all:"EnSnort" OR all:"EnCis"` → 5 unrelated ML/physics hits.

6. **GitHub live search (`gh search`):**
   - `issues`, `prs`, `code` for `"GraphDistance"` (only Mathematica/skfolio/Woxi/QICLean unrelated hits), `"1605.06801"` (0/0/0), `"Keeping Your Distance is Hard"` (0/0/0).

7. **Google Search (12 targeted queries):**
   - `"GraphDistance" "PSPACE" OR "complexity" OR "NP-hard" OR "open problem"`
   - `"William Lawlor" "GraphDistance" OR "Graph Distance"`
   - `"1605.06801" "GraphDistance" OR "PSPACE" OR "NP-hard" OR "complexity"`
   - `"Burke" "Heubach" "Huggan" "Huntemann" "distance games" "PSPACE" OR "complexity" OR "NP"`
   - `"Determining the Winner of Some GraphDistance Games is PSPACE-complete" OR ("William Lawlor" "Mount Saint Vincent" "PSPACE")`
   - `("Huntemann" OR "Huggan" OR "Heubach" OR "Burke") ("GraphDistance" OR "EnSnort" OR "EnCis" OR "EnCol") ("PSPACE" OR "2024" OR "2025" OR "2026")`
   - `"forbidden distance" "placement game" "PSPACE"`
   - `"distance game" OR "distance games" ("non-consecutive" OR "arbitrary" OR "all finite" OR "classification" OR "dichotomy") "PSPACE"`
   - `"Svenja Huntemann" "PSPACE" OR "distance" "2024" OR "2025" OR "2026"`
   - `"EnSnort" OR "EnCol" OR "EnCis" OR "GraphDistance" "2025" OR "2026"`
   - `"Keeping your distance is hard" site:arxiv.org OR site:github.com OR site:springer.com OR site:sciencedirect.com`
   - `"distance games" "forbidden" "Open Problem" "PSPACE"`

## Near Misses (Why None Settle the Full Target)

- **William Lawlor (Mount Saint Vincent Univ., 2nd Place, Science Atlantic MSCS 2026 Undergraduate Research Award, Oct 23–24, 2026, posted Nov 16, 2026):** Talk title *"Determining the Winner of Some GraphDistance Games is PSPACE-complete"*. No paper, PDF, preprint, slides, or repository exists online; the title explicitly covers only *"Some"* cases (not all finite `D, S ⊆ Z_{>=1}`). Flagged transparently for Gate 3 / final writeup disclosure.
- **Huntemann–Nash (*Integers* 22, #G4, 2022):** *"The Polynomial Profile of Distance Games on Paths and Cycles"* — enumerates legal positions on paths/cycles, not PSPACE-completeness on general graphs.
- **Huntemann (*arXiv:1908.10182*, 2019):** Game values of strong placement games — not PSPACE-completeness of arbitrary finite `(D, S)`.
- **Huntemann–Maciosowski (*TCS* 2025):** Snort temperature, not `GraphDistance(D, S)` complexity.
- **Our own prior result `targets/beaulieu-1202.5762-d-distance-coloring` (Dec 5, 2026):** Impartial multi-color `d`-distance coloring game (`k >= 1`), not partizan `GraphDistance(D, S)` for arbitrary non-consecutive finite `D, S`.
- **Burke–Leman–Tennenhouse (Aug 2026) / Burke–Tennenhouse (Jan 2025) / Burke–Ferland–Huntemann–Teng (*TCS* 2025):** PArcK, Col on triangular grids, Superstar nim-sums — different games.
- **Dots & Boxes (`arXiv:2105.02837`, 2021):** Only cites `GraphDistance` as known PSPACE-complete on planar graphs (from `1605.06801`).

## Coverage Gaps / Limitations

- OpenAlex & Semantic Scholar APIs returned HTTP 429 during this session (Crossref & OpenCitations v2 both succeeded and returned `0` citations).
- Content of William Lawlor's unindexed Science Atlantic 2026 undergraduate talk is unavailable publicly.
- Paywalled/unindexed proceedings, theses, and private repos were not exhaustively scanned.
