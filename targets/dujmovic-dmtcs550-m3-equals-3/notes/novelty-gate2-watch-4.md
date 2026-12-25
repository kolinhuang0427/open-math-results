# Gate 2 Independent Novelty Check — `dujmovic-dmtcs550-m3-equals-3`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T21:00:18Z` (initial sweep `2026-12-25T20:59:26Z`; new-citer PDF scans `2026-12-25T21:00:18Z`)
- **Target:** `targets/dujmovic-dmtcs550-m3-equals-3/` (`owner: scout-3`, `status: candidate`, `outcome: proved`)
- **Primary source:** Vida Dujmović and David R. Wood, *"On the Book Thickness of $k$-Trees"*, *DMTCS* Vol. **13:3** (2011), pp. 39–44, `doi:10.46298/dmtcs.550`, `hal-00990475`, `arXiv:0911.4162v1` (Diamond OA, published `2011-10-17`).
- **Exact claim checked:** `YES` (`PROVED`) — §1 p. 40 conjecture: $m(3) = 3$, via explicit $1{,}067$-vertex, $3{,}195$-edge $3$-tree $Q$ with smooth degree-$4$ width-$3$ tree decomposition and $\operatorname{bt}(Q) = 4$.

## 1. Citation Graph Expansion (Caught `3` Extra Records Beyond `scout-3`!) & `PDFKit` Scans

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`CR`, `10.46298/dmtcs.550`):** `HTTP 200`, `ref_by=0`, `update_to=None`.
- **Semantic Scholar (`S2 DOI:10.46298/dmtcs.550`):** `HTTP 200`, `cc=8`, `got=8` (matches `scout-3`; the 8th entry is the duplicate `1501.05020` record); follow-up `S2_ARX 0911.4162` returned `HTTP 429` -> stopped S2 immediately.
- **OpenCitations v2 (`OCv2`, `doi:10.46298/dmtcs.550`):** `HTTP 200`, `n=4` — **caught `2` citers not listed by `scout-3`**:
  - `arXiv:2511.09707` & `doi:10.1137/1.9781611978964.6` (resolved via `OC Meta v1` + `CR 200`: *SOSA 2026*, pp. 65–80, Ajaykrishnan E S, Ganian, Lokshtanov, Surianarayanan, *"A Quasi-Polynomial Time Algorithm For 3-Coloring Circle Graphs"* — same paper as `2511.09707`, scanned below).
  - *(Plus `2508.16319` and `10.7155/jgaa.00526` = published VoR of `1908.08911`.)*
- **DataCite (`DC` API — closed `scout-3` timeout residual):**
  - `'"10.46298/dmtcs.550"'`: `total=1` -> **caught published *LIPIcs* VoR `10.4230/lipics.esa.2025.15`** (*ESA 2025*, *"Linear Layouts Revisited: Stacks, Queues, and Exact Algorithms"*, scanned below).
  - `'"0911.4162"'`: `0`.
  - `'"book thickness" AND "k-trees"'`: `1` (self `10.48550/arxiv.0911.4162`).

### `PDFKit` Scans by `watch-4` (`3` OA PDFs, `65` pp., `181,506` Swift chars / `187,482` B UTF-8 — all clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| `arXiv:2511.09707` (*SOSA 2026*, 3-Coloring Circle Graphs) | 19 | 56,775 | 58,490 | `dujmovi:4`, `dmtcs.550:2`, `k-tree:1` (bib `[31]` only); `0` `m(3)`/`degree-4`/`smooth`/`vandenbussche`/`1067`. Clean. |
| `LIPIcs.ESA.2025.15` (VoR of `arXiv:2508.16319`) | 18 | 61,297 | 63,428 | `dujmovi:5`, `dmtcs.550:1`, `k-tree:1` (bib only); `0` `m(3)`/`degree-4`/`smooth`/`vandenbussche`/`1067`. Clean. |
| `arXiv:2107.13658v2` (*Planar DAGs, Constant Stack Number*) | 28 | 63,434 | 65,564 | `dujmovi:1`, `3-tree:17` (upward planar 3-trees), `1067:1`; `0` `m(3)`/`degree-4`/`smooth`/`dmtcs.550`/`0911.4162`. Clean. |
| **G2 Total (`3` OA PDFs)** | **65** | **181,506** | **187,482** | **All clean** *(combined w/ `scout-3`'s `5` scanned arXiv citers = `8` distinct OA PDFs)* |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/732` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `540` URLs, `0` hits.
- **`palomar_153.xml`:** `0` hits across `dujmovic`, `dmtcs.550`, `0911.4162`, `book thickness`, `stack number`, `smooth degree`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'dmtcs.550'={}`, `'0911.4162'={}`, `'book thickness'` (`1` open `IIS-O-5089` subdivisions, `1` outclaim `IIS-C-2277`, `18` unrelated reports).
- **`arXiv` API (`HTTP 200`):** `id_list=0911.4162` still **`v1`** (`2009-11-21`); `AX_SN=1` (`2107.13658v2`, scanned above); `AX_BT=1` (self); `AX_SD=1` (self).
- **`lefttosolve.com` (`LTS` API):** `'dmtcs.550'` (`43`, `hits=0`), `'0911.4162'` (`15`, `hits=0`), `'book thickness 3-tree'` (`2365`, `hits=0`), `'stack number 3-tree'` (`4`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0/0`.
- **`Zenodo` (`ZN` API):** `'"dmtcs.550"'=0`, `'"0911.4162"'=0`, `'"book thickness" "3-tree"'=20` (top 5 checked: `21622662` *Weighted Book Thickness*, `25312392` *straight linear k-tree resistance*, 3 biology figs — unrelated).
- **`Figshare` (`FS` API):** `'0911.4162'` (`5`, `rel=0`), `'dmtcs.550'` (`5`, `rel=0`), `'book thickness k-trees'` (`0`).
- **`HAL` API:** `1` (`hal-00990475` self), `0`, `1` (self).
- **`GitHub` (`GH` API):** `GH_issues=0`, `GH_repositories=0` (`"dmtcs.550" OR "0911.4162" OR "hal-00990475"`).
- **`search_web` (`3` queries):** Vandenbussche–West–Yu 2009, Dujmović–Wood 2011 `m(3)`, `3-tree` `stack number 4` smooth degree-4 — `0` prior resolutions of $m(3) = 3$.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` & `S2_ARX`:** `OA` NOT called (`429` ~`04:40Z`); `S2 ARXIV:0911.4162` returned `HTTP 429` (stopped cleanly).
2. **Unscanned / closed citers:** Binucci et al. (`10.1007/978-3-319-29516-9_4` / *EJC* 2018), Bannister (2015 PhD thesis), `10.7155/jgaa.00526` VoR diff vs `1908.08911`, `10.1137/1.9781611978964.6` *SOSA 2026* VoR diff vs `2511.09707`.
3. **`ZN 21622662` (*Weighted Book Thickness*)** title-cleared only; **`DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
