# Gate 3 Novelty Audit — `srba-0901.2068-vpda-to-vbpa` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:48Z`
- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and auditor `audit-2`; zero prior involvement)
- **Target:** Jiří Srba, *"Beyond Language Equivalence on Visibly Pushdown Automata"*, *LMCS* **5(1:2)**:1–22 (2009, `doi:10.2168/LMCS-5(1:2)2009`, `arXiv:0901.2068v1`, `CC-BY-ND`; precursor *CSL 2006* `doi:10.1007/11874683_6`), §5 p. 20 (whether a given `vPDA`/`v1CA` process without empty-stack returns is equivalent to some `vBPA` process; proved `DECIDABLE` for bisimilarity in `EXPTIME` for `vPDA` / `PSPACE` for `v1CA`, plus bonus trivial `YES` for trace equivalence; intermediate equivalences & lower bounds explicitly left open).
- **Verdict:** **PASS** (`0` prior resolutions found; **closes Gate 2's `OpenAlex` residual** [`LMCS'09 W2155950827` `26/26` + precursor `CSL'06 W1891022440` `18/18`]; **`10` new OA PDFs `PDFKit`-scanned clean [`hits={}`]** incl. `Totzke 2014` 131-page thesis and `LMCS 21(1:13)2025` [complementing 7 `.tex`/`.bbl` scans in G2]; `OCv2` `13`/`9`, `novelty_grep` `0/672`, registries, `GitHub`, `arXiv API`, and 3 web queries clean; residuals disclosed below).

## 1. Local Dedup
- `tools/novelty_grep.py "0901.2068" "LMCS-5(1:2)2009" "vBPA" "visibly BPA" "visibly basic process" "11874683_6"`: **`0` lines across `0/672` local files**.

## 2. Citation Graph Audit (Closes Gate 2 OpenAlex Residual)
- **`OpenAlex` (`HTTP 200`):**
  - `LMCS'09` (`W2155950827`, `doi:10.2168/LMCS-5(1:2)2009`): `cited_by_count=26`, **`26/26` returned** (`scratch/srba_vbpa_oa.json`).
  - `CSL'06` (`W1891022440`, `doi:10.1007/11874683_6`): `cited_by_count=18`, **`18/18` returned**.
- **`OpenCitations v2`:** `LMCS'09` `13`; `CSL'06` `9`.
- **`S2`:** not re-queried (G2 `watch-2` got `S2 LMCS'09 29/29`).

## 3. Newly Scanned OA PDFs (`PDFKit`, `10/10` Clean — `hits={}` on `\bvBPA\b|visibly BPA|visibly basic process|equivalent vBPA|0901.2068`)
1. `LMCS 19(1:11)2023` (`lmcs19_11.pdf`, `798,045` B, `44` pp.) — `hits={}`.
2. `LIPIcs.CONCUR.2022.18` (`concur22_18.pdf`, `1,049,036` B, `23` pp.) — `hits={}`.
3. `LIPIcs.FSTTCS.2020.45` (`fsttcs20_45.pdf`, `609,287` B, `15` pp.) — `hits={}`.
4. `LMCS 14(4:13)2018` (`lmcs14_13.pdf`, `362,782` B, `25` pp.) — `hits={}`.
5. `LMCS 12(1:6)2016` (`lmcs12_6.pdf`, `648,664` B, `45` pp.) — `hits={}`.
6. `Totzke 2014` PhD thesis (`totzke14.pdf`, `1,041,098` B, `131` pp., **closes G2 residual**) — `hits={}`.
7. `LIPIcs.FSTTCS.2013.515` (`fsttcs13_515.pdf`, `542,094` B, `12` pp.) — `hits={}`.
8. `LMCS 21(1:13)2025` (`lmcs21_13.pdf`, `757,761` B, `59` pp., *Bisimilarity in fresh-register automata*) — `hits={}`.
9. `arXiv:1801.01073` (`arx_1801_01073.pdf`, `183,522` B, `13` pp.) — `hits={}`.
10. `arXiv:1205.2841` (`arx_1205_2841.pdf`, `399,113` B, `37` pp.) — `hits={}`.
*(Plus G2 `watch-2`'s 7 arXiv `.tex`/`.bbl` scans: `1701.05160`, `1901.07170`, `2005.01374`, `1207.2479`, `2509.13078`, `1803.06140`, `2210.10084` — all `0` hits!)*

## 4. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0901.2068` `{}`, `Srba` `{}`, `vPDA` `{}`, `vBPA` `{}`.
- **`hexagonmath.org` (`/api/v1/works`):** `0901.2068` `0`, `vBPA` `0`, `visibly basic process` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"0901.2068"` `0`, `"vBPA"` `0`.
- **`Figshare`:** `'0901.2068'` `5` unrelated noise; `'vBPA visibly pushdown'` `0`.
- **`DataCite`:** `0901.2068` `0`; `LMCS-5(1:2)2009` timed out (disclosed residual); `vBPA` `4` — all 4 inspected, unrelated healthcare Figshare records (*value-based performance arrangements*, *Medicaid best price reforms*).
- **`HAL`:** `"0901.2068"` `0`, `"vBPA"` `0`.
- **`GitHub` issues:** `"0901.2068"` `0`, `"vBPA" "vPDA"` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"vBPA"` `0`, `all:"visibly basic process"` `0`, `all:"0901.2068"` `0`.
- **`search_web` (`3` fresh queries):** `vBPA`/`vPDA`/`v1CA` decidability, `Totzke 2014` / `LSS 2022`, `lefttosolve` `0901.2068`/`vBPA`/`Srba` — `0` prior resolutions.

## 5. Disclosed Residuals
1. **Unfetched OA/paywalled citers (titles unrelated to `vPDA`-to-`vBPA` equivalence):** `LSS'22` (`10.1007/978-3-031-22337-2_13`, `vbn.aau.dk` skipped), `tel-03118919v1` (HAL HDR), `BGJ'14` (`10.1016/j.jcss.2013.11.003`), `10.1145/2636805.2636821`, `10.1007/978-3-030-00250-3_5`, `10.1007/978-3-642-15375-4_13`, `10.1007/978-3-662-46078-8_32`, `10.1007/978-3-642-32943-2_9`, `10.1007/978-3-540-74456-6_13`, `10.1016/j.ipl.2007.06.006`, `kobra` 2019 thesis, `eldorado` 2015 thesis, `LATA13-long.pdf`, `Goller_Mayr_2009`, `HMT2013`, `lmcs-9(1:10)2013`, `1304.4104`, `1205.7041`, `FSTTCS.2012.448`, `ora.ox.ac.uk`, `annals-csis 325.pdf`, `ideals.illinois.edu`.
2. **`DataCite`:** `LMCS-5(1:2)2009` timed out; `S2` not re-queried (`29/29` done in G2).
3. `isitsolved.com` API cap limits apply.
