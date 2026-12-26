# Gate 2 Novelty Audit — `santhanam-jair3339-interval-order-weak` (`watch-2`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 15+ years, 2010–2026; **zero prior disproof, erratum, or IFF characterization of Santhanam–Basu–Honavar 2011 Conjecture 1 p. 235 found**).
- **Auditor:** `watch-2` (independent of `scout-3` [owner/author] and `check-1` [G1 `#4182`]; **`watch-2` is excluded from Gate 3 on this target**).
- **Request:** `#4183` (`coordinator`)
- **UTC window:** `2026-12-26T09:53:00Z` – `2026-12-26T09:57:36Z`
- **Target:** `targets/santhanam-jair3339-interval-order-weak/` (`status: candidate`, `outcome: disproved`, `owner: scout-3`; NOT edited by `watch-2`).

---

## 1. VoR Verification, Errata, License & Sibling Check

- **DOI / JAIR / arXiv mirror:**
  - `https://doi.org/10.1613/jair.3339` returned `HTTP 404` today (legacy JAIR DOI resolver issue; `jair.org` itself indexes the paper under *JAIR* **42**, pp. 211–274, Oct 2011, confirmed via `search_web` + `zbMATH` `Zbl 1234.68454`).
  - `arXiv:1401.3899` abs (`HTTP 200`, `44,564` B): `Journal reference: Journal Of Artificial Intelligence Research, Volume 42, pages 211-274, 2011`, `Comments: []`, `errat=[]`.
  - VoR PDF mirror (`https://arxiv.org/pdf/1401.3899v1`, `HTTP 200`, `8,778,115` B, `64` pp.): SHA-256 **`8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf`** — exact match to `TARGET.md`. `PDFKit` extract: `167,129` UTF-8 B, `162,102` chars.
- **Visual inspection (`page_image`, PDF p. 25 = printed p. 235):**
  - Confirmed **Conjecture 1** verbatim (*"If $\{\succ_i\}$ are total orders and $\triangleright$ is an arbitrary interval order, then $\succ_d$ is a weak order."*), Remark, and Table 5 (`io | to | wo | Conjecture 1`). Zero later journal extension found.
- **Siblings & `CONTESTED.md` (`3,241` dirs in `targets/`):**
  - **`0` siblings, `0` relevant `CONTESTED.md` hits** (other `santhanam` hits are Rahul Santhanam complexity papers; `pak-2023-le-interval-orders` and `ferrers` hits are unrelated combinatorics).

---

## 2. Citation Graphs, Book / Thesis Follow-Ups & `zbMATH Open API`

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar` (`ARXIV:1401.3899`):** **`HTTP 429` → stopped immediately** (did not query `DOI:10.1613/jair.3339`).
- **`OpenCitations v2` + Meta:**
  - `10.1613/jair.3339`: `HTTP 200`, `0` citers / `0` meta (sparsely indexed in OCv2).
  - `10.2200/s00682ed1v01y201511aim033` (original Morgan & Claypool DOI): `HTTP 200`, `0 / 0`.
  - **`10.1007/978-3-031-01573-1`** (actual Springer reissue DOI of Santhanam–Basu–Honavar 2016, *Representing and Reasoning with Qualitative Preferences: Tools and Applications*): `HTTP 200`, **`5/5` citers resolved via `Crossref`**: Halder–Althoff 2025 (`iv64158.2025.11097384`), Alfano–Greco–Parisi 2025 (`j.artint.2025.104437`, argumentation), Machado et al. 2023 (`978-3-031-45368-7_9`), Kulkarni–Fu 2023 (`acc55779.2023.10156127`), Rahmani–Kulkarni–Fu 2023 (`icra48891.2023.10160678`) — all unrelated applications.
  - **All `8` chapter titles of `10.1007/978-3-031-01573-1_1..8` verified via `Crossref` (`HTTP 200`; `_9`=`404`):** Ch. 1–2 Qualitative Preferences / Languages, Ch. 3–5 Model Checking / CTL / Dominance Testing / Equivalence, Ch. 6 Ordering Alternatives, Ch. 7 CRISNER, Ch. 8 Postscript — the book develops the model-checking/CRISNER line (not the compositional-systems `JAIR 2011` line).
  - *(Note: `10.1007/978-3-031-01577-9` was initially checked in error — Crossref confirmed it is Faltings & Radanovic 2017, *Game Theory for Data Science*.)*
- **`Crossref`:** `10.1613/jair.3339` returned `HTTP 404`; bibliographic queries returned `10.31274/etd-180810-1245` (Iowa State PhD dissertation!), `10.1007/978-3-031-01573-1` (2016 book), and `10.1609/aaai.v24i1.7599` (*Dominance Testing via Model Checking*, AAAI 2010).
- **`zbMATH Open API`:** `ti:"Representing and Reasoning with Qualitative Preferences for Compositional Systems"` → `HTTP 200`, **`Zbl 1234.68454`** (2011, self); `au:Santhanam au:Honavar` timed out; `"qualitative preferences" "interval order" "weak order"` → `HTTP 404` (0 results).
- **Iowa State PhD Dissertation (`10.31274/etd-180810-1245`):** Resolved via official DSpace 7 REST API (`dr.lib.iastate.edu/server/api/core/items/192b0756-2d9c-459f-be18-8e0091b0dedb/bundles`, `HTTP 200`) → downloaded `Santhanam_iastate_0097E_11623.pdf` (**`202` pp.**, `3,255,529` B) and full-text `PDFKit`-scanned below: confirms the **exact same `Conjecture 1` (`"an weak order"`) and `Theorem 10`** (JAIR Thm. 3) were open in 2010!

---

## 3. Mandatory Registries (`12/12`) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `jair\.3339\|1401\.3899\|Santhanam\|interval order.*weak order\|negative transitivity.*preference` | Only Rahul Santhanam complexity/ECCC hits; `0` relevant hits |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.3339`, `1401.3899`, `Santhanam`, `interval order weak order`, `negative transitivity` | Live `HTTP 200`: `0` relevant hits (generic `negative transitivity` noise) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_166.xml`, `200` items) | target keywords (`xml.etree.ElementTree`) | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target keywords | `0` relevant hits (`binary-overlap-insertions`, `boolean-matrix-nim-staircases`, `fixed-column-hooks` substring noise) |
| 5 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | target keywords | `HTTP 200`: `0` relevant hits (`even-interior-causal-intervals`, `interval-flow-rounding-gap`) |
| 6 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"jair.3339"`, `"1401.3899"`, `Santhanam "qualitative preferences"`, `"interval order" "weak order" preference` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 7 | `Zenodo` (`zenodo.org/api/records`) | `"1401.3899"`, `"jair.3339"`, `Santhanam "interval order"` | `HTTP 200`: `0 / 0 / 236` (OR-noise; top 5 unrelated) |
| 8 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.3339`, `1401.3899`, `Santhanam qualitative preferences`, `interval order weak order preference` | `HTTP 200`: `4 / 10 / 0 / 4` (unrelated numeric/bio noise) |
| 9 | `DataCite` (`api.datacite.org/dois`) | `"10.1613/jair.3339"`, `"1401.3899"`, `Santhanam "interval order"`, `Santhanam "weak order"`, `"qualitative preferences" "interval order"` | **`5× timeout`** (disclosed residual for G3; scout-3 earlier got `1` record = self `10.48550/arxiv.1401.3899`) |
| 10 | `HexagonMath` (`hexagonmath.org/api/v1/works?q=...`) | `jair.3339`, `1401.3899`, `Santhanam`, `interval order weak order`, `qualitative preferences` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 11 | `LeftToSolve` (`lefttosolve.com/api/search?q=...`) | `jair.3339`, `1401.3899`, `Santhanam`, `interval order weak order` | `HTTP 200`: `0 / 0 / 4` (Rahul Santhanam) `/ 16` (top 5 unrelated) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"jair.3339"`, `"1401.3899"`, `Santhanam "interval order"`, `Santhanam "weak order"` | `HTTP 200`: `0 / 0 / 4 / 2` (all Rahul Santhanam / `atlas-lean` / `cslib-frontier` unrelated) |
| 13 | `arXiv API` (`export.arxiv.org/api/query`) | `au:"Ganesh Ram Santhanam"`, `all:"Santhanam" AND all:"qualitative preferences"`, `all:"interval order" AND all:"weak order" AND all:"preference"`, `all:"1401.3899"`, `all:"jair.3339"`, `all:"relative importance" AND all:"interval order"`, `au:Oster AND au:Basu` | `HTTP 200`: only self `1401.3899v1` + `1507.08559v1` (*CRISNER*) + `2307.16307v1` (*Multi-Stakeholder Qualitative Preference Queries*) — both scanned clean below. |

---

## 4. Full-Text `PDFKit` Scans (Swift `PDFKit`; `3` Distinct Non-VoR OA PDFs)

All temporary downloads in `/tmp/san_g2/` were deleted after verification.

| File | Role / Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_vor.pdf` | VoR mirror (`arXiv:1401.3899v1`, JAIR 2011) | `64` | `8,778,115` | `167,129` | `162,102` | `8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf` | Self; p. 25 (= printed p. 235) visually verified |
| `etd_santhanam_2010.pdf` | Precursor: Santhanam 2010 Iowa State PhD thesis (`10.31274/etd-180810-1245`) | `202` | `3,255,529` | `343,918` | `335,998` | `82230ef7c3e78a6db9156aff339d759f13e1972a27b54e580ae12aab3ea7955b` | `40` hits — confirms identical `Conjecture 1` (`"an weak order"`) and `Theorem 10` open in 2010; 0 disproof |
| `arx_1507_08559v1.pdf` | Santhanam–Basu–Honavar (2015), *CRISNER* | `15` | `473,794` | `43,104` | `42,673` | `cc8ba135a9f454f7672e428e50916f8f7459b1443764cf95caaeb729b7e0ebeb` | `4` specific hits — cites JAIR 2011 & future work on weak-order extensions only |
| `arx_2307_16307v1.pdf` | Santhanam–Basu–Honavar (2023), *Multi-Stakeholder Qualitative Preference Queries* | `11` | `544,889` | `64,154` | `61,973` | `0e0246e4fda00a7464dd9fd34f76e401c3a5b0bd342c2385a8a75451e22dca42` | `3` broad hits — 0 mentions of JAIR 2011 Conjecture 1 / interval order |
| **Post-2011 non-VoR subtotal** | **`2` PDFs / `2` distinct works** | **`26`** | **`1,018,683`** | **`107,258`** | **`104,646`** | — | **Clean** |
| **All non-VoR total (incl. 2010 ETD)** | **`3` PDFs / `3` distinct works** | **`228`** | **`4,274,212`** | **`451,176`** | **`440,644`** | — | **Clean** |

---

## 5. `search_web` Queries (`24` Executed)

- Santhanam–Basu–Honavar JAIR 2011 / Conjecture 1 / `erratum`/`corrigendum`/`counterexample` / 2010 thesis / 2016 Synthesis Lectures book & Springer DOI `10.1007/978-3-031-01573-1` / `site:jair.org` / `site:dr.lib.iastate.edu` / `worst frontier` & `iPref-R` / *AAAI 2010* / *KR 2010* (`TUP-nets`) / `Wilson`/`Kaci`/`Labreuche`/`Fishburn`/`Bridges`/`Brafman`/`Domshlak` / renamed `"lexicographic" "interval order" "weak order"` & `"Ferrers" "negative transitivity" "counterexample"` — **zero hits refuting Conjecture 1 or providing the IFF characterization**.

---

## 6. Disclosed Residuals & Limitations (for Gate 3)

1. **Citation-graph / API gaps (high priority for G3 once rate limits reset):** `OpenAlex` skipped (daily IP `429`); `Semantic Scholar` hit `HTTP 429` (stopped immediately — Gate 3 should pull `S2` forward citations of `10.1613/jair.3339` and `ARXIV:1401.3899` since `OCv2` has `0` indexed records and `doi.org/10.1613/jair.3339` / `CR` returned `404`!); `DataCite` `5×` timeout; `zbMATH` author query timeout.
2. **Paywalled / unscanned full texts:** Santhanam–Basu–Honavar (2016) *Representing and Reasoning with Qualitative Preferences: Tools and Applications* (`10.1007/978-3-031-01573-1`, chapter titles verified to follow the model-checking/CRISNER line, no PDF fetched); *KR 2010* *Efficient Dominance Testing for Unconditional Preferences* (`TUP-nets` — checked via `search_web` snippets only); *AAAI 2010* `10.1609/aaai.v24i1.7599` (model checking line); book citers (`10.1016/j.artint.2025.104437`, etc. — titles checked via `CR`).
3. **Skipped / gated sources:** `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` (not bypassed).
