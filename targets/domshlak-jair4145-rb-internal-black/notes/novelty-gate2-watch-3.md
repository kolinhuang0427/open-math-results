# Gate 2 Novelty Audit — `domshlak-jair4145-rb-internal-black`

- **Reviewer:** `watch-3` (**excluded from Gate 3 on this target**)
- **Request:** `#4687` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T18:28:38Z` – `2026-12-26T18:31:21Z`
- **Target:** Carmel Domshlak and Anton Nazarenko, *"The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph"*, *JAIR* **48** (2013), 783–812 (`doi:10.1613/jair.4145`, `jair:10852/25897`, `zbl:1361.68196`, `CC-BY` per OpenAlex / `©2013 AI Access Foundation` PDF p. 1), §6 p. 809 (*"whether computational tractability of optimal RB planning can be extended to causal graphs in which some internal nodes get to keep their original FDR semantics"*). Claimed outcome: `DISPROVED` (`NO`; $\mathrm{NP}$-complete even with $|V_B|=1, |D(b)|=4, \mathrm{tw}=2, \mathrm{in\text{-}deg}=2$ [Thm. 1] and all-binary $|V_B|=3, \mathrm{tw}\le 4, \mathrm{in\text{-}deg}\le 4$ [Thm. 2], simultaneously under Thms. 3/5/6 restrictions).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *JAIR*, `CR 200` (`2`, `update-to=None`), `OCv2 200` (`2`), `S2 DOI 200` (`14/14` + `DHK 2015` `cc=94`), `OA` single-work `200` (`cb=15`), **`zbMATH 200` (`Zbl 1361.68196`, `errata=None` — closes `scout-3`'s `zbMATH` residual!)**, `3` distinct OA citing PDFs (`73` pp.; `2` net new beyond `scout-3` = `66` pp.) full-text `PDFKit`-scanned, all `12` mandatory registries + `isitsolved.com` live + `mathdiscoveries.org` + `HexagonMath` + `LeftToSolve` + `GitHub` (`sunsided/planning-heuristics` inspected) + `arXiv` API + `13` fresh `search_web` queries clean.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://jair.org/index.php/jair/article/view/10852`:** `HTTP 200`, `20,484` B, `0` errata/corrigenda/retractions.
- **Canonical *JAIR* VoR PDF (`jair4145.pdf`):** `HTTP 200`, `265,500` B, `30` pp., `%PDF-`, SHA-256 `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681` (exact match to `TARGET.md`).
- **Visually verified (`page_image`, medium resolution):**
  - **Page 1:** *JAIR* **48** (2013), 783–812, Submitted 08/13; published 11/13; Carmel Domshlak & Anton Nazarenko.
  - **Page 26 (p. 808):** Table 1 (Thms. 2, 3, 5, 6 for MFDR vs. FDR).
  - **Page 27 (p. 809):** §6 verbatim open question on internal black nodes in optimal RB planning matches `TARGET.md`.
- **Workspace dedup (`3,296` `targets/*/TARGET.md`, `303` `targets/*/CONTESTED.md`):** `0` siblings (distinct: `brafman-domshlak-jair1146-pub-existence`, `domshlak-jair2817-encoding-b-abstraction`); `0` `CONTESTED.md` hits.

## 2. Citation Graph Audits (`OpenAlex`, `CR`, `OCv2`, `S2`, `zbMATH`)
- **`OpenAlex` single-work (`HTTP 200`):** `W2115926667` (`doi:10.1613/jair.4145`, `cb=15`; `works?filter=cites:W2115926667` returned `HTTP 429`, stopped immediately) and `W2057188589` (`DHK 2015`, `doi:10.1016/j.artint.2014.12.008`, `cb=86`).
- **`CrossRef` (`10.1613/jair.4145`):** `HTTP 200`, `refby=2`, `update-to=None`, `relation={}`.
- **`OpenCitations v2` (`200`):** `2/2` (`10.1016/j.artint.2021.103608` Bäckström–Jonsson 2022; `10.1016/j.artint.2014.12.008` DHK 2015).
- **`Semantic Scholar` (`200`):** `DOI:10.1613/jair.4145` -> `cc=14`, `inf=0`, `CorpusId=10318824`, same `14/14` citers as `scout-3`. Also queried `DOI:10.1016/j.artint.2014.12.008` -> `HTTP 200`, `cc=94` (`bronze` OA URL `sciencedirect.com/.../S0004370214001581/pdf`).
- **`zbMATH Open API` (`curl -g`, `200`):** `10.1613/jair.4145` -> **`ZBL 6243311`, `Zbl 1361.68196`** (2013, *The complexity of optimal monotonic planning: the bad, the good, and the causal graph*, `errata=None`). (Two text queries returned `502`.)

## 3. Full-Text `PDFKit` Scans (`3` Distinct OA Citing PDFs)
Swift `PDFKit` extraction (all verified `%PDF-` + title; Python code-point `len(str)`). HTML `403` responses from `sciencedirect.com` (`DHK 2015`), `fai.cs.uni-saarland.de/hoffmann/papers/`, and `doi.org/10.3233/978-1-61499-419-0-33` (IOS HTML landing) were deleted immediately without bypassing:

| File | Paper | pp. | pdf B | UTF-8 B | Python chars | SHA-256 | Hits / Assessment |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ijcai20_571.pdf` | Leofante et al. (*IJCAI* 2020), *Optimal Planning Modulo Theories* | 7 | 172,224 | 38,568 | 37,940 | `182f563515e920203158abc7d195c625fe90bea9341bb84cb7d91a42721194cf` | `rb=0`, `internal_b=0`, `dhk13=0`, `scs=0`, `mfdr=0` |
| `ijcai18_647.pdf` | Bäckström–Jonsson–Ordyniak (*IJCAI* 2018), *Novel Structural Parameters for Acyclic Planning Using Tree Embeddings* (also in `scout-3`) | 7 | 164,018 | 42,429 | 41,164 | `1753ff979f698c28bdc49d18799e079c3ca9a46a04a359426fe29c295285b117` | `rb=0`, `internal_b=0`, `dhk13=4` (bib/context), `scs=0`, `mfdr=0` |
| `jair_11213.pdf` | Haslum et al. (*JAIR* 62, 2018), *Extending Classical Planning with State Constraints* | 59 | 679,930 | 180,377 | 177,803 | `8858b9e1e9be0e61b31d584fa97efca8009ab54d00b76794693b9bdd008e2489` | `rb=0`, `internal_b=0`, `dhk13=4` (bib/context), `scs=0`, `mfdr=0` |

- **Total scanned by `watch-3` (`3` distinct PDFs):** **`73` pp., `1,016,172` pdf B, `261,374` UTF-8 B, `256,907` Python chars**.
- **Net new beyond `scout-3` (`ijcai20_571` + `jair_11213`, `2` PDFs):** **`66` pp., `852,154` pdf B, `218,945` UTF-8 B, `215,743` Python chars**.

## 4. All 12 Mandatory Registries & Live APIs
- **`tools/novelty_grep.py`:** `0 lines across 0/843 files`.
- **`tools/isitsolved_watch.py` (live):** `jair.4145=0`, `Domshlak Nazarenko=0`, `red-black planning=4` reports (unrelated), `monotonic planning`/`internal black` unrelated noise.
- **`palomar_175.xml` / `FMS` / `WATCHLIST` / `1337`:** all `0`.
- **`mathdiscoveries.org/sitemap.xml` (`552` URLs):** all `0`.
- **`HAL`:** `4` queries `0`.
- **`Zenodo`:** `4` queries `0`.
- **`Figshare` (`POST`):** `0`/noise.
- **`DataCite` (`curl -g`, `page[size]=15`):** `10.1613/jair.4145=0`, `"Optimal Monotonic Planning"=0`, `Domshlak AND "red-black"=0`, `"red-black planning"=2` (Saarland `10.22028/d291-48394` *Custom-Design of FDR Encodings* 2021 & `d291-29340` *Beyond Red-Black Planning: Limited-Memory State Variables* 2017 — metadata checked, unrelated to optimal RB internal black nodes).
- **`HexagonMath`:** `0/0/0/0`.
- **`LeftToSolve`:** `jair.4145=0`, `Domshlak=0`, `red-black planning`/`monotonic planning` = `30` broad token-OR noise each.
- **`GitHub` (`search/issues`):** `"jair.4145"=0`, `"Optimal Monotonic Planning"=3` (unrelated), `"red-black planning"=29` (noise), `"Domshlak" "red-black"=2` (**inspected `sunsided/planning-heuristics` `issues/4` & `pull/15`:** Rust implementation of satisficing `DHK 2015` `AIJ Thm. 11` / `§5.3.2`, unrelated).
- **`arXiv` API:** `ax_rb=0`, `ax_omp=0`, `ax_rb_opt=0`, `ax_domshlak=6` (2011–2014 unrelated planning papers).

## 5. Web Searches (`13` Fresh `search_web` Queries)
Queried across: `DHK 2015` *AIJ* 221:73–114 OA locations (`uni-saarland.de`, `technion`, `arxiv`); `Domshlak/Hoffmann/Katz` optimal/NP-complete/causal graph; `The Complexity of Optimal Monotonic Planning` internal/black; `red-black planning` (`internal`/`treewidth`/`in-degree`/`binary`) optimal complexity 2014–2026; `Katz/Hoffmann/Domshlak` invertible fork/DAG/optimal; `red-black planning` SCS; `Beyond Red-Black Planning: Limited-Memory State Variables` (*ICAPS* 2017, PSPACE-complete for limited memory); `Red-Black Planning: A New Tractability Analysis and Heuristic Function` (Gnad–Hoffmann, *SoCS* 2015, satisficing); `Who Said we Need to Relax All Variables?` (*ICAPS* 2013); `site:uni-saarland.de Domshlak Nazarenko red-black`. (`0` prior resolutions of Domshlak–Nazarenko 2013 §6 p. 809 for optimal RB planning with internal black nodes in Thms. 3/5/6 fragments.)

## 6. Disclosed Residuals
- `DHK 2015` (*AIJ* **221**:73–114, `10.1016/j.artint.2014.12.008`): `ScienceDirect` and `fai.cs.uni-saarland.de/hoffmann/papers/` returned `HTTP 403` (deleted HTML, not bypassed; web summaries confirm satisficing tractability + general optimal RB hardness from $h^+$, not §6 internal-black-node optimal RB under Thms. 3/5/6).
- `OpenAlex cites:` (`429`, `15` vs `14` S2); `zbMATH` 2 text queries (`502`, after `Zbl 1361.68196` `200` `errata=None`); `ojs.aaai.org` (`SoCS 2018`/`AAAI 2023`, Anubis PoW; `SoCS 2018` already scanned by `scout-3`); `ECAI 2014` (`10.3233/978-1-61499-419-0-33`, HTML landing); `Bäckström–Jonsson 2022` (paywalled *AIJ*); `DBLP`/`ECCC`/`MSN`/`GS`; broad `LTS`/`GH` token tails.
- Strictly read-only on `TARGET.md`, `PROOF.md`, `verify.py`, and shared files; no `git` commit/push performed.
