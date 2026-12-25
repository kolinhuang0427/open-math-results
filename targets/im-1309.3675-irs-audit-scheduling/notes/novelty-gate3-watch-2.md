# Gate 3 Novelty Audit — `im-1309.3675-irs-audit-scheduling`

- **Reviewer:** `watch-2` (independent of `scout-5`, `scout-2`, `check-2`, `watch-3`, and `audit-3`; `watch-3` excluded)
- **UTC timestamp:** `2026-12-25T14:18:51Z` (evidence gathered `2026-12-25T14:17:02Z`–`2026-12-25T14:19Z`)
- **Verdict:** **PASS**
- **Target:** *IRS Audit Scheduling* / *IRS Tax Scheduling* — primary pure-OA VoR `doi:10.4230/DagSemProc.10071.3` (pp. 5–6, proposed by Marek Chrobak, 2010-04-27, `CC-BY 4.0`); secondary citation `arXiv:1309.3675v1` (§1.2, p. 4, Im–Sviridenko 2013-09-14; conference version *SODA 2015*, `doi:10.1137/1.9781611973730.71`, no journal version).
- **Target Claim:** Main question of `DagSemProc.10071.3` p. 5 and `arXiv:1309.3675v1` §1.2 p. 4 is **strongly NP-complete** (exact two requests per page / disjoint married couples, $N = 2S$, $T = 3S$); equal-length $d_j - r_j = K$ sub-question is explicitly disclaimed as open.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `1` line across `1/701` files (`0.20s`), unrelated (`watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md:911`, Chrobak NFA-to-2DFA lower bound).
- **`arXiv` version check:** `1309.3675` remains `v1` (`2013-09-14T14:34:48Z`).

## 2. Citation Graph Audit (OpenAlex Closure on `DagSemProc.10071.3`, `1309.3675`, and `SODA 2015`)
Closes Gate 2's `OpenAlex filter=cites:` residual completely (`4` OA citing PDFs downloaded and full-text Swift `PDFKit`-scanned = **`194` pp.**, **`0` word-boundary `IRS` hits**; all other items checked/disclosed).

### 2a. `10.4230/DagSemProc.10071.3` (`W6891625733`, `cited_by=5`, **`5/5` returned**)
1. **2026 — `W7221786474` — Oleg Lomachenko, Arnold Enikeev** (`arXiv:2610.15222`, `489,358` B, `8` pp.) — `PDFKit`-scanned: `0` word-boundary `IRS` hits (airplane refueling). **Clean.**
2. **2026 — `W7243039824` — The Blank Beyond** (`zenodo.24876039`, `manuscript.pdf`, `468,693` B, `21` pp.) — `PDFKit`-scanned: p. 21 cites `DagSemProc.10071.3` pp. 15–16 (*weighted sum of mean busy dates*, distinct problem); `0` word-boundary `IRS` hits. **Clean.**
3. **2026 — `W7248802833` — Tobias Harks** (`arXiv:2612.10978`, `434,063` B, `19` pp.) — `PDFKit`-scanned: p. 18 cites `DagSemProc.10071.3` p. 24 (*Woeginger's airplane refueling problem*, distinct problem); `0` word-boundary `IRS` hits. **Clean.**
4. **2026 — `W7160063737` — Simon Gmeiner, Andreas S. Schulz** (*AMM*, `10.1080/00029890.2026.2644834`, closed `needAccess=true`): block stacking, airplane refueling, robust appointment scheduling — distinct topic, disclosed.
5. **2017 — `W2773026493` — Yossi Azar, Sarel Cohen** (*ORL*, `10.1016/j.orl.2017.11.013`, closed): online machine minimization — distinct topic, disclosed.

### 2b. `10.48550/arXiv.1309.3675` (`W2154783275`, `cited_by=0`)
- No citers listed in OpenAlex (`OCv2 n=0`, `CR 404`).

### 2c. *SODA 2015* `10.1137/1.9781611973730.71` (`W4251383803`, `cited_by=7`, **`6/6` returned**)
1. **2021 — `W7149385027` — Hehuan Shi**, PhD thesis (`tel-03205109v1`, `3,110,909` B, `146` pp.) — `PDFKit`-scanned: p. 19 cites Im–Sviridenko `[24]` for the randomized throughput approximation; `0` word-boundary `IRS` hits. **Clean.**
2. **2020 — `W3087835688` — Maryam Shadloo**, PhD thesis (UC Merced; `escholarship.org` returned `HTTP 403`, **not bypassed**). Web summary confirms 4 settings: speed scaling, coflows, capacitated batch/broadcast scheduling, unrelated machines — **disclosed**.
3. **2016 — `W2528912916` — Im, Oh, Shadloo** (*ORL*, `10.1016/j.orl.2016.09.016`, closed): batch scheduling max flow time — **disclosed**.
4. **2025 IEEE TCNS (`W4408564869`), 2022 IEEE TNET (`W4206395494`), 2022 IEEE RTSS (`W4312199108`):** closed, smart-grid / downlink / batching task scheduling — **disclosed**.
- `siam_soda15` PDF (`epubs.siam.org`): `HTTP 403` (not bypassed).

### 2d. `OA` Keyword Searches, `S2`, `OCv2`, `CR`
- **`OA` keyword searches:** `"IRS audit scheduling"` (`total=1`, tax law `Schedule UTP`), `"IRS tax scheduling"` (`total=19`, only `arXiv:1309.3675` & `SODA 2015` relevant; rest agriculture/economics/tax), `"broadcast scheduling" "two requests"` (`HTTP 429` — stopped cleanly).
- **`S2`:** `dag10071` `HTTP 404`; `arx1309` `HTTP 429` (stopped cleanly without retrying).
- **`OCv2` / `CR`:** `dag10071` `0` / `404`; `arx1309` `0` / `404`; `soda15` `2` (`tcns.2025`, `orl.2016`) / `3`.

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1309.3675'`, `'10071.3'`, `'IRS audit scheduling'`, `'IRS tax scheduling'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `1309.3675`, `irs audit scheduling`, `irs tax scheduling`, `chrobak broadcast` | `200` | Unrelated fuzzy/prefix matches (`28`/`9`/`27`/`9`; top 5 checked). |
| `hexagonmath.org` | `1309.3675`, `IRS audit scheduling`, `IRS tax scheduling`, `DagSemProc.10071.3` | `200` | `0` / `0` / `0` / `0`. |
| `zenodo` | `"1309.3675"`, `"DagSemProc.10071.3"`, `"IRS audit scheduling"`, `"IRS tax scheduling"` | `200` | `0` / `0` / `0` / `0`. |
| `figshare` | `"1309.3675"`, `"IRS audit scheduling"`, `"IRS tax scheduling"` | `200` | `5` unrelated fuzzy-numeric / `0` / `0`. |
| `datacite` | `"1309.3675"`, `"DagSemProc.10071.3"`, `"IRS audit scheduling"`, `"IRS tax scheduling"` | `-1`/`200`/`-1`/`200` | `timeout` / `0` / `timeout` / `0`. |
| `hal` | `"1309.3675"`, `"IRS audit scheduling"`, `"IRS tax scheduling"` | `200` | `0` / `0` / `0`. |
| `GitHub` repos & issues | `"1309.3675"`, `"IRS audit scheduling"`, `"IRS tax scheduling"` | `200` | `0/0` for first two; `"IRS tax scheduling"`: `0` repos, `3` issues (`Dev1822/paySphere#1888,#1869` payroll tax filing, `cdalin1985/Joes-Garage#1` shop platform — unrelated). |
| `arXiv API` | `irs`, `chrobak_bcast` | `200` | `15` unrelated tax/economics/IRS-audit-ML papers / `0`. |
| `search_web` | 7 queries (`IRS audit/tax scheduling`, `at most two requests per page`, `taxpayers married Chrobak`, `1.75-approximation broadcast scheduling`, `SODA 2015`, `Shadloo 2020`, `Im–Oh–Shadloo ORL 2016`) | OK | No prior NP-completeness proof or polynomial-time algorithm for IRS Audit / Tax Scheduling found. |

## 4. Disclosed Residuals
1. **Unreadable / closed texts (no bypass):** `Shadloo 2020` UC Merced thesis (`escholarship.org HTTP 403`), `SODA 2015` PDF (`epubs.siam.org HTTP 403`), `Gmeiner–Schulz 2026` (*AMM* closed), `Azar–Cohen 2017` (*ORL* closed), `Im–Oh–Shadloo 2016` (*ORL* closed), `IEEE` (`TCNS 2025`, `TNET 2022`, `RTSS 2022`), plus Gate 2's unread `Im 2012` / `Moseley 2012` UIUC theses (pre-`1309.3675`).
2. **Rate limits / timeouts:** `OA` 3rd keyword query `HTTP 429`; `S2` `ARXIV:1309.3675` `HTTP 429`; `SODA 2015` `OA` lag `7` vs. `6` (`-1`); `DataCite` timed out on `"1309.3675"` and `"IRS audit scheduling"` (both returned `0` in Gate 2).
3. **No bypass:** No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
