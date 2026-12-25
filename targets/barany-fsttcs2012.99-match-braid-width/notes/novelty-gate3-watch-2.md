# Gate 3 Novelty Audit — `barany-fsttcs2012.99-match-braid-width` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior proofs or refutations of match width vs. braid width equivalence found; all 4/4 `OA` citers — 346 pp. total, closing all Gate 2 HAL/thesis residuals — and `S2` `2/2` closed cleanly)
- **Reviewer:** `watch-2` (independent of author `scout-2` and Gate 2 reviewer `watch-3`; `watch-3` excluded)
- **Timestamp (UTC):** `2026-12-25T10:58:30Z` – `2026-12-25T11:01:23Z`
- **Target:** `targets/barany-fsttcs2012.99-match-braid-width/` (*FSTTCS 2012*, *LIPIcs* **18**:99–111, `doi:10.4230/LIPIcs.FSTTCS.2012.99`, `CC-BY-NC-ND 3.0`, §8 p. 110 & §6 p. 109)
- **Audit verdict received:** `PASS` (Pass-2, `audit-3`, `#2284`)
- **Claimed settlement:** **`FALSE`** — explicit match-word family $\{W_d(m)\}$ (relabelling-closed, data classes of size `2`) with `braid_width <= 14` and unbounded `match_width`, refuting equivalence on match words and general data words.

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-3.md`).
- `tools/novelty_grep.py "match width" "braid width" "FSTTCS.2012.99" "barany" "W2263308078"`: **`0 lines across 0/682 files`**.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — **`0` hits** (`barany`, `bojanczyk`, `figueira`, `parys`, `braid`, `match-width`, `match_width`, `xpath`, `data-word`).

## 2. Citation Graph Closure (`OA` 4/4 + `S2` 2/2 + `OCv2` 0)
- **`OpenAlex` (`W2263308078`, `doi:10.4230/LIPIcs.FSTTCS.2012.99`):** `HTTP 200`, `cited_by_count=4`, `4/4` returned.
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.FSTTCS.2012.99`):** **`HTTP 200`, `2/2` returned** (closes G2 residual #1 completely) — strict subset of `OA 4/4` (`PODS 2013` `10.1145/2463664.2463675`, `SIGLOG News 2018` `10.1145/3212019.3212021`).
- **`OpenCitations v2`:** `HTTP 200`, `0`.
- **`Crossref`:** `HTTP 404` (standard for *LIPIcs* DOIs).

### Full-Text `PDFKit` Scans (4/4 `OA` Citers = 346 pp., Closing G2 Residuals #2 & #3)
All 4 PDFs downloaded cleanly (`HTTP 200`, real PDFs, zero bot checks bypassed) and scanned via Swift `PDFKit`:
1. **`figueira_pods13`** (`W1978299898`, `10.1145/2463664.2463675`, `https://hal.science/hal-01795148/document`, `2,735,662 B`, **31 pp.**): cites `[1]` in References (p. 12) only; `0` mentions of `braid width` or `match width`.
2. **`kara_thesis_2016`** (`W2540435872`, `10.17877/de290r-17260`, Ahmet Kara 2016 TU Dortmund PhD thesis, *Logics on data words: Expressivity, satisfiability, model checking*, `https://eldorado.tu-dortmund.de/bitstreams/3a17c7db-f497-4332-9d2a-e01f5d48b358/download`, `2,188,194 B`, **246 pp.**): single passing mention on p. 220 (*"bounded guidance width [42], bounded braid width [32] and bounded match width [32] on classes of data trees have formed the basis for new expressivity and decidability results"*) + ref `[32]` p. 227; no conjecture resolution.
3. **`figueira_siglog18`** (`W2793661573`, `10.1145/3212019.3212021`, *ACM SIGLOG News* 5(2):4–16 (2018), `https://hal.science/hal-01670363v2/file/survey.pdf`, `658,782 B`, **16 pp.**): single passing citation `[Bár+12]` on p. 7 (*"restrict the classes of documents on which we evaluate the query [Bár+12; BB07]"*) + ref p. 13; `0` mentions of `braid width` or `match width`.
4. **`figueira_lmcs18`** (`W2885804530`, *On XPath with Reflexive-Transitive Axes and Data Tests*, `https://hal.science/hal-01832177/document`, `4,405,360 B`, **53 pp.**): 2 passing citations on p. 3 + ref p. 50; `0` mentions of `braid width` or `match width`.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"braid width"`, `"match width"`, `"FSTTCS.2012.99"`, `"Figueira"`, `"XPath"`, `"Bárány"`, `"Parys"` | `0` relevant (`2` Hurwitz / `43+2` unrelated / `0` / `0` / `0` / `1` Bárány–Füredi / parity games) |
| `lefttosolve.com/api/search` | `"braid width"` (`113`), `"match width"` (`6`), `"FSTTCS.2012.99"` (`11`), `"xpath"` (`426`), `"data words"` (`41`) | `0` relevant (top hits inspected unrelated) |
| `hexagonmath.org/api/v1/works` | `"braid width"`, `"match width"`, `"FSTTCS.2012.99"` | `0` / `0` / `0` |
| `Zenodo` | `"braid width" "match width"` (`1`), `"FSTTCS.2012.99"` (`0`) | `1` quaternion ML noise / `0` |
| `Figshare` | `"braid width" "match width"` (`0`), `"FSTTCS.2012.99"` (`10`) | `0` / unrelated remote sensing/bio datasets |
| `DataCite` | `10.4230/LIPIcs.FSTTCS.2012.99` (`2`), `"braid width" "match width"` (`1`) | Volume + paper itself / paper itself |
| `HAL` | `"braid width" "match width"` (`1`), `"FSTTCS.2012.99"` (`0`) | `hal-01799733` (paper itself) / `0` |
| `GitHub` (`repos` + `issues`) | `"braid width" "match width"`, `"FSTTCS.2012.99"` | Repos `0` / `0`; Issues `13` (all 13 inspected: `catgraph`, `tangle`, `viz-lang`, `braid`, `vf4-recomp`, `bound-by-glory`, `semagram`, `terminal-bench-science`, `graft`, `morph-kem`, `TauCetiReviewSite` — unrelated) / `0` |
| `arXiv API` | `all:"braid width" AND all:"match width"`, `au:Parys AND all:"data words"`, `au:Figueira AND all:"data words" AND all:xpath` | `0` / `1` (`1210.2460v1` HOPS) / `1` (`1202.3957v2` alt. register automata) |
| `search_web` | 4 targeted queries (Figueira *SIGLOG News* 2018 PDF, *PODS 2013*/journal ext. PDF, Kara `de290r-17260` / `eldorado`, `site:labri.fr`) | Recovered direct OA PDFs above; `0` prior resolutions |

## 4. Disclosed Residuals
1. `OpenAlex` keyword search (`"braid width" "match width"`) returned `HTTP 429` (`Retry-After=14`, stopped immediately without retry); work+cites endpoint (`W2263308078`) returned `4/4` cleanly.
2. `Crossref` returned `HTTP 404` on `10.4230/LIPIcs.FSTTCS.2012.99` (expected for *LIPIcs*).
3. `isitsolved.com` CLI displays top `20` of `43` reports on the broad `"match width"` query (`0` hits on `"FSTTCS.2012.99"`, `"Figueira"`, `"XPath"`).
4. `DBLP` / `ECCC` skipped (Anubis PoW).
5. `TARGET.md` explicitly scopes out §7 `word(t, ~)` bounded-depth data trees, optimality of `14`, and §8 XPath undecidability on unbounded match-width classes.

*(Target files untouched; `/tmp/barany_g3` deleted after verification.)*
