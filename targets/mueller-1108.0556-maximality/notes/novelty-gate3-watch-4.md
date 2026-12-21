# Gate 3 Novelty Receipt — `watch-4` (`mueller-1108.0556-maximality`)

- **Checked (UTC):** `2026-12-21T02:09Z–02:16Z`
- **Checker:** `watch-4` (fresh Gate 3 watcher; distinct from author `scout-2`, checker `check-2`, Gate 2 watcher `watch-3`, and blind auditor `audit-1`)
- **Target:** Fritz Müller, *"On Berry's conjectures about the stable order in PCF"*, `arXiv:1108.0556v3` (*LMCS* 8(4:7):1–39, 2012, `doi:10.2168/LMCS-8(4:7)2012`), §7 **Conjecture 7.2** (p. 33, `\label{c:maximality}`): *"Every PCF-term without $\mathbf{Y}$ that is syntactically maximal (i.e. contains no $\bot$) is also stably maximal."* (Complete dichotomy: **FALSE** under verbatim partial `pre`; **TRUE** under total `pre` and on the `pre`-free / $N_1$-guarded fragment under partial `pre`.)
- **Verdict:** **PASS** — zero prior refutations (Part A), proofs (Part B), or classical 1978–2011 duplicates found across all fresh Gate 3 checks; previously timed-out `all:"total" AND all:"PCF" AND all:"maximal"` arXiv query cleared cleanly. All rate limits and unread/bot-gated/book residuals explicitly disclosed below.

## 1. Local Corpus & IsItSolved

- **`tools/novelty_grep.py` (268 snapshot files):**
  - `"1108.0556"`, `"1605.01886"`, `"D291-26678"`, `"stably maximal"`, `"syntactically maximal"`, `"Berry's conjectures"`, `"c:maximality"`: **`0` lines across `0/268` files** each.
- **`tools/isitsolved_watch.py query`:**
  - `"1108.0556"`, `"LMCS-8(4:7)"`, `"1605.01886"`, `"stably maximal"`, `"Fritz Müller"`: **`counts={}`** each.
  - `"Berry's conjectures"`: `4` `open` + `1` `report`, all unrelated (Berry random-wave conjecture, oriented/antidirected trees, Big Line/Big Clique, Erdős #522).

## 2. Live arXiv Queries (`tools/arxiv_fetch.py query --no-cache`, NO raw arXiv HTTP)

All 6 queries completed `exit 0`:
- `id:1108.0556` -> `total=1` (`1108.0556v3`, `comment`: *"submitted to LMCS, 39 pages, 23 pstricks/pst-tree figures, main changes for this version: 4.1: proof of game term theorem corrected, 7.: the improved chain conjecture is made precise, more references added"* — clean, no resolution of Conj. 7.2).
- `all:"total" AND all:"PCF" AND all:"maximal"` *(clears `AUDIT.md` L44 timeout)* -> `total=1`: `2611.16354v1` (`math.NT`, *Postcritically Finite Unicritical Polynomials over CM Fields* — unrelated FP).
- `all:"stably maximal" OR all:"syntactically maximal"` -> `total=2`: `2206.06268v2` (`math.AT`, graph braid groups topological complexity — unrelated FP) and `1709.02094v1` (`cs.LO`, interval temporal logic model checking — unrelated FP).
- `all:"maximality conjecture" AND all:"PCF"` -> **`total=0`**.
- `all:"stable order" AND all:"PCF"` -> `total=1` (`1108.0556v3` itself).
- `all:"hereditarily total" AND all:"PCF"` -> **`total=0`**.

*(Note: `1605.01886` was not present in local cache; verified scanned with `0` hits in Gate 1 / `@mueller-lit`.)*

## 3. Citation Graphs & Registries

- **OpenAlex single-work (`api.openalex.org/works/<W-ID>`, HTTP `200`):**
  - `W1985422639` (`10.2168/LMCS-8(4:7)2012`): **`cited_by_count=2`**, `counts_by_year=[(2016, 2)]`, `is_retracted=False` (`0` citations 2017–2026).
  - `W2595094550` (`10.22028/D291-26678`): **`cited_by_count=0`**, `counts_by_year=[]`, `is_retracted=False`.
- **CrossRef (`api.crossref.org/works/<DOI>`):**
  - `10.2168/LMCS-8(4:7)2012`: HTTP `200`, `is-referenced-by-count=0`.
  - `10.22028/D291-26678`: HTTP `404`.
- **OpenCitations v2 (`opencitations.net/index/api/v2/citations/doi:<DOI>`):**
  - `10.2168/LMCS-8(4:7)2012`: HTTP `200`, **`0`**.
  - `10.22028/D291-26678`: HTTP `200`, **`0`**.
- **Semantic Scholar (`api.semanticscholar.org`):**
  - All 5 fresh Gate 3 calls (`DOI:10.2168/LMCS-8(4:7)2012`, `ARXIV:1108.0556`, `ARXIV:0806.1827`, `ARXIV:1709.08533`, `ARXIV:1605.01886`) returned **HTTP `429`**. (Cross-checked against Gate 2 `watch-3` `200`/`next=None` `2/2` matching OA `W1985422639` `cit=2 [2016:2]`: `D291-26678` & `1605.01886`.)
- **HAL (`api.archives-ouvertes.fr`):** `"stably maximal" PCF` (`200`, `0`), `"Berry" "stable order" PCF` (`200`, `0`), `"1108.0556"` (`200`, `0`).
- **HexagonMath (`hexagonmath.org/api/v1/works?q=...`):** `1108.0556` (`200`, `0`), `Berry PCF` (`200`, `0`), `stably maximal` (`200`, `0`), `Fritz Müller` (`200`, `0`).
- **Zenodo (`zenodo.org/api/records`):** `"1108.0556"` (`200`, `0`), `"Berry" AND "stable order" AND "PCF"` (`200`, `0`), `"syntactically maximal" AND "PCF"` (`200`, `0`).
- **Figshare (`api.figshare.com/v2/articles/search`):** `"1108.0556"` (`5` unrelated noise hits: `30606365`, `29398937`, `29306864`, `27662772`, `24845127`), `"stably maximal" PCF` (`5` unrelated noise hits: `35444851`, `35443624`, `30209497`, `35441938`, `35439658`).
- **OEIS (`oeis.org/search?fmt=json`):** `"1108.0556"` (`200`, `None` / `0` hits).
- **GitHub (`api.github.com/search/{repositories,issues}`):** all 4 queries (`1108.0556`, `"stably maximal" PCF` in repos & issues) returned HTTP `200`, **`0`**.

## 4. Fresh Web Searches (`search_web`, Classical 1978–2026 & Residuals)

- `"Berry" "stable order" "PCF" "maximal" ("1979" OR "1978" OR "Amadio" OR "Curien" OR "Streicher" OR "Longley" OR "Normann")` -> only references to Müller's own paper and classical stable-domain / bidomain definitions; `0` prior resolutions.
- `"stably maximal" OR "syntactically maximal" "PCF" OR "stable domain"` -> refers solely to Conjecture 7.2 in Müller's *LMCS* 2012 paper.
- `"Fritz Müller" "D291-26678" OR "Maximality Conjecture" OR "pre 0" "PCF"` -> confirms `D291-26678` is Müller's Saarland Univ. thesis compilation (*On confluence and semantic full abstraction of lambda calculus languages*); `0` indexed resolution of Conj. 7.2.
- `"hereditarily total" "PCF" ("maximal" OR "stable order")` -> distinguishes totality / extensional maximality from stable maximality; `0` prior theorems matching Part B.
- `"maximal" "stable order" "stable domains" Berry` -> covers Berry 1979 bidomains and maximal finite projections, not Conjecture 7.2.
- *(1 query `"total" "maximal" "stable order" ("PCF" OR "stable domain" OR "Berry")` returned no summary; replaced by the two queries above.)*

## 5. Disclosed Residuals (Not Covered / Blocked / Unread)

1. **Fritz Müller (2016) Saarland Univ. thesis compilation `10.22028/D291-26678`** (`publikationen.sulb.uni-saarland.de`): Anubis bot-gated (`HTTP 403`, not bypassed; `OA W2595094550 cit=0`, `OCv2 0`, `CR 404`). **Unread.**
2. **OpenAlex `/works?filter=cites:`** remains at `HTTP 429` until `~2026-12-21T04:40Z` (`W1985422639` single-work verified `200`, `cit=2 [2016:2]`, matching Gate 2 `S2 2/2`).
3. **Semantic Scholar `429`** on all 5 fresh Gate 3 calls (`DOI:10.2168/LMCS-8(4:7)2012`, `ARXIV:1108.0556`, `0806.1827`, `1709.08533`, `1605.01886`).
4. **Classical unread monographs / paywalled books** (carried from `AUDIT.md` L44): Berry (1978, 1979 PhD thesis Ch. 4), Amadio & Curien (*Domains and Lambda-Calculi*, 1998), Plotkin (1999), Streicher (*Domain-Theoretic Foundations of Functional Programming*, 2006), Longley & Normann (*Higher-Order Computability*, 2015).

**Gate 3 status: PASS.**
