# Gate 2 Independent Novelty & VoR Check — `dujmovic-dmtcs315-track-layout-3col`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2004–2026` for **Q1** [`(2,2)`-track recognition] or **Q3** [fixed-order `3`-track colouring] in Dujmović, Pór, & Wood *DMTCS* **6:2** (2004), §8 p. 518; **Q2** [`3`-track recognition] confirmed previously resolved as $\mathsf{NP}$-complete by Bannister et al. *Algorithmica* **81(4)**, pp. 1561–1583, 2019 / online 2018, `arXiv:1506.09145v2`)
- **Reviewer:** `watch-2` (`watch-2` is **excluded from Gate 3** on this target)
- **Target:** `targets/dujmovic-dmtcs315-track-layout-3col/` (*DMTCS* **6:2** (2004), pp. 497–522, §8 *Computational Complexity* p. 518 / PDF p. 22; `doi:10.46298/dmtcs.315`, `hal:hal-00959023` v1, `dmtcs:315`, `arXiv:cs/0407033v1`, `Zbl 1066.68095`)
- **Window (UTC):** `2026-12-27T00:22:11Z` – `2026-12-27T00:27:17Z`

## 1. VoR, HAL, arXiv, Errata, Verbatim §8 Check & Local Dedup

- **VoR landing (`https://dmtcs.episciences.org/315`):** `HTTP 200`, `200,230` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; `datePublished: 2004-01-01`, `dateModified: 2026-11-20`, license `https://about.hal.science/hal-authorisation-v1`.
- **VoR PDF (`https://dmtcs.episciences.org/315/pdf`):** `HTTP 200`, **`255,240` B**, **`26` pp.** (exact match to published `pp. 497–522`; `72,113` UTF-8 B / `70,061` chars via Swift `PDFKit`).
- **VoR SHA-256:** `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845` (exact match to `TARGET.md:9`).
- **Visual verification (`p1.png`, `p22.png`):**
  - PDF p. 1: *Discrete Mathematics and Theoretical Computer Science* **6**, 2004, 497–522; *"Track Layouts of Graphs"* by Vida Dujmović, Attila Pór, and David R. Wood; `received November 4, 2003, revised September 7, 2004, accepted December 2, 2004`; footer `1365–8050 © 2004 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - PDF p. 22 (printed p. 518), §8 *Computational Complexity*, verbatim: *"We conclude with some open problems regarding the computational complexity of determining whether a given graph admits a particular type of track layout. Note that there is a simple linear time algorithm to recognise 2-track graphs. Is it $\mathcal{NP}$-complete to recognise $(2,2)$-track graphs? Is it $\mathcal{NP}$-complete to recognise $3$-track graphs? Given a vertex ordering $\sigma$ of a graph $G$, is it $\mathcal{NP}$-complete to test if $G$ has a $3$-colouring $\{V_1,V_2,V_3\}$ such that $\{(V_1,\sigma),(V_2,\sigma),(V_3,\sigma)\}$ is a track layout?"* (Exact match to `TARGET.md:27` and `pro-attack-audit-2.md:16`.)
  - Definitions (§1 PDF p. 2 / p. 498: proper vertex $t$-colouring, total order $<_i$, X-crossing, edge $k$-colouring, $(k,t)$-track layout; §5 Lemma 16 PDF p. 15 / p. 511: nested or interleaved-opposite X-crossing criterion for fixed $\sigma$) match `pro-attack-audit-2.md` §2.
- **HAL record (`hal-00959023`):** `HTTP 200`, `version_i=1` (no `v2+`), `status_i=11`, `page_s="497-522"`, `volume_s="Vol. 6 no. 2"`, `submittedDate_s="2014-03-13 17:06:46"`, `modifiedDate_s="2026-09-17 03:31:49"`, `licence_s="https://about.hal.science/hal-authorisation-v1/"`.
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=cs/0407033` returns `HTTP 200`, latest **`cs/0407033v1`** (`2004-07-13`; no `v2+`; `28` pp., `402,757` B, SHA-256 `4ff2c389b2947c029b2ad1bfb628219864b1284543eba45248fa02f7207e5d98`, distinct from VoR; excluded from non-VoR citing PDF totals).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:** `3,387` sibling `TARGET.md` `0` dupes, `RESULTS.md` `0`, `CONTESTED.md` (`303`) `0`.
- **Minor bibliographic note:** *Algorithmica* publication of Bannister–Devanny–Dujmović–Eppstein–Wood (`10.1007/s00453-018-0487-5`, `arXiv:1506.09145v2`) is online **2018** / print vol. **81(4)** pp. 1561–1583, **2019** (`TARGET.md` says `2018`, `pro-attack-audit-2.md` says `2019`; both refer to the same paper). Heath & Rosenberg (1992) verified via web search: *"Laying Out Graphs Using Queues"*, *SIAM J. Comput.* **21(5)**, pp. 927–958 (`doi:10.1137/0221055`), introduced $k$-queue layouts and proved `1`-queue graph recognition is $\mathsf{NP}$-complete.

## 2. Citation Checks (`2004–2026`)

| Source | Target | HTTP | Result | Notes |
| --- | --- | :---: | :---: | --- |
| Crossref | `10.46298/dmtcs.315` | `429` | stopped | Shared-IP rate limit; no retries |
| OpenAlex single-work | `W1549363509` | `200` | `cb=76` | `retr=False`, `diamond`, `upd=2026-12-24`, `cby`: `2026:11`, `2025:4`, `2024:7`, `2023:6` |
| OpenAlex search / `cites:` | — | `429` / skipped | stopped | Hit `429` on search; `cites:` skipped |
| Semantic Scholar DOI | `10.46298/dmtcs.315` | `200` | `cc=77` | `CorpusId 2381269`, `MAG 2950447537`, `DBLP journals/corr/cs-DM-0407033` |
| Semantic Scholar `/citations` | `baa56832…f05` | `429` | stopped | Shared-IP rate limit; no retries |
| OpenCitations v2 | `doi:10.46298/dmtcs.315` | `200` | **`18`** | **All `18/18` identified** (10 via OA PDF scans below + 8 titled via `search_web`, `0` Q1/Q3 hits) |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 1066.68095`** | `errata=None`, links `cs/0407033`, `eudml:124871`, `emis:51669` |

**Non-PDF `OCv2` citing DOIs (all `8` titled & screened):**
1. `10.1007/978-3-031-81414-3_16` (2025) — Gorelov, *"Lifting Maps Between Graphs to Embeddings"* (unrelated)
2. `10.1007/978-3-031-49272-3_11` (2023) — Bachmann, Rutter, & Stumpf, *"On 3-Coloring Circle Graphs"*, *GD 2023* LNCS 14465 pp. 152–160 (unrelated; circle-graph 3-col / 3-page book)
3. `10.1007/978-3-031-22203-0_25` (2023) — Pupyrev, *"Queue Layouts of Two-Dimensional Posets"*, *GD 2022* LNCS 13764 pp. 353–360 (unrelated)
4. `10.1007/s00493-021-4585-7` (2022) — Dujmović, Eppstein, Hickingbotham, Morin, & Wood, *"Stack-Number is Not Bounded by Queue-Number"*, *Combinatorica* **42** pp. 151–164 (unrelated)
5. `10.1007/978-3-030-92931-2_20` (2022) — Bekos, Gronemann, & Raftopoulou, *"On the Queue Number of Planar Graphs"*, *GD 2021* LNCS 13180 (unrelated)
6. `10.1016/j.jctb.2017.05.006` (2017) — Dujmović, Morin, & Wood, *"Layered separators in minor-closed graph classes with applications"*, *JCTB* **127** pp. 111–147 (unrelated)
7. `10.1016/j.ejc.2011.09.008` (2012) — Nešetřil, Ossona de Mendez, & Wood, *"Characterisations and examples of graph classes with bounded expansion"*, *EJC* **33(3)** pp. 350–373 (unrelated)
8. `10.1007/978-3-540-31843-9_15` (2005) — Dujmović & Wood, *"Layouts of Graph Subdivisions"*, *GD 2004* LNCS 3383 pp. 133–143 (journal version *DMTCS* **7** 2005 `dmtcs.346` scanned below)

*(Note: the remaining `10` `OCv2` records map to PDFs scanned in §5: `10.1007/s00453-025-01351-7` = `2312.05010`, `10.1016/j.tcs.2026.115811` = `2409.01889`, `2312.05010`, `2409.01889`, `2506.23943`, `2511.09707`, `10.1137/1.9781611978964.6` = SOSA 2026 version of `2511.09707`, `10.7155/jgaa.00630` / `10.1007/978-3-319-62127-2_23` = WADS 2017/JGAA 2023 companion to `1908.07647v1`.)*

## 3. Mandatory Registries (`12/12`) & Local Catalogs

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `dmtcs.315`: `0`; `hal-00959023`: `0`; `track layout`: `0`; `3-track`: `4 open / 1 outclaim / 1 program / 114 report` (unrelated; `0` lines match `track`/`layout`/`queue`/`dujmov`) |
| `lefttosolve.com` | `200` | `0` problem links for `track+layout`, `3-track`, `queue+layout` |
| `hexagonmath.org` (live sitemaps + snap `0016`) | `200` (`10,636` live URLs; `147,287` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `2` hits (`optimal-switching-curve-for-two-queue-polling`, queueing theory — unrelated) |
| Zenodo (`/api/records`) | `200` | `0` hits on tight queries (`"2,2-track" OR "(2,2)-track"`, `"3-track layout" OR "3-track graph" OR "three-track layout"`, `"Track Layouts of Graphs"`, `"dmtcs.315" OR "hal-00959023"`) |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits on `"(2,2)-track"` and `"dmtcs.315" OR "hal-00959023"`; broad queries (`10` each) unrelated Dec 2026 uploads |
| DataCite (`/dois`) | `200` | **`5` LIPIcs citers** of `10.46298/dmtcs.315` (all `5` PDFs scanned in §5); `0` for `"track layout" "3-track"` and `"(2,2)-track"` |
| HAL (`/search/`) | `200` | `1` self (`hal-00959023`); `0` for `"fixed-order" AND "track layout"`; `2` rail-interlocking false positives |
| GitHub Issues Search | `200` | `8` random slash-tokenized false positives (`dmtcs.315`/`hal-00959023`/`cs/0407033`, none relevant); `22,989` audio-track noise on `"track layout" "3-track"` |
| arXiv API (`export.arxiv.org`) | `200` | `cs/0407033v1` (self); `ARX_track22`: `2` entries (`1506.09145v2`, `1302.0304v1`, both scanned); `ARX_3track`: `25` M/G/1 queueing noise |
| `tools/novelty_grep.py` | `873` files | `0` hits |
| Local catalogs (`palomar_181.xml`, `FMS`, `watch/WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four (`431,307` / `513,061` / `1,392,642` / `467,872` B) |

## 4. Targeted `search_web` Queries (`14/14` returned)

1. `"(2,2)-track" OR "two-track thickness" OR "2-track thickness" OR "separated 2-queue" recognition "NP-complete"` — clean
2. `"3-track colouring" OR "3-track coloring" "vertex ordering" OR "fixed order" OR "fixed ordering" "track layout" "NP-complete"` — cites Bannister et al. (`3`-track) only
3. `"Dujmović" "Pór" "Wood" "Track layouts of graphs" ("(2,2)-track" OR "3-track" OR "fixed" OR "open problem") 2005..2026` — clean
4. `"1-queue" "twin" OR "subdivision" "S_3" OR "three degree-2" "track layout" OR "separated" "2-queue"` — points to `dmtcs.346` (`DW2005`, scanned below)
5. `"recognise (2,2)-track" OR "recognize (2,2)-track" OR "(2,2)-track graphs" OR "recognizing (2,2)-track"` — clean
6. `"separated 2-queue" OR "separated two-queue" OR "separated 2-stack" OR "2-track thickness" "NP-complete" OR "complexity" OR "recogn"` — clean
7. `"Track Layouts, Layered Path Decompositions, and Leveled Planarity" "Algorithmica" 2019 OR 2018 "1561"` — confirmed *Algorithmica* **81(4)**:1561–1583 (2019, online 2018)
8. `"Stacks, Queues and Tracks: Layouts of Graph Subdivisions" "Dujmović" "Wood" "DMTCS"` — confirmed *DMTCS* **7**:155–202 (2005)
9. `"2409.17776" "Transforming Stacks into Queues" "STACS" 2025` — STACS 2025 (`LIPIcs.STACS.2025.56`, scanned below)
10. `"Heath" "Rosenberg" "Laying Out Graphs Using Queues" "1992" "1-queue" "NP-complete" "927"` — confirmed *SIAM J. Comput.* **21(5)**:927–958 (1992)
11. `"fixed" "vertex ordering" "track layout" "3-coloring" OR "3-colouring" OR "three-track" OR "3-track"` — clean
12. `"ordered" "3-track" OR "ordered track layout" OR "fixed-order" "track layout" OR "improper track" "complexity"` — clean
13. `"2-track thickness" "2" OR "two" "graph" "NP-complete" OR "polynomial" OR "recognition" OR "bipartite"` — **debunked AI-summary conflation:** summary claimed *"recognizing k-track graphs for any fixed k >= 2 (including Gyárfás and West) is NP-complete"*, which conflates *track-interval* graphs (Gyárfás & West) with *track layouts* (`2`-track = forest of caterpillars, linear-time per DPW04 Lemma 1 & §8 p. 518)
14. `"separated" "queue" "NP-complete" "bipartite" OR "2-layer" "2-track" "NP-complete"` — clean (fixed-order separated pure stack/queue is polytime; unfixed $(2,2)$-track recognition not resolved)

*(Also ran 5 DOI-lookup `search_web` queries for the `OCv2` DOIs listed in §2 — `19` total `search_web` calls.)*

## 5. Non-VoR OA PDFs `PDFKit`-Scanned (`16` Distinct SHA-256, `0` Overlap w/ VoR or `cs/0407033v1`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1302_0304v1.pdf` | 11 | 469,466 | 27,730 | 27,228 | `26796c3e2e27b8eca2700fe775dcca04775921d13a54620fb9513b380fe00239` | *Graph Layouts via Layered Separators* (2013) — `0` Q1/Q3 |
| `ax_1506_09145v2.pdf` | 29 | 1,172,336 | 57,691 | 57,088 | `2e498f60090aa19798af91097b0f346ff449c5aee1fc48662f9b7aa7ff518f5f` | Bannister et al. (*Algorithmica* 2019) — resolves **Q2 only**; `0` `(2,2)` / fixed-order 3-col |
| `ax_1908_07647v1.pdf` | 10 | 592,817 | 25,709 | 25,102 | `d48c763a8ccb095d1abd347f228dee30ba50808a4a65c4cdf8de2cbb9bb632fc` | Chaplick et al. (2019, line/plane cover) — cites Q2 only; `0` Q1/Q3 |
| `ax_2312_05010.pdf` | 27 | 4,398,735 | 95,715 | 93,527 | `1e385bd774a6715bd47030e0a47ff539aa6c7d3c3e896d59cfb7fecb866c0936` | *Geometric Thickness of Multigraphs* (2024) — biblio cite only |
| `ax_2409_01889.pdf` | 42 | 1,775,033 | 146,795 | 143,303 | `b048c9479d39363ab9676844a467a35459af9b373245878c407a63a139a55938` | *Weakly Leveled Planarity w/ Bounded Span* (2024) — `s`-span LP, `0` Q1/Q3 |
| `ax_2409_17776.pdf` | 20 | 1,465,885 | 60,886 | 59,672 | `a3de786047e469e86582f140aacf094c59861b9115c59599498f1513a7e7c689` | Katheder et al. (2025 preprint) — separated mixed/stack/queue bounds, `0` Q1/Q3 |
| `ax_2506_23943.pdf` | 31 | 1,292,578 | 103,966 | 101,341 | `e0fd40ef5873c94eefe23fb46943096bff15daa199ff43a01521adfe4336da36` | *Linear Layouts w/ Priority Queues* (2025 preprint) — fixed-order PQ, `0` Q1/Q3 |
| `ax_2511_09707.pdf` | 19 | 907,518 | 58,671 | 56,958 | `1c465ed37520d635a36268e19861d5057e4518f17d45a800ec866829538bda89` | *3-Coloring Circle Graphs* (2025/SOSA 2026) — 3-page book, `0` Q1/Q3 |
| `ax_2607_24297.pdf` | 53 | 2,935,782 | 161,144 | 156,105 | `5d72365b09803effdac8f472d08d39ac2dafed178030cc87e3a7aeac237ee85a` | Bekos et al. (Dec 2026, *Outerplanar 1-Queue*) — `0` Q1/Q3 |
| `ax_2608_27096.pdf` | 13 | 753,253 | 37,833 | 36,798 | `03888cd22b7d7c6cd3acff51847198deefafa95d51ae6ecb6104a72c558c8e57` | *Product Structure Meets Track Layouts* (Aug 2026) — upper bounds only, `0` Q1/Q3 |
| `dmtcs_346_dw05.pdf` | 48 | 518,851 | 135,409 | 131,311 | `254c3bafa71cddea88b84338690da39b9e1750cd8da0ad621bd6606b624a3f95` | Dujmović–Wood (*DMTCS* **7** 2005) — defines `2`-track thickness $\theta_2(G)$ & `(2,2)`-track $\implies$ planar (Thm. 22), `0` Q1/Q3 complexity |
| `lipics_lipics_gd_2024_19.pdf` | 19 | 1,261,790 | 62,564 | 61,450 | `e13d276ba91e44f49b3c0e3996d4113bc9bd6af290239d8997dfafbaa04a21e5` | *LIPIcs.GD.2024.19* (published `2409.01889`) — `0` Q1/Q3 |
| `lipics_lipics_gd_2026_29.pdf` | 12 | 1,338,523 | 31,776 | 31,600 | `522416d4a3ca0c690c315573ce962b788a9de03f38aa059396d3da4147aa67b1` | *LIPIcs.GD.2026.29* (Circle Graph 3-Coloring) — biblio cite only |
| `lipics_lipics_stacs_2025_45.pdf` | 21 | 1,028,814 | 75,458 | 74,783 | `e6cf5cbe24a305bef87467cb7eaa9fd95b6d07cd7dd4dc17ceb2eb12c6a2d3a6` | *LIPIcs.STACS.2025.45* (*Forbidden Patterns in Mixed Linear Layouts*) — `0` Q1/Q3 |
| `lipics_lipics_stacs_2025_56.pdf` | 18 | 1,437,204 | 54,827 | 53,780 | `904d4b3a713179dc1069ab20fd21d666262eed132d97da14151ee2acdba6109e` | *LIPIcs.STACS.2025.56* (published `2409.17776`) — fixed-order separated pure stack/queue only, `0` Q1/Q3 |
| `lipics_lipics_wads_2025_29.pdf` | 17 | 1,162,897 | 58,310 | 57,090 | `9b353159db986d3b142de532897c4b054f67cf40cb8e4be751a7c7fc864e64ee` | *LIPIcs.WADS.2025.29* (published `2506.23943`) — §6 fixed-order PQ, `0` Q1/Q3 |
| **Total (`16` PDFs)** | **`390`** | **`22,511,482`** | **`1,194,484`** | **`1,167,136`** | — | **`0` Q1/Q3 resolving hits (`0` overlap w/ VoR or `cs/0407033v1`)** |

## 6. Disclosed Residuals & Hygiene

- **Rate-limited / skipped APIs:** Crossref (`429`), OpenAlex search (`429`), OpenAlex `filter=cites:` (skipped, daily `429`), Semantic Scholar `/citations` (`429`; `cc=77` obtained via single DOI query, leaving `~59` S2 citers beyond the `18` `OCv2` + `16` scanned PDFs unenumerated individually); `zbMATH` DOI lookups failed/returned empty on Springer/Elsevier/SIAM/JGAA DOIs (`0` issues for target's own `Zbl 1066.68095`).
- **Uninspected / non-OA:** `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` not directly queried; paywalled full texts of Springer/Elsevier/SIAM `OCv2` citers (`#1–#7` in §2) screened by title/venue/web snippets only; `notes/novelty-scout-4.md` did not exist in target dir.
- **Unmodified:** `TARGET.md`, `verify.py`, `notes/pro-attack-audit-2.md`, `notes/verify_attack_audit2.py` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/dmtcs315_g2` deleted after programmatic 64-hex SHA verification.
- **Scope:** Gate 2 novelty and VoR verification only — does not audit the mathematical proofs in `notes/pro-attack-audit-2.md` / `notes/verify_attack_audit2.py`.
