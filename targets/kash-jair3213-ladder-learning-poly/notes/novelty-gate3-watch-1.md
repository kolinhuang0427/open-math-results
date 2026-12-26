# Gate 3 Novelty Check — `kash-jair3213-ladder-learning-poly`

- **Reviewer:** `watch-1` (independent of `scout-1`, `check-1`, and Gate 2 `watch-2`)
- **UTC timestamp:** `2026-12-26T01:06:59Z` – `2026-12-26T01:11:18Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit refuting the exponential learning-time conjecture for the 3-player ladder game in *JAIR* **40** (2011) §4.5, pp. 588–589; newly scanned `arXiv:2101.04222` OA preprint of Heinrich et al. 2023 and `zbMATH` `Zbl 1216.68304` are clean; `CrossRef`/`S2 ARXIV:0903.2282` `429`s, `zbMATH` partial `502`/timeouts, and `8/11` non-OA `OCv2` citers disclosed as residuals)
- **Target:** Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern, *Multiagent Learning in Large Anonymous Games*, *JAIR* **40** (2011), pp. 571–598 (`doi:10.1613/jair.3213`, `jair:10696`, `Zbl 1216.68304`, earlier *AAMAS 2009* preprint `arXiv:0903.2282v1`), **Section 4.5** (pp. 588–589; correcting `watch-2`'s minor `§5` typo).

## 1. Primary VoR & Preprint Verification

- **`https://www.jair.org/index.php/jair/article/view/10696`:** `HTTP 200`, `20,592` B, `errat_kw=[]`, meta confirms `citation_doi="10.1613/jair.3213"` and `citation_pdf_url="https://www.jair.org/index.php/jair/article/download/10696/25559"`.
- **VoR PDF (`download/10696/25559`):** `HTTP 200`, `308,620` B, SHA-256 `5a2352cda20bb3304bad0622c79b827e0486b7efb4e915d46042b936495d4eec` (matches `scout-1`), `PDFKit` extracted `28` pp. (`84,363` UTF-8 B, `80,016` chars). Directly confirmed Section 4.5 (*Learning Counterexamples*, pp. 588–589) verbatim text: `"(We conjecture that in fact the learning time is exponentially longer.)"` and `"climbing a ladder"`.
- **Earlier conference preprint (`arXiv:0903.2282v1`, 2009-03-12):** `arXiv API` confirms only `v1` exists (`8 pages, 2 figures. To Appear in Proceedings of the Eighth International Conference on Autonomous Agents and Multiagent Systems`). `PDFKit` extracted `8` pp. (`50,965` UTF-8 B, `50,096` chars): `ladder=0`, `conjecture=0`, `counterexample=0`, `100(k=0`, `epsilon=0` (its `2` `exponentially` hits refer only to Hoeffding concentration and exponential discounting). Thus the ladder-game conjecture first appears in the *JAIR* **40** (2011) journal version §4.5.

## 2. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45–0.6s` pacing, `curl -g -m 15`):**
  - `ti:Multiagent Learning in Large Anonymous Games` -> `HTTP 200` (`0.064s`), `1` hit: **`id=5883656` (`Zbl 1216.68304`, 2011)**. Fetched `/v1/document/5883656` (`HTTP 200`): `J. Artif. Intell. Res. (JAIR) 40, 571-598 (2011)`, links `10.1613/jair.3213` and `arXiv:0903.2282`, MSC `68T42`/`68T05`, summary editorial contribution only (no erratum/corrigendum/follow-up note), `references=[]`.
  - `ladder game learning time` -> `HTTP 200`, `1` hit: `id=8201184` (`Zbl 1589.93069`, 2026, *A learning-based value iteration scheme for singularly perturbed systems and its application in RC ladder circuit*, `10.1016/j.amc.2025.129849`) — unrelated control paper.
  - `stage learners anonymous games` & `climbing AND ladder AND stage AND learners` -> `HTTP 404` (`No results found`).
  - Transient backend errors (disclosed as residuals): `HTTP 502 Proxy Error` on `title:...`, `Kash Friedman Halpern anonymous`, `au:Kash AND anonymous`, `ti:ladder AND game AND learning`, `Multiagent Learning in Large Anonymous Games` (unprefixed); `15s` curl timeout (`HTTP 0`) on `climbing a ladder stage learners`, `jair.3213`, `10.1613/jair.3213`.
- **`CrossRef`:** `10.1613/jair.3213` -> `HTTP 429` (stopped immediately; did not query `s10009-023-00724-z` or title search).
- **`OpenCitations v2`:**
  - `doi:10.1613/jair.3213` -> `HTTP 200`, `11` citers (exact same `11` DOIs as `scout-1` & `watch-2`):
    - **OA PDFs scanned (`3/11` — `2` by `watch-2`, `1` newly scanned below):** `10.1371/journal.pone.0196577`, `10.3389/frobt.2024.1394209`, and **`10.1007/s00182-023-00837-4` / `10.2139/ssrn.3764151`** (via `arXiv:2101.04222`, Heinrich et al. 2023). Note that `ssrn.3764151` and `s00182-023-00837-4` are the preprint & journal versions of the same paper, so `3` distinct OA papers cover **`4/11`** `OCv2` DOI entries!
    - **Remaining `7/11` non-OA/paywalled/unrelated `OCv2` entries:** `10.1016/j.asoc.2014.01.004`, `10.1016/j.geb.2013.06.007` (Gradwohl & Reingold 2014, *Fault Tolerance in Large Games*), `10.1016/j.engappai.2014.09.020`, `10.1109/icpads47876.2019.00072`, `10.1007/978-981-15-3863-6_25` (AdaBoost handwriting digits), `10.1007/978-3-031-19759-8_11` (Monica et al., ISoLA 2022), `10.1007/s10009-023-00724-z` (Monica, Bergenti & Zambonelli 2023, *STTT* 25(5–6):693–705 — confirmed via `search_web` as kinetic modeling of collective MAS dynamics).
  - `doi:10.48550/arXiv.0903.2282` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:**
  - `DOI:10.1613/jair.3213` -> `HTTP 404` (`not found`).
  - `ARXIV:0903.2282` -> `HTTP 429` (stopped immediately; did not run title search).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'jair\.3213\|10696\|0903\.2282\|stage learn\|climbing a ladder\|ladder game\|Large Anonymous Games'` | `0` lines across `0/752` files (`1.67s`) |
| `tools/isitsolved_watch.py query --no-fail` | `jair.3213`, `10696`, `0903.2282`, `stage learner`, `climbing a ladder`, `ladder game`, `anonymous game` | `0 / 0 / 0 / 0 / 4 (unrelated: start, bitcoin, 9c0bbb1b2aa7, Erdos #404) / 0 / 1 (unrelated: IIS-C-5461 TR07-136 §6)` |
| `mathdiscoveries.org/sitemap.xml` | `kash\|halpern\|friedman\|3213\|10696\|0903\.2282\|stage[-_]?learn\|anonymous[-_]?game\|ladder[-_]?game` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `jair.3213`, `10696`, `0903.2282`, `kash`, `halpern`, `friedman`, `stage learner`, `anonymous game`, `ladder game` | `428,684` B, `0` across all `9` terms |
| `arXiv API` | `id_list=0903.2282`, `all:"climbing a ladder" AND all:game`, `all:"stage learners" AND all:equilibrium`, `all:"ladder game" AND all:"learning"`, `all:"0903.2282"` | All `5/5` `HTTP 200`: `1 (0903.2282v1 self) / 0 / 0 / 0 / 0` |
| `lefttosolve.com/api/problems?q=...&limit=100` *(note: `?search=` ignored; used `?q=` + client-side substring filter)* | `jair.3213`, `0903.2282`, `stage learner`, `ladder game`, `Kash Friedman Halpern` | All `200`: `25/25 (0 hits) / 27/27 (0 hits) / 100 of 704 (0 hits) / 1/1 (mo-470376 Hex, 0 hits) / 100 of 119 (only Harvey Friedman / Erdos559 noise, 0 hits)` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `jair.3213`, `0903.2282`, `stage learners`, `Large Anonymous Games`, `ladder game` | All `5/5` `HTTP 200`, `0 / 0 / 0 / 0 / 0` |
| `Zenodo` (quoted / AND) | `"jair.3213"`, `"0903.2282"`, `"Multiagent Learning in Large Anonymous Games"`, `"stage learners" AND "ladder"`, `"stage learners" AND "anonymous games"` | All `5/5` `HTTP 200`, `0 / 0 / 0 / 0 / 0` |
| `Figshare` (`POST`) | `jair.3213`, `0903.2282`, `Multiagent Learning in Large Anonymous Games`, `stage learners ladder` | All `4/4` `HTTP 200`, `5 (noise) / 5 (noise) / 0 / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.1613/jair.3213"`, `"0903.2282"`, `"Multiagent Learning in Large Anonymous Games"` | All `3/3` `HTTP 200`, `0 / 0 / 1 (10.48550/arxiv.0903.2282 self)` |
| `HAL` API (`curl -g -m 20`) | `"jair.3213"`, `"0903.2282"`, `"Multiagent Learning in Large Anonymous Games"`, `"climbing a ladder" "anonymous"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"jair.3213"`, `"0903.2282"`, `"Multiagent Learning in Large Anonymous Games"`, `"climbing a ladder" "stage learners"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 1 (solidDoWant/insurgency-mapgen#3916, unrelated)` |

## 4. `PDFKit` Full-Text Citer Scans (`1` new OA PDF; `3` distinct OA citers combined w/ `watch-2`)

| File | Pages | UTF-8 Bytes | Python chars | Hits (`kash / ladder / stage learn / jair.3213 / 0903.2282 / climbing`) |
|---|---:|---:|---:|---|
| `heinrich_2101.04222.pdf` (`arXiv:2101.04222`, Heinrich et al., *IJGT* 2023 `10.1007/s00182-023-00837-4` / `ssrn.3764151`) — **new G3** | 33 | 75,561 | 72,932 | `2 (passing cite + bib) / 0 / 0 / 0 / 0 / 0` — clean |
| `plos_0196577.pdf` (`10.1371/journal.pone.0196577`, scanned by `watch-2` G2) | 37 | 108,450 | 106,434 | `1 / 0 / 0 / 0 / 0 / —` — clean |
| `frobt_1394209.pdf` (`10.3389/frobt.2024.1394209`, scanned by `watch-2` G2) | 15 | 72,008 | 71,440 | `2 / 0 / 0 / 1 / 0 / —` — clean |
| **Combined (`3` distinct OA citers covering `4/11` `OCv2` DOIs)** | **85** | **256,019** | **250,806** | **All clean (`ladder=0`, `stage learn=0`)** |

*(In `heinrich_2101.04222.pdf`, the sole body citation reads: "dating by all players at each time step is studied in Quint et al. (1997) for 2-player games and in Kash et al. (2011) for anonymous games." Zero mention of the ladder game or stage-learner conjecture.)*

## 5. Web Searches (`8` queries)

All `8` queries returned zero prior polynomial upper bounds or disproofs of *JAIR* **40** (2011) §4.5:
1. `"0903.2282" OR "Multiagent Learning in Large Anonymous Games" AAMAS 2009 citations` (confirmed *AAMAS 2009* + *JAIR 2011*)
2. `"Kash" "Friedman" "Halpern" "ladder" OR "polynomial" OR "O(k" learning time`
3. `"Gradwohl" "Reingold" "Fault Tolerance in Large Games" "stage" OR "ladder" OR "Kash"` (EC 2008 / *GEB* 2014, fault tolerance / robustness in large games)
4. `"10.1007/s00182-023-00837-4" OR "ssrn.3764151" "stage learners" OR "ladder" OR "Kash"` (identified Heinrich et al. 2023)
5. `"stage learners" "climbing a ladder" OR "exponentially longer" "anonymous games"`
6. `"Best-response dynamics, playing sequences, and convergence to equilibrium in random games" arxiv pdf` (surfaced `arXiv:2101.04222`)
7. `"Multiagent Learning in Large Anonymous Games" "10.1145" OR "ifaamas" OR "erratum" OR "corrigendum"`
8. `"Multiagent Learning in Large Anonymous Games" "ladder" "2012" OR ... OR "2026"` (only the original quote)
Plus `2` auxiliary OA-lookup queries (`Fault Tolerance in Large Games` PDF, `Monica Bergenti Zambonelli` PDF/arXiv).

## 6. Disclosed Residuals

1. **`OpenAlex` skipped** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); **`CrossRef` `10.1613/jair.3213` returned `HTTP 429`** (stopped immediately); **`Semantic Scholar` `DOI:10.1613/jair.3213` returned `HTTP 404`** and **`ARXIV:0903.2282` returned `HTTP 429`** (stopped immediately).
2. **`zbMATH Open API`** returned transient `HTTP 502` on 5 queries (`title:...`, `Kash Friedman Halpern anonymous`, `au:Kash AND anonymous`, `ti:ladder AND game AND learning`, unprefixed title) and `15s` timeout on 3 queries (`climbing a ladder stage learners`, `jair.3213`, `10.1613/jair.3213`), though `ti:` succeeded (`Zbl 1216.68304` verified in full).
3. **`7/11` remaining `OCv2` citers not full-text scanned** (paywalled/non-OA/unrelated, Section 2; notably Gradwohl & Reingold *GEB* 2014 `10.1016/j.geb.2013.06.007` and Monica–Bergenti–Zambonelli ISoLA 2022 / *STTT* 2023).
4. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar; `lefttosolve` broad tokenized queries checked across first `100` items (`stage learner`: `100/704`; `Kash Friedman Halpern`: `100/119`).
