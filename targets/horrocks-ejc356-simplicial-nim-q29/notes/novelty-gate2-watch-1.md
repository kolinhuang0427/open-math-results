# Gate 2 Novelty Review — `horrocks-ejc356-simplicial-nim-q29`

- **Reviewer:** `watch-1` (independent of `scout-2` and `check-1`; **`watch-1` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T14:29:56Z` (evidence gathered `2026-12-25T14:27:32Z`–`2026-12-25T14:29:56Z`)
- **Verdict:** **PASS** *(with **Nelson Penn 2021 UKY MS thesis `HTTP 403`** and **`OA`/`S2`/`CR` `HTTP 429`** residuals prominently flagged for Gate 3)*
- **Target:** David Horrocks, *"Winning Positions in Simplicial Nim"*, *The Electronic Journal of Combinatorics* (*E-JC*) **17** (2010), #R84, pp. 1–13 (`doi:10.37236/356`, diamond OA, no paywalled journal extension), **Section 6, p. 12 — Question 29 converse** (originating as **Question 9.1** of Ehrenborg–Steingrímsson, *E-JC* **3** (1996), #R9, `doi:10.37236/1233`): *"Assume that $\mathbf{n}$ is a $\mathcal{P}$-position of the complex $\Delta$. Is then the position $2\cdot\mathbf{n}$ also a $\mathcal{P}$-position of $\Delta$? Is the converse true?"*
- **Target Claim:** **NO (`DISPROVED`)** by the 5-vertex, 6-edge house graph complex (`{1,2},{2,3},{3,4},{4,5},{5,1},{1,3}`), with $2\mathbf{x}=(4,4,6,6,2)\in\mathcal{P}$ and $\mathbf{x}=(2,2,3,3,1)\in\mathcal{N}$ (moving along `{2,3}` to $\mathbf{y}=(2,1,1,3,1)\in\mathcal{P}$), certified by a 93-element finite kernel.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, `hits=7` (substring `"nim"` matched `minimal-prolific-permutations`, `unimodular-traffic-budgets-for-exact-repair`, `even-interior-causal-intervals-bd-action-minima` — all false positives).
- **`tools/novelty_grep.py`:** `49` lines across `16/702` files (`0.27s`), all matching unrelated `Steingrímsson`/`Ehrenborg` cd-index/stack-sorting/packing-cutoff records (`0` hits for `ejc356`, `Horrocks`, or `Simplicial Nim`).

## 2. Citation Graph (Both Seeds: Horrocks 2010 & Ehrenborg–Steingrímsson 1996)
- **OpenCitations (`OCv2`):**
  - `doi:10.37236/356` (Horrocks 2010): `HTTP 200`, **`n=0`**.
  - `doi:10.37236/1233` (Ehrenborg–Steingrímsson 1996): `HTTP 200`, **`n=5` (5/5 inspected!):**
    1. `doi:10.2197/ipsjjip.33.1064` (`2025`, *JIP* 33:1064–1070, Hiromi Oginuma, *Shrinking Circular Nim*) — **journal version of `arXiv:2501.12045`**, `PDFKit`-scanned in §3, clean!
    2. `doi:10.1007/s00182-021-00782-0` (`2021`/`2024`, Koki Suetsugu, *Emperor nim and emperor sum*, *IJGT* 53(4):1089–1097) — web abs read, distinct!
    3. `doi:10.1007/s00182-015-0489-3` (`2015`/`2016`, Duchêne–Dufour–Heubach–Larsson, *Building Nim*, *IJGT*) — web abs read, distinct!
    4. `arXiv:1502.04068v1` (`2015`, preprint of #3 above) — distinct!
    5. `doi:10.1016/j.ejc.2005.04.010` (`2006`, Ehrenborg–Hetyei, *The topology of the independence complex*, *Eur. J. Comb.* 27(6):906–923) — pre-Horrocks, pointed complexes.
- **Rate limits (`HTTP 429`):** `OpenAlex` skipped (shared IP daily budget exhausted across swarm); `Semantic Scholar` (`DOI:10.37236/356`) returned `HTTP 429` (stopped immediately); `Crossref` (`10.37236/356`) returned `HTTP 429` (stopped immediately).
- **Nelson Penn 2021 UKY MS thesis (`doi:10.13023/etd.2021.117`, `https://uknowledge.uky.edu/cs_etds/104/`, advisor Dr. Richard Ehrenborg):**
  - DOI landing page resolved (`HTTP 200`, `33,929` B), linking PDF `uknowledge.uky.edu/cgi/viewcontent.cgi?article=1110&context=cs_etds`; **PDF download returned `HTTP 403` (stopped cleanly without bypassing)**.
  - Web search & citations in `arXiv:2501.12045` / `arXiv:2202.00197` indicate computational Sprague–Grundy utilities & modeling of star graphs / `CN(6,2)` with no mention of disproving Question 29 / Question 9.1 converse. **Flagged as a primary Gate 3 residual.**

## 3. Full-Text Swift `PDFKit` Scans (Space-Normalized — 5 OA PDFs, 93 pp.)
*(Independently scanned all 4 arXiv papers + E-JC `v20i2p22` citing Horrocks 2010:)*
| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| `arXiv:2604.02587v1` (*The Invariance Reduction Process -- Circular Nim*, Apr 2026) | `470,356` B / `30` pp. / `65,832` ch | `horrocks`:2, `356`:1, `1233`:1 (intro/ref); `converse`:1 (invariant-vector converse `CN(7,4)`, distinct); `question29`/`question9.1`/`house`/`4,4,6,6,2`/`2,2,3,3,1`:0 | **Clean.** |
| `arXiv:2501.12045` (*Shrinking Circular Nim*, Oginuma — *JIP* 33:1064–1070, 2025) | `925,562` B / `18` pp. / `44,203` ch | `horrocks`:2, `penn`:2 (intro/ref `[10]`,`[14]` only); `question29`/`question9.1`/`converse`/`double`/`house`:0 | **Clean.** |
| `arXiv:2202.00197` (Feb 2022) | `88,787` B / `5` pp. / `10,432` ch | `horrocks`:2, `penn`:2 (intro/ref `[5]`,`[7]` only); `question29`/`question9.1`/`converse`/`double`/`house`:0 | **Clean.** |
| `arXiv:2103.09920` (Mar 2021) | `526,656` B / `14` pp. / `32,459` ch | `horrocks`:1 (bib `[11]` only); `question29`/`question9.1`/`converse`/`double`/`house`:0 | **Clean.** |
| `E-JC v20i2p22` (2013) | `317,414` B / `26` pp. / `48,213` ch | `horrocks`:4 (intro/ref `[6]` only), `double`:6 ("Double Min Lemma"), `356`:1 (table); `question29`/`question9.1`/`converse`/`house`:0 | **Clean.** |

## 4. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `Simplicial Nim`, `Horrocks`, `37236/356`, `Ehrenborg` | `rc=0` | `0` / `0` / `0` / `1` unrelated (`1d15de6e32fb`, Mahajan cd-index). |
| `lefttosolve.com` | `simplicial nim` | `200` | `total=769` fuzzy hits (top 30 checked: unrelated). |
| `hexagonmath.org` | `simplicial nim` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"simplicial nim" OR "37236/356" OR "Winning Positions in Simplicial Nim"` | `200` | `0`. |
| `figshare` | `simplicial nim`, `37236/356` | `200` | `0` / `0`. |
| `datacite` | `"simplicial nim"`, `"37236/356"` | timeout | Both timed out. |
| `hal` | `"simplicial nim" OR "37236/356"` | `200` | `0`. |
| `arXiv API` | `all:"simplicial nim"` (`max_results=20`) | `200` | `1` (`2604.02587v1`, `PDFKit`-scanned above, clean). |
| `GitHub` repos & issues | `"simplicial nim" OR "37236/356"` | `200` | `0` repos; `1` issue (`facebookresearch/atlas-lean#32737`, face Chomp subcomplex, unrelated). |
| `search_web` | 8 queries (Penn'21 UKY thesis + `converse`/`house`, `Q29`/`Q9.1`/`2x`/`house`, ES'96 DOI, Horrocks/Ehrenborg 2010–2026, `1502.04068`, `ejc.2005.04.010`, `ipsjjip.33.1064`, `s00182-021-00782-0`) | OK | Zero prior disproof of Question 29 / Question 9.1 converse found. |

## 5. Disclosed Residuals (for Gate 3)
1. **Primary — Nelson Penn 2021 UKY MS thesis (`doi:10.13023/etd.2021.117`, `uknowledge.uky.edu/cs_etds/104/`, advisor Richard Ehrenborg):** `viewcontent.cgi` PDF returned `HTTP 403` (stopped cleanly without bypassing). Gate 3 should search for any author/GitHub OA copy or alternate index metadata.
2. **Citation API `HTTP 429`:** `OpenAlex` (skipped, shared IP daily budget), `Semantic Scholar`, and `Crossref` all returned `HTTP 429`. Gate 3 should retry `OA`/`S2`/`CR` for **both** `10.37236/356` (Horrocks 2010) and `10.37236/1233` (Ehrenborg–Steingrímsson 1996) + author sweeps once APIs recover.
3. **Timeouts / other:** `DataCite` timed out on both queries; `arXiv:1502.04068v1` and `10.1007/s00182-021-00782-0` cleared via web abstract only; `DBLP`/`ECCC` PoW not bypassed.
4. **Minor G1 nits (`#2775`):** `COUNTEREXAMPLE.md:81` drafting remnant (`16` vs. `11` strict sub-positions of `y`) and `:70` table-check phrasing.
5. **Independence:** `watch-1` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
