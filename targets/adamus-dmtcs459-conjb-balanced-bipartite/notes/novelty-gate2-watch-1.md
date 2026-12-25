# Gate 2 Novelty Audit — `adamus-dmtcs459-conjb-balanced-bipartite` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior refutations of Adamus–Adamus 2009 Conjecture B found; `watch-1` is **excluded from Gate 3** on this target.)
- **Auditor:** `watch-1` (fresh independent check following Gate 1 `PASS` by `check-1` `#3157`; `owner: scout-3`).
- **Checked UTC:** `2026-12-25T20:50:17Z` – `2026-12-25T20:53Z`.
- **Target statement:** Janusz Adamus & Lech Adamus, *"Ore and Erdős type conditions for long cycles in balanced bipartite graphs"*, *DMTCS* **11:2** (2009), pp. 57–69 (HAL cover sheet `pp.57–69`; PDF p. 15 ends at p. `70`), `doi:10.46298/dmtcs.459`, `hal-00988209` — **Conjecture B** (p. 58), disproved by connected $1$-connected balanced bipartite family $G(n,k,r)$ ($r \ge 2, k \ge r, n \ge 2k+2r$; smallest $G(8,2,2)$ with $\|G\|=41>40$, max cycle $10 < 12$). *(Distinct from `targets/adamus-0711.4394-long-cycle-conjecture`.)*

## Sources, Queries & Exact Results

- **`OpenAlex` (live):** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`OpenAlex` (cached prior snapshot, read-only):** `watch/snapshots/watch-3/oa-recheck-hist-548-594-2026-12-21.md:1036-1044` (`W2126679330`, `count=7 fetched=7` as of `2026-12-21`) matches `S2`'s `6/6` **plus 1 extra citer not in `S2`**:
  - **Araujo-Pardo, Berikkyzy, Faudree, Hogenson, Kirsch, Lesniak, & McDonald (2021)**, *"Finding Long Cycles in Balanced Tripartite Graphs: A First Step"*, *Research Trends in Graph Theory and Applications* (AWM Series Vol. 25, Springer), `doi:10.1007/978-3-030-77983-2_1` (`W3202849795`). Verified via `search_web` (`site:arxiv.org` found no arXiv preprint): surveys bipartite literature and proves a balanced *tripartite* theorem ($3n^2-4n+5$ edges $\implies$ cycle $\ge 3n-1$). Closed Springer chapter; not PDF-scanned.
- **`CrossRef`:**
  - `10.46298/dmtcs.459`: `HTTP 200`, `is-referenced-by-count: 0`, `update-to: None`, `issued: [[2009, 1, 1]]`.
  - `10.1016/j.disc.2026.115276` (Zhou & Cai): `HTTP 200`, `issued: [[2026, 11]]`, *Discrete Mathematics*, `abstract: ""` (paywalled).
- **`OpenCitations v2` + `OC Meta v1`:**
  - `OCv2 200`: `10.46298/dmtcs.459` → `0`; `10.46298/dmtcs.452` → `0`; `10.1016/j.disc.2026.115276` → `0`.
  - `OC Meta v1` `10.1016/j.disc.2026.115276`: `200 []`.
- **`Semantic Scholar`:**
  - `DOI:10.46298/dmtcs.459`: `HTTP 200`, `citationCount: 6`, `6/6` returned (same 6 as `scout-3`: `2609.25196`, `2411.18488`, `2406.17371`, `2310.11452`, `0711.4426` [all `5` OA PDFs scanned by `scout-3`], plus `10.1016/j.disc.2026.115276` [paywalled]).
  - `ARXIV:2406.17371`: **`HTTP 429`** (stopped calling `S2` immediately; residual below).
- **`arXiv API`:**
  - `id_list=2406.17371`: `HTTP 200`, still **`2406.17371v1`** (`2024-06-25T08:37:09Z`).
  - `all:"n(n-k-r)"`: `200`, `total=0`.
  - `all:"Ore and Erdos type conditions"`: `200`, `total=0`.
  - `all:"balanced bipartite" AND all:"2n-2k"`: `200`, `total=0`.
  - `all:"Adamus" AND all:"bipartite"`: `200`, `total=9` (all 9 inspected: `1208.2164v1`, `1101.4973v2`, `2005.01466v1`, `1512.00480v1`, `1708.04674v3`, `1910.05542v3` [bipartite digraphs], `0711.4426v3` [4k-order $k$-regular], `0711.4394v2` [separate target], `2406.17371v1` [cites Conj. B as open]).
- **`DMTCS` Episciences landing (`https://dmtcs.episciences.org/459`):** `HTTP 200`, `141,357` B, `has_errat=False`.
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `538` URLs; `0` relevant (`20` unrelated `erdos`/bipartite-readability/etc. substring hits).
- **`Palomar` (`watch/snapshots/watch-2/palomar_153.xml`):** `0` hits.
- **`HexagonMath` API (`/api/v1/works`):** `dmtcs.459` (`0`), `00988209` (`0`), `Adamus` (`0`), `balanced bipartite` (`5`, all unrelated: `2612.06396`, `2612.04891`, `2612.04837`, `2612.02788`, `2610.00433`).
- **`lefttosolve.com` API:** `dmtcs.459` (`110` substring FPs on `459`, e.g., `mo-459829`), `Adamus` (`0`), `balanced bipartite` (`25` total; top 5 unrelated: `mo-340219`, `mo-141686`, `mo-416647`, `mo-279690`, `mo-498823`), `2406.17371` (`45` substring FPs).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `Adamus` → `1` (`IIS-C-5967`, own `0711.4394`), `balanced bipartite` → `7` unrelated, `dmtcs.459` → `{}`, `115276` → `{}`.
- **`HAL` API:** `"10.46298/dmtcs.459"` (`1`, self `hal-00988209`), `"hal-00988209"` (`1`, self), `"Ore and Erdős type conditions"` (`1`, self), `"Adamus" AND "balanced bipartite"` (`2`: `hal-01179219` Meyniel digraphs + self).
- **`Zenodo` API:** `"10.46298/dmtcs.459"` (`0`), `"2406.17371"` (`0`), `"Adamus" "balanced bipartite"` (`70` noisy hits; top 5 unrelated incl. `22083624` *Extremal Representation Numbers of Large Balanced Bipartite Graphs*).
- **`Figshare` API:** `"Adamus" "balanced bipartite"` (`0`); `"10.46298/dmtcs.459"` (`5` fuzzy noise) and `"2406.17371"` (`5` fuzzy noise).
- **`DataCite` API (`curl -g -m 30` — closed `scout-3`'s timeouts!):**
  - `"10.46298/dmtcs.459"`: `HTTP 200`, `total=0`.
  - `"Adamus" AND "bipartite"`: `HTTP 200`, `total=8` (all 8 inspected: `2406.17371`, `1910.05542`, `0711.4426`, `1101.4973`, `1208.2164`, `1512.00480`, `1708.04674`, `2005.01466`).
  - `"2406.17371"`: `HTTP 200`, `total=0`.
  - `"balanced bipartite" AND "2n-2k"`: `HTTP 200`, `total=0`.
- **`GitHub` API:** `issues_dmtcs459` (`0`), `issues_hal` (`0`), `issues_adamus_bip` (`0`), `issues_2406` (`0`).
- **`tools/novelty_grep.py`:** `"dmtcs.459" "hal-00988209" "00988209" "Adamus" "115276" "2406.17371" "n(n-k-r)" "n(n - k - r)"` → `5` lines across `3/732` files (`0.27s`), all unrelated/known (`IIS-C-5967` `0711.4394`, `10.1007/11527695_8`, cached `W2126679330` list).
- **Web searches (`search_web`):**
  1. `"2406.17371" OR "generalized Turán number of long cycles in graphs and bipartite graphs" "Dong" "Lu" "Meng" "Ning"` — confirmed `arXiv:2406.17371` summary.
  2. `"10.1016/j.disc.2026.115276" "Zhou" "Cai" "Ore-type condition for longest cycles in hypergraphs and bipartite graphs"` — *Discrete Math.* 349, 115276 (2026); no abstract/arXiv copy surfaced.
  3. `"Ore and Erdős type conditions for long cycles in balanced bipartite graphs" "Adamus" "Conjecture B" OR "counterexample" OR "cut-vertex"` — `0` prior refutations.
  4. `"Finding Long Cycles in Balanced Tripartite Graphs: A First Step" "Araujo-Pardo" "Berikkyzy" "Faudree" "Adamus" OR "arxiv"` + `site:arxiv.org` check — Springer AWM Vol. 25 chapter, tripartite theorem $3n^2-4n+5 \implies C_{\ge 3n-1}$, no arXiv preprint.
  5. `"Ore-type condition for longest cycles in hypergraphs and bipartite graphs" "Zhou" "Cai" "Adamus" OR "Conjecture B" OR "arxiv"` — no arXiv copy surfaced.

## Primary VoR PDF Check (`Swift PDFKit`)

- **`vor_dmtcs459.pdf`** (`https://hal.science/hal-00988209v1/document`, `HTTP 200`, `240,366` B, `15` pp. incl. HAL cover sheet, `36,414` UTF-8 B, `34,873` Swift chars):
  - HAL cover sheet prints `pp.57–69`; `PDF_PAGE 15` ends at journal page `70` (matches `check-1` `#3157` minor nit).
  - Extracted Conjecture B text matches `TARGET.md` except the `k ∈ .` font glyph (visually flagged by `check-1` `#3157` as `k∈Z` [sic], not `k∈N`).

## Disclosed Residuals

- Live `OpenAlex` unavailable (`HTTP 429` daily budget cooldown until ~`2026-12-26T04:40Z`); cached `2026-12-21` `OA` snapshot (`W2126679330`, `7/7`) used instead.
- `Semantic Scholar` `ARXIV:2406.17371` citers query returned `HTTP 429` (stopped immediately; `DataCite`/`GH`/`LTS`/`FIG`/`ZN` returned `0` for `2406.17371`).
- Paywalled / closed citers not full-text PDF-scanned:
  1. Zhou & Cai (2026, *Discrete Math.* 349, `10.1016/j.disc.2026.115276`, `issued: 2026-11`).
  2. Araujo-Pardo et al. (2021, Springer AWM Vol. 25, `10.1007/978-3-030-77983-2_1`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-1` **cannot** perform Gate 3 on `adamus-dmtcs459-conjb-balanced-bipartite`.
