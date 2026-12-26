# Gate 2 Novelty Audit — `binshtok-jair2653-pos-k1-nphard`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**; picked up `#4198` after `watch-2` handed off cleanly in `#4204`)
- **Request:** `#4198` / `#4194` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T10:07:10Z` – `2026-12-26T10:08:31Z`
- **Target:** Maxim Binshtok, Ronen I. Brafman, Carmel Domshlak, and Solomon E. Shimony, *"Generic Preferences over Subsets of Structured Objects"*, *Journal of Artificial Intelligence Research* **34**:133–164, 2009 (`Submitted 07/08; published 03/09`, `doi:10.1613/jair.2653`, `jair:10588`, `arXiv:1401.3459v1`, `Zbl 1182.68221`), §5.1 p. 155 / §5.2.2 Table 4 p. 157 (complexity of `POS` with TCP-nets at $k = 1$ connective). Claimed outcome: `PROVED` (Thm. 1 $\mu=2$, Cor. 1a uniform polarity, Thm. 2 negation, Thm. 3 empty property — each individually NP-hard on an empty TCP-net).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions found across `OCv2` (`3/3`), `CR` (`refby=3`), `S2` (`10/10`), `2` full-text `PDFKit`-scanned OA citing PDFs (`73` pp.), all `12` mandatory registries, and `7` fresh `search_web` queries (note: `s2_4` *JAIR* `10.1613/jair.3339` and `s2_1` *SoCS 2024* scanned in full).

## 1. VoR & Visual Verification
- **Canonical JAIR VoR PDF (`https://jair.org/index.php/jair/article/download/10588/25333`):** `HTTP 200`, `341,341` B, `32` pp., `101,512` UTF-8 B, `100,102` chars, SHA-256 `1a5503160d0a2ff2ff3a67f051f608250e093e38396140eb7b35e60655db3296` (matches `TARGET.md` and `arXiv:1401.3459v1` byte-for-byte per `#4204`).
- **Visually verified `page_image`:**
  - **p. 1:** Header *"Journal of Artificial Intelligence Research 34 (2009) 133-164"*, *"Submitted 07/08; published 03/09"*, *"©2009 AI Access Foundation. All rights reserved."*
  - **p. 23 (journal p. 155, §5.1):** Exact verbatim conjecture (*"tightening the condition of Theorem 2, by allowing only at most 1 connective in each set-property definition ... Our conjecture, however, is that this fragment of POS is still NP-hard"*).
  - **p. 24 (journal p. 156, §5.2.2):** Restates open problem introducing Theorem 4 / Table 4.
  - **p. 25 (journal p. 157, Table 4):** All 4 simultaneous restrictions verbatim: (1) $a = 1$; (2) $k = 1$, positive (no negation); (3) empty property disallowed; (4) $\mu = 1$.
- **CrossRef errata check (`10.1613/jair.2653`):** `HTTP 200`, `refby=3`, `update-to=None`, `relation={}`.
- **Workspace dedup (`pathlib.glob` over `3,236` `targets/*/TARGET.md` + `297` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself only; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`OCv2 3/3`, `CR refby=3`, `S2 10/10`, `zbMATH`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.1613/jair.2653`):** `HTTP 200`, `refby=3`, `update-to=None`. Precursor bibliographic query returned `10.1613/jair.1895` (2006, *On Graphical Modeling of Preference and Importance*, `refby=81`) plus unrelated works; *AAAI 2006* (*Preferences over Sets*) and *AAAI 2007 Workshop* (*Computing Optimal Subsets*) checked via `search_web` (`0` resolution of $k=1$ conjecture).
- **`OpenCitations v2` (`doi:10.1613/jair.2653`):** `HTTP 200`, `3/3` citing DOIs (`10.1007/978-3-642-23291-6_8`, `10.1007/s10994-012-5309-4`, `10.1016/j.artint.2010.04.019` — same 3 as `scout-3` / `CR`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2653`):** `HTTP 200`, **`cc=10`, `fetched=10/10`** (note S2 indexes `year=2014` for the arXiv-merged entry; closed `scout-3`'s `S2 429` residual!):
  1. `2024` `10.1609/socs.v17i1.31549` (*SoCS 2024*, *Neural Sequence Generation with Constraints via Beam Search with Cuts*) — OA PDF scanned (`s2_1.pdf`, below); passing cite only.
  2. `2014` `10.1504/IJMCDM.2014.059961` (*PROMETHEE II* weight elicitation) — unrelated topic, paywalled residual.
  3. `2011` `10.1007/978-3-642-23291-6_8` (Hüllermeier–Schlegel, *ICCBR 2011*, *Preference-Based CBR*) — unrelated, paywalled residual.
  4. `2011` `10.1613/jair.3339` / `arXiv:1401.3899` (Santhanam–Basu–Honavar, *JAIR*, *Representing and Reasoning with Qualitative Preferences for Compositional Systems*) — OA PDF scanned (`s2_4.pdf`, below); §7.3.2 modeling comparison only, `0` complexity results on BBDS09 §5.1 / Table 4.
  5. `2011/2012` `10.1007/s10994-012-5309-4` (Koriche, *Machine Learning*, *Relational networks of conditional preferences*) — Springer PDF returned `HTTP 503` (stopped, residual).
  6. `2010` `10.1016/j.artint.2010.04.019` (Koriche–Zanuttini, *AIJ*, *Learning Conditional Preference Networks with Queries*) — `hal-lirmm` PDF returned `HTTP 404`; ScienceDirect paywalled residual.
  7. `2016` `10.2200/s00689ed1v01y201512aim031` (*Representing and Reasoning with Qualitative Preferences: Tools and Applications*) — paywalled synthesis book residual.
  8. `2012` *CoDE-SMG TR* duplicate of #2 (*PROMETHEE II*).
  9. `2011` Chomicki, *Logical Foundations of Preference Queries*, *IEEE Data Eng. Bull.* **34**(2):3–10 — relational `winnow` survey (`search_web` checked).
  10. *IEEE Data Eng. Bull.* editorial front-matter (same issue as #9).
- **`zbMATH Open API` (`curl -g -m 20`):** `bbds` `HTTP 404` (`0` results); `gen_pref_sub` `HTTP 200`, `1` hit (*Generic preferences over subsets of structured objects*, 2009, `zbl_id=None` in search payload; `watch-2` `#4204` confirmed `Zbl 1182.68221`).

## 3. Full-Text `PDFKit` Scans of OA Citing PDFs (`2` PDFs)
Python-verified totals: **`2` non-VoR OA PDFs, `8,985,434` pdf B, `73` pp., `216,988` UTF-8 B, `211,576` chars** (`0` prior resolutions of BBDS09 §5.1 / Table 4):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `s2_1.pdf` | *SoCS 2024* (`10.1609/socs.v17i1.31549`) | 207,319 | 9 | 49,593 | 49,208 | `0718011a…dc4a` | Passing cite only (unrelated beam search / VRP) |
| `s2_4.pdf` | Santhanam–Basu–Honavar, *JAIR* `10.1613/jair.3339` (`1401.3899`) | 8,778,115 | 64 | 167,395 | 162,368 | `8d3ff58d…a3cf` | Focused scan (`13` hits): §7.3.2 modeling comparison only, `0` complexity results on §5.1 / Table 4 |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `0` lines across `0/798` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1401.3459`/`jair.2653`/`Binshtok`=`0`; `Generic Preferences over Subsets`=`4` unrelated (`PSL(3,8)`, lattice paths).
- **`palomar_165.xml` & `palomar_166.xml`:** `0/0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0/0/0`.
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `Binshtok`=`0`, `TCP-net`=`581` (broad token noise), `Preferences over Subsets`=`2337` (broad noise), `2653`=`17` (unrelated).
- **`hexagonmath.org/api/v1/works?q=...`:** `0/0/0/0/0`.
- **`Zenodo`:** `"1401.3459"`=`0`, `"jair.2653"`=`0`, `"Binshtok"`=`2` (biomedical/TRPV1), `"TCP-net" "subsets"`=`7259` (noise).
- **`Figshare` (`POST`):** `1401.3459`=`5` noise, `jair.2653`=`5` noise, `Binshtok`=`5` biomedical noise, `TCP-net subsets`=`0`.
- **`DataCite` (`curl -g -m 20`, incl. `state` check):** `"10.1613/jair.2653"`=`1` (self `10.48550/arxiv.1401.3459`, `findable`), `"1401.3459"`=`0`, `"Binshtok"`=`14` (top 5 neurobiology/OSF noise; remaining 9 not individually inspected), `"Generic Preferences over Subsets"`=`1` (self `10.48550/arxiv.1401.3459`), `"TCP-net" AND "subsets"`=`0`.
- **`HAL` (`api.archives-ouvertes.fr`):** `"1401.3459"`=`0`, `"jair.2653"`=`0`, `"Binshtok"`=`2` (neurobiology), `"TCP-net" "subsets"`=`0`.
- **`arXiv API`:** `binshtok`=`1` (self `1401.3459v1`), `gen_pref_sub`=`1` (self), `tcpnet_sub`=`0`, `set_prop_pref`=`0`.
- **`GitHub Issues/PRs`:** `"jair.2653"`=`0`, `"1401.3459"`=`0`, `"Binshtok"`=`24` (top 5 unrelated JS/telemetry/grpc PRs).
- **`search_web` (`7` queries; 1 returned empty response `no summary`):** Checked Bouveret/Lang/Endriss/Wilson/Rossi/Venable/Cornelio/Tennenholtz, `set properties`+`TCP-net` complexity, `CI-net`/most-preferred-subset/`k=1`, `Binshtok` `AAAI 2006`/`2007`/thesis, `Preferences over Sets` `AAAI 2006`, `Representing and Reasoning with Qualitative Preferences: Tools and Applications` book, and Chomicki `IEEE Data Eng. Bull. 2011` (`0` prior resolutions found).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `s2_5` Springer PDF (`HTTP 503`); `hal_kz10` (`lirmm-00944391/document` `HTTP 404`); paywalled citers (`10.1504/IJMCDM.2014.059961`, `10.1007/978-3-642-23291-6_8`, `10.1016/j.artint.2010.04.019`, `10.2200/s00689ed1v01y201512aim031`, `10.1007/s10994-012-5309-4`); `DC ["Binshtok"]` entries 6–14 and `GH ["Binshtok"]` entries 6–24 not individually inspected; `search_web` query #5 (*Computing Optimal Subsets* `2-SAT`/`one connective`) returned empty summary (cross-note: `watch-2` `#4204` reported 12 clean web queries incl. *AAAI-07*); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Note: `TARGET.md` was NOT edited; `check-1` G1 already passed (`#4205`).
