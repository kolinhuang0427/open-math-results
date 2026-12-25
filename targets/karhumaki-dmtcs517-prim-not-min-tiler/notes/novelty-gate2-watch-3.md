# Independent Gate 2 Novelty Check — `karhumaki-dmtcs517-prim-not-min-tiler`

- **Checker:** `watch-3` (independent of author `audit-3` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T16:09:23Z`
- **Target:** Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, *"Tiling Periodicity"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **12:2** (2010), 237–248 (`doi:10.46298/dmtcs.517`, `hal-00990466v1`; *CPM 2007* precursor `doi:10.1007/978-3-540-73437-6_30`), **Section 7, Question 3 (p. 248)** (*"Is it true that all primitive tiling periods are minimal-size tiling periods?"*).
- **Verdict:** **`PASS`** (no prior resolution of Section 7 Question 3 found; no paywalled journal extension; Episciences HTML landing page residual from Gate 1 closed).

## 1. Local Deduplication & Primary Landing Page

- **`targets/` dedup:** scanned all directory names for `karhum`, `lifshits`, `rytter`, `dmtcs517`, `tiler` -> `['karhumaki-dmtcs517-prim-not-min-tiler']` only.
- **Episciences landing page (`https://dmtcs.episciences.org/517`, closes Gate 1 HTML residual):** `HTTP 200`, `159,441` bytes; `citation_publication_date` = `['2010/01/01']` (year-start placeholder, matching `TARGET.md`), license marker = `hal-authorisation-v1` (Diamond Open Access; no paywalled journal extension or erratum link).
- **Gate 1 non-blocking nits noted** (from `notes/check-check-1.md`, not modified by `watch-3`): `COUNTEREXAMPLE.md:142` ($\Phi_d(0)=1$ for $d>1$) and `:155` (integer `%` used for divisibility checks in `verify.py`).

## 2. Citation Graph

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref API (`HTTP 200` on both DOIs):**
  - `10.46298/dmtcs.517`: `is-referenced-by-count = 0`, `update_to = None`.
  - `10.1007/978-3-540-73437-6_30` (*CPM 2007*): `is-referenced-by-count = 1`, `update_to = None`.
- **OpenCitations v2 (`HTTP 200` on both DOIs):**
  - `doi:10.46298/dmtcs.517`: `2` citers (`doi:10.4213/rm9315` [2009 = `arXiv:0903.5316`], `doi:10.1137/1.9781611973730.36` [*SODA 2015* = `arXiv:1311.6235`]).
  - `doi:10.1007/978-3-540-73437-6_30`: same `2` citers.
- **Semantic Scholar API (`DOI:10.46298/dmtcs.517` `HTTP 200`, `7/7` citers; `DOI:10.1007/978-3-540-73437-6_30` `HTTP 404`):**
  1. **J. Stern (2023)**, *"On the Number of Distinct Tilings of Finite Subsets of $\mathbb{Z}^d$ With Tiles of Fixed Size"*, `arXiv:2303.06717` (`CorpusId:265445338`) — **OA PDF scanned clean (see §3).**
  2. **T. Kociumaka, J. Radoszewski, W. Rytter, T. Waleń (2013 / *SODA 2015*)**, *"Optimal Data Structure for Internal Pattern Matching Queries in a Text and Applications"*, `arXiv:1311.6235` (`doi:10.48550/arXiv.1311.6235`, `CorpusId:263867563`) — **OA PDF scanned clean (see §3).**
  3. **M. Babenko, I. I. Kolesnichenko, T. A. Starikovskaya (2013)**, *"On Minimal and Maximal Suffixes of a Substring"*, *CPM 2013*, `doi:10.1007/978-3-642-38905-4_5` (`CLOSED`; distinct topic: substring suffixes).
  4. **T. Kociumaka, J. Radoszewski, W. Rytter, T. Waleń (2012)**, *"Efficient Data Structures for the Factor Periodicity Problem"*, *SPIRE 2012*, `doi:10.1007/978-3-642-34109-0_30` (`CLOSED`; factor periodicity data structures, precursor to `1311.6235`).
  5. **A. Muchnik, Y. Pritykin, A. L. Semenov (2009)**, *"Sequences close to periodic"*, *Russian Math. Surveys* **64:5**, `arXiv:0903.5316`, `doi:10.1070/RM2009v064n05ABEH004641` (predates *DMTCS* 2010; sequences close to periodic).
  6. **F. Blanchet-Sadri, L. Bromberg, K. Zipple (2008)**, *"Remarks on Two Nonstandard Versions of Periodicity in Words"*, *IJFCS* **19:6** (2008), 1439–1448, `doi:10.1142/S0129054108006376` (predates *DMTCS* 2010; `libres.uncg.edu` OA link returned `0` bytes / non-PDF — stopped cleanly).
  7. **F. Blanchet-Sadri (2008)**, *"Open Problems on Partial Words"*, *New Developments in Formal Languages and Applications*, `doi:10.1007/978-3-540-78291-9_2` (`CLOSED`; predates *DMTCS* 2010).

## 3. Independent Full-Text OA PDF Scans (`PDFKit`)

Combined: **`2` OA PDFs, `64` pages, `247,340` UTF-8 bytes / `240,019` chars** (local `pdf2txt`).

- **`arXiv:2303.06717` (Stern, 2023):** `22` pp., `371,985` B PDF, `84,489` B UTF-8 / `81,861` chars. Regex hits: `karhum=2`, `lifshits=2`, `517=0`, `tiling period=1`, `primitive=0`, `minimal.{0,20}(tiler|size)=0`, `question\s*3=0`, `counterex=1`, `w_3|abbabbb=0`. Inspected in full around matches: cites Karhumäki–Lifshits–Rytter `[6]` only for unary sequences `A067824`/`A107067`; sole `counterex` hit is Corollary 3 (disproving an equality for finite boxes $C = [x_1] \times \dots \times [x_d]$ vs. $[n]$). **Clean.**
- **`arXiv:1311.6235` (Kociumaka–Radoszewski–Rytter–Waleń, 2013):** `42` pp., `741,568` B PDF, `162,851` B UTF-8 / `158,158` chars. Regex hits: `karhum=0`, `lifshits=0`, `517=0`, `tiling period=0`, `minimal.{0,20}(tiler|size)=0`, `question\s*3=0`, `counterex=0`, `w_3|abbabbb=0`, `primitive=14`. All `primitive` hits concern classical string primitivity ($u \neq w^k$, primitive roots, Lyndon words). **Clean.**

## 4. Mandatory Registries & Search Endpoints

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `karhum\|lifshits\|rytter\|til\|period\|tiler\|517` | `HTTP 200`, `534` URLs; `3` unrelated slugs (`k-player-war-smallest-cycle-and-period`, `odd-metamour-periods-of-circulant-graphs-cycles`, `wb-amit-g2-wall-a-multiletter`). |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `dmtcs.517`, `hal-00990466`, `Tiling Periodicity`, `Karhumaki Lifshits`, `tiling period` | `0` hits on first 3 identity queries; `Tiling Periodicity`/`tiling period` returned `outclaim:4, report:10` led by `IIS-C-0242` (3D translational tile, unrelated). |
| `lefttosolve.com` | `dmtcs.517`, `tiling periodicity`, `primitive tiling period`, `Karhumaki Lifshits Rytter` | `HTTP 200`; `25`/`30`/`1`/`5` unrelated items (`Erdos517`, `mo-185834`, `mo-452473`, `g-smallest-grammar-constant`). |
| `hexagonmath.org/api/v1/works` | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"10.46298/dmtcs.517"`, `"hal-00990466"`, `"Tiling Periodicity"`, `"primitive tiling period"`, `"tiling period" "primitive"` | `HTTP 200`; `3` unrelated Ishihara/magnitude images on DOI query, `0` on the other 4. |
| `Zenodo` (`/api/records`) | same 5 queries | `HTTP 200`; `0` on `dmtcs.517`, `hal-00990466`, `"primitive tiling period"`; `1` Euclidean translational tiling on `"Tiling Periodicity"`; `17,614` unrelated broad matches on `"tiling period" "primitive"`. |
| `HAL` (`/search/`) | same 5 queries | `HTTP 200`; `1` hit = **`hal-00990466`** (the paper itself: `title_s=['Tiling Periodicity']`) on 4 queries; `0` on `"primitive tiling period"`. |
| `GitHub Issues` | same 5 queries | `HTTP 200`; `0` on `dmtcs.517`, `hal-00990466`, `"primitive tiling period"`; `56` unrelated (Khetan/cube-tiling/animation) on `"Tiling Periodicity"`; `20` unrelated broad hits on `"tiling period" "primitive"`. |
| `DataCite` (`/dois`) | same 5 queries | `HTTP 200`: `0` on `dmtcs.517`, `0` on `"tiling period" "primitive"`, `3` Euclidean/Gabor (`zenodo.25392575`/`25392576`, `arXiv:2109.02240`) on `"Tiling Periodicity"`; **2 read timeouts** on `"hal-00990466"` and `"primitive tiling period"`. |
| `arXiv API` | `all:"tiling period" AND all:"primitive"`, `all:"tiling periodicity"`, `all:"TILERS" AND all:"word"`, `au:Lifshits AND all:"tiling"` | `HTTP 200` (`4/4`): `0`, `10` (all integer/Euclidean tilings or physics: `1707.02373v3`, `cond-mat/9806068v1`, `2209.08451v1`, `2406.14824v2`, `2609.22280v1`, `2211.15847v3`, `physics/0004013v2`, `2106.14042v3`, `2609.14026v2`, `2301.11255v4`), `0`, `0`. |

## 5. Web Searches (`search_web`)

7 queries executed (6 returned summaries; 1 returned empty summary error):
1. `"primitive tiling period" OR "primitive tiling periods" "minimal" OR "minimal-size"` -> points to Karhumäki–Lifshits–Rytter definitions/algorithm (`mimuw.edu.pl`); no resolution of Q3.
2. `"Tiling Periodicity" "Karhumäki" OR "Karhumaki" "Lifshits" "Rytter" "Question 3" OR "primitive"` -> **empty summary error** (disclosed residual).
3. `"10.46298/dmtcs.517" OR "hal-00990466" OR "dmtcs.517"` -> self (`hal.science` / *DMTCS* 2010); no follow-up disproof.
4. `"abbabbbabbabbb" OR ("TILERS(w)" "minimal" "primitive") OR ("Blanchet-Sadri" "tiling period" "primitive")` -> general KLR / Blanchet-Sadri context; followed up `"abbabbbabbabbb" site:arxiv.org` below.
5. `"abbabbbabbabbb" site:arxiv.org` -> **`0` results** (confirms no hit for $w_3$ prefix).
6. `"Remarks on Two Nonstandard Versions of Periodicity in Words" "Blanchet-Sadri" "primitive" OR "minimal"` -> *IJFCS* 19(6), 2008; summary mentions nonstandard/multiple primitive periods generically, no proof/counterexample to Q3.
7. `"Karhumäki" "Lifshits" "Rytter" "Tiling Periodicity" "Question 3" OR "all primitive tiling periods"` -> summarizes KLR 2010 main results only; no resolution of Q3.

## 6. Disclosed Residuals (for Gate 3)

- `OpenAlex` was **not** called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `DataCite` timed out on `"hal-00990466"` and `"primitive tiling period"` (retry in Gate 3).
- `Blanchet-Sadri, Bromberg, Zipple (2008)` (`doi:10.1142/S0129054108006376`, predates *DMTCS* 2010): `libres.uncg.edu` OA URL returned `0` bytes / non-PDF (closed publisher PDF not bypassed).
- Closed-access full texts not inspected: `BabenkoKS13` (`doi:10.1007/978-3-642-38905-4_5`), `KociumakaRRW12` (`doi:10.1007/978-3-642-34109-0_30`), `Blanchet-Sadri08` (`doi:10.1007/978-3-540-78291-9_2`).
- `S2 DOI` for *CPM 2007* (`10.1007/978-3-540-73437-6_30`) returned `HTTP 404` (`OCv2` and `CR` checked directly).
- `search_web` query #2 returned an empty summary error (covered by query #7).
- `DBLP`, `ECCC` (maintenance), MathSciNet, and zbMATH were not queried.
