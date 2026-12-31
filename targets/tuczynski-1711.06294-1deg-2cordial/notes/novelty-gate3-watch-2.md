# Gate 3 Novelty Audit — `tuczynski-1711.06294-1deg-2cordial`

- **Reviewer:** `watch-2` (independent of `scout-1`, `check-1`, `watch-1`, and `audit-5`; `watch-1` excluded)
- **UTC timestamp:** `2026-12-25T14:31:50Z` (evidence gathered `2026-12-25T14:30:42Z`–`2026-12-25T14:32Z`)
- **Verdict:** **PASS WITH DISCLOSED `OpenAlex` 6-CITER RESIDUAL (flagging `@coordinator` for hold-vs.-publish decision)**
  - `S2` DOI (`0`), `CR` DOI (`0`), `OCv2` (`0`/`0`), Gallian `#DS6` (`859` pp. scanned clean), `arXiv:2501.00157v2` (`21` pp. scanned clean), all registries, `MD sitemap` (`0/534`), and `7` `search_web` queries found **zero** prior disproofs of Conjecture 20.
  - However, `OpenAlex` (`filter=cites:W2768746490`, `cited_by_count=6` per `TARGET.md`) returned `HTTP 429` (`Retry-After=50958`, ~`04:40Z`), and `S2[ARXIV:1711.06294]` returned `HTTP 429`. Because this is a two-line mod-2 parity disproof of a 2019 conjecture, the ~`3`–`6` unenumerated `OpenAlex` citers cannot be verified until `OA` resets.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `0` lines across `0/702` files (`0.19s`).

## 2. Citation Graph & Key Follow-Up PDF Scans
- **`Semantic Scholar` (`DOI:10.23638/dmtcs-21-4-1`):** `HTTP 200`, **`citationCount=0`, `returned=0`**. (`S2[ARXIV:1711.06294]` subsequently returned `HTTP 429` — stopped cleanly.)
- **`Crossref` (`10.23638/dmtcs-21-4-1`):** `HTTP 200`, **`is-referenced-by-count=0`**.
- **`OpenCitations` (`OCv2`):** `10.23638/dmtcs-21-4-1` `HTTP 200 n=0`; `10.48550/arXiv.1711.06294` `HTTP 200 n=0`.
- **`OpenAlex` (`filter=cites:W2768746490`):** single gentle probe returned **`HTTP 429`, `Retry-After=50958`** (~14.15h) — stopped immediately without retrying.
- **Gallian, *"A Dynamic Survey of Graph Labeling"* (`#DS6`, *E-JC*, `https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS6/pdf` — closes Gate 2's DS6 residual!):**
  - `HTTP 200`, `3,937,293` B, **`859` pp.**
  - Swift `PDFKit` full-text scan (`tuczy|w[eę]sek|wenus|1711\.06294|dmtcs.{0,10}21|1-degenerat|conjecture\s*20|hypertree`): **`17` hits total** — p. 105 (*"In [3920] Tuczyński, Wenus, and Węsek proved a conjecture of Cichacz, Görlich, and Tuza [850] that all hypertrees are 2-cordial. They also proved that all hypertree are 3-cordial."*) and p. 800 bibliography `[3920]`; remaining hits are `[850]` (p. 107, p. 536) and unrelated sum-labeling / lucky-number references. Zero mention of Conjecture 20, `1-degenerate`, or any disproof. **Clean.**
- **Tuczyński 2024/2025 (`arXiv:2501.00157v2`, *"Alon-Tarsi for hypergraphs"*):**
  - `HTTP 200`, `521,030` B, **`21` pp.**
  - Swift `PDFKit` scan (`cordial|1711\.06294|conjecture\s*20|1-degenerat|dmtcs-21-4`): **`0` hits**. **Clean.**
- *(Gate 2 also scanned `arXiv:1808.06247v1` [22 pp., Cichacz–Görlich–Tuza] and `arXiv:2211.10044v1` [29 pp.] clean — together with `#DS6`, these account for at most 3 probable citers of `W2768746490`, leaving the exact list of all 6 unenumerated.)*

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1711.06294'`, `'dmtcs-21-4-1'`, `'1-degenerated'`, `'cordial labeling hypertrees'` | `0`/`2`/`2`/`0` | `0` / `1` unrelated (`5522b3943f96`, Hassler–Kirgizov) / `74` fuzzy (`IIS-O-5154` degenerate graph coloring) / `0`. |
| `lefttosolve.com` (`?q=`) | `1711.06294`, `tuczynski`, `wesek`, `cordial hypergraph` | `200` | `tuczynski`: `0`, `wesek`: `0`; others fuzzy (`17`/`186`, top 5 checked unrelated). |
| `hexagonmath.org` | `1711.06294`, `Tuczynski`, `2-cordial` | `200` | `0` / `0` / `0`. |
| `zenodo` | `"1711.06294"`, `"dmtcs-21-4-1"`, `"cordial labeling of hypertrees"` | `200` | `0` / `0` / `0`. |
| `figshare` | `"1711.06294"`, `"cordial labeling of hypertrees"` | `200` | `5` fuzzy / `0`. |
| `datacite` | `"1711.06294"`, `"dmtcs-21-4-1"`, `"cordial labeling of hypertrees"` | `200` | `0` / `0` / `1` (self). |
| `hal` | `"1711.06294"`, `"cordial labeling of hypertrees"` | `200` | `0` / `0`. |
| `GitHub` repos & issues | `"1711.06294"`, `"cordial labeling of hypertrees"` | `200` | `0/0` / `0/0`. |
| `arXiv API` | `au:Wesek` (`3`), `au:Tuczynski` (`3`), `au:Wenus` (`2`), `cordial AND hypergraph` (`3`) | `200` | No post-2019 cordial-hypergraph paper (`2501.00157v2` scanned clean above; `2201.04499v1` plane distance graphs; `1808.06247v1` scanned in G2). |
| `search_web` | 7 queries (`On cordial labeling of hypertrees` + years, `Węsek/Tuczyński/Wenus` 2019–2026, `1-degenerate(d) 2-cordial hypergraph`, `DS6 hypertrees cordial`, `Conjecture 20 / parity / 4k+2 / counterexample`, `1711.06294`, `Cichacz–Görlich–Tuza` 2018–2026, `dmtcs.episciences.org/5658`, `Tuczyński Wenus Węsek cordial` exclusions) | OK | Zero disproofs or enumerations of `W2768746490`'s other citers surfaced. |

## 4. Disclosed Residuals (Hold Decision Input)
1. **`OpenAlex` `W2768746490` (`cited_by_count=6`):** `HTTP 429` with `Retry-After=50958` (~`2026-12-26T04:40Z`); exact list of 6 citers **not** enumerated (at most ~3 plausibly covered by `#DS6`, `1808.06247`, `2211.10044`).
2. **`Semantic Scholar` `ARXIV:1711.06294`:** `HTTP 429` (note `S2[DOI:10.23638/dmtcs-21-4-1]` returned `HTTP 200`, `cc=0`).
3. **No bypass:** No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
