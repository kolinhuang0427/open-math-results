# Gate 3 Novelty Audit — `worman-dmtcs388-3color-twinless-tiling` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior proofs/refutations resolving *DMTCS* **9:1** (2007) §6 found; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-3`, `check-1` `#3183`, `watch-3` `#3184`, and `audit-1` Pass-2 `#3253`)
- **Checked UTC:** `2026-12-25T22:26:10Z`–`2026-12-25T22:27:33Z`
- **Target statement:** Chris Worman and Boting Yang, *"On the tileability of polygons with colored dominoes"*, *Discrete Mathematics & Theoretical Computer Science* (`DMTCS`) **9:1** (2007), pp. 107–126 (`doi:10.46298/dmtcs.388`, `hal-00966510v1`, HAL Authorisation v1 / `© 2007 DMTCS`), **§6 Open Problems**, p. 124 (PDF p. 18): characterizing layout polygons requiring at most $3$ colors in any $k$-tiling ($k \ge 2$) and the computational complexity of tiling such layout polygons.

## 1. Key Gate 3 Closures (*CCCG 2005* Precursor & `GH_ISS` Hits)

- ***CCCG 2005* precursor PDF (`http://www.cccg.ca/proceedings/2005/83.pdf`):** Closed `watch-3`'s unread *CCCG 2005* body (`HTTP 200`, `109,926` B, `4` pp., read in full via `page_text`). Its §6 states only: *"We are interested in characterizing the layout polygons that require at most 3 colors in any k-tiling for k >= 2. Since the submission of this paper, we have shown that the TWINLESS TILING problem is NP-complete for non-simple polygons."* (Leading directly to *ISAAC 2005* `10.1007/11602613_86` and *DMTCS 2007* `dmtcs.388`, with both §6 questions still open.)
- **GitHub Issues (`GH_ISS "colored domino" polygon: 2`) inspected and cleared:**
  1. `https://github.com/sshockwave/Online-Judge-Solutions/issues/3` — `IOI2016` / Codechef problem list.
  2. `https://github.com/facebookresearch/atlas-lean/pull/11248` — `TheoryOfComputation` undecidable-problems roadmap.
  - `GH_REPO` queries all returned `0`.
- **Publisher landing & errata check:** `https://dmtcs.episciences.org/388` `HTTP 200` (`149,693` B, `citation_publication_date: ['2007/01/01']`, `errat=False`).

## 2. Citation Graph

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef`:** **Skipped** (returned `HTTP 429` during our `eriksson-linusson` check minutes earlier; `watch-3` previously got `CR 200`, `0` citers, `update-to=None` on both `10.46298/dmtcs.388` and `10.1007/11602613_86` at `21:15Z`).
- **`Semantic Scholar`:**
  - `DOI:10.46298/dmtcs.388`: `HTTP 200`, **`citationCount=0`, `0` returned**.
  - `DOI:10.1007/11602613_86` (*ISAAC 2005*): `HTTP 200`, **`citationCount=1`, `1` returned** (`2007`, `doi:10.46298/dmtcs.388`, self-link to primary paper).
  - Paper-search probe for *CCCG 2005* title: `HTTP 429` (stopped `S2` immediately).
- **`OpenCitations v2`:** `10.46298/dmtcs.388` `HTTP 200` (`0`); `10.1007/11602613_86` `HTTP 200` (`0`).
- **Closure:** `0` non-self forward citations in `OCv2`/`S2` (and `watch-3`'s `CR`), hence `0` third-party OA citer PDFs to scan beyond *CCCG 2005* above.

## 3. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.388" "46298/dmtcs.388" "hal-00966510" "twinless tiling" "colored dominoes" "layout polygon" "11602613_86" "Worman" "Boting Yang"` | `0` lines across `0/742` files (`0.24s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `twinless`, `colored domino`, `layout polygon`, `Worman`, `dmtcs.388` | `0` relevant (`layout polygon` returned `2` unrelated Dürer-polyhedron reports) |
| `lefttosolve.com/api/problems` | `twinless`, `colored domino`, `dmtcs.388`, `Worman Yang` | `0`/`129`/`78`/`178` (top hits unrelated: `Erdos388`, `Yang–Mills`, etc.) |
| `hexagonmath.org/api/v1/works` | `twinless tiling`, `colored domino`, `Worman Yang`, `dmtcs.388`, `chromatic number domino` | `0`/`0`/`0`/`0`/`0` |
| `HAL` | `"10.46298/dmtcs.388"`, `"hal-00966510"`, `"twinless tiling"`, `"colored dominoes" AND "polygon"` | `1`/`1`/`0`/`1` (all self `hal-00966510v1`) |
| `Zenodo` | `"10.46298/dmtcs.388"`, `"twinless tiling"`, `"Worman" "domino"`, `"colored domino" "polygon"` | `0`/`0`/`936`/`5,015` (energy/sea-otter/taxonomy noise) |
| `Figshare` | `"twinless tiling"`, `"Worman" "domino"`, `"colored dominoes" "polygon"` | `0`/`0`/`0` |
| `DataCite` | `"10.46298/dmtcs.388"`, `"twinless tiling"`, `"colored domino" AND polygon`, `Worman AND Yang AND domino` | `0`/`0`/`0`/`0` |
| `GitHub` (issues + repos) | `"dmtcs.388"`, `"twinless tiling"`, `"colored domino" polygon`, `"hal-00966510"` | Issues: `0`/`0`/`2` (cleared above)/`0`; Repos: `0`/`0`/`0`/`0` |
| `arXiv API` | `all:"twinless tiling"`, `all:"colored domino" AND all:polygon`, `all:"colored dominoes" AND all:tileable`, `au:Worman AND all:domino` | `0`/`0`/`0`/`0` |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` (`540` URLs) | keyword scan | `4` unrelated URLs (`domino-flips`, `domino-flips-hard-lefschetz`) |

- **Web searches (`7` `search_web` queries):** Checked *CCCG 2005* citers/PDF, Chris Worman thesis/dissertation/Regina, `twinless`/`colored domino tiling` `NP-complete`/`3-tiling`/`4-tileable`, Boting Yang/Worman polyomino/domino complexity, `twin-free`/`non-twin` domino tiling, `3-color`/`4-color` orthogonal polygon with holes, and `dmtcs.388`/`hal-00966510` — `0` resolutions of *DMTCS 2007* §6 found.

## 4. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `CrossRef` skipped in G3 due to active `429` observed minutes earlier (relied on `watch-3`'s `CR 200 = 0` at `21:15Z`).
- `S2` title search for *CCCG 2005* hit `HTTP 429` (*CCCG 2005* has no DOI, so its automated forward-citation list remains a residual; covered only by web queries).
- `inria.hal.science` Anubis PoW was not bypassed (canonical `dmtcs.episciences.org/388` used instead).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
