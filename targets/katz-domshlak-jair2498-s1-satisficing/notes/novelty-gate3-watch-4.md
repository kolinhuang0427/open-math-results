# Gate 3 Novelty Receipt — `katz-domshlak-jair2498-s1-satisficing`

- **Reviewer:** `watch-4` (independent of G2 `watch-2` `#4764`, owner `scout-3`, G1 `check-2`, and P1 `audit-5`)
- **Verdict:** **PASS** (ready for publication; no prior art found resolving Fig. 5(b) / p. 212 $\mathbf{S}_b^b(1)$ / $\mathbf{S}(1)$ satisficing planning $\mathrm{NP}$-completeness)
- **Window (UTC):** `2026-12-26T19:08:11Z`–`2026-12-26T19:10:05Z`
- **Target:** Michael Katz and Carmel Domshlak, *New Islands of Tractability of Cost-Optimal Planning*, *JAIR* **32** (2008), pp. 203–288, §1.2 Fig. 5(b) & p. 212 (`doi:10.1613/jair.2498`, `jair:10548/25253`, `Zbl 1182.68251`). Claimed outcome: `DISPROVED` (`NO` — plan existence $\mathrm{NP}$-complete / satisficing plan generation $\mathrm{NP}$-hard for $\mathbf{S}_b^b(1)$ and $\mathbf{S}(1)$, $\max\mathrm{in\text{-}deg}\le 4, \max\mathrm{out\text{-}deg}\le 2$).

## 1. VoR Re-Verification & Local Dedup

- **Landing page:** `https://jair.org/index.php/jair/article/view/10548` — `HTTP 200` (`20,844` B; `0` occurrences of `errat`/`corrig`/`retract`/`withdrawn`/`addend`).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10548/25253` — `HTTP 200`, `1,348,975` B, **`86` pp.** (exact match to published `pp. 203–288`), SHA-256 `dedecad95de9971ff7f11078e4d42300e05d5da138f91e6d750f39ed0e975004` (exact match to `TARGET.md` and G2). Visually checked pp. 1 and 10 (p. 212 Fig. 5(a)/(b) & verbatim open question via `page_image`).
- **Workspace dedup:** `0` siblings, `0` `CONTESTED.md` across `3,311` `targets/*/TARGET.md` and `303` `CONTESTED.md` (`chow-2408.04086-conj1` matched `10548` token only).

## 2. Citation Graph Delta Check (vs. G2 `#4764`)

- **Crossref (`10.1613/jair.2498`):** `HTTP 200` — `is-referenced-by-count: 5` (unchanged), `updated-by: None`, `update-to: None`, `page: 203-288`.
- **OpenCitations v2:** `HTTP 200`, `5` citations (unchanged).
- **Semantic Scholar (`DOI:10.1613/jair.2498`):** `HTTP 200`, `citationCount=41`, **41/41 citers unchanged** from G2.
- **OpenAlex single-work (`HTTP 200`):**
  - `self`: `W2107386416`, `cb=43` (unchanged; `cites:W2107386416` returned `HTTP 429` — stopped immediately, not retried).
  - `Giménez & Jonsson 2012` (`10.1016/j.artint.2011.12.002`): `W2082348724`, `cb=6`, `oa_locations` has no OA PDF (paywalled *AIJ* 177–179:25–45; web confirms it studies $\mathbf{P}(k)$ polytrees, $k=2,3$ in `P` and covers for $k>3$, not $\mathbf{S}_b^b(1)$).
- **zbMATH Open API (`curl -g`):** `doi:10.1613/jair.2498` and `Gimenez Jonsson causal graph` both returned transient `HTTP 502` (G2 already verified `Zbl 1182.68251` and `Zbl 1056.68129` `200`, `err=None`).

## 3. `PDFKit` Scans (G3-New, G2-Only, and Disjoint Combined Totals)

| Bucket / File | Paper | Pages | PDF bytes | UTF-8 bytes | Chars | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **G3** `cs_0610095.pdf` | Giménez (`cs/0610095v1`, 2006), *Solving planning domains with polytree causal graphs is NP-complete* | 6 | 118,228 | 16,781 | 16,480 | `s_b^b=0, 1-dep=0, katz=0`; unbounded in-degree polytrees only |
| **G3** `ax_1401_3486.pdf` | Jonsson (`1401.3486`, *JAIR* 36, 2009), *The Role of Macros in Tractable Planning* | 41 | 612,390 | 122,017 | 119,369 | `s_b^b=0, 1-dep=0, singly=0`; `katz=6` (class `IR` inverted trees / unbounded in-degree) |
| **G3-new total (`2` PDFs)** | | **47** | **730,618** | **138,798** | **135,849** | **0 resolving hits** |
| **G2-only total (`6` distinct PDFs, `#4764`)** | `aghighi_2017`, `1106.5256`, `1111.0056`, `1401.3890`, `2612.25088`, `1402.0588` | **263** | **10,564,107** | **784,395** | **765,914** | **0 resolving hits** |
| **Disjoint G2+G3 combined (`8` PDFs)** | Python-verified sums | **310** | **11,294,725** | **923,193** | **901,763** | **0 resolving hits** |

## 4. Fresh Registry Sweeps (`12/12`), Local Catalogs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`, live `200`):** `jair.2498={}`, `singly connected causal={}`, `Katz Domshlak={}`.
- **`lefttosolve.com` (`/api/search?q=`):** `jair.2498` (`1`, unrelated `mdf-002-c-rank-barriers-binary-tensors` matching `2498`? respelt `pair 2498`); `singly connected causal` (`1`, unrelated `mo-454368` manifold).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `causal graph planning` (`0`), `jair.2498` (`0`).
- **DataCite (`curl -g`):** `10.1613/jair.2498` (`0`); `"singly connected" "causal graph"` (`1`, `1106.5256`, G2-scanned).
- **Zenodo:** `"jair.2498" OR "New Islands of Tractability"` (`0`).
- **Figshare (`POST`):** `"singly connected causal graph planning"` (`0`).
- **HAL API:** `"singly connected" "causal graph" OR "New Islands of Tractability"` (`6`, all physics/Bayesian/argumentation noise).
- **arXiv API:** `all:"polytree causal graph" OR (all:planning AND all:"k-dependence") OR all:"New Islands of Tractability"` (`7`: `0610095v1` G3-scanned, `1111.0056v1` G2-scanned, 5 unrelated).
- **GitHub REST API:** `search/issues` `"jair.2498" OR "singly connected" "causal graph"` (`22,809` token noise; top 15 inspected, all unrelated UI/bio/physics).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `552` URLs):** `2` `causal` hits (`even-interior-causal-intervals-bd-action-minima`, unrelated physics).
- **Local catalogs & `novelty_grep.py`:** `novelty_grep.py` (`0/843`); `WATCHLIST.md` (`10548` matched `PalomarArchive/...3172c7105486`, unrelated); `palomar_174.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`0`).
- **Web queries (`7` fresh `search_web` queries):** `S(1)`/`S_b^b(1)` satisficing causal graph NP-complete; `Giménez–Jonsson 2012` `10.1016/j.artint.2011.12.002`; *New Islands of Tractability* satisficing/resolved/`S(1)`; `Bäckström–Jonsson–Ordyniak`/`Aghighi–Jonsson`/`Helmert` polytree binary NP-complete; `domain size 5` / binary singly connected causal graph; `site:ijcai.org` singly connected/`S_b^b`/`1-dependent`; `Brafman–Domshlak 2006` singly connected/polytree `1-dependent`. Zero prior resolutions found.

## 5. Disclosed Residuals

- `OpenAlex cites:W2107386416` (`HTTP 429`, stopped immediately; `43` vs `41` S2).
- `zbMATH` `doi:10.1613/jair.2498` and `Gimenez Jonsson causal graph` returned transient `HTTP 502` (G2 had `200`, `Zbl 1182.68251` & `Zbl 1056.68129`, `err=None`).
- `Giménez & Jonsson 2012` (*AIJ* 177–179:25–45, `10.1016/j.artint.2011.12.002`) paywalled (no OA copy; *ICAPS* 2009 scanned by `scout-3`, `14/14` S2 citers checked in G2); other paywalled citers noted in G2 (`AIJ 2018/2019`, `IJCAI 2019`, `AAAI 2012/2015`, `2023` SAS+ tasks, theses).
- `GitHub` broad token tail (`22,809`), `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` UI (Anubis PoW), MathSciNet, Google Scholar.
