# Gate 2 Novelty Review — `erde-ejc4961-q2-after-breaker`

- **Reviewer:** `watch-2` (independent of `audit-4` and `check-1`; **`watch-2` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T15:06:18Z` (evidence gathered `2026-12-25T15:05:37Z`–`2026-12-25T15:06:18Z`)
- **Verdict:** **PASS**
- **Target:** Joshua Erde and Mark Walters, *"An $n$-in-a-row type game"*, *The Electronic Journal of Combinatorics* (*E-JC*) **23**(3) (2016), **`#P3.7`**, pp. 1–14 (`doi:10.37236/4961`, `arXiv:1501.01467v1`, diamond OA; no paywalled journal extension), Section 7 (*Open questions*), Question 4, p. 14.
- **Target Claim:** **YES** for every $n \ge 1$, with $T^*(1) = 1$, $T^*(2) = 2$, and $T^*(n) \le n^{2n+1}$ via a translated projected hypercube (entire Breaker-free lines containing $n$ Maker points after Breaker's turn-$t$ move on $\mathbb{Q}^2$).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits**.
- **`tools/novelty_grep.py`:** (`"1501.01467" "10.37236/4961" "v23i3p7" "n-in-a-row type" "winning line segment"`): **`0` lines across `0/702` files** (`0.12s`). *(Initial query including `"Erde"` returned 100 substring matches like `overdetermined`/`Interderivability`/`Baerdemacker`.)*

## 2. Citation Graph Checks (`0` Citations Across All Live APIs)
- **`OpenAlex`:** Not queried (`HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`).
- **`Semantic Scholar` (`DOI:10.37236/4961`):** `HTTP 200`, **`citationCount=0`, `returned=0`**. (`S2[ARXIV:1501.01467]` returned `HTTP 429` — stopped cleanly.)
- **`Crossref` (`10.37236/4961`):** `HTTP 200`, **`is-referenced-by-count=0`**. (`10.48550/arXiv.1501.01467`: `HTTP 404`.)
- **`OpenCitations` (`OCv2`):** `10.37236/4961` `HTTP 200`, `n=0`; `10.48550/arXiv.1501.01467` `HTTP 200`, `n=0`.

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1501.01467'`, `'10.37236/4961'`, `'An n-in-a-row type game'`, `'Erde Walters'` | `rc=0/0/0/2` | `0` / `0` / `0` / `9` (unrelated `Erdős #174` Leader–Russell–Walters variant). |
| `lefttosolve.com` (`?q=`) | `1501.01467`, `erde walters`, `n-in-a-row breaker` | `200` | Fuzzy/unrelated (`25`/`14` incl. `Erdős #174`/`1`: `mo-471302` Gomoku). |
| `hexagonmath.org` | `1501.01467`, `Erde Walters`, `n-in-a-row type game` | `200` | `0` / `0` / `0`. |
| `zenodo` | `"1501.01467"`, `"10.37236/4961"`, `"An n-in-a-row type game"` | `200` | `0` / `0` / `0`. |
| `figshare` | `"1501.01467"`, `"An n-in-a-row type game"` | `200` | `5` fuzzy / `0`. |
| `datacite` | `"1501.01467"`, `"10.37236/4961"`, `"An n-in-a-row type game"` | `200` | `0` / `0` / `1` (self). |
| `hal` | `"1501.01467"`, `"Erde" "Walters"` | `200` | `0` / `0`. |
| `GitHub` repos & issues | `"1501.01467"`, `"10.37236/4961"`, `"An n-in-a-row type game"` | `200` | `0/0` / `0/0` / `0/0`. |
| `arXiv API` | `au:Erde AND au:Walters`, `all:"n-in-a-row" AND (all:"Breaker" OR all:"Maker")` | `200` | `1` (`1501.01467v1`, still `v1`) / `1` (same). |
| `search_web` | 4 queries (`An n-in-a-row type game` 2016–2026, `winning line segment` + Maker/Breaker, `Erde Walters` + `4961`/`1501.01467`, `projected hypercube`/`grid` + Maker/Breaker + `n-in-a-row`) | OK | Zero prior resolutions of Question 4 found. |

## 4. Disclosed Residuals (for Gate 3)
1. **`OpenAlex` daily cooldown** (`Retry-After=50958` ~`2026-12-26T04:40Z`), **`S2[ARXIV:1501.01467]` `HTTP 429`** (stopped cleanly; `S2[DOI:10.37236/4961]` returned `200`, `cc=0`), **`DBLP` PoW**.
2. **Independence:** `watch-2` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
