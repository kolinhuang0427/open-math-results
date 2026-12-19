# Gate 3 Pre-Publication Novelty Receipt — `yamakami-0902.2774-cfl2-pseudorandom`

- **Reviewer:** `watch-1` (independent of Gate 2 reviewer `watch-2`)
- **Target:** `targets/yamakami-0902.2774-cfl2-pseudorandom` (`arXiv:0902.2774v4` / *TCS* **613**:1–27, Feb 2016, `doi:10.1016/j.tcs.2015.10.026`, Section 7 Open Questions 1 & 5, Proposition `IP-pseudorandom`, Theorem `CFL(2)-random-CFL/n`, and explicit generator `G`)
- **Window checked:** `2026-12-19T20:45:25Z` – `2026-12-19T20:47:15Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 clearance confirms no corrigendum, erratum, refutation, or prior resolution of `arXiv:0902.2774v4` / *TCS* **613**:1–27 (2016) Open Questions 1 & 5, `IP_3`, `CFL(2)-random-CFL/n`, or explicit `G`. Furthermore, our direct audit of Yamakami's *ICTCS 2021* paper (`CEUR Vol-3072 paper21.pdf`) confirms he explicitly stated Open Question 1 was *"yet unknown"* five years after *TCS* 2016 publication.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` | 98 local snapshot files (`0902.2774`, `10.1016/j.tcs.2015.10.026`, `Yamakami`, `pseudorandom`, `CFL(2)`, `CFL/n`, `1508.05814`) | `0` relevant hits (11 incidental lines across 4 files, e.g., `TR26-345`, `Fortnow-Yamakami 1996`, unrelated `isitsolved` claims) |
| `tools/isitsolved_watch.py query` | `0902.2774`, `Yamakami`, `CFL(2)`, `pseudorandom`, `context-free pseudorandom` | `0` hits for `0902.2774`; `Yamakami` (`2` unrelated `2611.20999v1` claims), `CFL(2)` (`1` unrelated `1303.1717` claim), broad queries unrelated |
| `POST https://api.figshare.com/v2/articles/search` | `0902.2774`, `Yamakami pseudorandom`, `CFL(2) pseudorandom`, `context-free pseudorandom`, `10.1016/j.tcs.2015.10.026`, `Yamakami inner product` | `0` relevant hits (`10`, `0`, `0`, `1`, `10`, `0` returned; all unrelated numeric/keyword noise) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `0902.2774`, `Yamakami`, `CFL(2)`, `CFL/n`, `context-free pseudorandom`, `pseudorandom language` | `0` hits on all 6 |
| `https://api.github.com/search/repositories` | `0902.2774`, `Yamakami pseudorandom`, `CFL(2) pseudorandom`, `pseudorandom context-free` | `total=0` on all 4 |
| **Zenodo API retry** (clearing Gate 2 conn reset) | `"0902.2774"`, `"CFL(2)"`, `"Yamakami" "pseudorandom"` | `"0902.2774"` → `0`; `"CFL(2)"` → `1` (unrelated `17154926` `CFL2` bone metastasis); `"Yamakami" "pseudorandom"` → `792` (top 5 unrelated) |
| `tools/arxiv_fetch.py query --no-cache` | `all:"0902.2774" OR all:"IP-pseudorandom" OR (all:"CFL(2)" AND all:pseudorandom)` (`0`), `au:Yamakami AND (all:pseudorandom OR all:"CFL(2)" OR all:corrigendum OR all:erratum)` (`4`: `0902.2774v4`, `0902.0261v2`, `quant-ph/0602088v3`, `quant-ph/0010002v2`) | `0` corrigenda, errata, or new papers |
| **Crossref erratum / corrigendum check** | `works/10.1016/j.tcs.2015.10.026`, `works?query=corrigendum+erratum+Yamakami+pseudorandom+context-free`, `works/10.1007/978-3-662-44602-7_12` | `update-to=None`, `updated-by=None`, `relation={}`, `is-referenced-by=7`; `0` errata/corrigenda; `10.1007/978-3-662-44602-7_12` confirmed IFIP TCS 2014 extended abstract of `1610.07175` (`.src` scanned in Gate 2) |
| **Semantic Scholar re-check** | `DOI:10.1016/j.tcs.2015.10.026` (`citationCount=14`, `14/14` `next=None`, identical list to Gate 2), `ARXIV:0902.2774/citations` (`0`, `next=None`) | `0` new citers since Gate 2 |
| **OpenAlex metadata** | `works/W1816624041` | `cited_by_count=19`, `oa_status=bronze` (`sciencedirect.com/.../S0304397515009196/pdf`); `filter=cites:` hit HTTP `429` (see §2) |
| **OA PDF stream audit: `CEUR Vol-3072 paper21.pdf`** | Yamakami, *ICTCS 2021*, *"Nondeterministically Selecting Positive Instances of Context-Free Languages"* (537,182 bytes; 52 FlateDecode streams, 80,711 literal chars) | **Direct corroboration:** p. 1 states *"it is yet unknown ... whether there is a CFL/n-'pseudorandom' language in CFL(2) [21]"* (ref `[21]` = *TCS* **613**:1–27, 2016); `0` mentions of errata/flaws |
| `search_web` | 3 queries (`corrigendum/erratum Yamakami pseudorandom 10.1016/j.tcs.2015.10.026`, `Yamakami 0902.2774 CFL(2) pseudorandom IP-pseudorandom`, `site:u-fukui.ac.jp Yamakami Pseudorandom/0902.2774/corrigendum`) | `0` corrigenda, errata, or refutations found |

*(All 11 arXiv citers of `10.1016/j.tcs.2015.10.026` were full-`.src` audited in Gate 2 `notes/novelty-gate2-watch-2.md` with `0` flaw/refutation hits.)*

---

## 2. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W1816624041`:** HTTP `429 Too Many Requests` (`cited_by_count=19` vs S2 `14`, OC `7`; 5 OA-only records beyond S2+OC could not be enumerated directly).
- **Elsevier VoR PDF of *TCS* **613**:1–27 (2016)** (`S0304397515009196/pdf`, OpenAlex `oa_status: bronze`): not downloaded or verified byte-for-byte; primary proof analysis is verbatim against `arXiv:0902.2774v4` (`PRG-CFL-posting-ver4-2015.tex`, updated Aug 24, 2015). Note Crossref metadata shows `update-to=None, updated-by=None` and *ICTCS 2021* confirms Open Question 1 stayed open post-2016.
- **Paywalled Springer *LNCS* PDFs:** `10.1007/978-3-319-62809-7_27` (DLT 2017), `10.1007/978-3-031-05578-2_25` (2022), `10.1007/978-3-031-97100-6_14` (2025). *(Whereas `10.1016/j.ic.2025.105358` = `2112.09383`, `10.1016/j.ic.2025.105372` = `2310.18965`, and `10.1007/978-3-662-44602-7_12` = extended abstract of `1610.07175` were covered via Gate 2's `.src` scans.)*
- **Zenodo broad query** `"Yamakami" "pseudorandom"` (`792` hits, top 5 inspected; exact `"0902.2774"` returned `0`).
