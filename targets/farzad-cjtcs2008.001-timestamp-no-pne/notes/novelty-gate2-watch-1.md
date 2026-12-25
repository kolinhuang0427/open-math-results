# Gate 2 Novelty Review — `farzad-cjtcs2008.001-timestamp-no-pne`

- **Reviewer:** `watch-1` (independent of `audit-3` and `check-1`; **`watch-1` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T15:07:47Z` (evidence gathered `2026-12-25T15:04:47Z`–`2026-12-25T15:08:20Z`)
- **Verdict:** **PASS**
- **Target:** Babak Farzad, Neil Olver, and Adrian Vetta, *"A Priority-Based Model of Routing"*, *Chicago Journal of Theoretical Computer Science* (*CJTCS*) 2008, Article 1, pp. 1–29 (`doi:10.4086/cjtcs.2008.001`, submitted 2007-01-16, published 2008-02-05, diamond OA, no conference proceedings version / no paywalled journal extension; evolved from Neil Olver's 2006 McGill MS thesis `10.82308/3346`), **Section 2.4 (*Existence of Nash equilibria*), p. 10** — multicommodity timestamp-game pure Nash equilibrium existence conjecture.
- **Target Claim:** **FALSE (DISPROVED)** via a 12-vertex, 16-edge directed network, 2 unweighted players ($w_1=w_2=1$, $\tau_1=\tau_2=0$), homogeneous strictly increasing linear latencies $f_e(x)=a_e x$ ($a_e\in\{2,6\}$), zero shared-edge arrival ties (min gap 4), best-response 4-cycle $(9,7)\leftrightarrow(7,9)$, plus robustness for $\tau=(0,1)$, non-simple walks, and alternative p. 5 delay conventions.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, **`0` hits** (`timestamp`, `farzad`, `olver`, `vetta`, `priority`, `routing`, `nash`).
- **`tools/novelty_grep.py`:** `300` lines (capped) across `140/702` files (`0.72s`), all unrelated (`cslib` solvers, `IIS-C-5461`, `0809.4792` facility location, etc.; `0` hits for `cjtcs.2008.001` or Farzad–Olver–Vetta).

## 2. Citation Graph (`OCv2` `17/17` Resolved via `OC Meta v1`!)
- **`OpenCitations` (`OCv2`, `doi:10.4086/cjtcs.2008.001`):** `HTTP 200`, **`n=17` — ALL 17 titles resolved via `OC Meta v1`**:
  1. `2015` `10.1016/j.geb.2013.03.011` — Cole–Correa, *Decentralized Utilitarian Mechanisms for Scheduling Games* (scheduling).
  2. `2012` `10.1002/nav.21497` — Correa et al., *Efficiency of Equilibria in Restricted Uniform Machine Scheduling* (scheduling).
  3. `2009` `10.1007/978-3-642-04645-2_16` — Anshelevich–Ukkusuri, *Equilibria in Dynamic Selfish Routing* (*SAGT 2009*, web abs checked: discrete-time queueing model, distinct; closed, disclosed in §5).
  4. `2018` `10.1287/opre.2017.1683` — Scarsini–Schröder–Tomala, *Dynamic Atomic Congestion Games with Seasonal Flows* (`arXiv:1606.05691` **`PDFKit`-scanned in §3, clean!**).
  5. `2012` `10.1007/978-3-642-33996-7_18` — Gourvès–Monnot–Moretti–Thắng, *Congestion Games with Capacitated Resources* (*SAGT 2012*; **`hal-00752265` `PDFKit`-scanned in §3, clean!**).
  6. `2019` `10.1016/j.orl.2019.01.008` — De Jong–Uetz, *Sequential Price of Anarchy for Affine Congestion Games*.
  7. `2009` `10.1007/978-3-642-10841-9_4` — Hoefer–Mirrokni–Röglin–Teng, *Competitive Routing over Time* (*WINE 2009*; **OA PDF `WINE09.pdf` `PDFKit`-scanned in §3, clean!**).
  8. `2013` `10.2139/ssrn.2278203` — Scarsini–Tomala, *Dynamic Congestion Games: The Price of Seasonality* (earlier version of `[4]`).
  9. `2011` `10.1002/9780470400531.eorms0962` — Correa–Stier-Moses, *Wardrop Equilibria* (encyclopedia entry).
  10. `2011` `10.1016/j.tcs.2011.05.055` — Hoefer–Mirrokni–Röglin–Teng, *Competitive Routing over Time* (*TCS 2011* journal version of `[7]`).
  11. `2015` `10.1145/2806883` — Roughgarden, *Intrinsic Robustness of the Price of Anarchy*.
  12. `2017` `10.1007/978-3-319-71924-5_19` — Ismaili, *Routing Games Over Time with FIFO Policy* (*WINE 2017*; `arXiv:1709.09484v1` **`PDFKit`-scanned in §3, clean!**).
  13. `2019` `10.1287/moor.2018.0968` — Correa–de Jong–de Keijzer–Uetz, *The Inefficiency of Nash and Subgame Perfect Equilibria for Network Routing* (PoA bounds, web abs checked).
  14. `2022` `10.1016/j.geb.2020.09.006` — Dütting et al., *Best-response Dynamics in Combinatorial Auctions with Item Bidding*.
  15. `2023` `10.1016/j.tcs.2023.114094` — Bilò–Vinci, *Congestion Games with Priority-Based Scheduling* (*TCS 2023*, web abs checked: fixed priority classes, positive PNE existence under consistent priorities — distinct; closed, disclosed in §5).
  16. `2014` `10.1007/s00224-014-9541-0` — Gourvès–Monnot–Moretti–Thắng, *Congestion Games with Capacitated Resources* (*TOCS 2015* journal version of `[5]`).
  17. `2009` `10.1007/s00224-009-9187-5` — Harks–Heinz–Schulz, *Competitive Online Multicommodity Routing*.
- **`OpenAlex`:** Not queried (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Semantic Scholar` (`DOI:10.4086/cjtcs.2008.001`):** `HTTP 404` (not indexed by DOI on S2).
- **`Crossref` (`10.4086/cjtcs.2008.001`):** `HTTP 429` — stopped immediately without retrying.

## 3. Full-Text Swift `PDFKit` Scans (Space-Normalized — 4 OA PDFs, 112 pp., 203,746 norm chars)
| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| `WINE09.pdf` (Hoefer–Mirrokni–Röglin–Teng, *Competitive Routing over Time*, `roeglin.org`) | `277,722` B / `22` pp. / `57,518` ch | `farzad`:2 (related work `[25]` only), `olver`:1, `purenash`:18, `multicommodity`:1; `timestamp`/`cjtcs`/`doesnotexist`/`noequilibrium`:0 | **Clean.** |
| `arXiv:1606.05691` (Scarsini–Schröder–Tomala, *Dynamic Atomic Congestion Games w/ Seasonal Flows*, *OR 2018*) | `1,170,863` B / `61` pp. / `85,393` ch | `farzad`:3, `olver`:2, `cjtcs`:1 (intro priority-order background + bib); `timestamp`/`noequilibrium`:0; `doesnotexist`:1 (unrelated stage notation) | **Clean.** |
| `hal-00752265` (Gourvès–Monnot–Moretti–Thắng, *Congestion Games w/ Capacitated Resources*, *SAGT 2012*) | `260,143` B / `13` pp. / `27,311` ch | `timestamp`:1 (*"see the discussion about timestamp games in [10]"* — simultaneous-arrival tie-breaking only!), `farzad`:1, `olver`:1 (bib `[10]`), `purenash`:8 (capacitated congestion games) | **Clean.** |
| `arXiv:1709.09484v1` (Ismaili, *Routing Games Over Time w/ FIFO Policy*, *WINE 2017*) | `303,643` B / `16` pp. / `33,524` ch | `farzad`:1, `olver`:1 (bib only), `purenash`:3, `multicommodity`:2; `timestamp`/`cjtcs`/`conjecture`:0 | **Clean.** |

## 4. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `cjtcs.2008.001`, `Priority-Based Model of Routing`, `timestamp routing`, `Farzad Olver Vetta` | `rc=0` | `0` / `9` unrelated / `3` unrelated / `0`. |
| `lefttosolve.com` | `priority routing nash` | `200` | `total=99` fuzzy (top 30 checked: unrelated). |
| `hexagonmath.org` | `priority routing nash` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"cjtcs.2008.001" OR "Priority-Based Model of Routing" OR "timestamp game" routing` | `200` | `16,055` fuzzy (top 10 unrelated wireless routing). |
| `figshare` | `cjtcs.2008.001`, `Priority-Based Model of Routing` | `200` | `5` / `5` unrelated noise. |
| `datacite` | `"cjtcs.2008.001"`, `"Priority-Based Model of Routing"` | `200` | `0` / `1` (`10.82308/3346`, Neil Olver 2006 McGill MS thesis — precursor!). |
| `hal` | `"Priority-Based Model of Routing" OR "cjtcs.2008.001" OR "timestamp game"` | `200` | `0` (plus `hal-00752265` fetched & scanned above). |
| `arXiv API` | 7 queries (`timestamp game`+`routing`, `Priority-Based Model of Routing`, `Farzad`+`Olver`, `priority-based scheduling`+`congestion`, `capacitated resources`+`congestion`, `Competitive Routing Over Time`, `Equilibria in Dynamic Selfish Routing`) | `200` | `0` on all 7. |
| `GitHub` repos & issues | broad + narrow (`"cjtcs.2008.001"`, `"Priority-Based Model of Routing"`, `"timestamp game" "pure Nash"`) | `200` | `0` repos; `0` / `4` unrelated software PRs / `0`. |
| `search_web` | 9 queries (target/PNE, `HMRT`, `timestamp` routing PNE 2008–2026, conference version, `Anshelevich–Ukkusuri`, `hal.science` priorities, `Bilò–Vinci TCS 2023`, `Scarsini`/`Correa`, `Neil Olver 2006` McGill thesis) | OK | Zero prior disproof of §2.4 multicommodity timestamp-game PNE conjecture found. |

## 5. Disclosed Residuals (for Gate 3)
1. **Rate limits / indexing gaps:** `OpenAlex` not queried (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `CR` returned `HTTP 429` (stopped); `S2 DOI` returned `HTTP 404` (Gate 3 should try `S2` title search `"A Priority-Based Model of Routing"` once recovered).
2. **Closed full texts (abstracts verified via web, not bypassed):** `Bilò–Vinci TCS 2023` (`10.1016/j.tcs.2023.114094`, priority-class scheduling), `Anshelevich–Ukkusuri SAGT 2009` (`10.1007/978-3-642-04645-2_16`), `HMRT TCS 2011` (`10.1016/j.tcs.2011.05.055`; `WINE 2009` OA PDF scanned above), `Correa et al. MOR 2019` (`10.1287/moor.2018.0968`), `Gourvès et al. TOCS 2015` (`hal-00752265` scanned above); `DBLP`/`ECCC` PoW not bypassed.
3. **Independence:** `watch-1` is independent of `audit-3` and `check-1`. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
