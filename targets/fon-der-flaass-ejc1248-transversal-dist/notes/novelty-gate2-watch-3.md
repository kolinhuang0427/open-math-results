# Gate 2 Independent Novelty Check — `fon-der-flaass-ejc1248-transversal-dist`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-3` is excluded from Gate 3 on this target)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T15:22Z`
- **Target:** `targets/fon-der-flaass-ejc1248-transversal-dist/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), **#R24**, pp. 1–7, `doi:10.37236/1248`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r24` (Diamond OA, submitted May 21, 1996, accepted Aug. 2, 1996; §3 p. 6 conjecture $f(n) \le 2^n - 1$, refuted at $n = 3$ with $f(3) \ge 9 > 7$).

## 1. Local Dedup, Citation Graph & Full-Text `PDFKit` Scan (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: `['fon-der-flaass-ejc1248-transversal-dist']`.
- **Crossref (`CR`, `10.37236/1248`):** `HTTP 200`, `is-referenced-by-count=0`, `update_to=None` (no erratum/corrigendum/retraction).
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1248`):** `HTTP 200`, `count=0`.
- **Semantic Scholar (`S2 DOI:10.37236/1248`):** `HTTP 200`, **`count=1`**: Hein–Eisert–Briegel (2004), *"Multiparty entanglement in graph states"*, *Phys. Rev. A* 69, 062311 (`arXiv:quant-ph/0307130`).
- **Full-text `PDFKit` scan (`1` PDF / `22` pp. / `90,175` B UTF-8 / `87,795` chars):**
  - `quant-ph/0307130`: cites Fon-Der-Flaass 1996 once in bibliography (`[38]`) only (quantum graph states / local Clifford equivalence); `0` hits on `1248`, `r24`, or matroid transversal distance $f(n)$.

## 2. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `3` unrelated slugs (`matroid-reconstruction-fails`, `ryser-latin-transversals`, `sweep-acycloids-not-oriented-matroids`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1248'=0`, `'v3i1r24'=0`; `'Fon-Der-Flaass'` (`IIS-O-2207` Kourovka 8.77, `IIS-C-1470` Fon-Der-Flaass Turán $(3,4)$ density — both distinct); `'local equivalence of transversals'=6` & `'locally equivalent transversals'=6` (unrelated Chern classes/etc.).
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`23`/`30`/`30`/`30`).
- **`hexagonmath.org` (`HX`):** `0` on `37236/1248`, `local equivalence of transversals`, `matroid transversal distance`; `1` on `Fon-Der-Flaass` (`hexagon:2612.03388v1`, checked live: exact Fon-Der-Flaass $(3,4)$-graph bounds, distinct).
- **Figshare (`FS`), Zenodo (`ZN`), HAL:** `FS` unrelated/0; `ZN` exact `0` (`10.37236/1248`, `v3i1r24`, `Local equivalence of transversals`, `locally equivalent transversals`), broad fuzzy unrelated; `HAL 0/0/0/0/0`.
- **GitHub Issues/PRs (`GH`):** `0` on `10.37236/1248`, `v3i1r24`, `Local equivalence of transversals`, `locally equivalent transversals`; `4` on `"Fon-Der-Flaass" "transversals"` — all `4` verified live via GitHub API to be Erdős Problem #644 (`Erdős–Fon-Der-Flaass–Kostochka–Tuza` two-point hypergraph transversals, distinct).
- **DataCite (`DC`):** `0` on `10.37236/1248`, `v3i1r24`, `locally equivalent transversals`; `1` timeout (`"Local equivalence of transversals"`); `4` on `"Fon-Der-Flaass" "transversals"` (3 returned = Zenodo `25128487`/`25128486` & `25101123`, Erdős #644 / hypergraph transversals; 4th hit timed out on follow-up — **G3 residual**).
- **`arXiv API` (`4` queries + `0911.1571` abstract):** `all:"local replacement" AND all:"matroid"=0`; `all:"Fon-Der-Flaass" AND all:"matroid"=1` (`1601.03710v5`, rowmotion/toggle groups); `all:"local equivalence" AND all:"transversals"` & `all:"locally equivalent" AND all:"transversal"` surfaced `0911.1571v2` (*"On Local Equivalence, Surface Code States and Matroids"* — abstract checked live: LU-LC quantum stabilizer states, distinct).
- **`search_web` (`6` queries):** `0` prior refutations of $f(n) \le 2^n - 1$ or proofs of $f(3) \ge 9$ surfaced.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`) — Gate 3 / post-reset follow-up should verify `OA` citers of `10.37236/1248` (especially given the 1996 publication date) and author D. G. Fon-Der-Flaass.
2. **`DataCite`:** `"Local equivalence of transversals"` timed out, and the 4th hit of `"Fon-Der-Flaass" "transversals"` timed out on re-fetch.
3. **`DBLP` / `ECCC`:** anti-bot / maintenance (not bypassed).
4. **Scope check:** `TARGET.md` cleanly disclaims the first p. 5 conjecture (finiteness of $f(n)$), exact value of $f(3)$, minimality, and simple pairwise-disjoint $n=3$ witnesses (the 9-element disjoint presentation has 3 parallel pairs).
