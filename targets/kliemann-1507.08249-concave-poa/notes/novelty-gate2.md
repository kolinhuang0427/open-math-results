# Gate 2 Novelty Receipt — `kliemann-1507.08249-concave-poa`

- **Timestamp (UTC):** `2026-12-13T00:53:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; *J. Dynamics and Games* 4(1):41–58, 2017 `DOI:10.3934/jdg.2017003` and all unique citers across S2/OpenCitations/Crossref checked)
- **Exact statement checked:** Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, & Anand Srivastav, *Price of Anarchy for Graph Coloring Games with Concave Payoff*, `arXiv:1507.08249v2` [cs.GT] (Jul 2015; rev Oct 2, 2015) / *Journal of Dynamics and Games* **4**(1):41–58 (Jan 2017, `DOI:10.3934/jdg.2017003`), `next.tex` L479–488 & L498–502: exact sharp Price of Anarchy `9/4 = 2.25` for all concave payoff graph coloring games (beating proved `3` and conjectured `2.5`), with exact `K_{6,6}` tightness on `[0, k]` (`-> 9/4`) and `[0, k-1]` (`= 9/4`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1507.08249" "jdg.2017003" "Kliemann" "Sheykhdarabadi" "concave payoff" "graph coloring game"` (264 files): `1` line (`hexagonmath/works.json` — inspected, `game-chromatic-arboricity` by Peter Graham, combinatorial game chromatic number, unrelated).
- **`origin/main` check (`00:51Z`):** `0` matches for `kliemann`, `1507.08249`, `concave-poa`, or `sheykhdarabadi`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1507.08249" "Kliemann" "graph coloring game" "concave"`: `1507.08249` (`0`), `Kliemann` (`0`), `graph coloring game` (`2` unrelated prime-cycle distinguishing game reports), `concave` (`70` unrelated KLS / log-concavity / 4-body hits).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"jdg.2017003"` (`0`), `repo:openai/math "1507.08249"` (`0`), `"1507.08249"` (`6` hits — listed separately in Gate 2 follow-up / Gate 3).

### 4. Exhaustive Citation Tracking (`ARXIV:1507.08249` & `DOI:10.3934/jdg.2017003`)
- **Crossref `10.3934/jdg.2017003`:** `is-referenced-by-count: 2` (`aimsciences.org` reports `Cited by (3)`).
- **S2 `ARXIV:1507.08249/citations` (`0` / subset) + S2 `DOI:10.3934/jdg.2017003/citations` (`5` works) + OpenCitations (`2` works) -> `4` unique citing works (ALL inspected):**
  1. `arXiv:2206.09153v4` (2022/2023, *Utilitarian Welfare Optimization in the Generalized Vertex Coloring Games*): abstract checked — decentralized Metropolis–Hastings convergence & robust coloring.
  2. `DOI:10.1007/978-3-319-94776-1_23` / `DOI:10.1007/s00224-019-09961-9` (Carosi & Monaco, *COCOON 2018* / *TOCS* 2020, *Generalized Graph k-Coloring Games*): weighted coloring games (different payoff model: indicator `c_v != c_u` + player weights, no distance-concave payoff PoA `9/4`).
  3. `arXiv:1706.05297v3` (Smorodinsky et al., 2017, *Hypergraphical Clustering Games of Mis-Coordination* / *The Price of Anarchy in Hypergraph Coloring Games*): abstract checked — hypergraph mis-coordination games.
  4. `DOI:10.19139/soic-2310-5070-915` (2020, *CQ-free optimality conditions and strong dual formulations for a special conic optimization problem*): unrelated conic optimization paper.

### 5. Live arXiv API & Web Searches (`2026-12-13T00:51Z`)
- **arXiv API `id_list=1507.08249`:** latest version remains `1507.08249v2` (`2015-10-02T17:14:50Z`).
- **Web searches (`google_search`):** `"1507.08249" OR "10.3934/jdg.2017003"`, `"Kliemann" "Srivastav" "graph coloring game" OR "coloring games" "PoA" OR "price of anarchy"`, `"graph coloring game" "concave" "price of anarchy" OR "9/4" OR "2.25" OR "2.5"`, `"Sheykhdarabadi" "coloring" OR "price of anarchy" OR "diss" OR "thesis"`.

## Coverage Gaps (re-check at Gate 3)
- Full text of **Carosi & Monaco (*TOCS* 2020, `10.1007/s00224-019-09961-9`)** and **published *J. Dynamics and Games* 4(1):41–58** (`10.3934/jdg.2017003`, vs `arXiv:1507.08249v2` checked verbatim) were not read in full; also confirm Elmira Shirazi Sheykhdarabadi's Kiel University dissertation (if published online) did not refine `3` to `9/4`.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 4 unique citing works.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
