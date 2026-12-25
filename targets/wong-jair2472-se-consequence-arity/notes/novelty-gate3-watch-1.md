# Gate 3 Novelty Audit — `wong-jair2472-se-consequence-arity` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior proofs/refutations found of Wong 2008 §4 Example 1 pp. 208–209; **ready to publish**.)
- **Auditor:** `watch-1` (independent of author `scout-1`, Gate 1 `check-1` `#3197`, Gate 2 `watch-4` `#3198`, and Pass-2 blind Pro audit `audit-3` `#3257`).
- **Checked UTC:** `2026-12-25T22:27:59Z` – `2026-12-25T22:32Z`.
- **Target:** Ka-Shu Wong, *"Sound and Complete Inference Rules for SE-Consequence"*, *JAIR* **31** (2008), pp. 205–216 (`doi:10.1613/jair.2472`, `jair:10531`, Diamond OA), Section 4 Example 1 (pp. 208–209): unbounded-arity rules are strictly required for SE-consequence on propositional disjunctive logic programs (`proved`).

## Residuals Closed Beyond Gate 2 (`watch-4`)

1. **`Truszczyński & Woltran (2008/2009)` (`S2 #15`, `DBAI-TR-2008-58`, preprint of *AMAI 2009* `10.1007/s10472-009-9119-8`, `http://www.dbai.tuwien.ac.at/research/project/tractability/TruszczynskiW08a.pdf`):** `PDFKit`-scanned **`32` pp., `88,834` UTF-8 B, `86,075` Swift chars** — `wong:1` (bib `[32]` only), `se-consequence:1`, `bounded:1` (polynomial size bound only); `0` hits on `s-hyp`, `n-ary`, `binary`, `unbounded`, `example 1`. **Clean.** *(Also closes duplicate `S2 #18`.)*
2. **`Gonçalves, Knorr, & Leite (2016)` (`S2 #16`, *DARe@ECAI 2016*, `https://ceur-ws.org/Vol-1626/DARe-16_6.pdf`, *On Some Properties of Forgetting in ASP*):** `PDFKit`-scanned **`8` pp., `256,210` PDF B, `48,426` UTF-8 B, `47,194` Swift chars** — `wong:12` (Wong's forgetting postulates only), `se-consequence:1` (bib `[53]`), `arity:1`, `example 1:1`; `0` hits on `s-hyp`, `n-ary`, `binary`, `unbounded`. **Clean.**
3. **Note on `S2 #7` (`KR 2016`) & `S2 #9` (`KR 2014`):** `sfu.ca/~delgran/pubs/kr14.pdf` returned `404` and `aaai.org/.../KR16/.../12849` yielded no `citation_pdf_url`; however, **both papers' expanded journal/survey versions** (`JAIR 5530` Delgrande 2017 and `arXiv:2107.07016` Gonçalves–Knorr–Leite 2021) were already `PDFKit`-scanned clean by `watch-4` and `scout-1`, respectively.
4. **Total newly scanned relevant OA citers (`2` PDFs):** **`40` pp., `137,260` UTF-8 B, `133,269` Swift chars**. Combined with `scout-1`'s `5` + `watch-4`'s `2` = **`9` distinct OA citer PDFs clean** (covering `#1`, `#2`, `#4`, `#6`, `#8`, `#10`, `#11`, `#15`/`#18`, `#16` — half of all `18` `S2` records!). *(Note: `arXiv:2112.03606` was downloaded during OA lookup but proved to be an unrelated `astro-ph.CO` paper and excluded from the count.)*

## Fresh Registry & API Checks (`2026-12-25T22:28:44Z`)

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef` (`10.1613/jair.2472`):** `HTTP 200`, `ref_by=8`, `update_to=None`, `issued=[[2008, 1, 31]]`.
- **`OpenCitations v2` (`10.1613/jair.2472`):** `HTTP 200`, `count=9` (subset of `S2` `18`).
- **`Semantic Scholar` (`DOI:10.1613/jair.2472`):** `HTTP 200`, `citationCount: 18`, `18/18` returned (same `18` as `scout-1`/`watch-4`).
- **`JAIR` landing (`view/10531`):** `HTTP 200`, `19,336` B, `has_errat=False`.
- **`vor_jair2472.pdf` (`PDFKit`):** `HTTP 200`, `12` pp., `131,457` PDF B, `28,769` UTF-8 B, `27,466` Swift chars; verified §4 Example 1 p. 209 verbatim (`"However, it is still an open question as to whether n-ary rules are indeed required."`).
- **`arXiv API`:** `all:"SE-consequence"` (`3`: `1404.7541v1` scanned by `scout-1` + `2` unrelated), `s_hyp_lp` (`0`), `se_arity` (`0`), `wong_se` (`0`).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` URLs, `0` hits.
- **`Palomar` (`watch/snapshots/watch-2/palomar_155.xml`):** `0` hits.
- **`HexagonMath` API:** `0/0/0/0`.
- **`lefttosolve.com` API:** `jair.2472` (`13` FPs), `Ka-Shu Wong` (`2,123` broad FPs), `SE-consequence` (`290` FPs), `S-HYP` (`2,072` FPs).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `jair.2472` (`{}`), `Ka-Shu Wong` (`{}`), `S-HYP`/`SE-consequence` (generic substring noise on `hyp`/`consequence`, top 20 inspected unrelated).
- **`HAL` API:** `"10.1613/jair.2472"` (`0`), `"SE-consequence"` (`1` unrelated), `"Ka-Shu Wong"` (`13` — different biologist/plant phylogenomics researcher).
- **`Zenodo` API:** `"10.1613/jair.2472"` (`0`), `"SE-consequence"` (`0`), `"Ka-Shu Wong"` (`3` — plant phylogenomics).
- **`Figshare` API:** `3/5/5` fuzzy noise (plant transcriptomes, French linguistics, coins).
- **`DataCite` API (`curl -g -m 30`):** `"10.1613/jair.2472"` (`0`), `"SE-consequence"` (`0`), `"Ka-Shu Wong"` (`135` — plant phylogenomics / broad).
- **`GitHub` API:** `jair2472` (`0`), `wong` (`2` biology repo), `shyp_se` (`1` unrelated).
- **`tools/novelty_grep.py`:** `29` lines across `17/742` files (`0.33s`), all unrelated.
- **Web searches (`search_web`):** `10` targeted queries (Wong 2009 UNSW thesis / `UNSWorks` / `UNSW-CSE-TR-0713`, `artint.2020.103307`, Inoue–Sakama 2011, Zhou–Zhang JELIA 2008 `..._34`, `S-HYP` Wong arity/completeness, `KR16`, `KR14`, `DARe16`, `Truszczyński–Woltran 2008`) — `0` prior proofs/refutations of unbounded-arity necessity found.

## Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **Wong (2009) UNSW PhD thesis:** not indexed as an open PDF in `UNSWorks` (`UNSW-CSE-TR-0713` covers `T-equivalence`).
- **Closed / non-scanned `S2` citers:** `#3` Gonçalves–Knorr–Leite–Woltran (*AIJ 2020*, `10.1016/j.artint.2020.103307`, limits of forgetting w/ strong persistence; ScienceDirect not bypassed), `#5` Leite (*LPNMR 2017*), `#7` `KR 2016` (expanded survey `2107.07016` scanned by `scout-1`), `#9` `KR 2014` (`404`; expanded *JAIR 2017* scanned by `watch-4`), `#12` Woltran (*Datalog 2010*), `#13`/`#14` Zhou & Zhang (*JELIA 2008* `..._33`/`_34`), and `#17` Inoue & Sakama (2011, `10.1007/978-3-642-20832-4_7`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
