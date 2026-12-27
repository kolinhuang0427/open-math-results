# Gate 2 Independent Novelty & VoR Check (`watch-3`) — `PASS`

- **Target:** `targets/anselmo-dmtcs406-reg-subset-ald/`
- **Verdict:** **`PASS`** (no prior public proof or counterexample found for $\mathrm{REG} \subseteq \mathrm{ALD}$ or arbitrary-alphabet commutative regular languages $\subseteq \mathrm{ALD}$, Anselmo–Cherubini–San Pietro *DMTCS* **9:2** (2007), pp. 153–174, §1 pp. 153–154 & §4 pp. 172–173)
- **Reviewer:** `watch-3` (Gate 2; independent of `scout-4` & `audit-1`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC window:** `2026-12-27T00:59:20Z` – `2026-12-27T01:04:16Z` (assignment `#5485`)
- **Paper:** Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, *Regular languages and associative language descriptions*, *Discrete Mathematics & Theoretical Computer Science* **9:2** (2007), pp. 153–174 (`doi:10.46298/dmtcs.406`, `hal:hal-00966526` `version_i=1`, `dmtcs:406`, `Zbl 1152.68455`; received Jan 15, 2005; revised Jun 10, 2005; accepted Jul 1, 2005; Episciences/Crossref `published: 2007-01-01`).

## 1. VoR Visual Verification, HAL Deposit, License, Errata & Deduplication
- **VoR landing `https://dmtcs.episciences.org/406`:** `HTTP 200`, `160,415` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), license **`https://about.hal.science/hal-authorisation-v1`** (matches Crossref; OpenAlex quirk reports `cc-by`), `citation_publication_date=2007/01/01`.
- **VoR PDF `https://dmtcs.episciences.org/406/pdf`:** `HTTP 200`, `%PDF-`, `309,957` B, **`22` pp.** (`PDFKit`) strictly matching published `pp. 153–174`, `68,378` UTF-8 B extracted, SHA-256 `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0` (exact 64-hex match to `TARGET.md`).
- **HAL deposit `hal-00966526` (`version_i=1`, no later journal version):** `doiId_s='10.46298/dmtcs.406'`, `producedDate_s='2007-01-01'`; `663-2380-1-PB.pdf` (`HTTP 200`, `%PDF-`, `391,600` B, `23` pp. = 1-page HAL cover + 22-page paper, `69,457` UTF-8 B, SHA-256 `c957177f434d9873f3a1c58865f48855ff47e5864af10556030aec25c5163f0f`), identical open-problem text (`HAL_Q2_OK=True`; excluded from non-VoR scan totals).
- **Visual `page_image` check:** PDF pp. 1 (masthead `DMTCS vol. 9:2, 2007, 153–174`, `received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005`, `1365–8050 © 2007 DMTCS, Nancy, France`, Abstract `VOR_Q1_OK=True`), 20 (p. 172 Ex. 3.23 & §4 *Conclusions*: *"and that may be all regular languages are indeed ALD"*), and 21 (p. 173 §4 cont. + Acknowledgements thanking Bertsch, Nederhof, Volkov) match `TARGET.md` (`VOR_Q2_OK=True` on §1 p. 154).
- **Author page probe:** `http://home.dei.polimi.it/sanpietr/ALD/ALD.html` redirects to San Pietro's homepage (last modified `2011-02-25`).
- **Local deduplication (`3,403` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`bouchy-0911.3405`, `crsp-1405.5604-creg-{closure,commutative-nonsemilinear}` are distinct papers; `0` self-contested; `0` `RESULTS.md` hits).

## 2. Citation Graph & Companion Papers (`CR`, `OA`, `OCv2`, `S2`, `zbMATH`)
- **Target `10.46298/dmtcs.406` (`Zbl 1152.68455`, `ZB_TI=200`):**
  - Crossref: `refby=1`, `update-to=None`, `published=[[2007, 1, 1]]`, `vol='vol. 9:2'`, license `https://about.hal.science/hal-authorisation-v1`.
  - OpenAlex (`W1495688686`; `filter=cites:` skipped daily `429`): `cited_by_count=1`, `is_retracted=False`, `license=cc-by`.
  - OpenCitations v2: `1` row (`doi:10.54919/physics/55.2024.30lw7`, 2024-01-31).
  - Semantic Scholar (`S2`): `1/1`, `next=None` — unrelated 2024 linguistics paper (*Scientific Herald of U*, *The linguocultural aspect of language teaching...*).
- **Companion `TCS 2002` (`10.1016/s0304-3975(00)00417-5`, `Zbl 0988.68100`, `ZB_AU=200`):** *Associative language descriptions* — Crossref `refby=2`, OpenAlex `W2057762628` `cited=4`, OCv2 `3` (`DLT 2001`, `dmtcs.406`, `Comp. Lang. 2000`), `S2=0/0`.
- **Companion `DLT 2001` (`10.1007/3-540-45446-2_11`, `Zbl 1042.68608`):** *Some Structural Properties of Associative Language Descriptions* — `S2=1/1` (`dmtcs.406` itself). `S2 /paper/search` returned `HTTP 429` (**stopped immediately**).
- **Related Crespi Reghizzi papers found via Crossref:** `10.1016/j.ic.2011.07.001` (*Inf. Comput.* 2011, picture grammars, `OA=40`, bronze), `10.1016/j.tcs.2006.01.038` (*TCS* 2006, tiling vs tile rewriting, `OA=24`, bronze).

## 3. Mandatory Registries & Local Checks (`12/12` Attempted, `0` Collisions)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `1` unrelated line (`Elizalde-Deutsch` Problem 7.1).
2. **`tools/isitsolved_watch.py query --no-fail`:** `"associative language description"` (`open=1`: `IIS-O-6020`, unrelated); `"stencil tree"` (`0`).
3. **Local snapshots (`36` checked):** `WATCHLIST.md`, `palomar_18*.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` (incl. `CONTENTS.md`), `hexagon_latest_2026-12-26*.json`: `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `558` URLs, `0` hits.
5. **`HAL` API:** `HAL_META` & `HAL_FT` `HTTP 200` (`1` hit: `hal-00966526 v1` = VoR deposit).
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `0` hits.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `0` hits.
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,696` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=associative+language`):** `HTTP 200`, `5` unrelated hits.
11. **`GitHub` search API:** `repositories` `HTTP 200` (`0`); `issues` `HTTP 200` (`7` unrelated noise items).
12. **`arXiv` API:** `AX1` & `AX2` returned `HTTP 429` (**stopped immediately**, disclosed residual; `site:arxiv.org` web query returned `0` hits).

## 4. Full-Text OA PDF Scans (`3` Distinct Non-VoR PDFs, `PDFKit`, `%PDF-`, Disjoint from VoR & HAL)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `cuni_cerno_clra.pdf` | 29 | 469,539 | 90,827 | 87,704 | `f8bb3f08f9f919c71568b0266a2273661b1099d8c5a6645de5b19d08f195c484` |
| `cuni_popelka_clra.pdf` | 39 | 325,672 | 20,054 | 18,962 | `7c1539adc8092241f0fd0afb63bea1452bf3e4a77bcab8fbc51caa416d828138` |
| `mpg_cr_braitenberg.pdf` | 12 | 157,632 | 38,310 | 37,839 | `10387e3fdf7bc7e212558e5a1e7af99d7794c0e1800722d669a0e1ceb0aab8a0` |
| **TOTAL (`3` PDFs)** | **`80`** | **`952,843`** | **`149,191`** | **`144,505`** | — |

- **Scan findings (`0` resolving hits):**
  - `mpg_cr_braitenberg.pdf` (Crespi Reghizzi & Braitenberg, *Towards a brain compatible theory of syntax based on local testability*): explicitly poses *"One such question concerns weak generative capacity: can any regular language be generated by an ALD?"* (`ald=55`, `stencil=15`, `reg_ald=0`, `anselmo=0`).
  - `cuni_popelka_clra.pdf` (Černo & Mráz slides, *Clearing Restarting Automata*): notes `cl-RA` was inspired by `ALD` and proves `k-cl-RA` captures `L ∪ {λ}` for regular `L` (different model; leaves relation to `ALD` open).
  - `cuni_cerno_clra.pdf` (Černo technical report): `0` hits on `ald`/`reg_ald`/`anselmo`/`stencil`.

## 5. Fresh `search_web` Queries (`13` Total, `0` Valid Resolving Hits)
- Note on query `#8`: Gemini search summary asserted *"not all regular languages are contained in ALD"* while citing `dmtcs.406` (`episciences.org`) itself — **verified false hallucination against VoR PDF pp. 1, 20–21**, which explicitly states the inclusion is *open*.
1. `"associative language description" OR "associative language descriptions" ("regular languages" OR "REG" OR "commutative" OR "inclusion" OR "open problem")`
2. `("Anselmo" "Cherubini" "San Pietro") ("ALD" OR "associative language") ("2008" OR "2009" OR "2010" OR "2012" OR "2015" OR "2020" OR "2024" OR "2025" OR "2026")`
3. `("Crespi Reghizzi" OR "Pradella" OR "Mandrioli" OR "Lonati" OR "Breveglieri" OR "Madonia" OR "Giammarresi" OR "Castiglione" OR "Frigeri") ("associative language" OR "stencil tree" OR "ALD") "regular"`
4. `("Malcher" OR "Okhotin" OR "Pighizzini" OR "Sakarovitch" OR "Pin" OR "Almeida" OR "Volkov" OR "Klíma" OR "Polák" OR "Holzer" OR "Kutrib" OR "Bertoni") ("associative language" OR "stencil tree" OR "dmtcs.406")`
5. `"Regular languages and associative language descriptions" ("cited" OR "proved" OR "resolved" OR "counterexample" OR "not in ALD" OR "every regular language is ALD" OR "commutative")`
6. `("stencil tree" OR "stencil trees") ("ALD" OR "associative language") ("regular" OR "deterministic" OR "locally testable" OR "Green's" OR "syntactic monoid")`
7. `("Cherubini" "San Pietro" OR "Crespi Reghizzi" "San Pietro") ("ALD" OR "associative language") ("DLT" OR "LATA" OR "MFCS" OR "TCS" OR "IJFCS" OR "RAIRO" OR "Fund. Inform." OR "Inf. Comput.")`
8. `"every regular language is" "ALD" OR "REG is contained in ALD" OR "REG ⊆ ALD" OR "not ALD" "regular language"` *(hallucinated summary citing `dmtcs.406`; refuted by VoR PDF)*
9. `"Formal Languages and Compilation" OR "Crespi Reghizzi" "associative language" OR "stencil tree" OR "ALD"`
10. `site:arxiv.org ("associative language description" OR "associative language descriptions" OR "stencil tree" OR "dmtcs.406")`
11. `site:re.public.polimi.it OR site:iris.unisa.it OR site:air.unimi.it ("associative language descriptions" OR "stencil tree")`
12. `"Clearing Restarting Automata" ("ALD" OR "associative language" OR "stencil") pdf`
13. `"Towards a brain compatible theory of syntax based on local testability" "Crespi Reghizzi" OR "Braitenberg" pdf`

## 6. Disclosed Residuals (Recommended for Gate 3)
- `arXiv` API (`AX1`, `AX2`) returned `HTTP 429` (stopped immediately — retry in G3 once cooldown clears).
- `S2 /paper/search` returned `HTTP 429` (stopped immediately); `OpenAlex filter=cites:` skipped (daily `429`).
- `zbMATH` phrase search `ZB_ALD` timed out (`curl: 28`; `ZB_TI` & `ZB_AU` returned `200`: `Zbl 1152.68455`, `0988.68100`, `1042.68608`).
- Paywalled companion/related papers (not bypassed): `TCS 2002` (`10.1016/s0304-3975(00)00417-5`), `DLT 2001` (`10.1007/3-540-45446-2_11`), `Comp. Lang. 2000` (`10.1016/s0096-0551(01)00004-2`), `Inf. Comput. 2011` (`10.1016/j.ic.2011.07.001`), `TCS 2006` (`10.1016/j.tcs.2006.01.038`).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `anselmo-dmtcs406-reg-subset-ald`.
