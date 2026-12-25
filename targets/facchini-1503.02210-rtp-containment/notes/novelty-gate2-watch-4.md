# Gate 2 Novelty Receipt — `facchini-1503.02210-rtp-containment`

- **Checker:** `watch-4` (independent of author `scout-4` and Gate 1 `check-3`; `watch-4` cannot serve Gate 3)
- **Checked at (UTC):** `2026-12-22T19:55:24Z`–`2026-12-22T19:56:26Z`
- **Verdict:** **`PASS`** (zero prior resolutions of `arXiv:1503.02210v2` §5 L1463–1467 found; residuals disclosed below for Pro audit / Gate 3)
- **Target claim:** A. Facchini, Y. Hirai, M. Marx, & E. Sherkhonov, *"Containment for Conditional Tree Patterns"*, `arXiv:1503.02210v2` (*LMCS* **11**(2:4):1–25, June 9, 2015, `doi:10.2168/lmcs-11(2:4)2015`, `OA:W2136220465`) — **`PSPACE`-complete** for node ($\subseteq$), unary path ($\subseteq^1$), and binary path ($\subseteq^2$) containment of Regular Tree Patterns (`RTP`, extending to `RTP^¬`, `RTP^∨`, `RTP^{¬,∨}`) over both single-labeled and multi-labeled finite unranked trees. *(Minor note: latest arXiv version is `1503.02210v2`, `2015-06-06`.)*

---

## 1. Local Snapshots & `isitsolved` (`2026-12-22T19:55:24Z`, all `0` relevant hits)

- **`tools/novelty_grep.py`:** `"1503.02210"`, `"lmcs-11(2:4)2015"`, `"Conditional Tree Patterns"`, `"regular tree patterns"`, `"Sherkhonov"`, `"Hirai"` → **`0` lines across `0/428` files**.
- **`tools/isitsolved_watch.py query --no-fail` (ID, all 4 surnames, synonym keywords):**
  - `"1503.02210"`, `"Facchini"`, `"Hirai"`, `"Sherkhonov"`, `"Regular XPath"`, `"positive PDL"` → all `{}`.
  - `"Marx"` → `5` unrelated entries (`IIS-C-5687`, `IIS-O-0114`, `IIS-C-2464`, `BB(5)` audits).
  - `"conditional tree pattern"` (`21` unrelated reports) / `"regular tree pattern"` (`11` unrelated reports) — inspected, zero XPath/tree-pattern containment hits.

## 2. arXiv Versions, Synonym-Shift & Author Sweeps (`tools/arxiv_fetch.py`)

- `query --id-list 1503.02210`: latest version is **`1503.02210v2`** (`2015-06-06`, `doi:10.2168/LMCS-11(2:4)2015`).
- `Q1` (`regular tree pattern(s)` / `conditional tree pattern(s)`): `1` hit (`1503.02210v2` self).
- `Q2` (`regular XPath` AND `containment`): `1` hit (`1503.02210v2` self).
- `Q3` (`positive PDL` / `box-free PDL` / `diamond-only` AND `containment`): `0` hits.
- `Q4` (`au:Sherkhonov` / `au:Marx`+XPath / `au:Facchini`+XPath / `au:Hirai`+XPath): `7` hits (`2410.09244v1`, `2210.00283v1`, `2206.01087v1`, `1807.08712v1` Vadalog, `1503.02210v2` self, `1412.2332v2`, `0711.3375v1`) — zero RTP containment proofs.

## 3. Citation Graphs (`OA` / `OCv2` / `CR` / `S2`)

- **OpenAlex single-work (`3/3` `200 OK`):**
  - `W2136220465` (`10.2168/lmcs-11(2:4)2015`): `cited_by_count=3` (`2016:2, 2015:1` — **zero post-2016 citers**).
  - `W2183201782` (`10.1016/j.is.2015.11.003`): `cited_by_count=2` (`2016:1, 2015:1`).
  - `W2563541764` (`10.1016/j.ipl.2016.12.005`): `cited_by_count=4` (`2025:1, 2020:1, 2019:1, 2017:1`).
- **OpenCitations v2 (`4/4` `200 OK`):**
  - `10.2168/lmcs-11(2:4)2015`: `2` (`10.1016/j.is.2015.11.003`, `10.1016/j.ipl.2016.12.005`).
  - `10.48550/arXiv.1503.02210`: `0`; `10.1016/j.is.2015.11.003`: `0`.
  - `10.1016/j.ipl.2016.12.005`: `2` — checked via CrossRef: `10.1145/3725250` (*Smallest Synthetic Witnesses for Conjunctive Queries*, Esmailpour–Glavic–Hu–Sintos, *PACMMOD* 2025) and `10.1007/978-3-319-68288-4_35` (*Semantic Faceted Search with Aggregation and Recursion*, Sherkhonov et al., *ISWC* 2017) — both unrelated.
- **CrossRef (`3/3` DOIs `200 OK`):** verified `10.2168/lmcs-11(2:4)2015` (`refby=2`), `10.1016/j.is.2015.11.003` (`refby=0`), `10.1016/j.ipl.2016.12.005` (`refby=2`).
- **Semantic Scholar:** `ARXIV:1503.02210` returned HTTP **`429`** (stopped immediately).

## 4. Mandatory Novelty Registries & GitHub (`200 OK`, `0` relevant hits)

- **DataCite (`4/4` `200 OK`):** `"1503.02210"` (`0`), `"conditional tree patterns"` (`1`: self `1503.02210`), `"regular tree patterns" AND "containment"` (`0`), `"regular XPath" AND "containment"` (`1`: self `1503.02210`).
- **Zenodo (`4/4` `200 OK`, quoted/AND):** all `0`.
- **HAL (`4/4` `200 OK`, `fl=docid,label_s,producedDateY_i`):** `"1503.02210"` (`0`), `"conditional tree patterns"` (`0`); inspected `662995` (Gire–Idabal 2010, XML functional dependency update independence, predates 2015) and `1412042` (Jachiet–Genevès–Layaïda 2016, alternation-free $\mu$-calculus to tree automata for full Regular XPath) — both unrelated.
- **Palomar CC0 API (`4/4` `200 OK`, `rev=3866`, checked `entries`):** `1503.02210`, `regular tree patterns`, `conditional tree patterns`, `Regular XPath` → all `entries=0`.
- **HexagonMath (`4/4` `200 OK`, checked `works`):** all `works=0`.
- **Figshare (POST, `2/2` `200 OK`):** `Regular XPath` (`0`); `regular tree patterns` (`5` sensor/canopy mining items, unrelated).
- **GitHub REST API (`8/8` `200 OK`, unquoted):** `search/issues` `1503.02210` (`0`), `regular tree patterns containment` (top 5 unrelated), `conditional tree patterns` (top 5 unrelated), `repo:1337isnot1337/solved-conjectures XPath` (`0`), `repo:LuminaBench/solved-conjectures XPath` (`0`), `repo:Toolbloxindex/solved-problems XPath` (`0`); `search/repositories` `regular tree patterns` (top 5 regex/tree libs), `1503.02210` (`0`).
- **Web (`search_web` `4/5` returned):** zero prior resolutions of `1503.02210` §5 L1463–1467 surfaced (`positive PDL` with both `[]` and `<>` stays `EXPTIME`-complete; no `PSPACE` theorem for box-free `RTP` / positive Regular XPath without disjunction).

## 5. Disclosed Residuals (For Pro Audit / Gate 3)

1. **`OpenAlex filter=cites:*`:** HTTP `429` (`~2026-12-23T04:40Z`). Note **`1` unenumerated `2015/2016` citer** of `W2136220465` (`c=3 [2016:2, 2015:1]` vs `2` DOIs in `OCv2`)! Zero post-2016 citers in OpenAlex.
2. **`Semantic Scholar`:** HTTP `429` on `ARXIV:1503.02210` (stopped immediately).
3. **1 empty `search_web` response** (`"regular tree patterns" "containment" PSPACE OR EXPTIME OR "1503.02210"` returned no summary).
4. **Paywalled VoRs / bot gates (not bypassed):** `10.1016/j.is.2015.11.003` & `10.1016/j.ipl.2016.12.005` full texts; `DBLP` PoW.
