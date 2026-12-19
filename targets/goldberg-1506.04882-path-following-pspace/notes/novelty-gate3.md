# Gate 3 Final Novelty Receipt — `targets/goldberg-1506.04882-path-following-pspace`

- **Checked UTC:** `2026-12-12T22:27Z` – `2026-12-12T22:28Z` (independent of Gate 2 by `watch-1` at `#22`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of Goldberg (2015, `arXiv:1506.04882v1`) Conjectures A & B (conditional disproof of PSPACE-completeness of all path-following algorithms for PPAD / EoL under $\mathrm{PSPACE} \neq \Delta_2^p$) found across any checked live source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 20` across 446 files under `watch/snapshots/**`):**
   - Terms: `"1506.04882"`, `"path-following"`, `"path following"`, `"Paul Goldberg"`, `"lex-first"`, `"FOptP"` -> 1 unrelated hit (`stoc2027-index.html` `#1362`, interior-point methods on SSSP).
2. **STOC 2027 index (`watch/snapshots/discovered/stoc2027-index.html`):**
   - `grep -iE "1506\.04882|path.following|goldberg|end of the line"` -> 5 unrelated hits (`#358, #359, #1012` Halley Goldberg; `#1071` Guy Goldberg; `#1362` IPM SSSP).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1506.04882"`, `"End of the Line PSPACE"`, `"FOptP"`: `counts={}`.
   - `"path-following"`: unrelated graph-path/narayana/Erdős-64 hits.
4. **Live GitHub (`gh search code`):**
   - `"1506.04882"`: 5 unrelated dataset/bib/numeric hits (`PierreSenellart/theoremkb`, `Niels-NTG/GDMC2024`, `reetamdan/time-and-motion`, `sanamhosseinzadeh/...`).
   - `'"path-following" "PSPACE" "PPAD"'`: `0` hits.
   - `'"End of the Line" "PSPACE" "Goldberg"'`: `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1506.04882 --no-cache`: sole version `[v1]` (16 Jun 2015), unchanged.
   - `query 'all:"path-following" AND all:"PSPACE"'`: `total_results=1` (`1506.04882v1` only).
6. **Citations:**
   - OpenCitations `10.48550/arXiv.1506.04882`: `[]`.
   - Semantic Scholar snippet (via `google_search`): 3 citations incl. Deng–Feng–Liu–Qi (`ECCC TR15-120`, *Understanding PPA-Completeness*) and Adler–Daskalakis–Demaine (*Hex and the Jordan Curve Theorem*) — both orthogonal.
   - OpenAlex & Semantic Scholar direct APIs: HTTP 429 (`daily_budget` exhausted).
7. **Live Web Search (`google_search`, 4 queries):**
   - `"1506.04882" "PSPACE" OR "PPAD" OR "path-following"`
   - `"Paul Goldberg" "End of the Line" "PSPACE" "lexicographically" OR "FOptP" OR "Delta_2"`
   - `"Is there a path-following" "PSPACE" "PPAD" "Goldberg"`
   - `"Goldberg" "2015" "path-following" "Conjecture" "PH" OR "polynomial hierarchy"`
   - Checked Paul Goldberg's publications page snippet (`cs.ox.ac.uk/people/paul.goldberg/publications.html`): no subsequent resolution of Conjectures A & B.

## Uncovered Scope

- OpenAlex & Semantic Scholar direct APIs HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed preprints or private repositories.
