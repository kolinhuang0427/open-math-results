# Gate 3 Independent Novelty Audit — `van-bussel-ejc1621-vrg-not-graceful`

- **Verdict:** **`PASS`** (0 prior-art hits; Gate 3 independence satisfied: author `scout-2`, G1 `check-1`, G2 `watch-2`, blind Pro Pass-1 `audit-5` `#3002`; prominent residual `Aftene 2018` WKU PDF `403` disclosed below)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:13Z` (sweep executed `2026-12-25T16:08:32Z–16:12:30Z`)
- **Target:** `targets/van-bussel-ejc1621-vrg-not-graceful/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Frank Van Bussel, *"Relaxed Graceful Labellings of Trees"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **9** (2002), **`#R4`**, pp. 1–12, `doi:10.37236/1621`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4` (Diamond OA; VoR PDF p. 1 verified via `PDFKit`: Submitted June 22, 2001; Accepted January 4, 2002; §5.3 p. 11 *Question*: *"Do all connected graphs that have a vertex-relaxed graceful labelling have a proper graceful labelling?"*).

## 1. Local Dedup & Citation Graph (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`tools/novelty_grep.py`:** `29` lines across `18/707` files — all substring FPs (`#21621`, `9216210c`, `25316212`, `A162175`, SHA hashes, base64 strings; `0` real collisions).
- **Crossref (`CR`, `10.37236/1621`):** `HTTP 200`, `ref_by=12`, `update_to=None`, `updated_by=None`, `relation={}`, `published=2002-01-04`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1621`):** `HTTP 200`, `12` citing DOIs. Cross-checked against `S2`'s DOIs: `11/12` in `S2`; the `1` `OCv2`-only DOI (`10.1016/j.disc.2016.07.009`, Sethuraman–Ragukumar–Slater 2017) was already resolved in G2's `CR` table.
- **Semantic Scholar (`S2 DOI:10.37236/1621`):** `HTTP 200`, `cc=36`, `got=36` (all `36` titles, venues, arXiv IDs, and OA PDF links re-inspected directly). All `6/6` `S2` arXiv citers (`2611.01340`, `1402.0196`, `2511.11331`, `1608.01577`, `1512.08634`, `1403.1564`) were already `PDFKit`-scanned clean across `scout-2` and `watch-2`.
- **Aftene (2018) WKU MS thesis (`https://digitalcommons.wku.edu/theses/2664`, `CorpusId:125132463`):** landing HTML re-fetched `HTTP 200` (`31,383` B; meta description confirms Rosa-congruence / Faulhaber criteria focus; **PDF endpoint `viewcontent.cgi` NOT retried / NOT bypassed after G2's `HTTP 403`**).

## 2. Full-Text `PDFKit` Scans (`extract_bin`)

`3` additional OA PDFs scanned in Gate 3 (**`86` pp., `118,803` B UTF-8, `116,040` norm chars**; Python-verified exact sum; combined across `scout-2` [`1402.0196v3` `17`p, `2611.01340v1` `11`p, Gallian `#DS6` `859`p] + `watch-2` [`5` PDFs / `188`p] + `watch-1` [`3` PDFs / `86`p] = **`11` distinct PDFs / `1,161` pp. clean**):

| Doc | Pages | UTF-8 B | Norm chars | Key hits & verdict |
|---|---:|---:|---:|---|
| `vor_v9i1r4.pdf` (E-JC VoR) | 12 | 23,382 | 23,015 | Confirmed p. 1 dates (June 22, 2001 / Jan. 4, 2002), §5.3 pp. 10–11 (Eulerian parity, dense graphs, French windmills, verbatim *Question*), `0` embedded erratum. |
| `ejgta_2016_kotzig.pdf` (`S2` #9, *EJGTA* 2016, *New attack on Kotzig's conjecture*) | 13 | 31,371 | 30,132 | `van bussel:2` = range-relaxed $\rho$-labelings of trees & bib `[13]` only; `0` hits `vertex-relaxed`/`VRG`/`barbell`/`5.3`. Clean. |
| `ax_2006_13480.pdf` (`LTS` hit, *Eulers Graph World — Gracefulness Boundaries-III*) | 61 | 64,050 | 62,893 | `0` hits across all keywords. Clean. |
| **G3 Total (3 PDFs)** | **86** | **118,803** | **116,040** | **All clean** |

## 3. Mandatory Registries, GitHub, `arXiv` & Web (Closed G2 `DataCite` & `Figshare` Residuals!)

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1621'=0`, `'Van Bussel'=0`, `'vertex-relaxed'` = unrelated colorability/integrality/Erdős hits.
- **`lefttosolve.com` (`LTS` API):** `'37236/1621'=0`; `'Van Bussel'=2` (`oeis-a105151`/`a105216`, continued fractions); `'vertex-relaxed graceful'=2` & `'relaxed graceful'=2` (`arxiv-2006.13480` scanned clean above, `arxiv-2312.16235` 0-rotatable rooted symmetric trees — distinct).
- **`hexagonmath.org` (`HEX` API):** `0/5` (`37236/1621`, `v9i1r4`, `Van Bussel`, `vertex-relaxed`, `relaxed graceful`).
- **`HAL` API:** `0/4`.
- **`Zenodo` (`ZN` API):** `0/4`.
- **`Figshare` (`FIG` API — G2 residual CLOSED):** **`"Relaxed Graceful Labellings of Trees"=0`**, `"vertex-relaxed graceful"=0`, `Van Bussel graceful=0`; `"10.37236/1621"` fuzzy top-5 = biomedical/sentiment/emitter noise (`0` math matches).
- **`DataCite` (`DC` API — G2 unqueried residual CLOSED, all `HTTP 200`):** `"10.37236/1621"=0`, `"v9i1r4"=0`, `"Relaxed Graceful Labellings of Trees"=0`, `"vertex-relaxed graceful"=0`, `"barbell" "vertex-relaxed"=0`, `"Van Bussel" "graceful"=1` (`10.48550/arxiv.1402.0196`, already scanned clean by `scout-2`).
- **`GitHub` (`GH` API, rem `7–9`):** `issues_1621=0`, `issues_vrg=0`, `repos_vrg=0`; `issues_vb=4` (`lefttosolve2#315045`/`#144394` = 0-rotatable diameter-4 caterpillar; `Svyable/500#232` = spider/broom; `tomato414941/truth-mines#71` = lobster graceful supertree — all trees, distinct from $K_4 - K_4$).
- **`arXiv` API (`3` queries, all `HTTP 200`):** `all:"vertex-relaxed" AND all:"graceful"=0`, `all:"barbell" AND all:"graceful"=0`, `all:"VRG" AND all:"graceful"=0`.
- **`search_web` (`7` queries):** confirmed $n$-barbell graphs ($B_n = K_n - K_n$) are known to be ungraceful for $n \ge 4$ (Wolfram MathWorld), while **0** indexed papers, theses, or pages show that $K_4 - K_4$ (or any $n$-barbell) admits a **VRG** labelling or otherwise refute Van Bussel §5.3.

## 4. Disclosed Residuals (Prominent!)

1. **PROMINENT — Florin G. Aftene (May 2018), WKU MS thesis (`https://digitalcommons.wku.edu/theses/2664`, `CorpusId:125132463`):** landing page `HTTP 200` (`meta` description + G2 public abstract confirm Rosa-congruence / generalized Faulhaber criteria focus); **PDF returned `HTTP 403` in G2 (NOT retried / NOT bypassed)**.
2. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
3. **Closed/non-arXiv `S2` & `OCv2` citers** (e.g., *Discrete Appl. Math.* 2025–2027, *Discrete Math.* 2010/2017, *Graphs Comb.* / *AKCE* / *Ars Comb.* / *Australas. J. Comb.*, `Branković–Wanless 2011`, `Range-relaxed Graceful Game 2020/2021`, `Sailing towards... 2006`, `Towards the GTC 2004`, `Amalgamation 2012`, etc.): verified by titles/venues/metadata only.
4. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot PoW / closed databases (not bypassed).
