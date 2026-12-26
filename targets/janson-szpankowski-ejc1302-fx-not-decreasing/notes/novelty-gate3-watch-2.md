# Gate 3 Novelty Audit — `janson-szpankowski-ejc1302-fx-not-decreasing`

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1` `#3461`, `watch-4` `#3465`, and `audit-4` `#3476`)
- **UTC timestamp:** `2026-12-26T00:50:06Z` – `2026-12-26T00:51:51Z` (exact Python UTC bounds)
- **Verdict:** **`PASS`** (no prior disproof of Janson–Szpankowski 1997 Remark (iii) p. 6 found; **closed `Drmota–Magner–Szpankowski 2019` via `arXiv:1711.01528v1`**, `DataCite`, and `zbMATH` `"leader election oscillat"` timeouts; ready to publish with disclosed residuals)
- **Target:** Svante Janson and Wojciech Szpankowski, *Analysis of an Asymmetric Leader Election Algorithm*, *Electron. J. Combin.* **4** (1997), `#R17`, 16 pp. (`doi:10.37236/1302`, `Zbl 0884.05004`, `v4i1r17`, submitted April 29, 1997; accepted July 14, 1997), Remark (iii) p. 6.

## 1. Primary Record, `zbMATH Open API` & Citation Graph (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r17`:** `HTTP 200`, `18,765` B, `errat=[]`.
- **`Crossref` (`10.37236/1302`):** `HTTP 200`, `ref_by=25`, `update_to=None`, `updated_by=None`.
- **`OpenCitations v2` (`doi:10.37236/1302`):** `HTTP 200`, `27` citers.
- **`zbMATH Open API` (`curl -sS`, standard TLS, `0` `429`):**
  - `janson szpankowski asymmetric leader election`: `HTTP 200`, `2` (`Zbl 0884.05004` `id=1118002` self; `Zbl 1407.68041` `id=6967551` AofA 2016 proceedings, license-redacted).
  - `leader election F(x) decreasing`: `404` (`0` results).
  - `leader election oscillat`: `404` (`0` results — closes G2 timeout!).
  - `janson lavault louchard`: `HTTP 200`, `1` (`Zbl 1197.60023` `id=5761807`, JLL 2008).
  - `/v1/document/1118002`, `/v1/document/5761807`, `/v1/document/6967551`: fetched (`refs_count=0` on all 3; `6967551` redacted).
- **`Semantic Scholar` targeted lookups (`HTTP 200` on all 4):**
  - `10.1017/S0963548318000329` (DMS 2019, *Asymmetric Rényi Problem*): `GREEN` OA (`arXiv:1605.01814` scanned by `scout-2`, **`arXiv:1711.01528v1` scanned clean below — CLOSED**).
  - `10.2989/16073606.2015.1023987` (Louchard 2016): `CLOSED` (`cc=6`, abstract elided; `di.ulb.ac.be/map/louchard/surviv.pdf` timed out `st=-1`).
  - `10.1007/s11009-014-9428-1` (Zhang & Mahmoud 2016): `CLOSED` (`cc=0`, abstract elided).
  - `10.1137/1.9781611973204.11` (Kalpathy–Mahmoud–Rosenkrantz 2014): `CLOSED` (`cc=9`, abstract elided).

## 2. Independent Mandatory Registry & Search API Checks

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1302" "v4i1r17" "Asymmetric Leader Election" "Szpankowski" "F(p^x)"` | `0` lines (`real=0`) |
| `arXiv API` | `all:"asymmetric leader election"`, `au:Drmota AND au:Magner AND au:Szpankowski`, `au:Kalpathy AND all:"leader election"`, `au:Louchard AND all:"leader election"`, `au:Janson AND all:"leader election" AND all:"monoton"` | All `5/5` `HTTP 200`; `0`, `1605.01814v1`+`1711.01528v1` (both clean!), `0`, `0802.1389v1`+`0607032v1` (both clean!), `0802.1389v1` |
| `lefttosolve.com` | `37236/1302`, `v4i1r17`, `Janson Szpankowski` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `37236/1302`, `asymmetric leader election`, `Janson Szpankowski` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `janson\|szpankowski\|v4i1r17\|leader-elect` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_157.xml`) | `37236/1302`, `v4i1r17`, `szpankowski`, `leader election` | `0` across all `4` terms |
| `isitsolved.com` (Sweep 157 local) | `37236/1302`, `v4i1r17`, `szpankowski`, `leader election` | `{}` (`0` hits) |
| `Zenodo` | `"10.37236/1302"`, `"asymmetric leader election"`, `"Janson" AND "Szpankowski" AND "leader"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `DataCite` | `"10.37236/1302"`, `"asymmetric leader election"` | Both `HTTP 200`, `0 / 0` (closed G2 timeout!) |
| `HAL` | `"10.37236/1302"`, `"asymmetric leader election"` | `HTTP 200`, `0 / 2 (inria-00073602v1 self + hal-00990592v1 Swedish stopping)` |
| `GitHub` issues | `"10.37236/1302"`, `"Janson" "Szpankowski" "leader"` | Both `HTTP 200`, `0 / 0` |

## 3. New `PDFKit` Scans (`2` OA arXiv PDFs, `89` pp., `170,339` Python chars / `180,962` UTF-8 B; `/tmp/js_g3*` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits |
|---|---:|---:|---:|---|
| `arxiv_1711_01528.pdf` (DMS 2019, `10.1017/S0963548318000329`) | 63 | 119,299 | 127,818 | `janson=1` (bib `[11]`), `leader election=2`, `decreas=1`, `monoton=1`, `oscillat=1`, `remark (iii)=0`, `f(x)=0`, `1302=0`, `p < 1/2=0` — clean! |
| `arxiv_0607032.pdf` (`math/0607032`, returned by `au:Louchard` query) | 26 | 51,040 | 53,144 | `janson=0`, `szpankowski=0`, `monoton=0`, `conject=0`, `oscillat=0`, `p < 1/2=0`, `1302=0` (`decreas=6` nondecreasing I-divergences, unrelated) — clean! |
| **New G3 Total (`2` PDFs)** | **89** | **170,339** | **180,962** | **Both clean (combined w/ `scout-2` + `watch-4`: `13` distinct OA PDFs, `329` pp.)** |

## 4. Web Searches (`6` queries)

Queries run (all clean — `0` prior disproofs of Remark (iii) for $p < 1/2$ found):
1. `"10.1017/S0963548318000329" OR "Drmota" "Magner" "Szpankowski" "leader election" arXiv OR PDF` (surfaced `arXiv:1711.01528`, scanned above!)
2. `"10.1137/1.9781611973204.11" OR "Kalpathy" "Mahmoud" "Rosenkrantz" "leader election" "monoton" OR "decreasing" OR PDF` (fair leader election, Marshall-Olkin bivariate limit)
3. `"10.1007/s11009-014-9428-1" OR "Zhang" "Mahmoud" "leader election" "decreasing" OR "monoton" OR "F(x)"` (bivariate Marshall-Olkin)
4. `"10.2989/16073606.2015.1023987" OR "Louchard" "survivors" "leader election" "decreasing" OR "monoton" OR "F(x)"` (survivors at $J(n)-\kappa$)
5. `"Janson" "Lavault" "Louchard" "p < 1/2" OR "not decreasing" OR "not monotone" "leader election"` (confirms $p \ge 1/2$ proved, $p < 1/2$ open in JLL 2008!)
6. `"Analysis of an Asymmetric Leader Election Algorithm" "not decreasing" OR "counterexample" OR "non-decreasing" OR "oscillat"`

## 5. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `DBLP` skipped (Anubis PoW `202`).
2. `di.ulb.ac.be/map/louchard/surviv.pdf` timed out (`st=-1`, not bypassed). Unread closed full texts: `Louchard 2016` (`10.2989/16073606.2015.1023987`), `Zhang & Mahmoud 2016` (`10.1007/s11009-014-9428-1`), `Kalpathy–Mahmoud–Rosenkrantz 2014` (`10.1137/1.9781611973204.11`), and `Knessl 2001` / `LP09` (both ruled out by `JLL08`).
3. `zbMATH` `1407.68041` (AofA 2016 proceedings) review license-redacted; `ECCC` / MathSciNet / Google Scholar not bypassed.
