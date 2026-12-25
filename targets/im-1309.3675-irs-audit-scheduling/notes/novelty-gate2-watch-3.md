# Gate 2 Novelty Receipt — `im-1309.3675-irs-audit-scheduling`

- **Checker:** `watch-3` (independent of author `scout-5` and Gate 1 `check-2`)
- **Timestamp (UTC):** `2026-12-22T00:34:25Z`
- **Verdict:** **`PASS` (with disclosed `S2`/`OA filter=cites:` residuals for Pro audit & Gate 3)**
- **Claim checked:** **IRS Audit Scheduling** (`doi:10.4230/DagSemProc.10071.3` pp. 5–6, Marek Chrobak 2010) / **IRS Tax Scheduling** (`arXiv:1309.3675v1` `maxflow_bcast_ver_4.7.tex` L259, Im–Sviridenko 2013) is **strongly NP-complete** (exact 2 requests/page, disjoint married couples, $T = 3S$, $N = 2S$; equal-length $d_j - r_j = K$ sub-question explicitly disclaimed as open).

## 1. Local & `isitsolved` Checks

- **Verbatim source check (`tools/.arxiv_cache/eprint/1309.3675.src`):** Read `maxflow_bcast_ver_4.7.tex` L246–L275 verbatim via Python `tarfile` — L259 matches `TARGET.md` word for word; bibliography entry `\bibitem{Dagstuhlscheduling10}` cites `http://www.cs.pitt.edu/~kirk/dagstuhl2010openproblems.pdf` (10–14 Feb 2010). `maxflow_bcast_ver_4.7.bbl` is empty.
- **`tools/novelty_grep.py`:** `"1309.3675"`, `"DagSemProc.10071.3"`, `"IRS audit"`, `"tax scheduling"`, `"married couples"`, `"two requests per page"`, `"Chrobak"` → `1` unrelated line (`oa-recheck-batchA-2026-12-21.md:911`, Chrobak NFA-to-2DFA lower bound).
- **`tools/isitsolved_watch.py query <q> --no-fail` (by arXiv ID, DOI, and keywords):**
  - `"1309.3675"` → `{}`
  - `"10071.3"` → `{}`
  - `"tax scheduling"` → `{}`
  - `"broadcast scheduling"` → `{}`
  - `"IRS audit"` → `outclaim:9, person:1, report:89` (top hits: Irwin OEIS, Buhrman–Tromp–Vitányi, Jeandel, Teh, Mináč–Nguyen–Tân, Euler $\gamma$ — substring noise on `Ir`/`irr`)
  - `"two requests per page"` → `report:30` (Erdős #550/#489/#522/#677/#973, Nakamura, Mahajan, etc. — unrelated)
  - `"married"` → `open:2, outclaim:1, report:2` (Erdős–Szekeres, Random stable roommates, Generalized Vanishing, Erdős #708 — unrelated)

## 2. Citation Graph & Sibling-Venue Check

- **OpenAlex single-work lookups** (`filter=cites:` / title search NOT polled — in `HTTP 429` cooldown until `~2026-12-22T04:40Z`):
  - `doi:10.4230/DagSemProc.10071.3` → `200`, **`OA:W6891625733`**, `yr=2010`, **`cited_by_count=5`**, `counts_by_year=[{'year': 2026, 'cited_by_count': 4}, {'year': 2017, 'cited_by_count': 1}]`, venue `DROPS`.
  - `https://arxiv.org/abs/1309.3675` → `200`, **`OA:W2154783275`**, `yr=2013`, `cited_by_count=0`, `counts_by_year=[]`, venue `arXiv`.
  - Recommended: add `OA:W6891625733` and `OA:W2154783275` to `TARGET.md` `identifiers:` and queue `filter=cites:W6891625733` for post-OA-reset check (`~2026-12-22T04:40Z`) to inspect the 4×2026 + 1×2017 citers of the 24-page *Dagstuhl 10071* report!
- **OpenCitations v2:** `doi:10.4230/DagSemProc.10071.3` → `200`, `n=0`.
- **CrossRef:** `query.bibliographic` (4 queries) → `429`; single DOI `10.4230/DagSemProc.10071.3` → `404` (DagSemProc DOIs are registered via DataCite, not CrossRef).
- **Semantic Scholar:** `ARXIV:1309.3675` → `429` (twice + `/paper/search` `429`); `10.4230/DagSemProc.10071.3` → `429` then `404` (`Paper not found`). **Disclosed residual for Pro audit & Gate 3.**
- **Sibling venue check for `1309.3675`:** `arXiv`, `DataCite`, `OpenAlex`, and `search_web` (incl. `Im` `Sviridenko` + `SODA`/`ICALP`/`ESA`/`FOCS`/`STOC`/`TALG`/`SICOMP`/`Math. Program.`/`J. Scheduling`) show `1309.3675` remained a `CoRR abs/1309.3675` preprint (`31 pages`, `v1`, `2013-09-14`). `dblp.org` API returned `202` Anubis PoW shell (NOT bypassed).

## 3. DataCite, Zenodo, HAL, HexagonMath, Palomar, GitHub

- **DataCite (`api.datacite.org/dois`, explicit `AND`/quoted; all 4 initial timeouts retried to `200`):**
  - `"1309.3675"` → `0`; `"DagSemProc.10071.3"` → `0`; `"IRS audit scheduling"` → `0`; `"IRS tax scheduling"` → `0`; `"tax scheduling" AND "broadcast"` → `0`; `"tax scheduling" AND "Chrobak"` → `0`; `"audit scheduling" AND "married"` → `0`; `"two requests" AND "broadcast scheduling"` → `0`; `"two requests per page" AND "scheduling"` → `0`
  - `"at most two requests" AND "page"` → `1`: `10.5281/zenodo.23825287` (2026-10-30, René Manzano, *Strong NP-completeness of interval scheduling with two cancellations and one addition under commitment* — inspected directly via Zenodo API: recoverable weighted interval scheduling with $\le 2$ cancellations and $\le 1$ addition, **distinct**!)
  - `"10071" AND "scheduling"` → `3` (all 3 are `10.4230/dagsemproc.10071.{1,2,3}`)
  - `"Open Problems" AND "Scheduling" AND "2010"` → `8` (unrelated: `dagsemproc.10191.1`, `lipics.cp.2023.3`, unrelated Zenodo preprints)
  - `"IRS" AND "scheduling" AND "NP-complete"` → `1`: `10.48550/arxiv.2401.03062` (wireless OFDMA + Intelligent Reflecting Surface, **distinct**)
  - `"IRS" AND "audit" AND "NP-complete"` → `0`; `"IRS" AND "tax" AND "NP-complete"` → `0`
  - `"broadcast scheduling" AND "NP-complete"` → `1`: `10.48550/arxiv.2112.00449` (multi-channel conflict avoidance DBCA, **distinct**)
  - `"Im" AND "Sviridenko" AND "broadcast"` → `2`: `10.4230/lipics.stacs.2012.465`, `10.48550/arxiv.1309.3675`
  - `"Chrobak" AND "scheduling" AND "2026"` → `0`; `"Chrobak" AND "scheduling" AND "NP-complete"` → `0`; `"interval scheduling" AND "married"` → `0`
  - `"couples" AND "availability" AND "scheduling"` → `21` (unrelated: Skoog ship, KL hospitality, STARLI collections)
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted; incl. retry of Gate 1 timeout `"1309.3675"` → `200/0`):**
  - `"1309.3675"` → `0`; `"DagSemProc.10071.3"` → `0`; `"IRS audit scheduling"` → `0`; `"IRS tax scheduling"` → `0`; `"tax scheduling" AND "broadcast"` → `0`; `"tax scheduling" AND "Chrobak"` → `0`; `"audit scheduling" AND "married"` → `0`; `"two requests" AND "broadcast scheduling"` → `0`; `"two requests per page"` → `0`; `"at most two requests" AND "broadcast"` → `0`
  - `"DagSemProc"` → `1` (`10.5281/zenodo.24560526`, bilinear maps `AND` gates — unrelated)
  - `"10071" AND "scheduling"` → `1` (`10.17533/udea.redin.20210956`, renewable energy — unrelated)
  - `"Chrobak" AND "scheduling"` → `1` (`10.5281/zenodo.17672314`, autonomous vehicle tracking — unrelated)
- **HAL:** `"1309.3675"`, `"IRS audit scheduling"`, `"IRS tax scheduling"`, `"broadcast scheduling" AND "two requests"`, `"DagSemProc.10071.3"` → all `200`, `n=0`.
- **HexagonMath (`User-Agent` set):** `1309.3675`, `IRS audit scheduling`, `IRS tax scheduling`, `broadcast scheduling two requests`, `DagSemProc.10071.3` → all `200`, `len=0`.
- **Palomar CC0 API (bare URL `https://data.palomar-registry.org/api/v1/results`):** `200`, `59,811 B`, `25` entries. Raw substring `"irs "` matched inside an unrelated formal chess history paper abstract (`96 previous ...`); `0` scheduling/tax/audit/Chrobak/10071/1309.3675 matches.
- **GitHub REST API (quoted + unquoted issues & repos):**
  - `GH_issues`: `"1309.3675"` (`0`), `1309.3675` (`0`), `"IRS audit scheduling"` (`0`), `IRS audit scheduling` (`424` — IR/compiler/tax software noise), `"tax scheduling" broadcast` (`12` — unrelated), `tax scheduling chrobak` (`0`), `"DagSemProc.10071"` (`0`), `broadcast scheduling two requests` (`30387` — generic software noise), `"IRS audit"` (`766` — unrelated), `"taxpayer" "married" scheduling` (`9` — tax software), `"Dagstuhl 10071"` (`2734` — GitHub issue `#10071` noise), `org:LuminaBench scheduling` (`0`), `org:LuminaBench tax` (`0`), `org:isitsolved scheduling` (`0`), `taxpayer scheduling` (`2132` — unrelated). (`org:trureturing scheduling` → `422`.)
  - `GH_repositories`: `1309.3675` (`0`), `IRS audit scheduling` (`5` — tax prep tools), `tax scheduling broadcast` (`0`), `DagSemProc 10071` (`0`), `IRS audit scheduling chrobak` (`0`).

## 4. `tools/arxiv_fetch.py` (26 Queries)

- **Found only target + unrelated:** `all:"broadcast scheduling" AND all:"maximum flow time"` (`1`: `1309.3675v1`), `all:"broadcast scheduling" AND all:"Im" AND all:"Sviridenko"` (`1`: `1309.3675v1`), `au:Im AND ti:"broadcast scheduling"` (`3`: `1309.3675v1`, `0906.2395v1`, `0906.2048v1`), `all:"broadcast scheduling" AND all:"NP-complete"` (`1`: `2112.00449v1`, multi-channel DBCA), `all:"tax scheduling"` (`11`, none scheduling-theory), `all:"audit scheduling"` (`7`, none IRS taxpayers/broadcast), `all:"IRS audit"` (`1`: `2204.11910v3`, bandit audit selection).
- **All `0` results:** `all:"1309.3675"`, `all:"two requests per page"`, `all:"broadcast scheduling" AND all:"two requests"`, `all:"broadcast scheduling" AND all:"throughput" AND all:"NP-complete"`, `all:"broadcast scheduling" AND all:"throughput" AND all:"NP-hard"`, `all:"broadcast scheduling" AND all:"Chrobak"`, `au:Chrobak AND all:"taxpayer"`, `au:Chrobak AND all:"married"`, `all:"married" AND all:"availability interval"`, `all:"DagSemProc.10071"`, `all:"10071 Open Problems"`, `all:"Dagstuhl" AND all:"10071" AND all:"Scheduling"`, `all:"Chrobak" AND all:"broadcast"`, `all:"p-batch" AND all:"compatibility" AND all:"NP-complete"`, `all:"unit-length" AND all:"release" AND all:"deadline" AND all:"pairs"`, `all:"broadcast scheduling" AND all:"1.75"`, `all:"dagstuhl2010openproblems"`, `all:"married" AND all:"scheduling" AND all:"interval"`, `all:"two requests" AND all:"unit-sized" AND all:"page"`.

## 5. Web, WRS, Synonym-Shift & Theses

- `search_web` checked exact phrases (`"IRS audit scheduling"`, `"IRS tax scheduling"`, `"dagstuhl2010openproblems"`, `"if taxpayers" "married" "time slot"`), `WRS` (`worldresearchstate.com` + `1309.3675` / IRS audit / tax / broadcast scheduling), author/venue searches (`Chrobak`, `Im`, `Sviridenko`, `Bansal`, `Chang–Erlebach–Gailis–Khuller`, `Khuller–Kim`, `Dagstuhl 18101`/`23061`), university domains (`site:cs.pitt.edu`, `site:ucmerced.edu`, `site:cs.ucr.edu`, `site:escholarship.org`, `site:dagstuhl.de`), `site:github.com`, `site:zenodo.org`, `site:dblp.org`, and synonyms (`p-batch` capacity 2 compatibility/matching, disjoint pairs / share a slot, unit-length release/deadline, windows scheduling). **No prior proof or polynomial-time algorithm found.**
- **Note on `cs.pitt.edu`:** `search_web` confirmed Kirk Pruhs's `dagstuhl2010openproblems.pdf` hosts the same `IRS Audit Scheduling` statement.
- **Note on UIUC theses:** `Sungjin Im` (2012, *Online scheduling algorithms for average flow time and its variants*) and `Benjamin Moseley` (2012, *Online scheduling algorithms for broadcasting and general cost functions*) were identified via `search_web`; `site:ideals.illinois.edu` returned an empty tool response — full PDFs were NOT inspected.

## 6. Disclosed Residuals (Must Check at Pro Audit / Gate 3)

1. **`OA:W6891625733` (`DagSemProc.10071.3`) has `cited_by=5` (`2026: 4, 2017: 1`)**: inspect `filter=cites:W6891625733` once OpenAlex cooldown lifts (`~2026-12-22T04:40Z`).
2. **`S2` `HTTP 429`** on `ARXIV:1309.3675` (and `/paper/search`); `S2[10.4230/DagSemProc.10071.3]` returned `404`.
3. **`CrossRef`** `query.bibliographic` returned `429` (`DagSemProc.10071.3` single DOI `404`, DataCite-only).
4. **`dblp.org`** API behind Anubis PoW (`202`, not bypassed).
5. **`Im12thesis` / `Moseley12thesis`** UIUC PDFs not downloaded/read (`site:ideals.illinois.edu` query failed); `org:trureturing` GH qualifier `422`.
6. Paywalled VoRs of follow-up broadcast-scheduling papers not inspected; `DagSemProc.10071.3` DROPS PDF itself was not re-downloaded by `watch-3` (verified `1309.3675v1` `.tex` L259 verbatim).
