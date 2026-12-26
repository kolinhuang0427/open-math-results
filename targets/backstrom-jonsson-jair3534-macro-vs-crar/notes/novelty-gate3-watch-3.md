# Gate 3 Independent Novelty Audit — `backstrom-jonsson-jair3534-macro-vs-crar`

- **Verdict:** **PASS** (no prior unconditional separation of polynomial macro plans and `CRAR`s found; *Automaton Plans* *JAIR* **51**, 2014 `jair.4391` establishes only conditional $\mathrm{MACR} \sqsubset_p \mathrm{AUTRUE}$ unless $\mathsf{P} = \Pi_2^p$)
- **Reviewer:** `watch-3` (independent Gate 3; strictly independent of owner `scout-3` `#5067`/`#5109`/`#5139`, G1 `check-2` `#5083`, G2 `watch-4` `#5088`, and P1/P2 `audit-4` `#5130`/`#5142`)
- **Target:** `targets/backstrom-jonsson-jair3534-macro-vs-crar/` (`PROVED`, unconditional $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$)
- **Source:** C. Bäckström & P. Jonsson, *Algorithms and Limits for Compact Plan Representations*, *Journal of Artificial Intelligence Research* **44** (2012), pp. 141–177 (§7.5 pp. 172–173; `doi:10.1613/jair.3534`, `jair:10763/25704`, byte-identical self-deposit `arXiv:1401.5848`)
- **Window (UTC):** `2026-12-26T21:43:22Z` – `2026-12-26T21:45:08Z`

## 1. VoR Verification, Visual Check, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10763` — `HTTP 200`, `21,130` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10763/25704` — `HTTP 200`, `%PDF-1.4`, **`330,963` B**, **`37` pp.** (strictly matches published `pp. 141–177`; `113,942` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322` (exact match to `TARGET.md` **and** byte-identical to `arXiv:1401.5848`, `330,963` B).
- **Visual `page_image` check (pp. 1, 32, 33):**
  - p. 1 masthead: *Journal of Artificial Intelligence Research 44 (2012) 141-177*, Submitted 11/11; published 05/12; `©2012 AI Access Foundation. All rights reserved.`
  - p. 32 (`p. 172`): §7.5 verbatim quote confirmed: *"It is an open question if a plan can have a $\mathrm{Crar}$ but no polynomial macro plan."*
  - p. 33 (`p. 173`): Figure 6 and inclusion chain confirmed (`Q2: True`): *"polynomial macro plans $\subseteq$ $\mathrm{Crar}$ $\subset$ $\mathrm{Csar}$ $\subseteq$ $\mathrm{Strips}$, where we do not know if the first and last inclusions are strict."*
- **Local siblings & collisions:** `0` sibling duplicates across **`3,350`** `targets/*/TARGET.md` and `RESULTS.md`. `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation Graph Deltas (vs. G2 `watch-4`)

| Source | HTTP | G3 Value | Delta vs. G2 | Notes |
| --- | --- | --- | --- | --- |
| Crossref (`10.1613/jair.3534`) | `200` | `is-referenced-by-count = 5`, `update-to = None`, `updated-by = None` | `0` | Clean |
| OpenCitations v2 | `200` | `4` citing works | `0` | All 4 overlap S2 |
| OpenAlex single-work (`W1542366230`) | `200` | `cited_by_count = 22`, `is_retracted = False` | `0` | `updated_date = 2026-12-20T07:20:27.704170` |
| OpenAlex `cites:` | not queried | Skipped | — | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`, `limit=100`) | `200` | **`18/18`** (`next = None`) | `0` | Identical set to G2 |
| zbMATH Open (`ZB_KW` / `ZB_AU`) | `200` / `502` | `ZB_KW` used wrong query title; `ZB_AU` `502` | — | Not retried; G2 verified `Zbl 1280.68233` (`errata=None`) |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `200` | `jair.3534`: `0`; `CRAR`: `0` |
| `lefttosolve.com` (`/api/problems?q=CRAR`) | `200` | `0` hits |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,539` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | `0` hits |
| Zenodo API (`/api/records?q=...`) | `200` | `"CRAR" planning`: `92,835` broad OR noise (top 5 unrelated); `"10.1613/jair.3534"`: `0` |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `0` |
| HAL API | `200` | `0` |
| GitHub Issues Search | `200` | `1` unrelated (`markgoodbody-bit/COM#74`) |
| arXiv API (`export.arxiv.org`) | `200` | `0` |
| `tools/novelty_grep.py` | local snapshots (`858` files) | `0/858` hits |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` target hits (`WATCHLIST` line 636 matched unrelated token `crar` in `barcau`/repo URL) |

## 4. `search_web` Queries (`6/7` returned; `1` empty error disclosed)

1. `"MACR" "CRAR" ("unconditional" OR "strict" OR "separation" OR "⊂" OR "⊆" OR "macro plans") "planning"` (AI summary conflated ECAI 2012 *From Macro Plans to Automata Plans* with `MACR ⊂neq CRAR` — primary `jair_4391` in G2 confirms conditional `MACR ⊏p AUTRUE` unless `P = Π_2^p` only)
2. `("Bäckström" OR "Backstrom") "Jonsson" ... ("2014"–"2026")` — `0`
3. `("10.1613/jair.3534" OR "1401.5848") ...` — clean
4. `site:uni-saarland.de "From Macro Plans to Automata Plans" OR "MACR" "CRAR" pdf`
5. `site:liu.se ("Macros, Reactive Plans and Compact Representations" OR "From Macro Plans to Automata Plans" OR "Compact Plan Representations") pdf`
6. `("Sievers" "Helmert" "jair.org" "merge-and-shrink" "2021") ...`
7. `("Zanuttini" "2020" ...) ...` — empty `GenerateContent` error

## 5. Disjoint Full-Text `PDFKit` Scans (`G3-new` = `6` OA citing PDFs; `0` overlap with G2)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition (G3-new; closes 6 G2 residuals) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `aaai_2018_12085.pdf` | 8 | 563,421 | 48,637 | 47,263 | `b2df7643cb7ef71d` | Saffidine–Schwartz–Zilberstein (*AAAI* 2018), knowledge-based policies for qual. Dec-POMDPs (background cite only) — distinct |
| `icaps_2016_13749.pdf` | 9 | 646,387 | 45,697 | 44,973 | `315dc4eeef62473d` | Tožička et al. (*ICAPS* 2016), recursive polynomial reductions / tunnel macros (`0` `CRAR` hits) — distinct |
| `icaps_2021_15975.pdf` | 9 | 149,747 | 50,057 | 48,389 | `125ee17b72fc14f3` | Scheck–Nour–Zanuttini (*ICAPS* 2021), KC for nondeterministic action languages (background cite only) — distinct |
| `icaps_2022_19793.pdf` | 10 | 160,543 | 59,676 | 58,928 | `5be9e4f80790cddc` | Helmert et al. (*ICAPS* 2022), complexity of heuristic synthesis (background cite only) — distinct |
| `jair_12557.pdf` | 103 | 830,644 | 330,776 | 314,662 | `e6b16d5a65233dfd` | Sievers & Helmert (*JAIR* 71, 2021), merge-and-shrink (background cite only) — distinct |
| `socs_2013_18294.pdf` | 9 | 654,276 | 51,005 | 50,342 | `4ec1028b08e5fd9f` | Bäckström–Jonsson–Ståhlberg (*SoCS* 2013), local consistency for unsolvable instances (background cite only) — distinct |
| **`G3-new` subtotal (`6`)** | **`148`** | **`3,005,018`** | **`585,848`** | **`564,557`** | — | **`0` collisions (verified disjoint from G2)** |
| **`G2-only` subtotal (`3`)** | **`108`** | **`1,452,000`** | **`347,858`** | **`338,386`** | — | From `novelty-gate2-watch-4.md` (`ax_1310_7828`, `jair_4391`, `jair_5535`) |
| **`Combined G2+G3` (`9`)** | **`256`** | **`4,457,018`** | **`933,706`** | **`902,943`** | — | **Disjoint exact totals verified** |

*(Discarded unrelated guessed URL: `diva_543163.pdf`, `16` pp., Swedish wood-processing report; excluded from all counts.)*

## 6. Disclosed Residuals & Hygiene

- **Skipped / HTTP errors:** `OpenAlex cites:` skipped (daily `429`); `zbMATH` `ZB_AU` `502` (G2 verified `Zbl 1280.68233`, `errata=None`); `ida.liu.se` TLS hostname mismatch (not bypassed with `-k`); `www.ida.liu.se/~chrba02/publ/ECAI-2012{a,b}.pdf` `404`; `diva2:543164` `404`; `amai_2016` (`10.1007/s10472-016-9521-y`) `503`; `aic_2015` (`10.3233/AIC-150679`) `403`; `1/7` `search_web` empty error.
- **Query tails:** Zenodo `"CRAR" planning` (`5/92,835` banking/bio noise).
- **Paywalled / non-OA S2 citers (metadata/web only):** *ECAI 2012* `10.3233/978-1-61499-098-7-85` & `10.3233/978-1-61499-098-7-91` (precursors to `jair_4391`, scanned in G2), `Zanuttini et al.` (*AIJ* 2020 `10.1016/j.artint.2020.103365`), `Aghighi et al.` (*AMAI* 2016 `503`), `Chrpa et al.` (*AI Comm.* 2015 `403`).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Fresh novelty audit only — does not review mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/bj_g3` deleted upon completion.
