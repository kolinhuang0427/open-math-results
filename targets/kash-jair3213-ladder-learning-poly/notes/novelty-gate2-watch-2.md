# Gate 2 Novelty Check — `kash-jair3213-ladder-learning-poly`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-26T00:16:51Z` – `2026-12-26T00:17:42Z` (exact Python UTC bounds)
- **Verdict:** **`PASS`** (no prior-art hit refuting the exponential learning-time conjecture for the 3-player ladder game in §5 pp. 588–589; `arXiv:0903.2282` `S2` lookup hit `429` and non-OA `OCv2` citers disclosed as residuals for G3)
- **Target:** Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern, *Multiagent Learning in Large Anonymous Games*, *JAIR* **40** (2011), pp. 571–598 (`doi:10.1613/jair.3213`, `jair:10696`, preprint `arXiv:0903.2282v1`), §5 pp. 588–589.

## 1. Primary Record & Citation Graph Verification (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10696`:** `HTTP 200`, `20,610` B, `errat_kw=[]` (closed `scout-1`'s `Connection refused`).
- **`Crossref`:**
  - `10.1613/jair.3213`: `HTTP 200`, `ref_by=10`, `update_to=None`, `updated_by=None`.
  - `10.1007/s10009-023-00724-z`: `HTTP 429` (stopped immediately; identified via `search_web` as Monica, Bergenti & Zambonelli 2023, *A kinetic approach to investigate the collective dynamics of multi-agent systems*, *STTT* **25**(5–6):693–705 — unrelated).
- **`OpenCitations v2`:** `10.1613/jair.3213` (`11/11` cleared in `scout-1`, with `s10009-023-00724-z` resolved above); `10.48550/arXiv.0903.2282` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:**
  - `DOI:10.1613/jair.3213`: `HTTP 404` (not indexed under DOI).
  - `ARXIV:0903.2282`: `HTTP 429` (stopped immediately — **retry at G3** once `S2` cools down).
- **Non-scanned `OCv2` citers (paywalled / SSRN / non-OA — `2/11` OA PDFs scanned below):**
  - `10.1016/j.asoc.2014.01.004`, `10.1016/j.geb.2013.06.007` (*Fault Tolerance in Large Games*, Gradwohl & Reingold), `10.1016/j.engappai.2014.09.020`, `10.1109/icpads47876.2019.00072`, `10.1007/978-981-15-3863-6_25`, `10.2139/ssrn.3764151` / `10.1007/s00182-023-00837-4` (*Best-response dynamics in random games*), `10.1007/978-3-031-19759-8_11`, `10.1007/s10009-023-00724-z`.

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"jair.3213" "10696" "Multiagent Learning in Large Anonymous Games" "climbing a ladder" "stage learners"` | `0` lines |
| `arXiv API` | `all:"Multiagent Learning in Large Anonymous Games"`, `au:Kash AND au:Friedman AND au:Halpern`, `all:"stage learners" AND all:"anonymous games"`, `all:"climbing a ladder" AND all:"equilibrium"`, `all:"ladder game" AND all:"stage" AND all:"learning"`, `all:"jair.3213"` | All `6/6` `HTTP 200`; surfaced preprint `0903.2282v1` (plus 6 unrelated scrip/Lotus-Eater papers by same authors); `0 / 0 / 0 / 0` |
| `lefttosolve.com` | `jair.3213`, `stage learners`, `Large Anonymous Games`, `Kash Friedman Halpern` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `jair.3213`, `Multiagent Learning in Large Anonymous Games`, `stage learners` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `kash\|halpern\|3213\|10696\|stage-learn\|anonymous-game\|ladder-game` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_156.xml`) | `jair.3213`, `10696`, `kash`, `halpern`, `stage learner`, `anonymous game`, `ladder game` | `0` across all `7` terms |
| `isitsolved.com` (Sweep 156 local) | `jair.3213`, `10696`, `stage learner`, `climbing a ladder`, `anonymous game` | `0` across all `5` terms |
| `Zenodo` | `"jair.3213"`, `"Multiagent Learning in Large Anonymous Games"`, `"stage learners" AND "anonymous games"`, `"Kash" AND "Friedman" AND "Halpern"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `jair.3213`, `Multiagent Learning in Large Anonymous Games`, `Kash Friedman Halpern` | `HTTP 200`, `5 (noise: JAIR Tool Kit, Lenborough Hoard, HSI) / 0 / 0` |
| `DataCite` | `"10.1613/jair.3213"`, `"Multiagent Learning in Large Anonymous Games"`, `"Kash" AND "Friedman" AND "Halpern"` | `HTTP 200`, `0 / 1 (0903.2282 self) / 7 (same-author scrip/anonymous papers)` |
| `HAL` | `"jair.3213"`, `"Multiagent Learning in Large Anonymous Games"`, `"Kash" AND "Friedman" AND "Halpern"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub` issues | `"jair.3213"`, `"Multiagent Learning in Large Anonymous Games"`, `"stage learners" "anonymous"` | All `3/3` `HTTP 200`, `0 / 0 / 38 (unrelated LMS/learning-platform noise)` |

## 3. `PDFKit` Scans (`2` OA `OCv2` citers, `52` pp., `177,874` Python chars / `180,458` UTF-8 B; `/tmp/kash_g2` deleted)

| File | Pages | Python chars | UTF-8 Bytes | `ladder` / `stage learn` / `kash` / `exponential` / `jair.3213` / `anonymous game` / `0903.2282` |
|---|---:|---:|---:|---|
| `plos_0196577.pdf` (`10.1371/journal.pone.0196577`) | 37 | 106,434 | 108,450 | `0 / 0 / 1 / 9 / 0 / 1 / 0` (clean) |
| `frobt_1394209.pdf` (`10.3389/frobt.2024.1394209`) | 15 | 71,440 | 72,008 | `0 / 0 / 2 / 0 / 1 / 1 / 0` (clean) |
| **Total (`2` PDFs)** | **52** | **177,874** | **180,458** | **Both clean (`ladder=0`, `stage learn=0`)** |

## 4. Web Searches (`6` queries)

Queries run (all clean — `0` prior polynomial upper bounds / disproofs of §5 pp. 588–589 found):
1. `"Multiagent Learning in Large Anonymous Games" "ladder" OR "stage learners" OR "exponentially" OR "conjecture"`
2. `"Kash" "Friedman" "Halpern" "ladder" OR "stage learning" OR "climbing a ladder"`
3. `"10.1007/s10009-023-00724-z"` (identified Monica–Bergenti–Zambonelli 2023, *STTT* 25(5–6):693–705)
4. `"10.1613/jair.3213" OR "jair.3213" "erratum" OR "corrigendum" OR "ladder" OR "polynomial" OR "O(k"`
5. `"climbing a ladder" "stage learners" OR "anonymous games" "equilibrium"`
6. `"Multiagent Learning in Large Anonymous Games" "erratum" OR "correction" OR "follow-up" OR "revisited"`

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `Crossref` `s10009-023-00724-z` returned `HTTP 429` (stopped immediately).
2. **`Semantic Scholar`:** `DOI:10.1613/jair.3213` returned `404`; **`ARXIV:0903.2282` returned `429`** (stopped immediately — **expand at G3**, since *AAMAS 2009* / `0903.2282` may carry many citers not in `OCv2`!).
3. Unscanned `9/11` non-OA `OCv2` citers (Section 1; esp. `10.1016/j.geb.2013.06.007`, `10.1007/s00182-023-00837-4`, `10.2139/ssrn.3764151`, `10.1007/s10009-023-00724-z`).
4. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
5. `watch-2` is excluded from Gate 3 on this target.
