# Gate 3 High-Vigilance Novelty & VoR Audit — `dujmovic-dmtcs315-track-layout-3col`

- **Verdict:** **PASS** — `0` prior proofs, disproofs, errata, retractions, or sibling collisions found across `2004–2026` for **Q1** (`(2,2)`-track graph recognition) or **Q3** (fixed-order `3`-track colouring) in Dujmović, Pór, & Wood, *DMTCS* **6:2** (2004), pp. 497–522, §8 p. 518. (**Q2**, `3`-track graph recognition, confirmed already credited to Bannister–Devanny–Dujmović–Eppstein–Wood, *Algorithmica* **81**(4):1561–1583, 2019 / online 2018, `arXiv:1506.09145v2`.)
- **Reviewer:** `watch-1` (independent Gate 3; independent of `scout-4`, `audit-2`, `check-2` [G1], `watch-2` [G2], `audit-3` [P1 #1], and `audit-6` [P1/P2 #2])
- **Target:** `targets/dujmovic-dmtcs315-track-layout-3col/` (`doi:10.46298/dmtcs.315`, `hal:hal-00959023` v1, `dmtcs:315`, `arXiv:cs/0407033v1`, `Zbl 1066.68095`; `22.07` years since acceptance `2004-12-02`)
- **Window (UTC):** `2026-12-27T00:52:27Z` – `2026-12-27T00:54:09Z`

## 1. VoR Visual Check, HAL, arXiv, Errata, License & Local Dedup

- **VoR landing (`https://dmtcs.episciences.org/315`):** `HTTP 200`, `200,314` B; errata regex scan (`errat|corrigend|retract|addend|withdraw`) returned `[]`; license `https://about.hal.science/hal-authorisation-v1` (exact match to `TARGET.md` and Crossref metadata).
- **VoR PDF (`https://dmtcs.episciences.org/315/pdf`):** `HTTP 200`, `255,240` B, **`26` pp.** (`pp. 497–522`), SHA-256 `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845` (exact match to `TARGET.md`).
- **Visual `page_image` verification (`high`):**
  - **PDF p. 1:** *Discrete Mathematics and Theoretical Computer Science* **6**, 2004, 497–522; *"Track Layouts of Graphs"* by Vida Dujmović, Attila Pór, and David R. Wood; `received November 4, 2003, revised September 7, 2004, accepted December 2, 2004`; footer `1365–8050 © 2004 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - **PDF p. 22 (printed p. 518), §8 *Computational Complexity*:** exact verbatim match to `TARGET.md` (*"Note that there is a simple linear time algorithm to recognise 2-track graphs. Is it $\mathcal{NP}$-complete to recognise $(2,2)$-track graphs? Is it $\mathcal{NP}$-complete to recognise $3$-track graphs? Given a vertex ordering $\sigma$ of a graph $G$, is it $\mathcal{NP}$-complete to test if $G$ has a $3$-colouring $\{V_1, V_2, V_3\}$ such that $\{(V_1, \sigma), (V_2, \sigma), (V_3, \sigma)\}$ is a track layout?"*).
- **HAL (`hal-00959023`):** `HTTP 200`, `version_i=1` (no `v2+`), `docType_s="ART"`, `publicationDateY_i=2004`, `licence_s="https://about.hal.science/hal-authorisation-v1/"`, `files_s=["https://inria.hal.science/hal-00959023/file/dm060221.pdf"]`.
- **`arXiv:cs/0407033` API (`updated 2026-12-27T00:22:36Z`):** latest remains **`cs/0407033v1`** (`2004-07-13T15:31:02Z`; no `v2+`); PDF fetched & verified (`28` pp., `402,757` B, `71,779` u8 B, `69,777` ch, SHA-256 `4ff2c389b2947c029b2ad1bfb628219864b1284543eba45248fa02f7207e5d98`, distinct from VoR).
- **Local deduplication:** `targets=3,400` (`sibs=['dujmovic-dmtcs315-track-layout-3col', 'eriksson-0401175-binary-polytope']` — **verified unrelated**: `eriksson-0401175-binary-polytope` is Nicholas Eriksson's *ISSAC 2004* / `arXiv:math/0401175v1` Conjecture 4 on homogeneous phylogenetic polytopes, only matching substring `0407033` in its bibliography); `CONTESTED.md`: `[]`; `RESULTS.md`: `dujmovic-dmtcs550-m3-equals-3` only (unrelated book thickness of $k$-trees).

## 2. Citation APIs & Deltas vs Gate 2 (`2026-12-27T00:22Z`)

All five citation/index APIs returned **`HTTP 200`** (closing G2's `CR 429` and `S2 /citations 429` residuals — all **`77/77`** S2 citing titles individually screened):

| Source | Target | HTTP | G3 Result | Δ vs G2 |
| --- | --- | :---: | --- | :---: |
| Crossref | `10.46298/dmtcs.315` | `200` | `refby=7`, `upd_to=None`, `upd_by=None`, issued `2004-01-01`, license `hal-authorisation-v1` (`am`/`vor`/`tdm`) | **closed** (G2 `429`) |
| OpenAlex single-work | `W1549363509` | `200` | `cb=76`, `retr=False`, `oa_status=diamond`, `upd=2026-12-24T06:58:32.768515`, `cby`: `2026:11, 2025:4, 2024:7, 2023:6` | `0` (`76 → 76`) |
| OpenAlex `cites:` | — | skipped | Shared-IP daily `429` exhaustion | — |
| OpenCitations v2 | `doi:10.46298/dmtcs.315` | `200` | `18` citing works | `0` (`18 → 18`) |
| Semantic Scholar `/citations` | `DOI:10.46298/dmtcs.315` | `200` | **`77/77` citing titles** (`offset=0`, `limit=100`, `next=None`); `0` Q1/Q3 resolving titles | **closed** (G2 `429`, `~59` unenumerated) |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 1066.68095`** (`links=['cs/0407033', '124871', '51669']`, `errata=None`) | `0` (confirmed) |

## 3. Mandatory Registries (`12/12` checked) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `dmtcs.315`, `hal-00959023`, `0407033`, `track layout`: `{}`; `3-track`: `4 open/1 outclaim/1 program/114 report` noise (Lonely runner, ETH, Erdős #1094/#684/#390); `dujmovic`: `IIS-O-5472` (nonrepetitive colourings, unrelated) |
| `lefttosolve.com` (`?q=` & **`/api/problems?q=`**) | `200` | `track+layout` (`total=3`), `3-track` (`total=35`), `dujmovic` (`total=4`) — all `0` Q1/Q3 hits (`planar-graph-maximum-track-number`, `planar-3-tree-maximum-track-number`, `e-track-number-planar`, `e-free-set-exponent`, `planar-graph-maximum-queue-number`, `fixed-angle-chain-flat-state-connected`, all `solved=False`; `mo-366028` circular track riddle unrelated) |
| `hexagonmath.org` live sitemaps (`sitemap.xml` → `pages`, `2609-0`..`2612-1`) | `200` (`10,690` live URLs) | `0` target hits (`22` regex matches are purely numeric `315` substrings in IDs `261x.xx315` / `2612.0315x`) |
| `hexagonmath.org` local snap (`hexagon_latest_2026-12-27_0016.json`) | `147,287` B | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `2` unrelated (`optimal-switching-curve-for-two-queue-polling`) |
| HAL (`/search/`) | `200` | `numFound=3`: self (`hal-00959023v1`) + `2` rail-interlocking model-checking papers (`hal-01591338`, `hal-01398649`) |
| Zenodo (`/api/records`) | `200` | `0` hits across all 3 quoted queries (`dmtcs.315`/`hal-00959023`/`cs/0407033`, `(2,2)-track`/`Track Layouts of Graphs`, `3-track layout`/`colouring`/`coloring`) |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits on both queries |
| DataCite (`/dois?...&state=findable,registered,draft`) | `200` | `10.46298/dmtcs.315`: `5/5` LIPIcs citers (all scanned in G2: `GD.2026.29`, `WADS.2025.29`, `STACS.2025.45`, `STACS.2025.56`, `GD.2024.19`); `"track layout" 3-track`: `22` noise (railway/audio/lunar sintering); `"(2,2)-track"`: `0` |
| GitHub Search (`repositories` / `issues`) | `200` / `403` | `repos=30,121` (top 10 unrelated 3D object tracking); `issues`: **`HTTP 403`** unauthenticated IP rate limit (disclosed, not retried) |
| arXiv API (`export.arxiv.org`) | `200` | `"(2,2)-track" OR "2-track thickness"`: `0`; `"track layout" AND "NP-complete"`: `1` (`1506.09145v2`, Q2 only, scanned in G2); `"3-track" AND "track layout"`: `0` |
| `tools/novelty_grep.py` | `873` files | `0` hits |
| Local catalogs (`palomar_181.xml`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`, `solved-conjectures/{CONTENTS,HISTORY}.md`) | local files | `0` hits across all five (`428,684` / `1,389,007` / `463,708` / `455,201` / `405,366` B; `FMS*.json` absent locally) |

## 4. Targeted `search_web` Queries (`6/6` returned)

1. `"(2,2)-track" OR "2-track 2-colour" OR "2-track 2-color" OR "two-track two-color" OR "fixed-order 3-track" OR "fixed-order three-track" graph` — defines $(k,t)$-track layout; notes Q1/Q2/Q3 historically open, no resolution found.
2. `"Dujmović" "Pór" "Wood" "Track Layouts of Graphs" ("NP-complete" OR "open problem" OR "fixed" OR "3-track" OR "three-track" OR "(2,2)")` — Bannister et al. (Q2) and planar track-number bounds only.
3. `("Bannister" OR "Eppstein" OR "Pupyrev" OR "Katheder" OR "Bekos" OR "Ueckerdt" OR "Kaufmann" OR "Klemz" OR "Angelini") ("track layout" OR "track-number" OR "3-track" OR "2-track") ("NP-complete" OR "NP-hard" OR "fixed ordering" OR "fixed-order" OR "recognition") 2015..2026` — Bannister et al. (*Algorithmica* 2019 / *GD 2016*) only.
4. `("2-track thickness" OR "two-track thickness" OR "mixed linear layout" OR "separated track" OR "queue-2" OR "2-queue") ("(2,2)-track" OR "Dujmovic" OR "Dujmović" OR "3-track colouring" OR "3-track coloring")` — Dujmović–Wood (2004, 2005) only.
5. `("Hasunuma" OR "Fulek" OR "Pach" OR "Tóth" OR "Rutter" OR "Chaplick" OR "Da Lozzo" OR "Angelini" OR "Bose" OR "Morin" OR "Joret" OR "Micek" OR "Hickingbotham") ("(2,2)-track" OR "fixed-order 3-track" OR "3-track colour" OR "3-track color" OR "2-track thickness" OR "track layout") ("NP-complete" OR "NP-hard" OR "complexity")` — clean.
6. `("Bekos" "Kaufmann" "Klute" "Pupyrev" "Raftopoulou" "Ueckerdt") OR ("Angelini" "Bekos" "Kaufmann" "Pfister" "Ueckerdt") ("track" OR "queue" OR "3-track" OR "(2,2)")` — 4-page planar book embedding & beyond-planarity density only.

## 5. Full-Text `PDFKit` Scans — `23` G3-New Distinct Non-VoR OA PDFs

All `23` files verified `%PDF-`, extracted via `PDFKit` (`extract_bin`; `has_p1=True`, `garbled=False` on all `23`), strict `64`-hex lowercase SHA-256 verified programmatically, pairwise unique, and disjoint from VoR (`bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845`), `arXiv:cs/0407033v1` (`4ff2c389b2947c029b2ad1bfb628219864b1284543eba45248fa02f7207e5d98`), and all `16` G2 PDFs.

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `arx_1607_01196.pdf` | 30 | 1,405,336 | 77,101 | 74,729 | `4c893f0292648a1f00b3b5c44d5f732c329b65dded41cb639acdd5e4a7df07a2` |
| `arx_1607_06444.pdf` | 28 | 908,852 | 95,086 | 93,297 | `ffd542c3e79b6bcf03271a5d3a96d4f3b3694b2c3283d2b091af5e13f5aa6ea7` |
| `arx_1708_02114.pdf` | 21 | 408,536 | 83,515 | 80,431 | `6c9fa28d2f8021566f5e916eadf2300c057c7a60cb7fcc8f4ff3f4dc8b01dbf2` |
| `arx_1708_04773.pdf` | 34 | 657,719 | 77,889 | 75,631 | `72e672bc7a2a5bc607c7e8adc3af31e2e675c62928407c623b1200fe4c55a38f` |
| `arx_1808_10841.pdf` | 18 | 1,061,776 | 46,743 | 45,340 | `c0393abb94228b174022b14e972dcf1053cee662a0aa988c07911bc6e54828f1` |
| `arx_1811_00816.pdf` | 17 | 1,032,331 | 51,626 | 50,393 | `f2f2a09152efc45b0ccf363a88e38421c0333c2c69f20821c3426523fb82b371` |
| `arx_1901_05594.pdf` | 16 | 431,552 | 44,167 | 41,789 | `1b8c7510dde9801cdbe8eb5daec0a6590b8d4f2c6a0b764c13c05e87c709b49b` |
| `arx_1903_05256.pdf` | 15 | 939,142 | 40,853 | 40,431 | `6f82471700f9899ff1d332e4fc81161be3779320a16426c5f525a4cfa32e4cf6` |
| `arx_1904_04791.pdf` | 47 | 1,236,178 | 140,265 | 137,087 | `c0174fce355f2b2de997248e44ac5ca3091b33066176da668f5d94426d0fdede` |
| `arx_1910_14153.pdf` | 15 | 788,188 | 42,499 | 41,848 | `9315af2ef0a452f7b16ec39623e102e86ebe05e3deea5e7bd1c00c3bdd722bdc` |
| `arx_2004_03571.pdf` | 15 | 952,828 | 32,514 | 31,642 | `3affd9649812ad113d2a2a568e11c5ce755fae9ba1ab861f181712718aeda5d3` |
| `arx_2011_04195.pdf` | 11 | 442,066 | 29,752 | 28,748 | `f9648c633d08a3f35d9950d1a61ead72f50845fcbc0aebd495f39d73bee08d79` |
| `arx_2106_08003.pdf` | 13 | 805,229 | 51,592 | 50,751 | `b2522a06fbbde43ec85aad6f69155e257436672110ed0dd8f8844a0ff5f8423f` |
| `arx_2208_12802.pdf` | 9 | 908,519 | 18,503 | 18,217 | `bceea3464df79b60cd9f87a5989c4386667c5ff8abfa04c8e1f44829c79d4828` |
| `arx_2305_16087.pdf` | 28 | 2,525,025 | 87,713 | 86,474 | `86c44f479714db98bbef4509cd1d9f7ac838976d7ba3459b7daa8f0ae6c42c47` |
| `arx_2309_02258.pdf` | 18 | 860,331 | 35,779 | 34,877 | `450d18a63e2b8e46b77914f419183d422c0d5ecaa4bb681afddafec764efe1f6` |
| `arx_2412_12786.pdf` | 39 | 1,179,016 | 130,032 | 128,502 | `f7159f1ce5108f6285350e7ecef7be02803cda99e2ed91df5292ca00c7cb8ff1` |
| `arx_2607_19968.pdf` | 38 | 1,979,023 | 117,117 | 113,220 | `6eb6579655c1660763dad820103f91ee0428c75eaaca1db3da4c098077bec5a6` |
| `arx_2611_14817.pdf` | 19 | 561,670 | 60,002 | 59,110 | `924552600173a20f5792647e3de8fd49e27ef04841bba8633e0e091568b002b7` |
| `arx_2612_26600.pdf` | 7 | 351,997 | 21,488 | 21,180 | `0ee65f0188615279e873063dc418e8c4381633d6f874e05a265859f1ff171ca5` |
| `dmtcs_317.pdf` | 20 | 170,225 | 48,237 | 47,372 | `5d0ac5339890671d6c4f56e59789e6652f08ee61773531abfc33367023362cba` |
| `dmtcs_352.pdf` | 14 | 168,723 | 29,691 | 28,701 | `bf513ddf70537ef1e1ce786f2b44c599bc72780439919c95af7cb6d39962c96c` |
| `dmtcs_434.pdf` | 8 | 120,042 | 15,762 | 15,421 | `d8aa1deae4c3fc1df10a265bd79e958d8a44935943bb412f7d7297287f3d9e27` |
| **G3-new total (`23` PDFs)** | **`480`** | **`19,894,304`** | **`1,377,926`** | **`1,345,191`** | — |
| **G2-only (excl. `cs/0407033v1`, `16` PDFs)** | **`390`** | **`22,511,482`** | **`1,194,484`** | **`1,167,136`** | — |
| **Combined disjoint (excl. `cs/0407033v1`, `39` PDFs)** | **`870`** | **`42,405,786`** | **`2,572,410`** | **`2,512,327`** | — |
| **G2-only (incl. `cs/0407033v1`, `17` PDFs)** | **`418`** | **`22,914,239`** | **`1,266,263`** | **`1,236,913`** | — |
| **Combined disjoint (incl. `cs/0407033v1`, `40` PDFs)** | **`898`** | **`42,808,543`** | **`2,644,189`** | **`2,582,104`** | — |

### Notable Scan Hits & Near Misses (All Cleared)

- **`arx_2412_12786.pdf`** (*Forbidden Patterns in Mixed Linear Layouts*, arXiv preprint of *LIPIcs.STACS.2025.45*): proves `NP-hardness` for fixed-order mixed linear layouts ($s \ge 2, q \ge 1$ or $s \ge 4, q \ge 0$) and $k \ge 4$ ordered matchings — distinct model (stack/queue pages on one spine, no vertex tracks); `0` Q1/Q3 hits.
- **`arx_1708_04773.pdf`** (*Thickness and Antithickness of Graphs*, 2017): discusses `2-track thickness` and `2-track antithickness` strictly for extremal edge counts $k(n-k)$ and the `2-claw` example; `0` recognition/complexity results for Q1 or Q3.
- **`arx_2612_26600.pdf`** (*Improved Bounds on the Track Number of Planar and Beyond-Planar Graphs*, **Dec 2026**): upper bounds via `3`-track layouts of individual bags; `0` Q1/Q3 hits.
- **`arx_1811_00816.pdf`** (*Planar Graphs of Bounded Degree have Constant Queue Number*, 2018): notes `2-track thickness` $O(\Delta^6)$ upper bound for bounded-degree bipartite planar graphs; `0` Q1/Q3 hits.
- **`arx_1607_06444.pdf`** / **`arx_1607_01196.pdf`** (*Drawing Graphs on Few Lines and Few Planes*): `NP`/`∃R`-hardness for $\rho^1_d, \rho^2_3$ (mentions improper track number in passing); `0` Q1/Q3 hits.
- **`dmtcs_317.pdf`** (*On Linear Layouts of Graphs*, Dujmović & Wood, *DMTCS* **6:2**, 2004): stack/queue/arch-number only (`Lemma 5`, `track` appears `4` times in passing); `0` Q1/Q3 hits.
- All other `16` G3-new PDFs (incl. `arx_2611_14817.pdf`, `arx_2607_19968.pdf`, `arx_2309_02258.pdf`, `arx_2305_16087.pdf`, `arx_2208_12802.pdf`, `arx_2106_08003.pdf`, `arx_2011_04195.pdf`, `arx_2004_03571.pdf`, `arx_1910_14153.pdf`, `arx_1904_04791.pdf`, `arx_1903_05256.pdf`, `arx_1901_05594.pdf`, `arx_1808_10841.pdf`, `arx_1708_02114.pdf`, `dmtcs_352.pdf`, `dmtcs_434.pdf`): `0` Q1/Q3 hits (upper bounds / citations to `doi:10.46298/dmtcs.315` only).

## 6. Disclosed Residuals & Hygiene

- **Blocks / missing / rate limits (never bypassed):** `arx_2401_16191` (`HTTP 404` on arXiv PDF); `ruor_24581` (*Stack Number, Track Number, and Layered Pathwidth*, uOttawa 2020 thesis, `244` B HTML shell); `GitHub Issues Search` `HTTP 403` (IP rate limit, not retried); `OpenAlex cites:` skipped (shared-IP daily `429`); `FMS*.json` absent locally.
- **Uninspected / paywalled citers (all `77/77` S2 titles screened):** `10.1007/s00453-022-01037-4`, `10.1007/978-3-030-68211-8_20`, `10.1093/ietfec/e91-a.9.2292` (2008 `(d+1,2)`-track subdivisions), `10.1007/978-3-540-89550-3_14` (2006 `(3,2)`-track subdivisions), plus paywalled `OCv2` citers `#1–#7` noted in G2 and older non-OA S2 titles (`Ordered Covering Numbers` 2020, `Layered Pathwidth and Graph Layouts` 2019, `Queue Layout of Planar 3-Tree` 2019, `Outerplanar Graphs and Trees on Tracks` 2005).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/dpw04_g3` deleted after programmatic 64-hex SHA verification.
- **Scope:** Fresh-date novelty & VoR audit only — does not review proof correctness (`audit-3` / `audit-6`).
