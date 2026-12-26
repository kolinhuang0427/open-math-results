# Gate 2 Novelty Audit — `faliszewski-jair2676-dodgson-prime-bribery` (`watch-3`)

- **Auditor:** `watch-3` (independent of `scout-3` and `check-2`; `watch-3` excluded from Gate 3)
- **UTC window:** `2026-12-26T10:58:35Z` – `2026-12-26T11:05:18Z`
- **Verdict:** **`PASS`** (`TARGET.md` untouched; `0` prior resolutions found of `FHH09` §5 p. 526 `Dodgson'-{succinct}-bribery` conjecture or Corollary 1's binary-encoded `Dodgson`/`Young-{succinct}-bribery` `FPT(m)` bounds).

## 1. Canonical VoR & Statement Verification

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10614` (`HTTP 200`, `0` errata/corrigenda/retractions).
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10614/25385` (`HTTP 200`, **`472,172` B**, **`48` pp.**, `149,011` UTF-8 B extracted via `PDFKit`, SHA-256 `e12b3250cffd15a8be665641c2ebb586a8d3e48f1f7b14c50232bd22d70cd1be` — exact match to `TARGET.md`).
- **Separate arXiv build:** `arXiv:cs/0608081v3` (`445,555` B, `48` pp., `135,471` UTF-8 B / `133,189` chars, SHA-256 `2f8dc2573a9e8e52ab79f77717fd8c3c70066aac3f2972549bfd456471a63885`; conjecture wording matches VoR verbatim).
- **Visual `page_image` verification:** VoR PDF pp. 40–43 (printed pp. 524–527): confirmed Thm. 5.5, Thm. 5.6, `Dodgson'` definition (p. 525), Thm. 5.7 (p. 525), verbatim conjecture *"we conjecture that it is not"* (p. 526), and Thm. 5.8 (`Kemeny-{succinct}-bribery`, pp. 526–527).
- **Workspace siblings:** `0` duplicates across `3,268`+ `targets/*/TARGET.md` and `CONTESTED.md` (`27` other Faliszewski/Hemaspaandra folders are distinct papers/theorems).

## 2. Citation Graph (All `scout-3` `429` Residuals Closed!)

- **OpenAlex:** skipped cleanly (daily `HTTP 429`).
- **Crossref (`HTTP 200`):** `10.1613/jair.2676` -> `is-referenced-by-count = 100`.
- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.1613/jair.2676` and `ARXIV:cs/0608081` (`paperId=f9e0809084db877733e80a1e55bd2899e9003e0d`, `CorpusId: 6201054`) both report **`citationCount = 263`**.
  - Retrieved **`263 / 263`** citers (`stop = None`); triaged all `134` keyword-matched / `>= 2019` entries (plus cross-checked against `OCv2`). Key leads scanned in full below (`KKM18`, `KKM20`, `KT21`, `FH19`, `BCF14`, `BFNST20`, `JT26`, `BBKL23`, `SCH24`, `NP17`, `Woods15`).
  - Note: hop-2 S2 probe on `ARXIV:1801.09584` returned `HTTP 429`; stopped immediately.
- **OpenCitations `OCv2` (`HTTP 200`):** `10.1613/jair.2676` -> `104` rows (`102` citing DOIs, `101` `OC Meta v1` records resolved). Cross-diff against `S2`: `73` in S2, `29` OCv2-only — all `29` triaged (including blank-title `10.1007/978-3-031-47546-7_32` resolved via web search as Auletta–Carbone–Ferraioli, *AIxIA 2023*, *Election Manipulation in Social Networks with Single-Peaked Agents*).
  - **Hop-2 `OCv2` (`HTTP 200`):** `10.1007/s10458-019-09410-4` (`FH19`, `4/4` — unrelated uncertain-weights/online-bribery papers), `10.1145/3396855` (`KKM20`, `24/24` — incl. `theoretics.25.15`, verified via web search as 2-stage stochastic / n-fold IPs with large entries, no `Dodgson'`/succinct-PA resolution), `10.1609/aaai.v35i6.16693` (`KT21`, `4/4`), `10.1613/jair.3136` (`FHH11`, `45`).
- **zbMATH Open API (`curl -g`, default TLS):** `fhh09` -> `200` (`Zbl 1180.91090` self + 5 others); `dodgson_succinct` -> `502`; `kkm_dodgson` -> timeout; `dodgson_prime`, `kt_presburger`, `young_succinct` -> `404`.

## 3. All 12 Mandatory Registries + `FMS (148)` + `palomar_167.xml`

1. `tools/novelty_grep.py`: `0` lines across `0/803` files (`0.39s`).
2. `tools/isitsolved_watch.py query --no-fail`: `jair.2676`, `0608081`, `Faliszewski`, `Dodgson` -> `{}`; `bribery` -> `1` unrelated claim (`IIS-C-5552`, `arXiv:1410.5186v3`, CP-nets).
3. `watch/snapshots/watch-2/palomar_167.xml`: `0` hits.
4. `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` hits.
5. `mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,224` B, `548` URLs): `0` relevant hits (`2` `young` matches are Young diagrams).
6. `HAL` API (`HTTP 200`): `dodgson_brib=0`, `dodgson_succ=0`, `presb_brib=0`.
7. `Zenodo` API (`HTTP 200`): broad tails (`586`, `816`, `105,476`; disclosed residual).
8. `Figshare` (`POST /v2/articles/search`, `HTTP 200`): `dodgson_brib=1` (`10.1613/jair.4647`, single-peaked electorates, unrelated), `dodgson_succ=0`, `presb_brib=0`.
9. `DataCite` (`curl -g`, `HTTP 200` — closed `scout-3` `Dodgson+Presburger` timeout!): `jair2676=0`, `dodgson_bribery=1` (self `cs/0608081`), `dodgson_presburger=0`, `young_succinct=0`, `bribery_cooper=0`.
10. `HexagonMath` (`HTTP 200`): `dodgson=0`, `bribery=0`.
11. `LeftToSolve` (`HTTP 200`): `dodgson=0`, `bribery=0`, `faliszewski=0`.
12. `GitHub` (`HTTP 200`): `repos=0/0`, `issues_dodgson_brib=4` (incl. `facebookresearch/atlas-lean#39980` swap pricing, unrelated), `issues_jair2676=2` (`atlas-lean#2495` Approval, `#2538` Plurality-weighted-$bribery — unrelated).
13. `arXiv` API (`HTTP 200`): `dodgson_brib=2` (self + `1801.09584v1`), `dodgson_succ=1` (self), `young_succ_brib=0`, `presb_brib=0`, `koutecky_dodgson=1` (`1801.09584v1`), `falisz_dodgson=1` (self), `hemasp_dodgson=5` (self + `1806.08763`, `cs/0703097`, `cs/0509061`, `cs/9907036`), `cooper_brib=5` (unrelated cooperative MAS/corruption).

## 4. Full-Text `PDFKit` Scans (`11` non-VoR OA PDFs = `11` distinct works + `1` arXiv build of VoR)

Exact totals computed in Python:

| File | Work | PDF B | Pages | UTF-8 B | Chars | SHA-256 (prefix) | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `bbkl23.pdf` | Boehmer–Bredereck–Knop–Luo `2105.08376v1` (2021/2023) | `323,837` | `27` | `97,124` | `94,925` | `9ea15b2a7e71f397` | Group identification; `0` Dodgson |
| `bcf14.pdf` | Bredereck–Chen–Faliszewski–Guo–Niedermeier–Woeginger `1407.2143v1` (2014) | `307,705` | `23` | `72,433` | `71,505` | `7bd1918520c908a8` | Survey; `Dodgson Score` only |
| `bfnst20.pdf` | Bredereck–Faliszewski–Niedermeier–Skowron–Talmon `1709.02850v2` (2017/2020) | `333,557` | `31` | `87,246` | `85,498` | `b54d425b0e578e46` | Convex/concave MIP; `0` Dodgson |
| `fh19_hm.pdf` | Fitzsimmons & Hemaspaandra `1611.08927v5` (2016/2021, *JAAMAS* 2019) | `318,271` | `23` | `73,879` | `72,286` | `dd391070a45e476a` | p. 23 leaves open unbounded-`m` `Dodgson`/`Young-HM-Winner` (`Θ_2^p`-hard, in `Δ_2^p`); `0` fixed-`m` `Dodgson'` bribery |
| `jt26.pdf` | Jain & Thakur `2603.28574v1` (2026) | `531,408` | `15` | `57,800` | `55,854` | `7a134b0e95a6aec3` | Ranked aggregation; `0` Dodgson |
| `kkm18.pdf` | Knop–Koutecký–Mnich `1801.09584v1` (*AAMAS 2018*) | `284,160` | `15` | `55,681` | `53,970` | `41875486498d55bc` | p. 5 explicitly **unary only** (not succinct/binary!); p. 6 notes `FHH09` gives no FPT for `Dodgson'`-Bribery; p. 12 remarks `1^T` gives `Dodgson'` (unary) |
| `kkm20.pdf` | Knop–Koutecký–Mnich `1812.01852v1` (*ACM TEAC 2020*) | `574,527` | `22` | `65,486` | `63,274` | `9b47170fd921e011` | `Dodgson Score`/`Young Score` Table 2 only; `0` succinct/`Dodgson'` |
| `kt21.pdf` | Koutecký & Talmon `2005.04455v1` (*AAAI 2021*) | `259,057` | `15` | `56,817` | `55,474` | `86197c6d36c0323f` | Multi-party campaigning via Cooper; `0` `Dodgson'`/succinct bribery |
| `np17.pdf` | Nguyen & Pak `1708.08179v3` (*FOCS 2017*) | `404,947` | `31` | `76,921` | `73,681` | `5b4747e54be1ccb9` | Disproves Woods' `m>=3` conj.; `0` voting |
| `sch24.pdf` | Schierreich `2403.05273v1` (2024) | `237,095` | `7` | `55,369` | `54,860` | `02652bf6867c0cfe` | Post-quantum voting survey; `0` Dodgson |
| `woods15.pdf` | Woods `1211.0020` (*JSL* 2015) | `226,342` | `17` | `45,102` | `44,194` | `5cf8927f4a966eba` | Presburger arithmetic; `0` voting |
| **Non-VoR total (`11` PDFs = `11` distinct works)** | — | **`3,800,906`** | **`226`** | **`743,858`** | **`725,521`** | — | — |
| `arx_cs0608081.pdf` | `FHH09` `cs/0608081v3` (arXiv build of VoR) | `445,555` | `48` | `135,471` | `133,189` | `2f8dc2573a9e8e52` | Target paper itself |
| **All scanned (`12` PDFs)** | — | **`4,246,461`** | **`274`** | **`879,329`** | **`858,710`** | — | — |

## 5. `search_web` Queries (25+)

Covered: `"Dodgson" "bribery" "succinct" "fixed" OR "FPT" OR "polynomial"`, `"Dodgson'"` / `"Dodgson′"` + `"bribery"`, `"Knop" "Koutecký" "Mnich" "Dodgson" "bribery" "succinct" OR "binary" OR "unary"`, `"Koutecký" "Talmon"` + `"Presburger"`, `"Nguyen" "Rothe"`, `"Handbook of Computational Social Choice"` Ch. 5 & Ch. 7 (`Faliszewski–Rothe`), `"Bredereck" "Faliszewski" "Kaczmarczyk" "Knop"`, `"Caragiannis" "Covey" "Feldman" "Homan"`, `site:koutecky.name`, `"Barvinok" "Woods" "voting" OR "bribery"`, `"Short Presburger" "Dodgson"`, `"overwrite" "preference list" "Condorcet winner"`, `"Young-bribery" "succinct" OR "high-multiplicity"`, `"Cslovjecsek" "Eisenbrand" "Hunkenschröder"`, `"Parameterized Algorithms For Block-Structured Integer Programs With Large Entries"`, `"Fitzsimmons" "Menton"`, `"Keller" "Hassidim" "Hazon"`, `"Dorn" "Schlotter"`, `"Betzler" "Guo" "Niedermeier"`, `"Misra" "Saurabh" "Zehavi" "Kanesh" "Sornat" "Schierreich"`, `"High-Multiplicity Election Problems"`, `"10.1007/978-3-031-47546-7_32"`.

## 6. Disclosed Residuals

- `OpenAlex` daily `HTTP 429` skipped cleanly; `S2` hop-2 probe on `ARXIV:1801.09584` returned `HTTP 429` and stopped immediately.
- `zbMATH`: `dodgson_succinct` (`502`), `kkm_dodgson` (timeout), 3x `404`.
- `Zenodo` broad multi-term query totals (`586`, `816`, `105,476`) not exhaustively paged.
- Paywalled / Anubis-gated / unfetched items: `Brandt et al. (2016) Handbook of COMSOC` (`hal.science` PDF skipped), `10.1609/aaai.v33i01.33011764` (*Generalized Distance Bribery*, `ojs.aaai.org` Anubis), `10.1016/j.tcs.2015.06.016` (d-approval), `DBLP` (Anubis), `ECCC` (maint), Google Scholar / MathSciNet.
- Classicality note: Bounded Cooper quantifier elimination (Cooper 1972; Oppen 1978; Koutecký–Talmon 2021) and Barvinok–Woods (2003) / Woods (2015) are classical tools; what is novel here is closing `FHH09` p. 526 (`Dodgson'-{succinct}-bribery` in `FPT(m)` / fixed-`m` `P`, plus Corollary 1 for binary-encoded `Dodgson`/`Young` succinct bribery), which `KKM18` explicitly notes it does **not** cover (unary only).
