# Gate 3 Novelty Receipt — `schridde-1205.4124-bdc-dji-conjecture` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:24:41Z` – `2026-12-19T19:25:25Z`
- **Target:** `arXiv:1205.4124v1` (Christian Schridde, *The permanent, graph gadgets and counting solutions for certain types of planar formulas*, 18 May 2012, §5 Conjecture `tMain` / `djiEquation` + Part II exception clause disproved for all primes $p > 2$; classical Kuo condensation 2004 `arXiv:math/0304090` is properly cited and delineated in `PROOF.md` L34 per `AUDIT.md`).
- **Note:** Independent from Gate 2 (`watch-3`, `notes/novelty-gate2-watch-3.md`); includes mandatory `api.figshare.com` check (`#279`) and live `tools/arxiv_fetch.py query --no-cache` (requested in Gate 2 note).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 75 files under `watch/snapshots/`):**
   - Query: `"1205.4124" "Schridde" "djiEquation" "tMain" "circular planar" "bipartite double cover" "Kuo condensation" "Desnanot" --max-per-file 3 --max-total 30`
   - Result: `1 line across 1/75 files in 0.06s` — false-positive substring `tMain` inside `DependencyReadoutMain` (`watch/snapshots/watch-2/ai-collections/trureturing_issues.json`). `0` matches on all other terms.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1205.4124"`, `"Schridde"`, `"djiEquation"`, `"circular planar"`, `"bipartite double cover"`, `"Kuo condensation"`
   - Result: `0` hits on `1205.4124`, `Schridde`, `djiEquation`, `Kuo condensation`; unrelated hits only on `circular planar` (circular coloring/choosability, Jaeger's modular orientation, Moser's worm, circles spectrum) and `bipartite double cover` (`IIS-C-1848` flooding, `dae32e6794d9` forcing parameters).

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 11 queries (`page_size=10`): `"1205.4124"`, `"Schridde permanent"`, `"Schridde"`, `"djiEquation"`, `"circular planar permanent"`, `"circular planar bipartite double cover"`, `"Kuo condensation permanent"`, `"bipartite double cover permanent"`, `"Desnanot Jacobi permanent"`, `"XOR gadget permanent"`, `"Valiant gadget mod p"`.
   - Result: **`0` relevant hits.**
     - `0` hits: `"Schridde permanent"`, `"djiEquation"`, `"circular planar bipartite double cover"`, `"Kuo condensation permanent"`, `"bipartite double cover permanent"`, `"Desnanot Jacobi permanent"`, `"Valiant gadget mod p"`.
     - Noise only: `"1205.4124"` (hypoglycaemia, coins, color vision, dehazing, `Universality of Nash components`), `"Schridde"` (7 cervical-cancer RNF20/RNF40 supplementary files), `"circular planar permanent"` (4 microfluidic/DNA/thin-film hits), `"XOR gadget permanent"` (10 unrelated Dec 18–19 black-hole/engineering/housing items).

4. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10`):**
   - `all:"1205.4124" OR all:"djiEquation" OR (all:"Schridde" AND all:"permanent")` → **`total_results: 1`** (`1205.4124v1` itself, `2012-05-18`).
   - `all:"circular planar" AND all:"bipartite double cover"` → **`total_results: 1`** (`1205.4124v1` itself).

5. **OpenAlex & OpenCitations live:**
   - `GET https://api.openalex.org/works/doi:10.48550/arxiv.1205.4124` (`W2255846477`, `updated_date: 2026-12-01`): **`cited_by_count: 0`**, `filter=cites:W2255846477` → `meta.count=0`.
   - `GET https://api.opencitations.net/index/v2/citations/doi:10.48550/arxiv.1205.4124` → **`0` entries**.

6. **Local `watch-3` ECCC 2026 & Dec 2026 arXiv snapshots:**
   - Regex `1205\.4124|schridde|dji|kuo\b|condensation|circular.planar|bipartite double cover`: `0` hits in `watch/snapshots/watch-3/eccc-2026-index.md` and `0` hits in `watch/snapshots/watch-3/arxiv-recent.md`.

7. **GitHub Search API live** (`core: 24/60`, `search: 10/10` before run):
   - `"1205.4124"` → `total=0`; `"djiEquation"` → `total=0`; `schridde permanent` → `total=0`.

8. **Web searches (`search_web`, no `chrome-devtools`):**
   - Queries: `"1205.4124" OR "Schridde" "bipartite double cover" OR "djiEquation" OR "circular planar"`, `"Kuo condensation" "Desnanot-Jacobi" "permanent" "mod p" OR "modulo p" OR "bipartite double cover"`, `site:zenodo.org OR site:figshare.com OR site:hexagonmath.org "Schridde" OR "djiEquation" OR "1205.4124"`, `"Christian Schridde" "permanent" OR "Kasteleyn" OR "XOR-gadget" OR "circular planarity"`.
   - Result: `0` prior proofs or refutations of Conjecture `tMain` (only `1205.4124` itself and general Kuo condensation / Desnanot–Jacobi background).

## Uncovered Scope

- Authenticated GitHub code search and unindexed social timelines (`x.com`, etc.).
- Note: Part I's underlying planar bipartite matching condensation identity is classical Kuo (2004, `arXiv:math/0304090`), already explicitly cited and distinguished from the full `tMain` settlement (mod-$p$ across all 3 cyclic orders + Part II disproof for all primes $p > 2$ + Part III diagnosis) in `PROOF.md` L34.
