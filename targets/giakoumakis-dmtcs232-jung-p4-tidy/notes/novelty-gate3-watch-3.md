# Gate 3 Independent Prior-Art & Novelty Check — `giakoumakis-dmtcs232-jung-p4-tidy`

- **Reviewer:** `watch-3` (strictly independent Gate 3; excluded nothing on this target — did **not** rely on prior Gate 2 PDFs or prior `notes/novelty-*` / `prior-art-*` files)
- **Target:** `targets/giakoumakis-dmtcs232-jung-p4-tidy/`
- **Primary Source:** V. Giakoumakis, F. Roussel, and H. Thuillier, *"On $P_4$-tidy graphs"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **1**, No. 1 (1997), pp. 17–41 (`doi:10.46298/dmtcs.232`, `hal:hal-00955688` v1, `Zbl 0930.05073`)
- **UTC Window:** `2026-12-27T07:57:42Z` – `2026-12-27T08:04:08Z`
- **Verdict:** **`G3_PASS`** (`0` prior proofs, `0` exact `IFF` characterizations of Jung $P_4$-tidy graphs, `0` published §3.4 errata found across all searched sources, registries, local snapshots, and `23` unique disjoint non-self non-VoR OA PDFs; residuals disclosed below)

## 1. Independent VoR Verification

- **Landing page:** `https://dmtcs.episciences.org/232` (`HTTP 200`, `263,253` B raw / `263,105` B text): confirms `doi:10.46298/dmtcs.232`, `hal-00955688v1` (no `v2+`), license metadata `https://about.hal.science/hal-authorisation-v1/`, and `0` errata/corrigenda/retractions.
- **VoR PDF:** `https://dmtcs.episciences.org/232/pdf` (`HTTP 200`, `150,118` B, `%PDF-`, `25` pages == published `pp. 17–41`, `62,988` UTF-8 B, `61,375` chars, SHA-256 `eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce`).
  - Visually inspected **PDF p. 1**: masthead *Discrete Mathematics and Theoretical Computer Science* **1**, (1997), 17–41; footer `1365–8050 © 1997 Chapman & Hall`.
  - Visually inspected **PDF p. 23** (printed **p. 39**), **Problem** verbatim: *"Characterize the family of Jung $P_4$-tidy graphs (determine more precisely $B$ such that $G$ is a Jung graph if and only if $B(G) = \mathrm{TRUE}$)."*
  - Independently inspected extracted §3.4 text (PDF pp. 18–23, printed pp. 34–39), confirming the §3.4 issues addressed by `PROOF.md`: swapped Case 1 (parallel) vs Case 2 (series) formulas on p. 34; printed $s(\overline{P_5}) = s(C_5) = 2$ on p. 34; `s(H_2) = 1` omitting `s(H_2) \le 0` in `3.2.1.4` and omitted $K$-replaced-by-$S_2$ subcases (`3.2.1.5`/`3.2.2.5`) on pp. 34–39; missing `+1` typo on $\rho(H_2)$ in `3.2.2.2` (p. 37); and Claim 3.2(c) path defect for $y = s_1$ / $y \in \{s_3, \dots, s_l\}$ (pp. 38–39).
- **HAL self-deposit:** `hal-00955688` (`status_i=11`, `producedDateY_i=1997`, `v1` only). Single GET to `https://hal.science/hal-00955688v1/document` returned Anubis anti-bot HTML (`200`, `12,542` B, `anubis=True`) — skipped and not bypassed.

## 2. Citation Graph & Metadata Checks

- **Crossref (`doi:10.46298/dmtcs.232`):** `HTTP 200`, `is-referenced-by-count=53`, `update-to=None`, `updated-by=None`, `assertion=None` (`0` errata/retraction).
- **OpenAlex (`W2145937415`):** `HTTP 200`, `cited_by_count=97`, `counts_by_year`: `2026:10, 2025:2, 2024:2, 2023:5, 2022:4, 2020:2, 2019:5, 2018:4, 2017:3, 2015:5, 2014:5, 2013:3, 2012:4`; `is_retracted=False`; `oa_status=diamond`. (`filter=cites:` not queried due to prior daily IP `429`.)
- **zbMATH (`0930.05073`):** `HTTP 200`, *Discrete Math. Theor. Comput. Sci.* 1, No. 1, 17–41 (1997), links to EuDML `120093` and EMIS `51759`.
- **Semantic Scholar (`10.46298/dmtcs.232`):** `HTTP 200`, `citationCount=67`, returned **`67/67`** citing papers (incl. 2026 items `10.1016/j.dam.2026.03.028`, `10.1016/j.ejc.2026.104345`/`arXiv:2301.13607`, `10.1145/3800938`, `10.3934/math.20261435`, and 2025 items `10.1007/s40840-026-02055-z`/`arXiv:2506.21235`, `10.1016/j.dam.2024.12.014`, `10.1007/s41980-025-01017-8`/`arXiv:2502.09153`). All relevant OA PDFs downloaded & scanned below.
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `50` citing DOIs. All `19` DOIs absent from `S2` were resolved individually via Crossref metadata (`19/19` `HTTP 200`):
  - `2025` `10.1051/ro/2025012` (*Structural characterizations of tree $t$-spanners for graphs with few $P_4$'s*, Couto–Cunha–Ferraz)
  - `2023` `10.1016/j.dam.2023.05.016` (*Partitioning...*, Bravo–Oliveira–da Silva–Souza)
  - `2019` `10.1145/3310228` (*Fully Polynomial FPT Algorithms for Some Classes of Bounded Clique-width Graphs*, Coudert–Ducoffe–Popa — preprint `arXiv:1707.05016` scanned!)
  - `2018` `10.5753/etc.2018.3142` (*Problema de partição em conjunto independente e árvore quando restrito à classe dos grafos $P_4$-tidy*, Silva–Bravo–Oliveira–Souza)
  - `2017` `10.1016/j.endm.2017.10.051` (Laplacian eigenvalue), `2015` `10.1016/j.endm.2015.07.031` (identifying codes), `2012` `10.1007/978-3-642-32147-4_28` (packing coloring), `2011` `10.1016/j.endm.2011.05.058` (probe interval), `2011` `10.1016/j.endm.2011.05.011` (restricted coloring), `2010` `10.1016/j.endm.2010.05.071` ($k$-limited packing), `2010` `10.1016/j.dam.2009.12.009` (First-Fit coloring), `2009` `10.1016/j.endm.2009.11.008` (balanced graphs), `2004` `10.1016/j.endm.2004.03.032` ($P_5$-sparse), `2004` `10.1016/s0012-365x(03)00295-4` (clique-width), `2001` `10.1016/s0166-218x(01)00220-7` (bandwidth), `2001` `10.1016/s0166-218x(00)00221-3` (MSO enumeration), `1999` `10.1142/s0129054199000241` (clique-width), `1998` `10.1007/10692760_1` (bounded clique-width), `1997` `10.1016/s0020-0190(97)00081-1` (maximum matching).
  - None address Jung $P_4$-tidy characterization or §3.4 errata.

## 3. Mandatory Registries, arXiv API, Web Queries & Local Dedup

- **arXiv API queries:**
  - `ax_q1` (`P4-tidy` / `Jung`), `ax_q2` (`scattering number`), `ax_giak` (`all:giakoumakis AND (roussel OR thuillier OR jung OR scattering OR tidy)`) -> `1` entry (`2609.19240v1`).
  - `ax_p4tidy` (`all:"P4-tidy" OR all:"P_4-tidy"`) -> `11` entries (incl. `2026-07` `2609.19240v1`, `2026-07` `2607.10629v2`, `2026-06` `2606.31815v1`, `2025-11` `2511.17369v3`, `2025-06` `2506.21235v1`, `2021-03` `2103.07972v4`, `2018-07` `1807.07372v2`, `2016-08` `1608.06804v1`, `2016-01` `1601.00032v1`, `2013-12` `1312.4059v3`, `2011-06` `1107.0056v2`).
  - `ax_jung` (`all:"Jung graph" OR all:"Jung graphs" OR (all:"scattering number" AND all:"modular decomposition")`) -> `1` entry (`1201.5985v1`, Java JUNG library homonym).
  - `ax_pathpart` (`(path partition OR path cover OR hamiltonian) AND (P4-tidy OR P4-sparse)`) -> `0` entries.
  - `ax_scat_p4` (`scattering number AND (cograph OR P4 OR spider)`) -> `0` entries.
- **Registries:**
  - `HAL` API (`hal_q1`, `hal_q2`): `1` doc (`hal-00955688`, 1997, `v1` only).
  - `DataCite` API (`dc_q1`): `total=0`.
  - `Figshare` (`fs_q1`): `HTTP 404`.
  - `Zenodo` (`zn_q1`): `HTTP 403` (stopped immediately).
  - `GitHub` issues search (`gh_i`): `7,156` noisy software results (top `10` inspected: `clang-tidy`, `go mod tidy`, `sch_tidy`, `P4-extra`; `0` graph theory).
  - `isitsolved.com` (`tools/isitsolved_watch.py` + `md_sm` `54,259` B): `0` matches.
  - `lefttosolve.com` (`lts_html` `280,462` B): `0` matches.
  - `hexagonmath.org` live sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`): `0` matches; local `watch/snapshots/watch-4/gh-discovery-*.json` + `watch/snapshots/watch-1/hexagon*` (`360` files): `0` matches.
- **Local Dedup (`targets/*/TARGET.md`, `RESULTS.md`, `watch/snapshots/`):**
  - `3,603` targets, `310` `CONTESTED.md`: `0` collisions (`2` sibling slugs `vlassis-jungers-1310.1930-continuous-switched-stab` & `williams-2605.24933-conj1.4` unrelated; `RESULTS.md` hits all `Jungers`/`Eun Jung Kim`).
  - `903` snapshot files: `12` false-positive hits (`10` `palomar_142..151.xml` general scattering/toughness definitions + `2` `formal-math-studies-catalog-2026-12-26.json` neighbor-isolated scattering number Conj. 2.10).
- **Web searches (15 independent `search_web` queries):** queried `"P4-tidy"` with `Jung`/`scattering number`/`toughness`/`path partition`/`path cover`/`Hamiltonian cycle`/`Hamilton-connected`/`1-tough`/`3-sun-free`/`starfish`/`urchin`/`B(G) = TRUE`, `Rusu`/`Nikolopoulos`/`Palios`/`Asdre`/`Hoàng`/`Brandstädt`/`Kratsch`/`Gurski`/`Fouquet`/`Vanherpe`/`Kloks`/`Bodlaender`/`Chvátal`/`Woodall`/`Bauer–Broersma–Schmeichel`, `dmtcs.232`/`hal-00955688` errata/corrigenda, `2025`/`2026` citers, `Token Sliding` (Busolini–Valencia-Pabon `arXiv:2606.31815`), `Li–Wu` (`dmtcs.2082`), `k-Independence` (`10.3934/math.20261435`), theses/MathOverflow/StackExchange, and `graphclasses.org`. `0` prior resolutions or published §3.4 errata found. *(Note: `search_web` misattributed `10.1016/j.dam.2023.05.016` and `10.1051/ro/2025012`; Crossref primary metadata above is authoritative.)*

## 4. Full-Text `PDFKit` Scan Inventory & Hit Triage

Scanned with native Swift `PDFKit` extractor (`%PDF-` verified, exact `===PAGE` counts, pairwise unique lowercase 64-hex SHA-256). Regex: `dmtcs\.?232|00955688|giakoumakis|roussel|thuillier|jung\s+graph|jung\s+p[_ ]?4|b\(g\)|b\(r\)|3\.2\.1\.5|3\.2\.2\.5|claim\s*3\.2|claim\s*3\.1|errat|corrigend|scattering|path\s+partition|path\s+cover|hamilton|p_?4[- ]?tidy|urchin|starfish|3-sun`.

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `aims_2026_1435.pdf` | 25 | 343,283 | 76,634 | 73,641 | `f9461a61399937386c79eae22b87485059f827fdd600328a51602f82b5685f5a` |
| `ax_0803_2135.pdf` | 9 | 203,397 | 4,180 | 3,936 | `583c8d4de4d8573fb01fb6f61ad5a6c532f5cef6963cc7bd2820d79153c87e29` |
| `ax_0804_4093.pdf` | 7 | 111,713 | 18,190 | 17,739 | `437de81db3334a5030a806ab1396c097ea89b83c5aa37e5e46430c8762bbe4b5` |
| `ax_1107_0056.pdf` | 11 | 169,054 | 34,865 | 33,985 | `9f69d97864f6b763b33cab8c56bc06ef7c0a63d7ec8bda1f2cc96ce39220dfc1` |
| `ax_1201_5985.pdf` | 21 | 1,181,733 | 45,274 | 44,677 | `ea8c3a71fbebb6b678dfa6817184f7444127196d87dec1bbcbdb658fe0ac5ae8` |
| `ax_1508_02559.pdf` | 19 | 305,185 | 51,032 | 49,942 | `6ab761b75d3caed3bfbcfade4df4eabdf1f1f3d49aeadf6d2e3a9d7a741513b0` |
| `ax_1601_00032.pdf` | 25 | 607,681 | 103,722 | 101,872 | `033f94f50f34783b4c610745c712c8167bfcad928de534280f83e74faa8ec9c6` |
| `ax_1608_06804.pdf` | 15 | 236,587 | 48,405 | 47,228 | `257e27a27cb51bc6f9a6046bcd37274bbd089e91ec1232f7768120d4b0fbf4fb` |
| `ax_1707_05016.pdf` | 60 | 931,568 | 168,492 | 163,151 | `bb390cd047d0cd19bc77ec44a78a5baffeb127fdb73780c781e6d70d15b2a89a` |
| `ax_1807_07372.pdf` | 34 | 941,208 | 84,237 | 83,354 | `298581b7133fea7bf0e778ea402be52ce83aec33c58aee3e39c6049cc124f88d` |
| `ax_2004_06340.pdf` | 13 | 547,926 | 56,636 | 55,402 | `eedf4ed43c88d1e03701ab98957f39c330a289c4ca82e0011601ebf572fd6ebd` |
| `ax_2101_02095.pdf` | 15 | 179,886 | 31,588 | 30,698 | `337db18ad9eb3e3fdd19d9e4699ff53e41da40fda896abbfb7df5f9f2119d783` |
| `ax_2103_07972.pdf` | 18 | 286,845 | 63,054 | 61,776 | `44a4db082cd776dfa736a1097fd59b7c69d7ce36b712b0adba0dc26a925c09ab` |
| `ax_2112_05537.pdf` | 48 | 1,109,329 | 221,627 | 215,287 | `ca05850bc4ed0ff25ed64c3e4b20a2dfcde242cd0e1bb763095564a441c0bd1f` |
| `ax_2208_14309.pdf` | 12 | 379,893 | 35,704 | 35,019 | `eed81317c83047c2d149a951ca044ffc76e7f34d08215009b053b2890f919feb` |
| `ax_2301_13607.pdf` | 42 | 1,204,820 | 93,151 | 89,470 | `346f3218c76838f40468ec69ae3a4b6cd1eddb8017c1d487fcc51690441b4fa1` |
| `ax_2502_09153.pdf` | 17 | 263,521 | 55,172 | 53,788 | `c2c4cc4582c2f48068c06d956bc07b0ae7d7527bbd465fe7963dfb49c81f0543` |
| `ax_2506_21235.pdf` | 19 | 439,682 | 50,623 | 47,202 | `0fdd1d539cde7e3b8fa4e4f14978af87811bed017ac40f7ae718bf694125b359` |
| `ax_2606_31815.pdf` | 16 | 406,812 | 45,576 | 43,470 | `64939c83afff4c874cd933ef47d8ac6b32f4baa5b7b0bf0172cbf7df2364d8c0` |
| `ax_2607_10629.pdf` | 19 | 720,599 | 60,947 | 59,284 | `315b52874077a85be14f8d6d1c7c3dd903135ad77687489a69cd45d69a8af2d1` |
| `ax_2609_19240.pdf` | 25 | 582,628 | 96,339 | 95,158 | `c114d7ed0d411f8f7e0f12d3eb2d6ee285cc45a39895d64aa866c258449b695f` |
| `dmtcs_2082_liwu15.pdf` | 86 | 764,032 | 252,995 | 241,591 | `ef735032574fcd8950c1da624c51cf9d86fb4be02adababb81d46cefbb712921` |
| `dmtcs_602.pdf` | 18 | 249,356 | 57,420 | 56,408 | `f02e2ec15c1c291fd5e878d495e6c642cb4781e7d78a9ad9cfb96eba616a12aa` |
| `vor_dmtcs232.pdf` | 25 | 150,118 | 62,988 | 61,375 | `eaf54809a89ccf0b3cb5f7433cf2e72012410162ea957c1f663525244a972bce` |
| **Non-self disjoint total (23)** | **574** | **12,166,738** | **1,755,863** | **1,704,078** | **23/23 unique** |
| **Including VoR (24)** | **599** | **12,316,856** | **1,818,851** | **1,765,453** | **24/24 unique** |

### Nearest Misses / Context Triage (0 Real Collisions)
- **`dmtcs_2082_liwu15.pdf`** (Li & Wu, *DMTCS* 16:2 (2015), pp. 125–210, `doi:10.46298/dmtcs.2082`): p. 139 defines *Jung's family* / *Jung graph* (citing GRT97 *DM* 165–166) and remarks *"For every $P_4$-tidy graph, a good discussion on when it is a Jung graph is given in Giakoumakis et al. (39)."* No characterization, no `IFF`, no §3.4 errata — confirms the Problem remained open as of 2015.
- **`ax_1201_5985.pdf`** (`arXiv:1201.5985v1`, AGAPE project): *"Jung graph"* denotes the Java **JUNG** graph library (homonym).
- **`ax_2101_02095.pdf`** (`arXiv:2101.02095v1`): linear-time scattering number for **strictly chordal** graphs (`B(S)` = boundary cliques), unrelated class.
- **`ax_2609_19240.pdf`** (`arXiv:2609.19240v1`, Jul 2026), **`ax_2606_31815.pdf`** (`arXiv:2606.31815v1`, Jun 2026, token sliding), **`ax_2607_10629.pdf`** (`arXiv:2607.10629v2`, Jul 2026, Dilworth reconfiguration), **`aims_2026_1435.pdf`** (`doi:10.3934/math.20261435`, $k$-independence), **`ax_2506_21235.pdf`** (Grundy double domination), **`ax_2502_09153.pdf`** (stress transit): all unrelated graph parameters / reconfiguration problems.
- All other `14` non-self PDFs (`ax_0803_2135`, `ax_0804_4093`, `ax_1107_0056`, `ax_1508_02559`, `ax_1601_00032`, `ax_1608_06804`, `ax_1707_05016`, `ax_1807_07372`, `ax_2004_06340`, `ax_2103_07972`, `ax_2112_05537`, `ax_2208_14309`, `ax_2301_13607`, `dmtcs_602`) only cite GRT97 as structural background or study unrelated parameters.

## 5. Disclosed Residuals

1. **Paywalled / gated / unavailable full texts not scanned:** `10.1016/j.dam.2026.03.028`, `10.1016/j.dam.2024.12.014`, `10.1016/j.amc.2019.01.074`, `10.1080/00207160410001661690` (Zhang & Peng 2004), `10.1016/s0012-365x(96)00180-x` (GRT97 *DM* 165–166), `10.1051/ro/2025012`, `10.1016/j.dam.2023.05.016`, `10.5753/etc.2018.3142` (`20,198` B HTML landing), Springer `503` (`s13173-011-0053-3`, `s41980-025-01017-8`), UoI DSpace HTML redirects (`Asdre 2007` `10.1002/net.20200` and `10.1016/j.jpdc.2006.08.011`), HAL Anubis HTML (`hal-00955688v1`, `hal-03540513v3`, `hal-00643180`), `umd_vldb10.pdf` (`404`), `arXiv:1312.4059` (Identifying Code) and `arXiv:2511.17369` (Roman `{2}`-domination) PDF endpoints (`404`).
2. **OpenAlex `filter=cites:` not queried** (prior daily IP `429`): the difference between `OA=97` (`2026:10`) and `S2=67` + `OCv2=50` was checked via `arXiv` API (`ax_p4tidy` caught `2026` preprints `2606.31815`, `2607.10629`, `2609.19240`) and targeted `search_web` queries, not exhaustive OpenAlex citer enumeration.
3. **Low PDFKit text extraction:** `ax_0803_2135.pdf` yielded `4,180` UTF-8 B across `9` pp.; p. 1 was rendered and visually confirmed as Fouquet & Vanherpe, *"On $(P_5, \overline{P_5})$-sparse graphs and other families"* (`arXiv:0803.2135v1`, 4 Mar 2008).
4. **Anti-bot / rate-limit stops:** `Zenodo` (`403`), `Figshare` (`404`), `HAL` PDF downloads (Anubis HTML) were stopped/skipped strictly per policy.
