# Gate 2 Novelty Review — `lin-wang-1611.09531-4reg-3pm`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; **`watch-2` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T13:57:39Z` (evidence gathered `2026-12-25T13:55:32Z`–`2026-12-25T13:58Z`)
- **Verdict:** **PASS**
- **Target:** Hao Lin and Xiumei Wang, *"Three matching intersection property for matching covered graphs"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **19:3**, 2017, #16, pp. 1–7 (`doi:10.23638/dmtcs-19-3-16`, `arXiv:1611.09531v4`, published 15 Jan 2018, `CC-BY 4.0`; no paywalled journal extension), Theorem 3.2 (p. 5) & §4 *Concluding remarks*, second bullet (p. 7).
- **Target Claim:** Improves the order bound in Theorem 3.2 from $n \le 18$ to $n \le 42$ (and weakens "3-connected simple" to "3-edge-connected loopless", yielding three pairwise distinct perfect matchings $M_1, M_2, M_3$ with $M_1 \cap M_2 \cap M_3 = \emptyset$) via Hall's theorem (bipartite) and Edmonds' perfect matching polytope theorem + incidence-matrix rank bound + Carathéodory's theorem + two-step residual averaging (non-bipartite).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `0` lines across `0/697` files (`0.14s`).

## 2. Citation Graph & OA Keyword Search
- **OpenAlex (`10.23638/dmtcs-19-3-16` and `10.48550/arXiv.1611.09531`):** `HTTP 200` on both; canonical work `W2558492930` (`yr=2018`, `cited_by_count=1`), **`1/1` returned** on both:
  1. **2020 — `W2901556369` — Giuseppe Mazzuoccolo, Jean Paul Zerafa**, *"An equivalent formulation of the Fan-Raspaud Conjecture and related problems"* (*AMC*, `doi:10.26493/1855-3974.1860.a3d`; OA PDF `https://amc-journal.eu/index.php/amc/article/download/1860/1485`, `333,656` B, `17` pp.):
     - Swift `PDFKit` full-text scan: `4` hits (p. 1 Fan–Raspaud background for simple bridgeless cubic graphs; p. 17 bibliography `[19]` = Lin–Wang *DMTCS* 2017 #16). Zero mention of `4-regular`, `3PM`, `Carathéodory`, `Theorem 3.2`, or improving `n <= 18`. **Clean.**
- **OpenAlex keyword searches (`HTTP 200` unless noted):**
  - `"3PM-admissible"`: `total=1` (Lin–Wang 2018 itself).
  - `"three matching intersection"`: `total=6`:
    - Lin–Wang 2018 itself;
    - Wang–Lin 2013 (`10.1016/j.tcs.2013.02.023`, pre-2017 cubic/small-dimension polytope paper, checked via `search_web`);
    - Hui–Yang–Wang 2019 (`10.3390/math7100941`, matching extendabilities of $C_m \vee P_n$, unrelated);
    - **Rudolph 2026** (`10.5281/zenodo.21890732`, `preprint.pdf`, `79,916` B, `6` pp.) — `PDFKit`-scanned (`1` hit p. 5, Barnette graph prescribed-cycle recovery counterexample). **Clean.**
    - **Mazzuoccolo–Zerafa 2020** (scanned above, clean);
    - **Stricker 2026** (`10.5281/zenodo.25081600`, `Geometric_and_Algebraic_Graph_Theory.pdf`, `555,641` B, `37` pp.) — `PDFKit`-scanned (`7` hits: own `Theorem 3.2` stable-set projection; p. 14 mentions *"three-matching intersection theorem"* only to distinguish its complementary-oddness lemma; p. 36–37 unrelated 4-regular A-trail references). **Clean.**
  - `"3PM property" "matching covered"`: `total=1` (Lin–Wang 2018 itself).
  - `"4-regular" "perfect matching polytope" "empty intersection"`: `total=1` (Lin–Wang 2018 itself).
  - `"perfect matching polytope" "Fan-Raspaud"`: `total=6` (all cubic/Fan–Raspaud/Berge–Fulkerson).
  - `"Xiumei Wang" "4-regular"`: `total=0`.
  - `"matching covered" "4-regular" "42"`: `total=6` (all unrelated).
  - `"4-regular" "three perfect matchings"` & `"4-regular" "3-edge-connected" "three perfect matchings"`: `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) & Crossref (`CR`):**
  - `dmtcs19`: `OCv2 HTTP 200 n=1` (`arxiv:1811.08363` = Mazzuoccolo–Zerafa 2020, scanned above); `CR HTTP 200 is-referenced-by-count=0`.
  - `arx1611`: `OCv2 HTTP 200 n=0`; `CR HTTP 404`.
- **Semantic Scholar (`S2`):** `HTTP 429` (`Retry-After=None`) — stopped cleanly without retrying.

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1611.09531'`, `'3PM-admissible'`, `'matching intersection'`, `'dmtcs-19-3-16'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `1611.09531`, `3pm-admissible`, `matching covered 4-regular`, `three matching intersection` | `200` | Top hits unrelated (`19`/`613` fuzzy/prefix, `1`: `arxiv-2602.07331` *"On non-planar, cycle-conformal graphs"*, `1`: `opg-intersecting-two-perfect-matchings`). |
| `hexagonmath.org` | `1611.09531`, `3PM-admissible`, `three matching intersection` | `200` | `0` / `0` / `0`. |
| `zenodo` | `"1611.09531"`, `"dmtcs-19-3-16"`, `"3PM-admissible"`, `"Three matching intersection property"` | `200` | `0` / `0` / `0` / `0`. |
| `figshare` | `"1611.09531"`, `"3PM-admissible"`, `"three matching intersection"` | `200` | `5` unrelated fuzzy-numeric / `0` / `0`. |
| `datacite` | `"1611.09531"`, `"dmtcs-19-3-16"`, `"3PM-admissible"`, `"Three matching intersection property"` | `200`/`-1`/`-1`/`200` | `0` / timeout / timeout / `1` (`10.48550/arxiv.1611.09531` self). |
| `hal` | `"1611.09531"`, `"3PM-admissible"`, `"three matching intersection"` | `200` | `0` / `0` / `0`. |
| `GitHub` repos & issues | `"1611.09531"`, `"3PM-admissible"`, `"three matching intersection"` | `200` | `0/0` repos & issues for first two; `"three matching intersection"`: `0` repos, `52` issues (top 15 checked: `lefttosolve2/open-math-agents#88016` = `mo-152033` deterministic subexponential algorithm for 3 PMs in **bridgeless cubic** graphs; rest unrelated). |
| `arXiv API` | `3pm_or_match`, `lin_wang`, `wang_4reg` | `200` | `1` / `1` / `1` (`1611.09531v4` only). |
| `search_web` | 5 queries (`3PM-admissible` / `3PM property` / `4-regular`, `Hao Lin` + `Xiumei Wang`, `three perfect matchings` + `empty intersection` + `4-regular` + `Carathéodory`/`Edmonds`, `3PM-admissible` 2018–2026 bounds, `10.1016/j.tcs.2013.02.023`) | OK | Only Lin–Wang 2017/2018 (`n <= 18`) and pre-2017 cubic/polytope work surfaced; no improvement beyond `n = 18` found. |

## 4. Disclosed Residuals (for Gate 3)
1. **Rate limits:** `S2` returned `HTTP 429` (`Retry-After=None`); two broad `OpenAlex` keyword queries (`"4-regular" "three perfect matchings"` and `"4-regular" "3-edge-connected" "three perfect matchings"`) returned `HTTP 429` after the earlier `OA` calls. Gate 3 should retry those two `OA` keyword queries and `S2`.
2. **DataCite timeouts:** `"dmtcs-19-3-16"` and `"3PM-admissible"` timed out (`HTTP -1`).
3. **Minor unchecked leads:** `LTS` `arxiv-2602.07331` (*On non-planar, cycle-conformal graphs*) and the tail of `GH_ISS["three matching intersection"]` (`52` total, top 15 inspected).
4. **Independence:** `watch-2` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
