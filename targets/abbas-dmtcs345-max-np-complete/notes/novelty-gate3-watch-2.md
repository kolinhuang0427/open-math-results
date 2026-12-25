# Gate 3 Novelty Audit — `abbas-dmtcs345-max-np-complete`

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1`, `watch-3`, and `audit-4`; `watch-3` excluded)
- **UTC timestamp:** `2026-12-25T14:20:38Z` (evidence gathered `2026-12-25T14:19:42Z`–`2026-12-25T14:21Z`)
- **Verdict:** **PASS**
- **Target:** Nesrine Abbas, Joseph Culberson, and Lorna Stewart, *"Recognizing Maximal Unfrozen Graphs with respect to Independent Sets is CO-NP-complete"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) Vol. **7**, 2005, pp. 141–154 (`doi:10.46298/dmtcs.345`, `hal-00959035v1`, diamond OA; `DAM 2005` `.003`/`.004` distinct), Section 5, p. 151.
- **Target Claim:** Affirmative answer via $P_0 = \{G : G \text{ simple, } 3\text{-colorable, } |E(G)| \le 2|V(G)|\}$ (edge-deletion-monotone per §1 p. 141, non-trivial, both $P_0$ and $\mathrm{MAX}(P_0)$ $\mathbf{NP}$-complete; explicitly disclaims vertex-heredity and $U(Q)$ form).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `7` lines across `5/701` files (`0.18s`), all unrelated (`max(p)=3/4` pattern avoidance, `Abbasizanjani`, `Mirasheh–Abbasi–Vatandoost`, `Mourad–Abbas`).

## 2. Citation Graph & Follow-Up PDF Checks
- **Semantic Scholar (`DOI:10.46298/dmtcs.345`):** `HTTP 200`, `citationCount=1`, **`1/1` returned** (`conf/mfcs/CaoCS09`, `10.1007/978-3-642-03816-7_18`, Yi Cao, Joseph C. Culberson, Lorna Stewart, *"DP-Complete Problems Derived from Extremal NP-Complete Properties"*, *MFCS 2009*).
- **OpenAlex (`10.46298/dmtcs.345`):** work lookup `HTTP 200` (`W1539135222`, `cited_by=1`); `filter=cites:` returned `HTTP 429` (stopped cleanly; Gate 2 returned `1/1`, identical *MFCS 2009* paper).
- **OpenCitations (`OCv2`) & Crossref (`CR`):** `dmtcs345` `0` / `0`; `mfcs09` `0` / `0`.
- **Frei–Hemaspaandra–Rothe `arXiv:1910.00305v4` (`Complexity of Stability`, *JCSS* 2022 — closes G2's `arXiv` residual!):**
  - Downloaded `https://arxiv.org/pdf/1910.00305` (`HTTP 200`, `690,997` B, `27` pp.).
  - Narrow Swift `PDFKit` full-text scan (`abbas|culberson|stewart|dmtcs|345|MAX\(|maximal|2\|V\||P_0|edge-deletion-monotone|monotonic`): **`4` hits total** — pp. 4, 6, 13 (citing Beacham & Culberson *DAM* 2005 for unfrozenness) and p. 25 (`EqualMaxSat`). Zero mention of Abbas, Stewart, `dmtcs.345`, `MAX(P)`, or `2|V|`. **Clean.**
- **Cao–Culberson–Stewart *MFCS 2009* (`10.1007/978-3-642-03816-7_18`):** web search (incl. University of Alberta thesis probe) returned only the *MFCS 2009* summary (DP-completeness for extremal colorability w/ restricted degree and extremal unfrozen non-implicant); no OA PDF or thesis copy surfaced. **Disclosed.**

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'dmtcs.345'`, `'maximal unfrozen'`, `'Abbas Culberson Stewart'` | `rc=0` | `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `dmtcs.345`, `maximal unfrozen`, `culberson stewart` | `200` | Unrelated fuzzy/prefix matches (`123`/`2082`/`29`; top 5 checked). |
| `hexagonmath.org` | `dmtcs.345`, `maximal unfrozen`, `Culberson Stewart` | `200` | `0` / `0` / `0`. |
| `zenodo` | `"dmtcs.345"`, `"maximal unfrozen"`, `"DP-Complete Problems Derived from Extremal"` | `200` | `0` / `0` / `0`. |
| `figshare` | `"dmtcs.345"`, `"maximal unfrozen"` | `200` | `5` unrelated fuzzy / `0`. |
| `datacite` | `"dmtcs.345"`, `"maximal unfrozen"` | `-1`/`200` | `timeout` (G2 `0`) / `0`. |
| `hal` | `"dmtcs.345"`, `"maximal unfrozen"` | `200` | `1` / `1` (both `hal-00959035v1`, self). |
| `GitHub` repos & issues | `"dmtcs.345"`, `"maximal unfrozen"` | `200` | `dmtcs.345`: `0` repos, `2` EOSC metadata issues (`cyfronet-fid/eosc-search-service#950,#1018`); `"maximal unfrozen"`: `0` repos, `9` issues (all 9 inspected — Goldbach, `lean-object-model`, `recipe-dev`, `zerorouter`, `commonfabric`, `fusion-qec`, `eosc-search-service`). |
| `arXiv API` | `au:Frei AND ti:"Complexity of stability"`, `all:"maximal unfrozen"` | `200` | `1` (`1910.00305v4`, scanned above) / `0`. |
| `search_web` | 4 queries (`Yi Cao` + `Culberson` + `Stewart` / thesis, `Frei–Hemaspaandra–Rothe` arXiv, `MAX(P)` + `NP-complete` + monotone/3-colorable, `maximal unfrozen` + `NP-complete`) | OK | Zero prior resolutions of §5 p. 151 found. |

## 4. Disclosed Residuals
1. **Paywalled *MFCS 2009*:** `Cao, Culberson & Stewart (2009)` (`10.1007/978-3-642-03816-7_18`) has no OA PDF or located thesis copy; abstract confirms DP-completeness focus rather than `NP`-completeness of `MAX(P)`.
2. **Rate limits / timeouts:** `OA filter=cites:` returned `HTTP 429` (stopped cleanly; G2 returned `1/1` and live `S2` returned `1/1`); `DataCite` timed out on `"dmtcs.345"` (G2 returned `0`).
3. **No bypass:** No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
