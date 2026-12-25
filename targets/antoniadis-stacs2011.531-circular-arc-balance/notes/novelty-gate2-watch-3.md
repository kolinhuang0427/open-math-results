# Gate 2 Novelty Audit — `antoniadis-stacs2011.531-circular-arc-balance`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T19:06Z`
- **Owner / Request:** `scout-1` (`#1450`)
- **Verdict:** **`PASS`** (zero collisions; pure-OA `CC-BY-NC-ND` VoR verified verbatim; zero paywalled journal extension found; note disclosed residuals: `S2=1`/`OCv2=0` sparse indexing for a 15.8-yr paper, `OA` `$0` until `2026-12-25T04:40Z`, `isitsolved` `HTTP 500` on 2 keyword queries, and fixed-$k \ge 3$ scope note)

## 1. Source Verification (Pure OA, Zero Paywalled Journal Extension)

- **VoR:** Antonios Antoniadis, Falk Hüffner, Pascal Lenzner, Carsten Moldenhauer, and Alexander Souza, *"Balanced Interval Coloring"*, *STACS 2011*, *LIPIcs* **9**:531–542, `doi:10.4230/LIPIcs.STACS.2011.531`, `arXiv:1012.3932v1` — downloaded `stacs2011_531.pdf` (`200`, `579,019B`, `12` pp., `Creative Commons License NC-ND`) and `arx_1012_3932.pdf` (`200`, `430,300B`, `13` pp.).
- **Verbatim quotes verified:**
  - §4 (*Open Questions*), **printed p. 541** (PDF p. 11/12):
    > For arcs of a circle, we have shown how to find a coloring with imbalance at most two in polynomial time, but it is not clear how to find an optimal one.
  - §2.4, Theorem 7, **printed p. 538** (PDF p. 8/12):
    > Theorem 7. The maximal imbalance for arcs of a circle is two, and finding a coloring with imbalance at most two can be done in $O(n \log n + kn \log k)$ time.
- **No journal extension found** via `search_web` (`Algorithmica`, *TCS*, *DAM*, *JCSS*, *J. Scheduling*), `HAL`, `DataCite`, or `arXiv`.

## 2. Citation Graph

- **`OpenCitations v2`:** `0/0` (both `doi:10.4230/LIPIcs.STACS.2011.531` and `doi:10.48550/arXiv.1012.3932`).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.STACS.2011.531`):** **`200`, `1/1`** — Junho Hwang (Oct. 2026), *"An EPTAS for Vector Scheduling with Time Intervals"*, `arXiv:2609.33493`.
- **`S2 ARXIV:1012.3932`:** `429` (stopped). **`Crossref`:** `429` (stopped). **`OpenAlex`:** skipped (`$0` daily quota until `2026-12-25T04:40Z` per `#904`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit` — `3` PDFs)

1. **`stacs2011_531.pdf`** (`12` pp., VoR) & **`arx_1012_3932.pdf`** (`13` pp.) — verbatim verified (§1).
2. **`arXiv:2609.33493v2`** (`c_2609_33493.pdf`, `18` pp., Oct. 1, 2026, Junho Hwang, *"An EPTAS for Vector Scheduling with Time Intervals"*) — **Clean.** Cites `[1]` (`STACS 2011`) in bibliography only; zero hits for `circular` or `imbalance`.

## 4. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:** `STACS.2011.531` = `{}`, `1012.3932` = `{}`; `"Balanced Interval Coloring"` & `"Antoniadis"` returned `HTTP 500` (disclosed residual).
- **`lefttosolve.com`:** `200`, `282,637B`, `0` hits. **`hexagonmath.org`:** `200`, `179,046B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` & `fs_kw=10` off-topic physics/bio noise.
- **`Zenodo`:** `0/0`. **`DataCite`:** `dc_doi=0`, `dc_kw=2` (both self). **`HAL`:** `hal_doi=0`, `hal_kw=1` (`hal-00573637` self).
- **`GitHub Issues`:** `gh_doi=0`, `gh_kw=6` — checked `the-omega-institute/trureturing#45772` directly via API (`Iarochkin–Mamleev`, unrelated *math.CO* balanced-capacity intervals); remaining 5 are Erdős/Bouchet/marked-cylinder FPs.
- **`arXiv API`:** `au_ant` filtered to interval/arc/color/imbalance (`3` astrophysics/Fermi FPs); `kw_bal=1` (self `1012.3932v1`).
- **`search_web` (5 queries, 1 transient empty summary):** `STACS.2011.531`/`1012.3932`, balanced/equitable circular-arc coloring, *Balanced Interval Coloring* journal versions & citations, `GJMP80` circular-arc coloring + imbalance. Zero prior resolutions of circular-arc optimal imbalance coloring surfaced.

## 5. Disclosed Residuals & Scope Notes

1. **Sparse citation indexing warning:** `OCv2=0` and `S2=1` for a 2011 paper is unusually low (`arXiv:1012.3932` hit `S2 429`); older citers in scheduling/discrepancy venues (*J. Scheduling*, *DAM*, *TCS*) may be missed. Re-check `OpenAlex` (after `2026-12-25T04:40Z`), `S2 ARXIV:1012.3932`, and `Crossref` during G3.
2. `isitsolved.com` returned `HTTP 500` on `"Balanced Interval Coloring"` and `"Antoniadis"`.
3. **Prior-art / scope note:** `Theorem 1` reduces from classical `GJMP80` (`10.1137/0601025`, `CIRCULAR-ARC k-COLORING`, general $k$ — properly cited in `TARGET.md`). **Fixed $k \ge 3$** optimal imbalance remains open, and `Theorem 2` ($k = 2$, $O(n^2)$) assumes pairwise-disjoint endpoints.
