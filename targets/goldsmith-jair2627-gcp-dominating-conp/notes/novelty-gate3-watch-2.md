# Novelty Gate 3 — `goldsmith-jair2627-gcp-dominating-conp`

- **Reviewer:** `watch-2` (independent of `scout-4`, `check-1` `#3740`, `watch-1` [G2 `#3741`, excluded from Gate 3], and `audit-5` `#3749`)
- **Outcome:** **`PASS`** (no prior proof of $\mathrm{coNP}$-completeness of `DOMINATING OUTCOME` or `EXISTENCE OF DOMINATING OUTCOME` for consistent GCP-nets or consistent CP-nets found; Haret–Novaro–Grandi *KR 2018* `hal-03622863` explicitly confirms both remained only known to be *"in coNP"*)
- **UTC bounds:**
  - Primary API / registry batch (`task-8069`): `2026-12-26T03:54:29Z`–`2026-12-26T03:56:03Z`
  - Repository OA PDF probes & `malizia_2018_unibo` scan (`task-8078`): `2026-12-26T03:55:24Z`–`2026-12-26T03:55:35Z`
  - `CORA` UCC `wt_cp2011` scan (`task-8085`): `2026-12-26T03:56:04Z`–`2026-12-26T03:56:28Z`
  - Follow-up (`ZBL_1561`, `HAL_HARET18`, `LTS`, `HEX_PREF`, `haret18` scan, `task-8089`): `2026-12-26T03:56:27Z`–`2026-12-26T03:56:51Z`
  - `haret_3622` Table 1 extraction & `hal-03888672` check: `2026-12-26T03:57Z`
- **Primary source:** Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, and Nic Wilson, *The Computational Complexity of Dominance and Consistency in CP-Nets*, *JAIR* **33** (2008), 403–432, §7 Prop. 13 pp. 429–430, `doi:10.1613/jair.2627`, `jair:10577`, `arxiv:1401.3453` (`Zbl 1182.68089` recovered in G2, not in YAML `identifiers`).
  - Canonical OJS landing `https://www.jair.org/index.php/jair/article/view/10577`: **HTTP 200** (`21,139` B), `errat_kw=[]`.

## Mandatory Registries & APIs Checked

1. **Repo overlap (`tools/novelty_grep.py`):** `0` lines across `0/768` files (`1.09s`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `10.1613/jair.2627`: `{}`; `1401.3453`: `{}`; `GCP-net`: `{}`; `dominating outcome`: `{'report': 7}` (unrelated `rh-lean-roadmap`/Plascencia prose checks).
3. **Palomar (`watch/snapshots/watch-2/palomar_160.xml`, `428,684` B):** `0` hits.
4. **`formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `512,187` B, `148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** HTTP 200 (`53,005` B), `0` hits.
6. **HAL (`api.archives-ouvertes.fr/search/`):** `"10.1613/jair.2627"`: `numFound=0`; `"CP-net" (coNP OR dominating)`: `numFound=0`; `"Preference Aggregation with Incomplete CP-Nets"`: `numFound=2` (`hal-03622863`, `hal-03888672` — Haret–Novaro–Grandi *KR 2018*, full-text scanned below).
7. **Zenodo (`zenodo.org/api/records`):** `"10.1613/jair.2627"`: `total=0`; `"CP-net" OR "CP-nets" OR "GCP-net"`: `total=7` (all 7 titles inspected: `24572579`, `14451692`, `14414298` full-text scanned by `scout-4`; `7001061`, `22703632`, `21599715`, `1106227` unrelated).
8. **Figshare (`api.figshare.com/v2/articles/search`):** `"10.1613/jair.2627"`: `n=5` (all 5 numeric noise); `"CP-net dominating outcome"`: `n=3` (`30113146` lung cancer ML; `26288953` scanned by `scout-4`; `26244092` scanned by `watch-1`).
9. **DataCite (`api.datacite.org/dois`):** `DC_2627`: `ERR(28)` timeout (`15s`; `scout-4` got `1` = self); `DC_GCP`: HTTP 200, `total=2` (`physics/0603029`, `2101.09870`, unrelated).
10. **HexagonMath (`hexagonmath.org/api/v1/works`):**
    - `CP-net`: HTTP 200, `works=0`.
    - `preference`: HTTP 200, `works=20` (all 20 titles inspected — Kerr geometry, envy-free assignment, compensated Ising, Gale–Shapley, committee lotteries, replicator dynamics, market convergence, sorting networks, pairwise comparison matrices, entropy tensorisation, missing stable pair, zeta zeros — `0` relevant).
    - `coNP-complete`: HTTP 200, `works=7` (all 7 titles inspected: fair chores, three-valued logic, modular circulations, spanning trees, negative eigenvalue equilibrium, lexicographic canonicity, zero-error quantum local bases — `0` relevant).
11. **LeftToSolve (`lefttosolve.com/api/problems`):** `jair.2627`: `total=12` (all 12 inspected, unrelated); `CP-net`: `total=3` (all 3 inspected, unrelated).
12. **arXiv API (`export.arxiv.org/api/query`):** `AX_CP_CONP`: `0`; `AX_CP_DOM`: `10` (unrelated trading/coordination/cosmic-ray/agentic hits); `AX_GCP`: `2` (unrelated burst-imaging/solar-eclipse hits).
13. **GitHub issues/PRs (`api.github.com/search/issues`):** `jair.2627`: `0`; `"dominating outcome" CP-net`: `2` (`suchow/multiagentics#2671/#2672` — distinct *AIJ* 2019 aggregation analysis).

## Citation Graph & `zbMATH Open API`

- **`zbMATH Open API` (`curl -sS --max-time 20`):**
  - `document/5547962`: `ERR(28)` timeout (`20s`; G2 recovered `Zbl 1182.68089`).
  - `CP-net dominating outcome`, `GCP-net complexity`, `dominating outcome coNP`: HTTP `404`.
  - `consistent CP-net`: HTTP 200, `n=3` (`Zbl 1448.91089` possibilistic, `Zbl 1404.68105` online query learning, `Zbl 1561.91050` Jiang & Allen *ADT 2024/2025* *Independent relaxed subproblems for dominance testing in CP-nets*). `ZBL_1561` detail fetch timed out (`20s`).
- **OpenCitations v2:** `10.1613/jair.2627` = `55`; `10.48550/arXiv.1401.3453` = `1` (both HTTP 200).
- **Crossref (`10.1613/jair.2627`):** HTTP **429** (stopped immediately; G2 got `refby=61`).

## Full `PDFKit` Scans (`3` New Distinct OA PDFs — `67` pp. / `272,398` chars / `282,383` B UTF-8)

Combined with Gate 2 (`watch-1`: `7` PDFs / `247` pp. / `736,475` chars / `759,453` B UTF-8): **`10` G2+G3 distinct OA PDFs / `314` pp. / `1,008,873` chars / `1,041,836` B UTF-8** (plus `scout-4`'s `12` PDFs + `1` `.tex` / `513` pp. = **`22` distinct OA PDFs + `1` `.tex` / `827` pp.**). All temp dirs (`/tmp/gold_g3`, `/tmp/gold_g3b`, `/tmp/gold_haret`, `/tmp/haret_chk`) deleted immediately after scanning.

| Paper | Pages | Chars | UTF-8 B | Hits & Finding |
|---|---:|---:|---:|---|
| `cris.unibo.it/.../aij2202-ComplexityMCP-NetsMaxRank.pdf` (Lukasiewicz & Malizia *AIJ* 2022 extending *AAMAS 2018* `Malizia18`) | 39 | 176,488 | 184,029 | `9` hits (gCP-net background & `mgCP-nets` reference; max/rank mCP-net voting only). **Clear.** |
| `cora.ucc.ie/.../10468/1412` (Wilson & Trabelsi *CP 2011*) | 16 | 40,249 | 41,401 | `0` hits (search pruning rules for constrained CP-nets). **Clear.** |
| `hal.science/hal-03622863/document` (Haret, Novaro, Grandi *KR 2018*; duplicate copy `hal-03888672` also checked, not double-counted) | 12 | 55,661 | 56,953 | `9` hits; Table 1 / p. 5–6 explicitly states: *"If $N$ is consistent, then the DOM'ING and $\exists$DOM'ING problems are in coNP."* — confirms still open in 2018! **Clear.** |
| **G3 Total (`3` distinct PDFs)** | **67** | **272,398** | **282,383** | **`0` prior resolutions.** |

## Web Searches (`7` queries) & Disclosed Residuals

- Targeted `search_web` queries covered: `Malizia18` (*AAMAS 2018*), `SikdarAX17` (*AAMAS 2017*, extended abstract summary — loss-function optimization), `RauerBHT26` (*AAMAS 2026*, eliminating inconsistencies), `WilsonT11` (*CP 2011*) / `Bessiere` / `Siler 2017` (`10.13023/ETD.2017.470`) / `Trabelsi 2013`, `site:dauphine.fr`, `Haret mgCP-nets`, and `Jiang & Allen` (`Zbl 1561.91050`). Zero hits resolving Proposition 13.
- **Disclosed residuals:**
  - `OpenAlex` skipped (daily `429` cooldown until `~2026-12-26T04:40Z`).
  - `CR_2627` (`429`, stopped; G2 got `61`); `DC_2627` timeout (`15s`; `scout-4` got `1`); `ZBL_5547962` & `ZBL_1561` timeouts (`20s`; G2 got `Zbl 1182.68089`).
  - Anti-bot/access gates respected (not bypassed): `ore.exeter.ac.uk` `HTTP 202` (`len=0`; Unibo *AIJ* 2022 extended copy scanned instead), `uknowledge.uky.edu` PDF `HTTP 403` (`Siler 2017` MS thesis).
  - Unread paywalled/non-OA items: `SikdarAX17` (*AAMAS 2017* — web abstract summary only), `RauerBHT26` (*AAMAS 2026*), `Jiang & Allen` (*ADT 2024/2025*, `Zbl 1561.91050`), `BessiereCHP16`, `AIJ 2023/2025`, `AAMAS 2024`, `IA 2022`, `Trabelsi 2013` PhD thesis.
  - `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar not queried.
