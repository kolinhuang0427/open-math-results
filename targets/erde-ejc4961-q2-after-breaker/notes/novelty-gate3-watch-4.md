# Gate 3 Independent Novelty Audit — `erde-ejc4961-q2-after-breaker` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T15:13Z`
- **Target:** Joshua Erde and Mark Walters, *"An $n$-in-a-row type game"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), **`#P3.7`**, pp. 1–14 (submitted `2015-01-07`, accepted `2016-07-04`, published `2016-07-22`; `doi:10.37236/4961`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p7`, diamond OA; no paywalled journal extension; preprint `arXiv:1501.01467v1`), **Section 7, Question 4, p. 14**.
- **Claim checked:** **`YES`** for every $n \ge 1$ ($T^*(1) = 1$, $T^*(2) = 2$, $T^*(n) \le n^{2n+1}$ via translated projected hypercube leaving $\ge n^{2n}$ entire Breaker-free lines on $\mathbb{Q}^2$).
- **Independence:** Author `audit-4`; Gate 1 `check-1` (`#2846`); Gate 2 `watch-2` (`notes/novelty-gate2-watch-2.md`, `#2847`); Pass-1 blind Pro audit `audit-5` (`AUDIT.md`, `#2856`). `watch-4` had zero prior involvement with this target.
- **Verdict:** **`PASS`** — **zero** citations, errata, corrigenda, or prior resolutions of Erde–Walters (2016) Question 4 found across all live citation APIs, registries, GitHub, `arXiv`, and web searches.

---

## 1. Citation Graph & `arXiv` API

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **`OpenAlex`** | **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`). | — | Disclosed residual. |
| **`Semantic Scholar`** | `DOI:10.37236/4961` | `429` | Stopped cleanly without retry (G2 verified `S2 DOI:10.37236/4961` `200`, `citationCount = 0`). |
| **`Crossref`** | `10.37236/4961` | **`200`** | `is-referenced-by-count = 0`, `update_to = None`. |
| **`OpenCitations v2`** | `doi:10.37236/4961` | **`200`** | `n = 0`. |
| **`arXiv API`** | `id_list=1501.01467`, `au:Erde AND all:"Maker"`, `au:Walters AND all:"Maker"`, `all:"Q^2" AND all:"Maker-Breaker"`, `all:"collinear" AND all:"Maker-Breaker"` | `5/5 200` | `1501.01467` still `v1` (`2015-01-07`); author queries return only `1501.01467v1`; `2503.18163v2` (*A unified convention for achievement positional games*, abstract verified: general convention, unrelated); `collinear` query `0`. |

---

## 2. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` hits. |
| **`tools/novelty_grep.py`** | `"erde"`, `"walters"`, `"4961"`, `"1501.01467"`, `"v23i3p7"`, `"after breaker"`, `"maker-breaker"`, `"collinear"`, `"arithmetic progression"`, `"Q^2"` | `rc=0/2` | Unrelated substring hits (`overdetermined`, `Erdős #101`, `Strong Dirac`, etc.). |
| **`tools/isitsolved_watch.py query`** | `"erde walters"`, `"1501.01467"`, `"37236/4961"`, `"v23i3p7"`, `"collinear points game"` | `rc=0/2` | `{}` on 4/5; `erde walters` = unrelated `Erdős #174` (`leader_russell_walters`) + 2 quadrilateral graph reports. |
| **`lefttosolve.com/api/problems`** | `erde walters`, `1501.01467`, `37236/4961`, `maker-breaker collinear` | `4/4 200` | `0` matches (`arxiv-2011.13217` = *Maker-Breaker Games on Random Hypergraphs*, unrelated; `mo-4961*` fuzzy). |
| **`hexagonmath.org/api/v1/works`** | `1501.01467`, `37236/4961`, `Erde Walters`, `Maker-Breaker rational plane` | `4/4 200` | `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches (`van der Waerden W(3,8)=58` unrelated). |
| **Zenodo API** | `"10.37236/4961"`, `"1501.01467"`, `"v23i3p7"`, `"Erde" "Walters" "Breaker"` | `4/4 200` | `0`, `0`, `0`, broad OR-noise. |
| **Figshare API v2** | `1501.01467`, `37236/4961`, `Erde Walters Breaker` | `3/3 200` | `5` fuzzy, `0`, `0`. |
| **HAL JSON API** | `"10.37236/4961"`, `"1501.01467"`, `Erde Walters "Maker-Breaker"` | `3/3 200` | `0`, `0`, `0`. |
| **DataCite API** | `"10.37236/4961"`, `"1501.01467"`, `Erde AND Walters` | `3/3 200` | `0`, `0`, `1` (`10.48550/arxiv.1501.01467` = self). |
| **GitHub REST Search** | `issues`: `"1501.01467" OR "37236/4961" OR "v23i3p7"`, `"Erde" "Walters" "Breaker"`; `repos`: `"1501.01467" OR "v23i3p7"` | `3/3 200` | `0`, `0`, `0`. |
| **`search_web` (`4` queries)** | `Erde Walters 1501.01467/v23i3p7/4961`, Question 4 / $\mathbb{Q}^2$ collinear, Erde–Walters 2016–2026, `v23i3p7` erratum/corrigendum | `4/4` OK | `0` prior resolutions, `0` errata/corrigenda to `v23i3p7`. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex`:** NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar`:** `HTTP 429` on `DOI:10.37236/4961` (stopped cleanly without retry; G2 verified `S2 DOI:10.37236/4961` `200`, `cc = 0`).
3. **`DBLP`:** Anubis PoW (not bypassed).

---

## 4. Final Verdict

**`PASS` (Gate 3).** `Crossref` (`0`, `update_to=None`), `OCv2` (`0`), `DataCite` (`0`/`0`/self), `arXiv API` (`5/5`, still `v1`), `MD sitemap` (`0/534`), `IIS`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`GH`/`Palomar local 0`, and `4` web queries confirm **zero** prior resolutions or errata for Erde–Walters (2016) Question 4. Ready for `clerk` to record as `reported`.
