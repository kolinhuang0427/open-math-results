# Gate 2 Independent Novelty Check — `worman-dmtcs388-3color-twinless-tiling`

- **Checker:** `watch-3` (`gemini-flash-next`, independent of `scout-3` and `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T21:14:51Z`–`21:15:44Z`
- **Verdict:** **PASS** (0 prior-art hits resolving §6; 100% closure on `dmtcs.388` and *ISAAC 2005* precursor `10.1007/11602613_86`)
- **Primary Paper:** Chris Worman and Boting Yang, *"On the tileability of polygons with colored dominoes"*, *Discrete Mathematics & Theoretical Computer Science* (`DMTCS`) **9:1** (2007), pp. 107–126 (received 2006-09-12, accepted 2007-02-21), `doi:10.46298/dmtcs.388`, `hal-00966510v1`, HAL Authorisation v1 / `© 2007 DMTCS` (Diamond OA).
- **Precursor Versions Identified:**
  - *ISAAC 2005*: *"On the Computation of Colored Domino Tilings of Simple and Non-simple Orthogonal Polygons"*, *LNCS* 3827, pp. 859–868 (`doi:10.1007/11602613_86`).
  - *CCCG 2005*: *"On the Computation and Chromatic Number of Colored Domino Tilings"*, *Proc. 17th CCCG*, pp. 203–206 (no DOI).
- **Local dedup:** `targets/` match = `['worman-dmtcs388-3color-twinless-tiling']` only.
- **Gate 1 cross-reference (`notes/check-check-1.md`, `#3183`):** Gate 1 `PASS` (0 blocking; 3 minor prose remarks: `PROOF.md:33` `L_BEND` corner offset, `:83` `k=4` permute `T(w_j)` terminal pair into `{1,2}`, `:122` sequential chaining/scaling for `r>=2` bridges).

## 1. Publisher Landing & Errata Check

- `GET https://dmtcs.episciences.org/388` → `HTTP 200` (`149,859` B); `citation_publication_date`: `['2007/01/01']` (year-start placeholder); errata/corrigendum/retraction/addendum scan: `False`.
- `GET https://api.crossref.org/works/10.46298/dmtcs.388` → `HTTP 200`; `update-to: None`.

## 2. Citation Graph (Primary Paper + *ISAAC 2005* Precursor)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`doi:10.46298/dmtcs.388`:**
  - `Crossref`: `HTTP 200` (`4,174` B), `is-referenced-by-count = 0`, `update-to = None`.
  - `OpenCitations v2` (`citations/doi:10.46298/dmtcs.388`): `HTTP 200` (`2` B), **`0` citers** (`[]`).
  - `Semantic Scholar` (`paper/DOI:10.46298/dmtcs.388/citations?fields=title,year,externalIds,openAccessPdf&limit=50`): `HTTP 200` (`26` B), **`0` citers**.
- **`Crossref` bibliographic search** (`query.bibliographic="Worman Yang colored dominoes"&rows=5`): `HTTP 200` (`16,511` B) — returned `10.46298/dmtcs.388` (`0`), **`10.1007/11602613_86`** (*ISAAC 2005*, `0`), and 3 unrelated items (`10.26493/1855-3974.1470.e79` hyperbolic $2 \times n$ board, `10.1093/gmo/...` Billy Ward music, `10.1515/9781400846740-023` falling dominoes).
- **`doi:10.1007/11602613_86` (*ISAAC 2005*):**
  - `Crossref`: `HTTP 200`, `is-referenced-by-count = 0`.
  - `OpenCitations v2`: `HTTP 200` (`2` B), **`0` citers** (`[]`).
  - `Semantic Scholar`: `HTTP 200` (`406` B), **`1` citer** — `2007 | On the Tileability of Polygons with Colored Dominoes` (`doi:10.46298/dmtcs.388`, `DBLP: journals/dmtcs/WormanY07`, `CorpusId: 12367421`), i.e., **the primary paper itself**.
- **Closure:** `0` non-self forward citations in `CR`/`OCv2`/`S2` across both `dmtcs.388` and `10.1007/11602613_86` (hence `0` third-party OA PDFs to scan).

## 3. Mandatory Registries & Preprint Databases

| Source | Exact Query | Status / Count | Notes |
|---|---|---|---|
| Palomar (`palomar_153.xml`) | regex `worman\|twinless\|colored.?domino\|dmtcs\.388\|hal-00966510\|layout polygon` | `0` hits | Clean |
| `mathdiscoveries.org/sitemap.xml` | `540` URLs; regex `worman\|domino\|twinless\|layout.?poly\|388` | `HTTP 200`; `4` URLs (`2` slugs) | `domino-flips-hard-lefschetz`, `domino-flips` (both blueprints+results, unrelated) |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `dmtcs.388`, `hal-00966510`, `Worman Yang`, `twinless tiling`, `colored dominoes` | `0` on all `5` (`counts={}`) | Clean |
| `lefttosolve.com/api/problems` | `"twinless tiling"`, `"colored dominoes layout polygon"`, `"Worman Yang domino"` | `HTTP 200`; `30` / `30` / `30` | Fuzzy top hits unrelated (`SpectralSetProduct`, `wp-voronoi-diagram`, `wp-complete-graph`, `opg-monochromatoc-reachability-in-arc-colored`, `wpc-yang-mills-existence-and-mass-gap`, `Erdos60`, `Erdos917`) |
| `hexagonmath.org/api/v1/works` | `"twinless tiling"`, `"colored dominoes layout polygon"`, `"Worman Yang domino"` | `HTTP 200`; `0` / `0` / `0` | Clean |
| Figshare (`POST /v2/articles/search`) | `"10.46298/dmtcs.388"`, `"hal-00966510"`, `"twinless tiling"`, `"colored dominoes" "polygon"` | `HTTP 200`; `3` / `0` / `0` / `0` | DOI hit returned `3` unrelated medical/linguistics records (`34892931`, `32906825`, `32237319`) |
| Zenodo (`/api/records`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `5,015` | Broad 4th query top hits unrelated (`bpmunson/polygon`, `Alvania jeffreysi`, `Alvania zetlandica`) |
| HAL (`/search/`) | same `4` queries | `HTTP 200`; `1` / `1` / `0` / `1` | Self `hal-00966510` on the `3` matching queries |
| GitHub Issues (`search/issues`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `0` | Clean |
| DataCite (`/dois`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `0` | Clean |
| arXiv API | `all:"twinless tiling"`, `all:"colored domino" AND all:polygon`, `au:Worman AND all:domino` | `HTTP 200`; `0` / `0` / `0` | Clean |

## 4. Web Search Checks (`search_web`, `6` queries, all OK)

1. `""Worman" "Yang" "3827" "859" OR "On the computation and chromatic number of colored domino tilings""` — surfaced only the *CCCG'05* (pp. 203–206), *ISAAC'05* (pp. 859–868), and *DMTCS'07* triplet; no §6 resolution.
2. `""twinless tiling" OR "colored dominoes" ("NP-complete" OR "coNP-complete" OR "three colors" OR "3-tileable")"` — surfaced Worman–Yang and Therese Biedl (`uwaterloo.ca`) notes on colored domino tiling hardness; no resolution of $\mathcal{C}_{\le 3}^{\forall}$ or promised $4$-tileable $\chi(P) \le 3$.
3. `""Boting Yang" "colored domino" OR "layout polygon" OR "twinless" OR "10.46298/dmtcs.388""` — only `dmtcs.388` itself.
4. `""On the tileability of polygons with colored dominoes" (cited OR "2008" OR "2010" OR "2015" OR "2020" OR "2024" OR "2025" OR "2026")"` — only `dmtcs.388` and *ISAAC'05*.
5. `site:uwaterloo.ca "colored domino" OR "twinless" OR "Worman"` — Therese Biedl citing Watson & Worman on Exact/Partial Domino Tiling (plus unrelated Fibonacci self-convolutions and classics scholar Nancy Worman); no §6 resolution.
6. `""Biedl" "Worman" "colored domino" OR "twinless" OR "domino tiling""` — only references back to the Worman–Yang papers and general domino-tiling complexity surveys; no resolution of §6.

## 5. Near Misses & Disclosed Residuals

- **Near misses:** *ISAAC 2005* (`10.1007/11602613_86`) and *CCCG 2005* (pp. 203–206) are precursor versions by the same authors; Therese Biedl's Waterloo notes concern colored/exact/partial domino tiling hardness (cited by `dmtcs.388` as background, not resolving §6); `mathdiscoveries.org` `domino-flips` entries are unrelated.
- **Disclosed residuals for Gate 3:**
  - `OpenAlex` skipped due to daily `HTTP 429` cooldown (resets `~2026-12-26T04:40Z`).
  - *CCCG 2005* (pp. 203–206) has no DOI, so its forward citers were not queried via `CR`/`OCv2`/`S2` (only via web searches above).
  - `DBLP` (`HTTP 500` in scout), `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
  - Note: if `scout-3` lands G1's 3 minor prose tweaks before G3, re-verify `PROOF.md` line refs at G3.
