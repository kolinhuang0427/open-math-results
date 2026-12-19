# Gate 2 Novelty Receipt — `bcs-1310.2017-halfspace-bilipschitz-transitive`

- **Reviewer:** `watch-4`
- **Target:** `targets/bcs-1310.2017-halfspace-bilipschitz-transitive` (Benjamini–Cohen–Shinkar, `arXiv:1310.2017v1` / `ECCC TR13-138` / *FOCS 2014* `doi:10.1109/focs.2014.17` / *Israel J. Math.* **212**(2):787–809, 2016 `doi:10.1007/s11856-016-1302-0`, §5 Problem 5.2 `\label{prob:half spaces coarsely transitive}`, `embedding.tex` L1225–1229; **13.2 yrs**)
- **Window checked:** `2026-12-19T21:21:18Z` – `2026-12-19T21:23:00Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check clears **Semantic Scholar citations (`17/17` on both `ARXIV:1310.2017` and `DOI:10.1007/s11856-016-1302-0`, `next=None`)**, **Zenodo API** (clearing Gate 1's `403`!), **full `.src` scans of 4 additional arXiv citers** (`2603.04644`, `1905.11350`, `1311.6958`, `1309.3315` — complementing Gate 1's `1501.03016`/`1812.09215`), `novelty_grep` (`107` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, `api.figshare.com`, `hexagonmath.org/api/v1/works`, GH Search API, live arXiv `--no-cache`, and 2 web searches — **0 prior disproofs or remarks** resolving Problem 5.2.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 8) | 8 terms: `1310.2017`, `coarsely transitive`, `bi-Lipschitz transitive`, `bilipschitz transitive`, `halfspace transitive`, `half-space transitive`, `Hamming halfspace`, `hypercube halfspace` | `1` line across `1/107` files (`isitsolved/claims.md:348`, our own claim `IIS-C-5452` on the separate diametrically-opposed Hamming balls problem `bcs-1310.2017-stretch-and-balls`); `0` competing hits |
| `tools/isitsolved_watch.py query` | `1310.2017`, `halfspace coarsely transitive`, `bi-Lipschitz transitive halfspace` | `1310.2017`: our own `IIS-C-5452` only; other 2 `{}` |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `1310.2017`, `halfspace coarsely transitive`, `bi-Lipschitz transitive halfspace`, `linear threshold function bi-Lipschitz`, `geodesically convex Hamming cube transitive` | `0` on all 4 plain-phrase queries (`1310.2017`: 15 fuzzy numeric noise hits) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1310.2017`, `coarsely transitive`, `bi-Lipschitz transitive`, `halfspace metric`, `half-space hypercube`, `Hamming cube halfspace` | `total=0` on all 6 |
| Live GitHub Search API (`repositories`) | `"1310.2017"`, `"coarsely transitive"`, `"bi-Lipschitz transitive"`, `"halfspace" "transitive" "Hamming"` | `total=0` on all 4 |
| Quoted Zenodo API (clears Gate 1's `403`!) | `"1310.2017"`, `"coarsely transitive" AND "halfspace"`, `"bi-Lipschitz transitive"` | `"1310.2017"`: `4` unrelated records (plants, biosensor, frog, monuments); other 2 `total=0` |
| Live `tools/arxiv_fetch.py query --no-cache` | 4 queries: `bi-Lipschitz`+`halfspace`+`transitive`/`Boolean cube`/`Hamming`; `coarsely transitive` / `coarse transitivity`; `1310.2017`; `Benjamini`+`Cohen`+`Shinkar` | `0`, `9` (all unrelated: Monte Carlo, hyperbolic quotients, diffusion, etc.), `0`, `1` (`1310.2017v1` itself) |
| **Semantic Scholar citations** (clears Gate 1's `429`!) | `ARXIV:1310.2017` (`17/17`, `next=None`), `DOI:10.1007/s11856-016-1302-0` (`17/17`, `next=None`), `DOI:10.1109/FOCS.2014.17` (`404`) | `17` unique citers (matching `OA 8 + OA 9 = 17`!). Also cross-checked against our prior `bcs-1310.2017-stretch-and-balls/notes/novelty-gate3.md` (`2026-12-12`). |
| OpenAlex single-work API | `10.1007/s11856-016-1302-0` (`W2406726738`, `cited_by=8`, `oa=green`) and `10.1109/focs.2014.17` (`W2099260703`, `cited_by=9`, `oa=closed`) | Both `filter=cites:` returned HTTP `429` (covered by S2 `17/17`) |
| `search_web` | (1) `"Benjamini" "Cohen" "Shinkar" "halfspace" "bi-Lipschitz" "transitive" OR "Problem 5.2" OR "pendant" OR "counterexample"`; (2) `"Bi-Lipschitz Bijection between the Boolean Cube and the Hamming Ball" "halfspace" "Israel Journal" OR "s11856-016-1302-0"` | `0` disproofs / remarks found |

---

## 2. Full `.src` Scans of 4 Additional ArXiv Citers
Regex: `half[- ]?space|linear threshold|LTF|coarsely transitive|coarse transitivity|bi[- ]?lipschitz transitive|problem\s*5\.2|1310\.2017|pendant`
- **`arXiv:2603.04644`** (Mar 2026, *Metric embeddings of cubes into dense subsets of cubes*, 1 `.tex`/`.bbl`): **`0` hits**.
- **`arXiv:1905.11350`** (Boczkowski–Shinkar, *On Mappings on the Hypercube with Small Average Stretch*, 2 `.tex`/`.bbl`): **`0` hits**.
- **`arXiv:1311.6958`** (*Juntas in the $\ell^1$-grid and Lipschitz maps between discrete tori*, 1 `.tex`/`.bbl`): **`0` hits**.
- **`arXiv:1309.3315`** (*On the failure of concentration for the $\ell_\infty$-ball*, 2 `.tex`/`.bbl`): **`1` hit** (`Lip-on-ellinfty-IJM2.bbl:15`, bibliography entry for `1310.2017` only).
*(Note: Gate 1 already `.src`-checked `1501.03016` and `1812.09215` with `0` hits.)*

---

## 3. Uncovered Scope (Flagged for Gate 3)
- **Published *FOCS 2014* / *Israel J. Math.* 2016 PDFs** (`doi:10.1109/focs.2014.17`, `doi:10.1007/s11856-016-1302-0`): verify in Gate 3 (if an OA copy is accessible — `OA` reports `W2406726738` `oa=green`) whether the published *IJM* 2016 version revised Problem 5.2 to say *"balanced halfspace"* vs *"any halfspace"*! (Very important check given the simplicity of the unbalanced counterexample!)
- **Non-arXiv sampling-LB citers** (`10.1145/3404858`, `10.1137/18m1198405`, `10.1145/2934308`, `LIPIcs.ICALP.2026.109`, `LIPIcs.CCC.2023.26`, `LIPIcs.ITCS.2022.40`): titles/venues clearly orthogonal sampling lower bounds; full PDFs not read.
- **`OA filter=cites:`** returned HTTP `429` (mitigated by S2 `17/17` `next=None`).
