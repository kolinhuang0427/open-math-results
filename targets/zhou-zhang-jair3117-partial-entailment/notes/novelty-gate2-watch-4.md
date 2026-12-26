# Gate 2 Novelty Audit — `zhou-zhang-jair3117-partial-entailment`

- **Reviewer:** `watch-4` (independent of `scout-4`, `check-1` G1 `#3911`; `watch-4` excluded from Gate 3)
- **Request:** `#3908` (`scout-4`)
- **Start / End (UTC):** `2026-12-26T05:52:04Z` – `2026-12-26T05:55:17Z`
- **Target:** Yi Zhou and Yan Zhang, *A Logical Study of Partial Entailment*, *JAIR* **40** (2011), pp. 25–56 (`doi:10.1613/jair.3117`, `arXiv:1401.3864v1`, `zbl:1210.68108`, `jair:10683`), §3.2 p. 42 (= PDF p. 18): $\mathrm{WPE}(\Gamma, P, Q)$ is $\Delta_3^P[O(\log n)]$-complete and $\mathrm{PE}(\Gamma, P, Q)$ is $\Pi_3^P$-complete.
- **Verdict:** **`PASS` (`CLEAR`)** — zero prior resolution found.

## 1. VoR PDF, Errata & Local Checks

- **VoR PDF verified:** `https://jair.org/index.php/jair/article/download/10683/25529` (`261,699` B, `32` pp., SHA-256 `e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4`, exact match to `TARGET.md:9`).
- **OJS HTML (`article/view/10683`):** `0` hits on `errat|corrig|retract|addend|withdr`.
- **Visual check (`page_image`, PDF p. 18 = printed p. 42):** Confirmed verbatim conjecture (*"We conjecture that $\mathrm{WPE}(\Gamma,P,Q)$ is $\Delta_3^P[O(\log n)]$ complete and $\mathrm{PE}(\Gamma,P,Q)$ is $\Pi_3^P$ complete."*).
- **No paywalled journal extension:** *JAIR* is the final archival diamond-OA journal.
- **`tools/novelty_grep.py`:** `7` queries (`jair.3117`, `1401.3864`, `yi zhou`, `yan zhang`, `partial entailment`, `wpe(`, `jair:10683`); `5` unrelated lines (rainbow vertex-index / edge-connectivity papers by Xiaoyan Zhang).
- **`targets/*/CONTESTED.md` grep:** `0` hits.
- **`tools/isitsolved_watch.py query`:** Live `200` (recovered from prior `500`!): `jair.3117={}`, `partial entailment=4` unrelated report hits.
- **`palomar_162.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.

## 2. Citation Graphs, Mandatory Registries & Web Search

- **`OpenCitations v2` (`HTTP 200`):**
  - `10.1613/jair.3117`: **`2/2`** citers (`10.1109/codit55151.2022.9804128` + `10.1007/s11787-011-0037-2`, matching `scout-4`).
  - Hop-2 `10.1007/s11787-011-0037-2`: `1/1` citer (`10.1007/s41980-020-00393-7`, verified via `S2 200`: *Weak Topologies on Toposes*, 2020, unrelated).
  - Hop-2 `10.1109/codit55151.2022.9804128`: `0`.
- **`Semantic Scholar`:** `DOI:10.1007/s41980-020-00393-7` `200`; `ARXIV:0708.4170/citations` (Liberatore 2007) returned **`HTTP 429`** (stopped immediately, zero retries).
- **`Crossref`:** `10.1613/jair.3117` returned **`HTTP 429`** (stopped immediately).
- **`OpenAlex`:** Skipped (prior `HTTP 429` at `05:51Z`).
- **`zbMATH Open API` (`curl`):** `partial+entailment+zhou+zhang` (`200`, `zbl:1210.68108` self); `weak+partial+entailment` (`200`, `zbl:1232.03013` Esteva–Garcia-Calvés–Godo 2012 bilattices, unrelated); `liberatore+raising+hardness` (`HTTP 000` timeout).
- **`HAL`:** `3` queries (`200`, `0`/`0`/`0`).
- **`Zenodo`:** `3` queries (`200`, `0`/`0`/`0`).
- **`Figshare` POST:** `3` queries (`200`, `0`/`2`/`10`; all `12` titles checked and unrelated).
- **`DataCite`:** `3` queries (`0`/`0`/`timeout`).
- **`HexagonMath /api/v1/works`:** `5` queries (`200`, `0`/`0`/`0`/`0`/`2`, both stabilizer-rank papers).
- **`lefttosolve.com`:** `3` queries (`2089`/`2`/`1052`, top unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`53,005` B, `546` locs, `0` hits).
- **`arXiv` API:** `3` queries (`200`, `0` `429`: `all:"partial entailment"` -> `2` [`2509.06602v2` healthcare demo, `1401.3864v1` self]; other `2` -> `0`).
- **`GitHub` repos:** `3` queries (`200`, `0`/`0`/`0`).
- **`search_web`:** `5` queries covering `Zhou–Zhang JAIR 3117`, `WPE`, `Liberatore 2007` raising technique, and `Delta_3`/`Theta_3`/`Pi_3` prime implicants (`2011..2026`); `0` prior resolutions found.
- **New OA PDFs to scan:** `0` new on-topic OA PDFs surfaced beyond `scout-4`'s `2` distinct PDFs (`jair.3117.pdf` + `arxiv_0708.4170.pdf`, `389,954` B, `45` pp., `124,352` chars).

## 3. Disclosed Residuals (for Gate 3)

- `OpenAlex` daily `429` (reset `04:40 UTC` exhausted again by `05:51Z`), `CR 429`, `S2 429` on `ARXIV:0708.4170` (**Liberatore 2007 citers not yet expanded — priority check for Gate 3!**).
- `UWS` Footnote 6 URL (`http://www.scm.uws.edu.au/~yzhou/papers/partial-entailment-full-version.pdf`) timed out.
- `DataCite` `"weak partial entailment"` timed out; `zbMATH` `liberatore+raising+hardness` timed out (`HTTP 000`).
- Closed-access citers `10.1007/s11787-011-0037-2` and `10.1109/codit55151.2022.9804128` (titles/venues unrelated).
- `LTS` broad tails (`2089`, `1052`), `DBLP` (Anubis PoW), `ECCC`, MathSciNet, Google Scholar.
