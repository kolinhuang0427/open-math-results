# Gate 3 FINAL Novelty Audit — `fy79-contrajunctive-complexity`

- **Reviewer:** `watch-3` (fresh & independent of author `scout-2`, Gate 1 `check-2`, Gate 2 `watch-2`, and Pro blind audit `audit-2`).
- **Verdict:** **`PASS`** (0 prior resolutions of `Contrajunctive` complexity on cyclic or acyclic digraphs found across 1979–2026; honest residuals disclosed below).
- **Audit window (UTC):** `2026-12-23T05:59:54Z–06:02:21Z`.
- **Target:** `targets/fy79-contrajunctive-complexity/` — Fraenkel & Yesha (*Discrete Appl. Math.* **1**(1–2):15–30, 1979, `doi:10.1016/0166-218x(79)90012-x`) via Demaine & Hearn (`arXiv:cs/0106019v2` §4.3, `sanitized.tex:L726–730, L756–759`).

## 1. Independent Citation-Graph & Recent-Citer Closure

- **Post-reset OpenAlex `filter=cites:` (`>= 2020`, `HTTP 200`):**
  - `FY79` (`W1990439037`, total `c=98`, `2026:9`): `22/22` (`>= 2020`) checked — `0` game/keyword hits; **ALL `9/9` `2026` citers individually inspected** (Zenodo `25265305`/`25301755` KQQBF/Two-Quadratic rings, `LIPIcs.APPROX-RANDOM.2026.19`, `2610.34404` Gabidulin, `1145/3815436.3815453` homotopy, `2609.07769` binary quadratic, `ssrn.7442320`, `2609.14052` syndrome decoding, `978-3-032-46399-9_5` Crossbred — all relate to FY79's algebraic-equations half, `0` games).
  - `cs/0106019` (`W2246692594`, total `c=46`, `2026:2, 2024:2`): `11/11` (`>= 2020`) checked — **ALL `4/4` `2024–2026` citers individually inspected** (`10.1016/j.tcs.2026.115793` topological network-control games, `zenodo.10630009` Pomax games, `10.7302/25006` EGTA tree structure, `2606.28931` Quoridor/Maze Attack/Pinko Pallino/Blockade Hex reduction — none addresses `Contrajunctive`).
  - `FG87` (`W2077313418`): `8/8` (`>= 2020`) — `0` keyword hits.
  - `GONC3` (`W1543366997`): `41/41` (`>= 2020`) — `0` keyword hits.
  - `GPC` book (`W4214952174`): **`103/103` (`>= 2020`, paginated pp. 1–2)** — `3` kw hits (`2609.18330`, `10.3390/a14030070` Custodian Capture, `10.1007/978-981-96-1090-7_38` Graph Convexity Partizan Games) + page-2 tail (`Normal domination game`, `2611.41310` Fjords, `2611.40233` Tenebrae Lux) — none addresses `Contrajunctive`.
- **`.src` scan of `arXiv:2609.18330` (*The Complexity of Undirected Partizan Edge Geography*, 2026):** `0` hits on `contrajunct|annihilat|fraenkel.*yesha|0106019`.
- **Semantic Scholar `ARXIV:cs/0106019/citations` (`200 OK`, full pagination `0/50/100/200`):** **`231/231`, `next=None`** — keyword matches are only `Token Swapping on Trees` (`1903.06981`), `Sequentially Swapping Colored Tokens`, `Pomax Games` (`1405.1914`), and `The Complexity of Node Blocking for Dags` (Dereniowski 2008/2011) — `0` `Contrajunctive` resolutions.

## 2. Registries, Repos, arXiv, & Web

- **`tools/novelty_grep.py`:** `0/462` files. Local `1337-solved-conjectures/`: `0` hits.
- **`tools/isitsolved_watch.py query --no-fail` (`7/7`):** `contrajunctive`, `90012-x`, `Yesha`, `partizan annihilation` → `{}`; `0106019` → sibling `IIS-C-3490` (`edge-blocking`); `annihilation` → sibling `IIS-C-5696` (`fg87-annihilation-cyclic`) & unrelated; `Fraenkel` → unrelated.
- **DataCite / Zenodo / HAL / Figshare v2 POST / HexagonMath:**
  - `contrajunctive`: `DC 0`, `ZN 0`, `HAL 0`, `FS 0`, `HX 0`.
  - `cs/0106019`: `ZN 0`, `HAL 0`, `FS 0`, `HX 0` (`DC` timeout).
  - `partizan annihilation`: `ZN 0`, `HAL 0`, `FS 0`, `HX 0` (`DC` timeout).
- **Palomar (bare URL, `200 OK`, `rev=3950`):** `0` hits.
- **GitHub REST API:**
  - `issues?q="contrajunctive"` & `contrajunctive`: `200`, `2/2` (`CodingThrust/problem-reductions#580` `[Model] Annihilation` and `#590` `VERTEX COVER to ANNIHILATION` — **both directly fetched via REST API `200 OK`**; `#580` quotes GJ `[GP9]` and notes `CONTRAJUNCTIVE` among NP-hard variants from FY77, impartial DAG Annihilation only).
  - `issues?q="0106019"`: `45` (top 5 unrelated commit/PR numbers).
  - `org:the-omega-institute "contrajunctive"`: `0`. `repo:1337isnot1337/solved-conjectures "annihilation"`: `5` (all unrelated). `repositories?q=contrajunctive`: `0`.
- **`tools/arxiv_fetch.py query`:** `all:"contrajunctive"` → `0` hits.
- **`search_web` (`4` queries):** confirmed Yaacov Yesha's 1978 Weizmann PhD thesis (*Theory of Annihilation Games*, supervised by Fraenkel), GJ `[GP9]` p. 256, and *Games, Puzzles, and Computation* secondary mentions — `0` resolutions of `Contrajunctive` complexity beyond FY79 NP-hardness.

## 3. Honest Residuals

1. **Blocked `FY79` primary PDF (`10.1016/0166-218x(79)90012-x`):** ScienceDirect returned `403` Cloudflare (not bypassed; zbMATH `Zbl 0429.90103` `text: null`; `AMS BAMS 1976` `403`; `SLMath GONC3` `404`), as disclosed in `AUDIT.md` §5; primary rules verified verbatim from `arXiv:cs/0106019v2` §4.3, with both `ST=COLLIDE` and `ST=BLK` proved.
2. **Timeouts / `403` during Gate 3:** `DC` timed out on `cs/0106019`, `partizan annihilation`, and `Fraenkel Yesha`; `tools/arxiv_fetch.py` timed out on `all:"partizan" AND all:"annihilation"` (covered by `search_web` + `OA` + `S2`); `GH` hit unauth `403` on `LuminaBench/solved-conjectures "annihilation"` and `CodingThrust/problem-reductions "contrajunctive"` (the latter already covered by global `issues?q="contrajunctive"` = `2/2`, both `#580`/`#590` inspected).
3. **`DBLP`:** Anubis PoW gate (not bypassed).
