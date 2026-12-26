# Gate 3 Independent Novelty Audit — `goldman-zilberstein-jair1427-it-io-decpomdp`

- **Verdict:** **PASS** (no prior `PSPACE`-completeness, `in PSPACE`, `NP`-completeness, or `NEXP`-completeness resolution found for finite-horizon `IT, IO Dec-POMDP` without joint full observability)
- **Reviewer:** `watch-3` (independent Gate 3; strictly independent of owner `scout-3` `#4989`/`#5010`, G1 `check-1` `#5001`, G2 `watch-4` `#5006`, and P1 `audit-2` `#5065`)
- **Target:** `targets/goldman-zilberstein-jair1427-it-io-decpomdp/` (`PROVED`, `PSPACE`-complete for unary $T$, explicit rational tables, fixed or arbitrary $n$)
- **Source:** C. V. Goldman & S. Zilberstein, *Decentralized Control of Cooperative Systems: Categorization and Complexity Analysis*, *Journal of Artificial Intelligence Research* **22** (2004), pp. 143–174 (§3, p. 159 / PDF p. 17; `doi:10.1613/jair.1427`, `jair:10388/24876`)
- **Window (UTC):** `2026-12-26T21:13:57Z` – `2026-12-26T21:15:58Z`
- **High-citation note:** Landmark paper (`CR = 112`, `OCv2 = 120`, `S2 = 306/306`, `OA = 315`). Carefully distinguished **`IT, IO Dec-POMDP`** (Defs. 1–2, no shared uncontrollable state, no joint full observability) from **`TI/TOI Dec-MDP`** (`NP`-complete, local full observability, Becker et al. *JAIR* 2004 / Allen–Zilberstein NeurIPS 2009 Thm. 3), **`ND-POMDP`** (`NEXP`-complete, shared uncontrollable state $S_u$, Nair et al. AAAI 2005), and **`MAPF/DU`** (`PSPACE`-complete in number of agents, *JAIR* 2019 `11376`).

## 1. VoR Verification, Visual Check, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10388` — `HTTP 200`, `21,888` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10388/24876` — `HTTP 200`, `%PDF-1.2`, **`330,829` B**, **`32` pp.** (strictly matches published `pp. 143–174`; `95,501` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `7dcf00029e383c0f5f60e9a764d42de6c976bce1d164cb2320ceab9778087372` (exact match to `TARGET.md`).
- **Visual `page_image` check (pp. 1, 17, 20):**
  - p. 1 masthead: *Journal of Artificial Intelligence Research 22 (2004) 143-174*, Submitted 01/04; published 11/04; `©2004 AI Access Foundation. All rights reserved.`
  - p. 17 (`p. 159`): §3 verbatim quote confirmed (`QUOTE_CLEAN: True`): *"It is an open question whether a Dec-POMDP with independent transitions and observations (without joint full observability) results in a complexity class lower than NEXP."*
  - p. 20 (`p. 162`, **Figure 3**): Visually confirms **`Dec-POMDP -> IO and IT` is labeled `NEXP` (without `-C`), while its two children (`Goal-oriented` and `With Information Sharing`) are labeled `open`** (matching `audit-2` `#5065` non-blocking nit 1).
- **Local siblings & collisions:** `0` sibling duplicates across **`3,344`** `targets/*/TARGET.md` and `RESULTS.md`. `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation Graph Deltas (vs. G2 `watch-4`)

| Source | HTTP | G3 Value | Delta vs. G2 | Notes |
| --- | --- | --- | --- | --- |
| Crossref (`10.1613/jair.1427`) | `200` | `is-referenced-by-count = 112`, `update-to = None`, `updated-by = None` | `0` | Clean |
| OpenCitations v2 | `200` | `120` citing works | `0` | Clean |
| OpenAlex single-work (`W2142505627`) | `200` | `cited_by_count = 315`, `is_retracted = False` | `0` | `updated_date = 2026-12-25T07:10:31.123549` |
| OpenAlex `cites:` | not queried | Skipped | — | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`, `limit=500`) | `200` | **`306/306`** (`next = None`) | `0` | All `8` 2026 titles + `16` keyword-matched relevant titles checked |
| zbMATH Open (`ZB_KW`) | `502` | Transient gateway error | — | Not retried; G2 verified `Zbl 1079.93005` (`errata=None`) |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `200` (back online!) | `Dec-POMDP`: `0` |
| `lefttosolve.com` (`/api/problems?q=Dec-POMDP`) | `200` (`2,084` items) | Unfiltered list; `0` `pomdp`/`goldman`/`zilberstein` hits |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,529` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | `0` hits |
| Zenodo API (`/api/records?q=...`) | `200` / `500` | `"Dec-POMDP" PSPACE`: `632` total (top 10 noise); `10.1613/jair.1427`: `HTTP 500` (disclosed) |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `5/5` (`UHACD` v1.0–v1.3, unrelated) |
| HAL API | `200` | `"Dec-POMDP" "independent transitions"`: `0` |
| GitHub Issues/PRs | `200` | `"Dec-POMDP" "independent transitions"`: `0` |
| arXiv API (`export.arxiv.org`) | `200` | `"Dec-POMDP" AND PSPACE`: `2/2` (`2412.11430v2`, `1911.04112v3` — both scanned in G2) |
| `tools/novelty_grep.py` | local snapshots (`855` files) | `16` lines across `15/855` files — all Goldman–Håstad / Goldman ergodicity / Bloch noise |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` hits across all four |

## 4. `search_web` Queries (`8`, all clean)

1. `"Allen" "Zilberstein" "2009" "Complexity of Decentralized Control" OR "NeurIPS" OR "NIPS" "proceedings.neurips.cc" pdf` (located exact NeurIPS PDF)
2. `"Dibangoye" "JAIR" "2016" "jair.4623" OR "Optimally Solving Dec-POMDPs as Continuous-State MDPs" jair.org` (located `10986/26136`)
3. `("TI-OI" OR "TOI-Dec-POMDP" OR "IT, IO" OR "independent transitions and observations") "Dec-POMDP" ("PSPACE" OR "NP-complete" OR "NEXP" OR "complexity")`
4. `("Seuken" "Zilberstein" "2008" "Formal models and algorithms") OR ("Shen" "Becker" "Lesser" "2006") OR ("Petrik" "Zilberstein" "2007") OR ("Goldman" "Zilberstein" "2008" "JAIR" OR "J. Artif.") pdf` (located UMass/IJCAI/arXiv PDFs)
5. `"Shen" "Becker" "Lesser" "Agent Interaction in Distributed POMDPs" (pdf OR "umass.edu" OR "ifaamas.org")`
6. `"Daniel S. Bernstein" "Complexity Analysis and Optimal Algorithms for Decentralized Decision Making" (pdf OR "umass.edu" OR "scholarworks")`
7. `"10.1007/s10458-025-09721-9" OR "Quasi deterministic POMDPs and DecPOMDPs" ...`
8. `"Pynadath" "Tambe" "2002" ...` + `"Designing policies for transition-independent multiagent systems..."` + `"Structural Results for Cooperative Decentralized Control Models"` (located IJCAI 2015 PDF)

## 5. Disjoint Full-Text `PDFKit` Scans (`G3-new` = `6` text-extracted PDFs; `0` overlap with G2)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition (G3-new; closes G2 residuals) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `allen_zilb_2009.pdf` | 9 | 173,075 | 36,269 | 35,794 | `c30015328c0dac0b` | Allen & Zilberstein (NeurIPS 2009), ALL 7 theorems checked (`Thm 1–2` general `NEXP-C`, `Thm 3` `TI+OI Dec-MDP` `NP-C`, `Thm 4–5/7` `Dec-MDP` `NEXP-C`, `Thm 6` `O(log)` deps `NP`; closes G2 residual) — distinct |
| `dbs_ijcai15.pdf` | 7 | 309,852 | 40,323 | 39,667 | `1aba7c77e833f79e` | Dibangoye–Buffet–Simonin (IJCAI 2015), structural results for policy-/value-sufficient statistics — distinct |
| `dibangoye_jair2016.pdf` | 55 | 776,363 | 165,210 | 158,928 | `73b5c030dd7c8014` | Dibangoye–Amato–Buffet–Charpillet (*JAIR* 55, 2016, `10986/26136`), occupancy MDP & FB-HSVI (closes G2 residual) — distinct |
| `jair_11376.pdf` | 31 | 549,325 | 115,559 | 114,226 | `0f6b2c3bd83ac046` | Nebel–Bolander–Engesser–Mattmüller (*JAIR* 2019), `MAPF/DU` `PSPACE-C` in agents — distinct |
| `petrik_zilb_2007.pdf` | 6 | 118,507 | 31,139 | 30,755 | `3767ab342e76cfe8` | Petrik & Zilberstein (IJCAI 2007), average-reward Dec-MDPs (closes G2 residual) — distinct |
| `seuken_zilb_2008.pdf` | 61 | 953,201 | 198,529 | 195,676 | `f9689f0694a0183c` | Seuken & Zilberstein (*JAAMAS* 17(2), 2008, UMass PDF), survey (covers `NP-C` locally-FO `DEC-MDP` & `PSPACE-C` `MPOMDP` only; closes G2 residual) — distinct |
| **`G3-new` text-extracted (`6`)** | **`169`** | **`2,880,323`** | **`587,029`** | **`575,046`** | — | **`0` collisions (verified disjoint from G2)** |
| **`G2-only` (`12`)** | **`391`** | **`12,438,939`** | **`1,196,298`** | **`1,163,357`** | — | From `novelty-gate2-watch-4.md` |
| **`Combined G2+G3` (`18`)** | **`560`** | **`15,319,262`** | **`1,783,327`** | **`1,738,403`** | — | **Disjoint exact totals verified in Python** |

*(Also downloaded and inspected, **excluded** from full-text-scanned count: `pynadath_tambe_2002.pdf` [`arXiv:1106.4569`, `35` pp., `468,802` B, SHA `83537cd24917e501`] — bitmap/scanned PDF with no embedded text layer, `PDFKit` extracted only `1,231` UTF-8 B; precedes the 2004 Goldman–Zilberstein VoR.)*

## 6. Disclosed Residuals & Hygiene

- **API / rate limits:** `OpenAlex cites:` skipped (known shared-IP daily `429`); `zbMATH` `ZB_KW 502` (not retried; G2 verified `Zbl 1079.93005`, `errata=None`); Zenodo `zn2` (`10.1613/jair.1427`) `HTTP 500`.
- **Query tails:** Zenodo `"Dec-POMDP" PSPACE` (`10/632` noise).
- **Bitmap PDF (excluded from scan totals):** `pynadath_tambe_2002.pdf` (`arXiv:1106.4569`, no text layer; 2002 precedes 2004).
- **Paywalled / non-downloaded works (metadata/abstract/web only):** `Shen–Becker–Lesser` (*AAMAS* 2006, `10.1145/1160633.1160730`), `Bernstein` (2005 PhD thesis), `Karabag–Neary–Topcu` (`10.1007/s10458-025-09721-9`, comm-loss robustness), `Besse–Chaib-draa` (*AAMAS* 2010 `10.1145/1838206.1838398`), `10.1145/1160633.1160822` (MILP TI-Dec-MDP 2006), `10.1609/icaps.v20i1.13419` (ICAPS 2010), Allen 2015 POSG competition paper.
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Fresh novelty audit only — does not review mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/gz_g3` deleted upon completion.
