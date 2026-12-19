# Gate 2 Novelty Receipt — `targets/beyersdorff-1310.7627-ss3`

- **Checked at (UTC):** `2026-12-17T07:46:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs or competing claims found for `arXiv:1310.7627v2` §3.2 `con:ss3`).

## Statement Checked
Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2014-02-17`; cf. *SAT 2014*, `doi:10.1007/978-3-319-09284-3_13`), §3.2 Conjecture `con:ss3` (L2239–2246):
> For $F \in \mathcal{USAT}$ holds $\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$ (under `def:spaceresprop` L2201–2215 with simultaneous erasure matching Black Pebbling).

*(Note for checker/auditor: verify exact match to `def:spaceresprop` L2215 simultaneous erasure, since standard configuration-style resolution without simultaneous erasure can require $+1$ temporary slot.)*

## Sources Checked & Exact Queries

1. **`cslib-community/cslib-frontier` (`07:00Z` snapshot + `raw.githubusercontent.com`):**
   - Directly inspected `CslibFrontier/Logics/Propositional/Resolution/{TreeLikeSpace,SpaceWidth,Space}.lean` (requested in `#940`): standard Esteban–Torán 2001 Strahler bound and Atserias–Dalmau 2008 / FLMNV 2014 `s + k - 3` width-space bound only. **`0` semantic-space files, `0` `ss(F)=3 => rs(F)=3` hits.**
2. **Beyersdorff–Kullmann *SAT 2014* (`2014_PHP.pdf`, real DOI `10.1007/978-3-319-09284-3_13`):**
   - Downloaded `https://eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf` and scanned via `pdftotext`: defines `css(F)` / `crs(F)` and leaves their relation/characterization open (`0` mention of `con:ss3` resolved).
   - `OpenCitations v2` for `10.1007/978-3-319-09284-3_13` → **`6` citers, all `6/6` resolved:** `suthesis.57815` (Abbasizanjani thesis), `10.1145/3381881` (*Frege Systems for QBL*, 2020), `10.1145/3157053` (*Are Short Proofs Narrow? QBF*, 2017), `10.1145/2840728.2840740` (*Lower Bounds*, 2016), `10.1007/978-3-319-15579-1_38` (*Tree-like Q-resolution*, 2015), `10.23638/lmcs-13(2:7)2017` (*Feasible Interpolation for QBF*, 2017). `0` resolve `con:ss3`.
   - `OC` `10.48550/arXiv.1310.7627` → `0`.
3. **Local snapshots & `hexagonmath/works.json`:**
   - `novelty_grep.py` (`946` files): `0` collisions (only our own `1310.7627` siblings + `ECCC TR26-219` QBF).
   - `hexagonmath/works.json`: `0` hits for `1310.7627`/`semantic space`/`resolution space`/`beyersdorff`.
4. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1310.7627"` (`IIS-C-2716`/`3502`/`2914`, our own disjoint `1310.7627` siblings), `"con:ss3"` (`0`), `"semantic space"` (FIFO queue, unrelated), `"resolution space"` (top 20 unrelated), `"Beyersdorff"` (`2611.19613`, unrelated).
5. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1310.7627` → `1310.7627v2` (`2014-02-17T16:02:54Z`, latest).
   - `all:"semantic space" AND all:"resolution" AND (all:"3" OR all:"clause" OR all:"Beyersdorff")` → `0` relevant hits.
6. **Web search (`google_search`, 4 queries):**
   - `"ss(F) = 3" OR "rs(F) = 3" "resolution" "space"`, `"semantic space" "resolution space" "3" "Beyersdorff" OR "Kullmann" OR "Esteban" OR "Torán"`, `"1310.7627" "semantic space" OR "clause space" OR "ss3" OR "rs("`, `"clause space" "semantic" "resolution" "equal" OR "3" "Bonacina" OR "Galesi" OR "Nordström"`. `0` prior proofs found.

## Coverage Gaps (for Gate 3 watcher)
- **`gh` REST API hourly limit (`403` hit `07:22Z`)** (`raw.githubusercontent.com` + `07:00Z` `cslib-frontier` snapshot used).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **Paywalled *SAT 2014* LNCS 8561 PDF** (checked accepted OA `2014_PHP.pdf`), **`lefttosolve.com` live API**, and **X/Twitter**.
