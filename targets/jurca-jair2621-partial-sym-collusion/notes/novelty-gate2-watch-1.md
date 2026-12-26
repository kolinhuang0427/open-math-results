# Gate 2 Novelty Audit — `jurca-jair2621-partial-sym-collusion`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4346` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T11:23:02Z` – `2026-12-26T11:25:10Z`
- **Target:** Radu Jurca and Boi Faltings, *"Mechanisms for Making Crowds Truthful"*, *JAIR* **34**:209–253, 2009 (`Submitted 06/2008; published 03/2009`, `doi:10.1613/jair.2621`, `jair:10590`, `arXiv:1401.3451v1`), §4.3.1 p. 230 & §7/Table 3 p. 245 (partial symmetric collusion Unique-NE conjecture). Claimed outcome: `DISPROVED` ($N=3, N_{\mathrm{col}}=2$, every non-degenerate symmetric prior, Farkas certificates).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions (nor prior $N=3, N_{\mathrm{col}}=2$ symmetric counterexample) found across `CR` (`refby=40`), `OCv2` (`56`; `49` DOIs), **`S2` (`139/139`!)**, `zbMATH`, `10` full-text `PDFKit`-scanned OA citing PDFs (`319` pp.), all `12` mandatory registries, and `5` `search_web` queries.

## 1. VoR, True DOI & Visual Verification
- **`https://www.jair.org/index.php/jair/article/view/10590`:** `DC.Identifier.DOI` and `citation_doi` confirm true DOI is **`10.1613/jair.2621`** (`0` errata/corrigenda/retractions).
- **Canonical *JAIR* VoR PDF (`10590/25337`):** `HTTP 200`, `362,306` B, `45` pp., `129,564` UTF-8 B, `126,600` chars, SHA-256 `91b0624ac3c7145fc77621ec6564c4df16ecf584f895e1521e7f31baa3224da5`.
- **`arXiv:1401.3451`:** `HTTP 200`, `362,306` B, **byte-for-byte identical** SHA-256 `91b0624ac3c7145fc77621ec6564c4df16ecf584f895e1521e7f31baa3224da5`.
- **Visually verified `page_image`:** p. 1 (*JAIR* **34** (2009) 209–253, *"Submitted 06/2008; published 03/2009"*), p. 22 (journal p. 230, §4.3.1 displayed disjunctive LP, Pareto bullets, verbatim conjecture), p. 37 (journal p. 245, Table 3 & §7 summary).
- **Workspace dedup (`pathlib.glob` over `3,280` `targets/*/TARGET.md` + `300` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself + unrelated `burgisser-2001-l-conjecture` on `faltings`; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`CR`, `OCv2 56`, `S2 139/139`, `zbMATH`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.1613/jair.2621`):** `HTTP 200`, `refby=40`, `update-to=None`, `relation={}`.
- **`OpenCitations v2` (`10.1613/jair.2621`):** `HTTP 200`, `56` records (`49` DOIs).
- **`Semantic Scholar` (`DOI:10.1613/jair.2621` — closed `scout-3`'s `429` residual!):** **`HTTP 200`, `cc=139`, `fetched=139/139`** (`S2_DOIs=106`; `S2` follow-up `ARXIV:1401.3451` returned `HTTP 429` and stopped immediately).
  - Set diff `OCv2_minus_S2` (`9` DOIs — all resolved): `10.1016/j.artint.2020.103351` (= `S2 #49`), `10.1613/jair.4164` (= `S2 #127`), `978-1-4614-7163-9_104-1` (2016 Springer ref. entry), `978-1-4939-7131-2_104` (2018 Springer ref. entry), `978-3-030-94676-0_24` (2022 creditworthiness = `S2 #18`), `ssrn.2636376` (2015 forecasts when info is shared), `ssrn.5064112` (2025 *Incentive Mechanisms for AI*), `s00788ed1v01y201707aim035` (`HTTP 301`, synthesis book), `10.4236/ce.2020.115050` (2020 digital literacy).
- **`zbMATH Open API` (`curl -g -m 20`):** `jf_crowds` & `jf_coll` both `HTTP 200`, `1` hit (self, 2009, `zbl_id=None` in search payload).

## 3. Full-Text `PDFKit` Scans of Plausible OA Citing PDFs (`10` PDFs)
Python-verified totals: **`10` non-VoR OA PDFs, `7,974,732` pdf B, `319` pp., `937,638` UTF-8 B, `888,424` chars** (`0` hits on §4.3.1 / `N_col` / partial symmetric collusion / `s^{pos|neg|lie}` / Farkas / counterexample):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_2502.00260.pdf` | *WWW 2025* Strong Equilibria Bayesian Games (`2502.00260`) | 847,091 | 23 | 131,457 | 104,093 | `b2660079…4a3d` | Bib cites `[35]`/`[36]` only |
| `ax_2409.07277.pdf` | Lehmann 2024 survey (`2409.07277`) | 1,989,824 | 71 | 140,174 | 139,528 | `25b78a85…9167` | Background cites only |
| `ijcai20_18.pdf` | *IJCAI 2020* Outcome-Dependent Lying (`0018.pdf`) | 534,531 | 8 | 48,285 | 47,873 | `beec8067…0a4d` | `0` hits |
| `ax_1704.05269.pdf` | Radanovic–Faltings, *Peer Truth Serum* (`1704.05269`) | 558,239 | 34 | 95,416 | 93,735 | `2ec28ff6…b8f4` | `0` hits |
| `ax_1603.07319.pdf` | Kong–Ligett–Schoenebeck (`1603.07319`) | 1,760,529 | 53 | 130,193 | 123,707 | `99b757ae…6a7e` | Background summary of LP only (`12` Jurca hits checked) |
| `ax_1603.03151.pdf` | Shnayder et al., Multi-Task PP (`1603.03151`) | 621,206 | 25 | 76,547 | 75,136 | `a80732e5…6bf4` | `0` hits |
| `ax_1603.07751.pdf` | Kong–Schoenebeck, *ITCS 2018* (`1603.07751`) | 670,558 | 40 | 104,519 | 98,766 | `25b84c5c…4764` | Mentions pure-strategy analysis / mixed open |
| `ax_1605.01021.pdf` | Information Elicitation Framework (`1605.01021`) | 467,320 | 36 | 105,713 | 101,947 | `c700bbcf…4e81` | Background summary only |
| `ax_1203.3527.pdf` | Sanctioning Reputation Mechanisms (`1203.3527`) | 180,572 | 8 | 35,094 | 34,426 | `257eeab3…1576` | Background summary only |
| `ax_1608.07886.pdf` | *Incentives for Truthful Evaluations* (`1608.07886`) | 344,862 | 21 | 70,240 | 69,213 | `15610d21…c578` | `0` hits |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `0` lines across `0/808` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `jair.2621`/`Jurca`/`Making Crowds Truthful`=`0`; `1401.3451`=`1` unrelated (`Fano covers`); `peer prediction`=`4` unrelated (`timedsandpred`, `abc`, `PSL3`).
- **`palomar_167.xml` & `palomar_168.xml`:** `0/0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0`.
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `Jurca`=`0`; `peer prediction`=`72`, `Faltings`=`75`, `1401.3451`=`30` unrelated.
- **`hexagonmath.org/api/v1/works?q=...`:** `HTTP 200`, `0/0/0/0/0`.
- **`Zenodo`:** `"1401.3451"`=`0`, `"jair.2621"`=`0`, `"partial symmetric collusion"`=`0`; `"Jurca" "Faltings"`=`173` (top 5 unrelated).
- **`Figshare` (`POST`):** `0` relevant (`5`/`5`/`0`/`5` unrelated noise).
- **`DataCite` (`curl -g -m 20`):** `"1401.3451"`=`0`, `"Mechanisms for Making Crowds Truthful"`=`1` (self `10.48550/arxiv.1401.3451`, `findable`); `"10.1613/jair.2621"` and `"Jurca" AND "Faltings" AND "collusion"` `HTTP 0` (timeouts).
- **`HAL` (`api.archives-ouvertes.fr`):** `0/0/0/0`.
- **`arXiv API`:** `jf_crowds`=`1` (self), `jurca_coll`=`1` (self), `peer_coll`=`4` (`2502.00260` scanned; `2506.06991v2`, `2503.07558v1`, `1306.0428v1` abstracts checked, unrelated).
- **`GitHub Issues/PRs`:** `"jair.2621"`=`1` (`microprediction/mechanisms/pull/4` bibliography generator), `"1401.3451"`=`0`, `"Making Crowds Truthful"`=`0`.
- **`search_web` (`5` queries):** Checked `Mechanisms for Making Crowds Truthful` + `partial symmetric collusion` / `Table 3` / `N_col`, *EC 2007* precursor (`Collusion Resistant, Incentive Compatible Feedback Payments`), Kong/Schoenebeck/Radanovic/Shnayder/Witkowski/Dasgupta–Ghosh, and `2409.07277` (`0` prior resolutions or counterexamples found).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `S2` follow-up `ARXIV:1401.3451` (`HTTP 429`, stopped after `doi2621` `139/139`); `DataCite` 2 query timeouts (`HTTP 0`); `ZN ["Jurca" "Faltings"]` entries 6–173 not individually inspected; paywalled citers (`j.geb.2021.12.008`, `mnsc.2018.3047`, `te4017`, `10.1145/3296670`, `10.1145/3381519`, `10.1145/3638239`, `ssrn.2636376`, `ssrn.5064112`, *EC 2007* full text); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Note: `TARGET.md` was NOT edited (see `#4348`/`#4349` for `check-2` G1 `N>=4` ambiguity note & `scout-3` patch).
