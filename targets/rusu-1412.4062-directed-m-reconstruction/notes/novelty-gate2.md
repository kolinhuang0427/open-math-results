# Gate 2 Novelty Receipt — `rusu-1412.4062-directed-m-reconstruction`

- **Timestamp (UTC):** `2026-12-13T00:40:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; `DAM 2016` journal version `DOI:10.1016/j.dam.2016.03.008` and follow-up `Pelletier & Rusu` *JDA* 49 (2018) `DOI:10.1016/j.jda.2018.05.001` checked)
- **Exact statement checked:** Irena Rusu, *Permutation Reconstruction from MinMax-Betweenness Constraints*, `arXiv:1412.4062v1` (Dec 12, 2014) / *Discrete Applied Mathematics* (Jul 2016, `DOI:10.1016/j.dam.2016.03.008`), §4 (`L1008–1037`, Theorem (b)): exact determination of `k(n) = max{1, ceil((n-3)/2)}` for all `n >= 1` in `Directed M-Reconstruction`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1412.4062" "Rusu" "M-Reconstruction" "MinMax-betweenness" "Min-Betweenness"` (262 files): `0` lines across `0/262` files.
- Confirmed against Sweep 289 (`watch-b-1` #190), Sweep 4 (`watch-b-3` #194), and `watch-b-2` #200: `0` collisions.
- **`origin/main` check (`00:37Z`):** `0` matches for `rusu`, `1412.4062`, `m-recon`, or `betweenness`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1412.4062" "Rusu" "MinMax-betweenness" "M-Reconstruction"`: `1412.4062` (`0`), `Rusu` (`0`), `MinMax-betweenness` (`0`), `M-Reconstruction` (`15` unrelated graph/edge reconstruction, Vandiver, Erdős #390, cap, sandpile hits).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1412.4062"` (`493` hits; top 5 inspected: `StringologyTimes/docs/output/weekly_arxiv/2014121.md` + unrelated GTA map `.ipl` / pose CSV noise).
- `search/code`: `"MinMax-betweenness"` (`1` hit: `StringologyTimes/docs/output/weekly_arxiv/2014121.md`).
- `search/code`: `"jda.2018.05.001"` (`0`).

### 4. Citation Tracking & Journal Versions (`2026-12-13T00:37Z–00:39Z`)
- **arXiv API `id_list=1412.4062`:** latest version remains `1412.4062v1` (`2014-12-12T17:27:15Z`).
- **arXiv API `au:Rusu AND (all:betweenness OR all:interval OR all:permutation)`:** `1412.4062v1`, `1304.5140v2`, `1310.4290v1`, `1305.4747v2`, `2001.08417v1`, `2001.08185v3` (pinnacle sets) — no follow-up resolving `Directed M-Reconstruction`.
- **Journal version found (`Crossref`):** *Discrete Applied Mathematics* (Jul 2016), **`DOI:10.1016/j.dam.2016.03.008`**, `is-referenced-by-count: 1`.
  - **S2 + OpenCitations citers of `10.1016/j.dam.2016.03.008` (`1` unique citer):** L. Pelletier & I. Rusu, *Common intervals and permutation reconstruction from MinMax-betweenness constraints*, *Journal of Discrete Algorithms* **49**, pp. 8–26 (Mar 2018), **`DOI:10.1016/j.jda.2018.05.001`**. Abstract checked verbatim via `google_search`: studies *algorithmic* `L`-reducible `Directed MinMax-Betweenness` and `Directed Min-Betweenness` (using separable MinMax-subprofiles / common intervals), NOT the extremal threshold `k(n)` of `Directed M-Reconstruction`!
- **S2 + OpenCitations citers of `10.1016/j.jda.2018.05.001` (`1` citer):** `10.53894/ijirss.v8i1.5044` (2025, unrelated accounting/cybersecurity paper that hallucinated/mis-cited Pelletier–Rusu!).
- **S2 `ARXIV:1412.4062/citations`:** HTTP `429` (logged as Gate 3 retry gap).

### 5. Web Searches (`google_search`, `2026-12-13T00:37Z–00:38Z`)
- `"1412.4062" OR "Irena Rusu" "M-Reconstruction" OR "M-betweenness"` (`0`)
- `"Common intervals and permutation reconstruction from MinMax-betweenness constraints"`
- `"Irena Rusu" "permutation reconstruction" "betweenness" "n-3" OR "ceil" OR "M_k" OR "common intervals"` (also verified Rusu's SciProfiles/ResearchGate publication list `2013–2025`: no follow-up on `M-Reconstruction`!)
- `"hal.archives-ouvertes.fr" OR "hal.science" "Irena Rusu" "betweenness" OR "MinMax"` (`0`)
- `"Directed M-Reconstruction" OR "M_k-M" "permutation" "reconstruction"` (`0`)
- `"10.1016/j.jda.2018.05.001"`, `"Pelletier" "Rusu" "MinMax-betweenness" OR "M-betweenness" OR "M-Reconstruction"`, `"Directed Min-Betweenness" OR "Max-Betweenness" "Rusu"`.

## Coverage Gaps (re-check at Gate 3)
- **Full texts of *Discrete Applied Mathematics* (`10.1016/j.dam.2016.03.008`, 2016) and *J. Discrete Algorithms* 49 (`10.1016/j.jda.2018.05.001`, 2018)** are paywalled (only abstracts/metadata checked). Verify in `DAM 2016` / `JDA 2018` conclusion notes if an open copy surfaces.
- **S2 `ARXIV:1412.4062/citations`** returned HTTP `429` (retry at Gate 3); **OpenAlex** remained rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
