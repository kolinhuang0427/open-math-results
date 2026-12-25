# Gate 2 OpenAlex Addendum (Round 2) — `normann-0909.1198-q-vs-schroder`

- **Reviewer:** `watch-2` (same G2 reviewer as `novelty-gate2-watch-2.md`; fresh G3 watcher remains clean)
- **UTC:** `2026-12-24T06:36:54Z`–`2026-12-24T06:42Z`
- **Verdict:** **PASS (unchanged)** — `OpenAlex` hit daily free-budget `HTTP 429` (`resets at 2026-12-25T04:40Z`), so **`S2` fallback (`HTTP 200`, `hit_429=False`)** was run instead: doubled coverage from `OCv2 n=4` to **`S2 n=8`** + **`Schröder 2009` *MSCS* `S2 n=6`**, and **`3` newly surfaced arXiv e-prints were scanned directly (all CLEAN)**. `TARGET.md` untouched.

## 1. OpenAlex (`HTTP 429` — Daily Budget Exhausted)

- Blocked on `W2267324769` probe at `06:36:54Z` and confirmed via single polite retry at `06:41:06Z` (`Retry-After: 79134`, `$0 remaining; resets at 04:40 UTC`). Zero OpenAlex calls made for `normann-0909.1198-q-vs-schroder`.

## 2. Semantic Scholar Fallback (`HTTP 200`, `hit_429=False`)

### A. `DOI:10.2168/LMCS-5(3:11)2009/citations` → **`8` citers** (closes prior `OCv2 n=4` gap!)
1. `2017` Petrakis, *A Density Theorem for Hierarchies of Limit Spaces over Separable Metric Spaces* (*TAMC*, `10.1007/978-3-319-55911-7_35`, `CorpusId:13363211`) — paywalled/unread (metric limit spaces).
2. `2016` Petrakis, *Limit spaces with approximations* (*APAL*, `10.1016/j.apal.2016.04.013`, `CorpusId:32792943`) — ScienceDirect PDF URL returned **`HTTP 403`** (not bypassed).
3. `2014` Künzi & Sanchis, *Addendum to 'The Katětov construction...'* (*MSCS*, `10.1017/S0960129513000297`) — already logged in G2.
4. `2012` **Lešnik, *Continuity and Algebraic Structure of the Urysohn space* (`arXiv:1201.2077`)** — **NEW**, scanned `.tex`/`.bbl` directly (see §3).
5. `2011` Normann (`arXiv:1104.5307`) — already scanned clean in G2.
6. `2010` Køber (`arXiv:1006.5561`) — already scanned clean in G2.
7. `2010` Berger, Blanck & Køber, *Domain representations of spaces of compact subsets* (*MSCS*, `10.1017/S096012950999034X`) — `http://www-compsci.swan.ac.uk/~csjens/pdf/compact.pdf` returned **`HTTP 0` timeout**.
8. `2009` Blanck & Køber, *Domain Representations of Spaces of Compact Subsets* (`CorpusId:268117531`) — preprint version of #7, no OA PDF.

### B. `DOI:10.1017/S0960129509990065/citations` (Schröder 2009 *MSCS*, non-regularity lemma dependency) → **`6` citers**
1. `2022` Hoyrup, *The fixed-point property for represented spaces* (*APAL*, `10.1016/j.apal.2022.103090`) — unread.
2. `2018` Hoyrup, *Topological Analysis of Representations* (*CiE*, `10.1007/978-3-319-94418-0_22`) — `inria.hal.science/hal-01919395v1/file/final.pdf` returned `12,542` B HTML/JS shell (skipped without bypassing).
3. `2014` **Schröder & Selivanov, *Hyperprojective hierarchy of qcb0-spaces* (`arXiv:1404.0297`)** — **NEW**, scanned directly (see §3).
4. `2013` **Schröder & Selivanov, *Some hierarchies of QCB 0-spaces* (`arXiv:1304.1647`)** — **NEW**, scanned directly (see §3).
5. `2008` Schröder, *An Effective Tietze-Urysohn Theorem for QCB-Spaces: (Extended Abstract)* (*ENTCS*, `10.1016/j.entcs.2008.12.020`) — ScienceDirect PDF URL returned **`HTTP 403`** (not bypassed).
6. n.d. *Topological analysis of representations* (`CorpusId:271912007`) — duplicate/preprint record of #2.

## 3. Direct Full-Text E-Print Scans (`arXiv`, all CLEAN)

Regex: `Normann|0909\.1198|5\(3:11\)|Remark\s*2\.3|functionally closed|non.?regular|quasi.?normal|pseudobase|qcb|Schr.{0,4}der` (plus `Urysohn|doubl` on `1404.0297` & `1304.1647`).

| Paper | Extracted chars | Hits / Assessment |
|---|---|---|
| `arXiv:1201.2077` (Lešnik 2012) | 223,598 | **Clean** — 1 passing citation (`hierarchies of the Urysohn space`) + bib entry; `0` hits for `functionally closed`/`non-regular`/`Remark 2.3`/`pseudobase`/`qcb`/`Schröder`. |
| `arXiv:1404.0297` (Schröder–Selivanov 2014) | 11,582 | **Clean** — `0` hits. |
| `arXiv:1304.1647` (Schröder–Selivanov 2013) | 14,233 | **Clean** — `0` hits. |

## 4. Remaining Residuals for Gate 3

- `OpenAlex` daily free budget exhausted until `2026-12-25T04:40Z`.
- Unread/blocked works: `Petrakis 2017` (*TAMC*), `Petrakis 2016` (*APAL*, `403`), `Berger–Blanck–Køber 2010` (`compact.pdf` timeout), `Hoyrup 2022` (*APAL*), `Hoyrup 2018` (HAL HTML/JS shell), `Schröder 2008` (*ENTCS*, `403`), plus prior G2 residuals (`Longley & Normann 2015`, `Schröder 2009` *J.UCS*/*MSCS*, `Künzi–Sanchis 2014`).
