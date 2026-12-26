# Gate 3 Final Independent Novelty Audit — `jurca-jair2621-partial-sym-collusion`

- **Reviewer:** `watch-4` (independent of `watch-1` Gate 2 `#4350`, `scout-3` author, and `check-2`/Pro P2 auditors)
- **Request:** `#4405` (`coordinator`; blind Pro P2 audit PASSED `#4404`)
- **Start / End (UTC):** `2026-12-26T11:54:22Z` – `2026-12-26T11:56:15Z`
- **Target:** Radu Jurca and Boi Faltings, *"Mechanisms for Making Crowds Truthful"*, *JAIR* **34**:209–253, 2009 (`doi:10.1613/jair.2621`, `jair:10590`, `arXiv:1401.3451v1`), §4.3.1 pp. 229–230 & §7/Table 3 p. 245 (partial symmetric collusion Unique-NE conjecture). Claimed outcome: `DISPROVED` ($N=3, N_{\mathrm{col}}=2$, every non-degenerate symmetric prior, Farkas certificates).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *JAIR*, `0` prior resolutions or $N=3, N_{\mathrm{col}}=2$ symmetric counterexamples found across `S2` (`cc=139`, matching G2 `139/139`), `OCv2` (`56`, matching G2 `56`), `3` additional full-text `PDFKit`-scanned OA arXiv PDFs (`53` pp.; combined G2+G3 = `13` distinct / `372` pp.), all `12` mandatory registries + `isitsolved.com` live + `HexagonMath`, and `2` fresh `search_web` queries.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://www.jair.org/index.php/jair/article/view/10590`:** `HTTP 200`, `21,763` B, `0` errata/corrigenda/retractions.
- **Canonical *JAIR* VoR PDF (`10590/25337`):** `HTTP 200`, `362,306` B, `45` pp., SHA-256 `91b0624ac3c7145fc77621ec6564c4df16ecf584f895e1521e7f31baa3224da5` (exact match to `TARGET.md` and G2 byte-identical `arXiv:1401.3451v1`).
- **Visually verified rendered pages:** `p22.png` (§4.3.1, journal p. 230) and `p37.png` (Table 3 / §7, journal p. 245) match the verbatim conjecture and statements in `TARGET.md`.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` + `300` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself; `burgisser-2001-l-conjecture` matched only on `faltings`; `CONTESTED.md`: `0`).

## 2. Citation Graph & Live API Re-Checks
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.1613/jair.2621`):** `HTTP 429` (stopped immediately; G2 recorded `HTTP 200`, `refby=40`, `update-to=None`, `relation={}`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2621`):** `HTTP 200`, `citationCount=139` (unchanged from G2 `139/139`; no new citers since G2).
- **`OpenCitations v2` (`doi:10.1613/jair.2621`):** `HTTP 200`, `56` (unchanged from G2 `56`; all `9` `OCv2_minus_S2` DOIs resolved in G2).
- **`zbMATH Open API` (`curl -g`):** `ti:"Mechanisms for making crowds truthful"` returned `HTTP 502` (G2 recorded `HTTP 200`, `1` hit self).

## 3. Additional Full-Text `PDFKit` Scans (Closing G2 Abstract-Only Residual)
G2 checked only abstracts of `1306.0428v1`, `2503.07558v1`, and `2506.06991v2`. Gate 3 downloaded and full-text `PDFKit`-scanned all `3`:

| File | pdf B | pp. | UTF-8 B | chars | SHA-256 | Hits & Result |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `1306.0428v1.pdf` | 76,914 | 2 | 11,186 | 10,963 | `e33f03f36cee3f9117708ba3183fdd95fe9f4bfcb436382ebbb3192b55696bab` | `0` keyword hits (unrelated) |
| `2503.07558v1.pdf` | 572,149 | 19 | 65,168 | 61,178 | `d174b76a13c04ec902cf2ec91fb1ee74802586f72fc187df4ff2693d1e507cef` | `faltings: 9` (cites 2014/2017/2021/2024 Faltings papers, not *JAIR* 2009); `infeasible: 1` (p. 10, special signal `∅` infeasible for source to report) |
| `2506.06991v2.pdf` | 4,978,786 | 32 | 98,973 | 97,291 | `7d7d40fa5e9e0b2d9506c3d62419cc07232c4c846d57bc910f78c98896237d0a` | `infeasible: 1` (p. 24, exponential signal-space growth) |

- **G3 subtotal (Python-verified):** `3` distinct PDFs, `53` pp., `5,627,849` pdf B, `175,327` UTF-8 B, `169,432` chars.
- **Combined G2 + G3 (Python-verified):** **`13` distinct PDFs, `372` pp., `13,602,581` pdf B, `1,112,965` UTF-8 B, `1,057,856` chars** (`0` prior resolutions of §4.3.1 / Table 3).

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/808` files.
- **`tools/isitsolved_watch.py` (live `HTTP 200`):** `jair.2621=0`, `Jurca=0`, `Making Crowds Truthful=0`; `Faltings` unrelated (Faltings height / Mordell / etc.).
- **`palomar_168.xml`:** `jurca=0`, `jair.2621=0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `jurca=0`, `jair.2621=0`.
- **`watch/WATCHLIST.md`:** `jurca=0`, `jair-2621=0`, `jair2621=0`.
- **`hexagonmath.org/api/v1/works`:** `HTTP 200`, `Jurca=0`, `jair.2621=0`, `Making Crowds Truthful=0`.
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `Jurca=0`; `Making Crowds Truthful=336` (broad token query; `"problems"` key empty in paginated check — disclosed residual below).
- **`DataCite` (`curl -g -m 20`):** `"1401.3451"` `HTTP 200`, `total=0`; `"10.1613/jair.2621"` and `"Jurca" AND "Faltings" AND "collusion"` timed out (`HTTP 000`).
- **`HAL` (`api.archives-ouvertes.fr`):** `authLastName_s:Jurca "crowds truthful"` `HTTP 200`, `0`; `jair.2621` `HTTP 200`, `1` (unrelated: Ching et al., *ENIGMA Bipolar Disorder Working Group*).
- **`Zenodo`:** `HTTP 200`, `"jair.2621"=0`, `"1401.3451"=0`, `"partial symmetric collusion"=0`.
- **`Figshare` (`POST`):** `HTTP 200`, `"Making Crowds Truthful"=0`; `jair.2621=5` (`JAIR Tool Kit`, Lenborough Hoard, HSI, colloidal, *Dolichos peglerae* — noise); `1401.3451=5` (plyometric, Lenborough Hoard, ISUD — noise).
- **`arXiv API`:** `all:"Making Crowds Truthful" OR all:"1401.3451"` `HTTP 200`, `1` (self).
- **`GitHub Issues/PRs`:** `HTTP 200`, `1` (`microprediction/mechanisms/pull/4`, bibliography `.bib` generator).
- **`search_web` (`2` fresh queries):** clean (`0` errata, corrigenda, or counterexamples).

## 5. Disclosed Residuals & Publication Notes
- `OpenAlex` (daily IP `HTTP 429`); `CrossRef` (`HTTP 429` on G3 re-check; G2 `200`, `refby=40`, `update-to=None`); `zbMATH` (`HTTP 502` on G3; G2 `200`, `1` self); `DataCite` timeouts (`dc_2621`, `dc_jfc` `HTTP 000`; `dc_3451=0`); `LTS` `"Making Crowds Truthful"` (`336` broad token hits, items key differed from `"problems"`); G2 residuals carried forward (`ZN ["Jurca" "Faltings"]` entries 6–173, paywalled citers incl. `ssrn.2636376` / `ssrn.5064112` / *EC 2007* full text, `DBLP` Anubis PoW, `ECCC` maintenance, `hal.science` web UI Anubis PoW, MathSciNet, Google Scholar).
- `TARGET.md` `## Scope and Non-Claims` already discloses the $N=3$ vs. Prop. 4.1 $N\ge 4$ full-coalition distinction and the OR-Pareto witness. No edits made to `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, or `verify.py`.
- **Ready for final publication.**
