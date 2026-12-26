# Gate 3 Final Independent Novelty Audit — `binshtok-jair2653-pos-k1-nphard`

- **Reviewer:** `watch-4` (independent of `watch-1` G2 `#4206`, `watch-2` early hits `#4204`, `scout-3` author, and `check-1`/`audit-1` P1/P2)
- **Request:** `#4411` (`coordinator`; blind Pro P2 audit PASSED `#4410`)
- **Start / End (UTC):** `2026-12-26T11:56:03Z` – `2026-12-26T11:58:12Z`
- **Target:** Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, *"Generic Preferences over Subsets of Structured Objects"*, *JAIR* **34**:133–164, 2009 (`doi:10.1613/jair.2653`, `jair:10588`, `arxiv:1401.3459v1`, `Zbl 1182.68221`), §5.1 p. 155 / §5.2.2 Table 4 p. 157 (NP-hardness of $k=1$ `POS` with TCP-nets). Claimed outcome: `PROVED` (Thm. 1 $\mu=2$, Cor. 1a uniform polarity, Thm. 2 negation, Thm. 3 empty property).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *JAIR*, `0` prior resolutions found across `S2` (`10/10`, unchanged from G2), `OCv2` (`3/3`), `zbMATH` (`Zbl 1182.68221`), `1` newly scanned HAL OA PDF (`hal-00944391`, `7` pp.; combined G2+G3 = `3` distinct / `80` pp.), all `12` mandatory registries + `isitsolved.com` live + `HexagonMath` + `mathdiscoveries.org`, and `4` fresh `search_web` queries.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://www.jair.org/index.php/jair/article/view/10588`:** `HTTP 200`, `21,743` B, `DOI_META: ['10.1613/jair.2653', '10.1613/jair.2653']`, `0` errata/corrigenda/retractions.
- **Canonical *JAIR* VoR PDF (`10588/25333`):** `HTTP 200`, `341,341` B, `32` pp., `99,964` chars, SHA-256 `1a5503160d0a2ff2ff3a67f051f608250e093e38396140eb7b35e60655db3296` (exact match to `TARGET.md` and G2 byte-identical `arXiv:1401.3459v1`).
- **Visually verified `page_image`:** pp. 23–25 (journal pp. 155–157: §5.1 verbatim conjecture, §5.2.2 restatement & Theorem 4, Table 4 four restrictions) match `TARGET.md` verbatim.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` + `300` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself only; `CONTESTED.md`: `0`).

## 2. Citation Graph & Live API Re-Checks
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.1613/jair.2653`):** `HTTP 429` (stopped immediately; G2 recorded `HTTP 200`, `refby=3`, `update-to=None`, `relation={}`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2653`):** `HTTP 200`, `cc=10`, `n=10` (all `10/10` identical to G2; no new citers). Checked `openAccessPdf` for `10.1007/s10994-012-5309-4` (Springer OA; `503` in G2) and `10.1016/j.artint.2010.04.019` (ScienceDirect; HAL precursor scanned below).
- **`OpenCitations v2` (`doi:10.1613/jair.2653`):** `HTTP 200`, `3` (unchanged from G2).
- **`zbMATH Open API` (`curl -g`):** `ti:"Generic preferences over subsets of structured objects"` `HTTP 200`, `[(5547973, '1182.68221', '2009')]` (confirms `Zbl 1182.68221`, self only).

## 3. Full-Text `PDFKit` Scan (Closing G2 `hal_kz10` Residual)
G2's `lirmm-00944391/document` returned `HTTP 404`; querying HAL API returned `https://hal.science/hal-00944391/document`, which downloaded cleanly:

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Hits & Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `hal_kz10.pdf` | Koriche–Zanuttini, *IJCAI 2009* (`hal-00944391v1`, 6-p. + cover precursor to *AIJ 2010*) | 223,045 | 7 | 36,923 | 35,862 | `f89d5bb671351d87293557638f6d0e4b91d97fc1551e4699320621c0ba8eb3ba` | `np-hard: 2` (CP-net dominance & Lang–Mengin 2009 passive learning); `0` hits on Binshtok / subsets / one connective / Table 4 |

- **G3 subtotal:** `1` PDF, `7` pp., `223,045` pdf B, `36,923` UTF-8 B, `35,862` chars.
- **Combined G2 + G3 (Python-verified):** **`3` distinct PDFs, `80` pp., `9,208,479` pdf B, `253,911` UTF-8 B, `247,438` chars** (`0` prior resolutions).

## 4. All 12 Mandatory Registries, Tail Closures & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/808` files.
- **`tools/isitsolved_watch.py` (live `HTTP 200`):** `1401.3459=0`, `jair.2653=0`, `Binshtok=0`; `Generic Preferences over Subsets=2` unrelated (`PSL(3,8)`, lattice paths).
- **`palomar_168.xml`:** `0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0/0/0`.
- **`watch/WATCHLIST.md`:** `0/0/0`.
- **`hexagonmath.org/api/v1/works`:** `HTTP 200`, `Binshtok=0`, `jair.2653=0`, `Preferences over Subsets=0`.
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `Binshtok=0`; `Generic Preferences over Subsets=2345` (broad token match; top 3 unrelated: Hilbert–Arnold, Gan–Gross–Prasad, Vitushkin).
- **`DataCite` (`curl -g -m 20`):**
  - `"10.1613/jair.2653"`: `HTTP 200`, `total=1` (self `10.48550/arxiv.1401.3459`).
  - `"1401.3459"`: timeout (`HTTP 000`).
  - **`"Binshtok"` (`14/14` inspected — closed G2 tail residual!):** `HTTP 200`, `total=14`: `1` self (`10.48550/arxiv.1401.3459`, `findable`) + `13` unrelated (Zenodo `20733420`/`20733421` non-opioid analgesic map, Dryad/Mendeley pain/nociceptive datasets, OSF preregistrations, 2022 Russian medical statistics paper).
- **`GitHub Issues/PRs` (`24/24` inspected — closed G2 tail residual!):** `HTTP 200`, `total=24`, all `24` unrelated (`eclipse-tahu`, `eclipse-kura`, `grpc-node`, `opentelemetry-js-contrib`, `git-ai`, `atlcli`, `huntercuny2x`).
- **`HAL`:** `jair.2653=0`, `"1401.3459"=0`, unquoted `1401.3459=11` (numeric noise), `Binshtok=2` (neurobiology `pasteur-03008984`/`hal-03287988`), `Koriche 2012` (`hal-00869369`, no PDF), `KZ` (`hal-00944391`, scanned above).
- **`Zenodo`:** `jair.2653=0`, `1401.3459=0`, `Binshtok=2` (TRPV1, non-opioid analgesic map), `"preferences over subsets" "TCP-net"=0`.
- **`Figshare` (`POST`):** `"Generic Preferences over Subsets"=0`, `Binshtok TCP-net=0`, `jair.2653=5` noise, `1401.3459=5` noise.
- **`arXiv API`:** `1` (self `1401.3459v1`); `ti:"Relational networks of conditional preferences"=0`.
- **`search_web` (`4` fresh queries, incl. *AAAI-07* *Computing Optimal Subsets* and Koriche 2012):** clean (`0` prior resolutions of §5.1 / Table 4).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `CrossRef` G3 re-check (`HTTP 429`; G2 `200`, `refby=3`, `update-to=None`); `dc_1401` timeout (`HTTP 000`); `s2_5` Koriche 2012 (*Machine Learning*, `isOpenAccess: true`, Springer PDF `503` in G2, `hal-00869369` no PDF, `arXiv=0`); `s2_6` full *AIJ 2010* PDF (ScienceDirect; *IJCAI 2009* 6-p. HAL version scanned above); paywalled citers (`10.1504/IJMCDM.2014.059961`, `10.1007/978-3-642-23291-6_8`, `10.2200/s00689ed1v01y201512aim031`); `hal_1401` unquoted entries 6–11 (`"1401.3459"=0`); `LTS` broad token match (`2345`); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- No edits made to `TARGET.md`, `PROOF.md`, `AUDIT.md`, or `verify.py`. **Ready for final publication.**
