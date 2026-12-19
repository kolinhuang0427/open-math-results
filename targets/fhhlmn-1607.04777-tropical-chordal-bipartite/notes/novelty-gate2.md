# Gate 2 Novelty Receipt — `fhhlmn-1607.04777-tropical-chordal-bipartite`

- **Timestamp (UTC):** `2026-12-13T00:58:40Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; *Discrete Applied Mathematics* 229:64–81, 2017 `DOI:10.1016/j.dam.2017.04.027`, HAL Sept 2024 `hal-01520739v1`, and all 11 unique citers across S2/OpenCitations/Crossref checked)
- **Exact statement checked:** Florent Foucaud, Ararat Harutyunyan, Pavol Hell, Sylvain Legay, Yannis Manoussakis, & Reza Naserasr, *The complexity of tropical graph homomorphisms*, `arXiv:1607.04777v2` (rev Jan 30, 2018) / *Discrete Applied Mathematics* **229**:64–81 (2017, `DOI:10.1016/j.dam.2017.04.027`) / `HAL hal-01520739v1` (Sep 29, 2024), §7 Question `conj:nocycle` (`L1940–1942`): disproved unconditionally (assuming `P != NP`) via an explicit 31-vertex connected simple chordal bipartite `G_1`-free false-twin blow-up `H` of the Trotter–Moore graph `G_2` with explicit 14-colouring `c_H`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1607.04777" "01520739" "dam.2017.04.027" "tropical homomorphism" "tropical colouring" "tropical coloring"` (264 files): `0` lines across `0/264` files.
- **`origin/main` check (`00:57Z`):** `0` matches for `fhhlmn`, `1607.04777`, `tropical`, or `foucaud`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1607.04777" "Foucaud" "tropical coloring" "tropical homomorphism"`: all `0`.

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `repo:openai/math "1607.04777"` (`0`).
- `search/code`: `"1607.04777"` (`6` hits, ALL inspected: `StringologyTimes/docs/output/weekly_arxiv/2016072.md` + 5 unrelated CSV/SVG/txt noise files).
- `search/code`: `"j.dam.2017.04.027"` hit HTTP 429 rate limit (`try again in 726s`; retry at Gate 3).

### 4. Exhaustive Citation Tracking (`ARXIV:1607.04777`, `DOI:10.1016/j.dam.2017.04.027`, `hal-01520739v1`)
- **Crossref `10.1016/j.dam.2017.04.027`:** `is-referenced-by-count: 8` (*DAM* 229:64–81, 2017).
- **S2 `ARXIV:1607.04777/citations` (`9` works) + S2 `DOI:10.1016/j.dam.2017.04.027/citations` (`9` works) + OpenCitations (`7` works) -> `11` unique citing works (ALL inspected):**
  1. `DOI:10.1016/j.asoc.2026.115753` (Lima–Sampaio–Cunha, 2026) & `DOI:10.1007/978-3-031-45368-7_3` (Sampaio–Lima, 2023): applied network-structure heuristics/CO models.
  2. `DOI:10.1016/j.dam.2019.11.005` (Feder & Hell, *DAM* 2020, *Complexity of correspondence H-colourings*): generalization to correspondence homomorphisms (abstract/search checked; no refutation of `conj:nocycle` found; flagged for Gate 3 full-text gap).
  3. `DOI:10.1007/978-3-319-94776-1_40` (COCOON 2018, *Maximum Colorful Cliques in Vertex-Colored Graphs*): optimization of colorful cliques.
  4. `DOI:10.1007/978-3-030-00...` / `conf/csr/ItalianoMTP18` (CSR 2018, *Maximum Colorful Cycles in Vertex-Colored Graphs*): colorful cycles.
  5. `DOI:10.1007/s10878-019-00416-y` / `10.1007/978-3-319-71147-8_20` (Cohen–Italiano–Manoussakis–Nguyen–Pham, COCOA 2017 / *JOCO* 2019, *Tropical Paths in Vertex-Colored Graphs*): tropical paths.
  6. `DOI:10.1016/j.jda.2018.03.001` (Anglès d'Auriac et al., *JDA* 2018, *Tropical dominating sets in vertex-coloured graphs*): tropical dominating sets.
  7. `DOI:10.1016/j.ipl.2017.02.009` (Ochem & Pinlou / OchemM17, *IPL* 2017, *Oriented, 2-edge-colored, and 2-vertex-colored homomorphisms*): 2-colored/oriented homomorphisms.
  8. `arXiv:1610.05115` / *DMTCS* 20-2-1 (Highley–L..., 2016/2018, *Tropical Vertex-Disjoint Cycles*): barter exchange digraph cycles.

### 5. Live arXiv API & Web Searches (`2026-12-13T00:57Z`)
- **arXiv API `id_list=1607.04777`:** latest version remains `1607.04777v2` (`2018-01-30T07:04:11Z`).
- **Web searches (`google_search`):** `"1607.04777" OR "10.1016/j.dam.2017.04.027" OR "hal-01520739"`, `"tropical" "chordal bipartite" "homomorphism" OR "colouring" OR "coloring"`, `"Foucaud" "Manoussakis" "Naserasr" "tropical" "bipartite"`, `"Trotter-Moore" OR "Trotter–Moore" "tropical" OR "homomorphism" "NP-complete"`, `"tropical" "homomorphism" "dichotomy" "bipartite" 2017..2026`, `"Complexity of correspondence H-colourings" "Feder" "Hell" "chordal bipartite" OR "tropical"`, `"hal-01520739" "G1" OR "chordal bipartite" OR "conjecture" OR "question"`.
- **HAL Sept 29, 2024 deposit (`hal-01520739v1`):** verified as an archival extended version of the 2017 DAM paper ("Note to readers: A shorter version of this article appeared in *Discrete Applied Mathematics* 229 (2017)").

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` for `"j.dam.2017.04.027"` hit HTTP 429 cooldown (`~12 min`; retry at Gate 3).
- Full PDF of **Feder & Hell (*DAM* 2020, `10.1016/j.dam.2019.11.005`)** and **OchemM17 (*IPL* 2017, `10.1016/j.ipl.2017.02.009`)** were not downloaded/read in full (note `Feder–Hell 2020` shows Bronze OA on ScienceDirect).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 11 unique citing works.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
