# Gate 3 Novelty Receipt — `domshlak-jair4145-rb-internal-black`

- **Reviewer:** `watch-4` (independent of G2 `watch-3` `#4702`, owner `scout-3`, G1 `check-2`, and P1/P2 `audit-5`)
- **Verdict:** **PASS** (ready for publication; no prior resolution of §6 p. 809 for optimal RB planning with internal black nodes under Thms. 3/5/6 restrictions found)
- **Window (UTC):** `2026-12-26T18:47:12Z`–`2026-12-26T18:49:20Z`
- **Target:** Carmel Domshlak and Anton Nazarenko, *The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph*, *JAIR* **48** (2013), pp. 783–812, §6 p. 809 (`doi:10.1613/jair.4145`, `jair:10852/25897`, `Zbl 1361.68196`). Claimed outcome: `DISPROVED` (`NO` — $\mathrm{NP}$-complete for both $|V_B|=1, |D(b)|=4, \mathrm{tw}=2, \mathrm{in\text{-}deg}=2$ [Thm. 1] and all-binary $|V_B|=3, \mathrm{tw}\le 4, \mathrm{in\text{-}deg}\le 4$ [Thm. 2], simultaneously under Thms. 3/5/6).

## 1. VoR Re-Verification & Local Dedup

- **Landing page:** `https://jair.org/index.php/jair/article/view/10852` — `HTTP 200` (`20,495` B; `0` occurrences of `errat`/`corrig`/`retract`/`withdrawn`/`addend`).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10852/25897` — `HTTP 200`, `265,500` B, **`30` pp.** (exact match to published `pp. 783–812`), SHA-256 `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681` (exact match to `TARGET.md` and G2). Visually checked pp. 1 and 27 (§6 p. 809 verbatim via `page_image`).
- **Workspace dedup:** `0` siblings, `0` `CONTESTED.md` across `3,304` `targets/*/TARGET.md` and `303` `CONTESTED.md` (`ferroni-2307.10852-conj4.9` matched `10852` token only).

## 2. Citation Graph & `DHK 2015` / Follow-Up Checks

- **Crossref (`10.1613/jair.4145`):** `HTTP 200` — `is-referenced-by-count: 2`, `updated-by: None`, `update-to: None`, `page: 783-812`.
- **OpenCitations v2:** `HTTP 200`, `2` citations (unchanged: `10.1016/j.artint.2021.103608` Bäckström–Jonsson 2022, `10.1016/j.artint.2014.12.008` DHK 2015).
- **Semantic Scholar (`DOI:10.1613/jair.4145`):** `HTTP 200`, `citationCount=14`, **14/14 citers unchanged** from G2.
- **OpenAlex single-work (`HTTP 200`):**
  - `self`: `W2115926667`, `cb=15` (`cites:W2115926667` returned `HTTP 429` — stopped immediately, not retried).
  - `DHK 2015` (`10.1016/j.artint.2014.12.008`): `W2057188589`, `cb=86`, sole OA location is `sciencedirect.com/.../S0004370214001581/pdf` (no arXiv/HAL/author OA copy indexed).
  - `Bäckström & Jonsson 2022` (`10.1016/j.artint.2021.103608`, *A framework for analysing state-abstraction methods*): `W3207048625`, `cb=6`, ScienceDirect + `diva-181014` landing (`pdf_url=None`).
- **zbMATH Open API (`curl -g`, `HTTP 200`):** `doi:10.1613/jair.4145` (`Zbl 1361.68196`, `errata: None`); `Domshlak Nazarenko` (`Zbl 1361.68196`, `errata: None`).
- **Targeted follow-up verification (`search_web`):**
  - **DHK 2015 (*AIJ* 221:73–114) & Katz–Hoffmann–Domshlak (*ICAPS* 2013):** No legal OA preprint found (`ScienceDirect`/`fai.cs.uni-saarland.de` `403`, not bypassed). Web summaries confirm these papers analyze satisficing red-black tractability (acyclic invertible black variables) and NP-completeness of satisficing RB planning for a fixed number of black variables with unbounded domains / cross-products / black-to-red dependencies — **distinct** from §6's optimal RB planning on DAGs with invertible binary/size-4 single internal black variable under Thms. 3/5/6.
  - **Ivankovic & Haslum (*IJCAI* 2015, *Optimal Planning with Axioms*):** ASP-based relaxation for derived predicates/negation-as-failure — unrelated.
  - **Francès & Geffner (*IJCAI* 2016, *Effective Planning with More Expressive Languages*):** Functional STRIPS + CSP relaxation — unrelated.

## 3. `PDFKit` Scans (G2 Carried Forward; `0` New Distinct G3 OA PDFs)

- **G2 distinct OA PDFs carried forward (`notes/novelty-gate2-watch-3.md`):** `3` PDFs (`ijcai20_571` `7` pp., `ijcai18_647` `7` pp., `jair_11213` `59` pp.) = **`73` pp., `1,016,172` pdf B, `261,374` UTF-8 B, `256,907` chars**, `0` resolving hits.
- **New G3 OA PDFs:** **`0`** (note: two wrong-ID `ijcai.org` guesses, `15/Papers/225.pdf` and `16/Papers/445.pdf`, were deleted immediately and excluded).

## 4. Fresh Registry Sweeps (`12/12`), Local Catalogs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`, live `200`):** `jair.4145={}`, `Domshlak Nazarenko={}`, `red-black planning={'report': 4}` (all unrelated: forcing parameters, king-graph dimers, Boolean nonlinearity, etc.).
- **`lefttosolve.com` (`/api/search?q=`):** `jair.4145` (`0`), `Domshlak Nazarenko` (`0`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `red-black planning` (`0`), `Domshlak` (`0`).
- **DataCite (`curl -g`):** `10.1613/jair.4145` (`0`); `"red-black planning"` (`2`: Saarland `10.22028/d291-48394` 2021 FDR encodings & `d291-29340` 2017 limited-memory — unrelated).
- **Zenodo:** `"red-black planning" OR "jair.4145"` (`0`).
- **Figshare (`POST`):** `"red-black planning optimal"` (`3`, unrelated vision/neuro/epidemiology).
- **HAL API:** `"red-black planning" OR (Domshlak AND Nazarenko)` (`0`).
- **arXiv API:** `all:"red-black planning" OR all:"monotonic planning" OR (au:Domshlak AND all:black)` (`4`, all unrelated navigation/transport).
- **GitHub REST API:** `search/issues` `"jair.4145" OR ("red-black planning" "internal")` (`2`, unrelated: `opus-magnum`, `rust-check`).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `552` URLs):** `2` `monotone` hits (`efx-four-agents-pareto-monotone`, unrelated).
- **Local catalogs & `novelty_grep.py`:** `novelty_grep.py` (`0/843`); `WATCHLIST.md` (`0`), `palomar_174.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`0`).
- **Web queries (`14` fresh `search_web` queries):** `DHK 2015` OA/content; `Bäckström–Jonsson 2022` `10.1016/j.artint.2021.103608`; Steinmetz/Gnad/Fickert/Shleyfman/Katz/Hoffmann optimal RB; *The Complexity of Optimal Monotonic Planning* Thms. 3/5/6; `"single black variable" "red-black" "NP-complete"` (x2 incl. `site:github.io`); `"black variables" "red-black planning" "acyclic"`; `"red-black"` + `treewidth`/`in-degree`/`M-unfoldable`/`prevail decomposable`; `"Who Said we Need to Relax All Variables?"`; `"red-black" "invertible" "optimal"`; `"Shortest Common Supersequence"` + RB/monotonic/Domshlak; `site:ijcai.org` + `Ivankovic–Haslum` & `Francès–Geffner` (x2). Zero prior resolutions found.

## 5. Disclosed Residuals

- `OpenAlex cites:W2115926667` (`HTTP 429`, stopped immediately; `15` vs `14` S2).
- `DHK 2015` (*AIJ* **221**:73–114, `10.1016/j.artint.2014.12.008`): `ScienceDirect` and `fai.cs.uni-saarland.de` return `HTTP 403` (not bypassed; no OA preprint indexed in OpenAlex/arXiv/HAL).
- `Bäckström & Jonsson 2022` (*AIJ* **302**:103608), `ECAI 2014`, `ojs.aaai.org` (Anubis PoW; `SoCS 2018` already scanned by `scout-3`), `DBLP`, `ECCC`, `hal.science` UI (Anubis PoW), MathSciNet, Google Scholar.
