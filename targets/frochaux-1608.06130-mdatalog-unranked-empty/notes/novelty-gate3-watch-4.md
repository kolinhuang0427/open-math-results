# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/frochaux-1608.06130-mdatalog-unranked-empty/` (`arXiv:1608.06130v1`, *AMW 2016* CEUR-WS **1644**, Paper 35, `main.tex` L892–918 `tbl:results`; `doi:10.18452/17719` Frochaux 2017 thesis)
- **Claim checked:** **`2EXPTIME`-complete** for Boolean and unary emptiness on finite unranked labeled trees across both open columns of Table 1 — unordered $\mathrm{mDatalog}(\tau_u^{N\cup\{\mathrm{Desc}\}})$ and ordered $\mathrm{mDatalog}(\tau_o^{M\cup\{\mathrm{Child},\mathrm{Desc}\}})$, even over a fixed finite alphabet $\Sigma_0$.
- **Timestamp:** `2026-12-22T01:01:30Z` – `2026-12-22T01:02:54Z`
- **Role independence:** `watch-4` ≠ author (`attack-1`), ≠ Step-0 (`watch-3`, `frochaux-lit`), ≠ Gate 1 (`check-1` R2 `#1862`), ≠ Gate 2 (`watch-1`, `#1853`), ≠ blind Pro audit (`audit-2` R2 `PASS`, `#1879`) & helper (`frochaux-audit-lit`).
- **Verdict:** **`PASS`** — **ALL 6 `S2` citation lists closed `200 OK next=None`** (including prior `429`s on `ARXIV:1608.06130`, `ARXIV:1404.0606`, `DOI:10.18452/17719`, `DOI:10.1145/2925986`, `DOI:10.1145/3344514`, `DOI:10.1007/978-3-662-48057-1_31`), **ALL `Palomar`/`DC`/`ZN`/`HX`/`HAL`/`FS`/`GH` (incl. `1337`/`LuminaBench`) queries `200 OK`**, `2508.12805` `.tex`-scanned, `OA 2026:1` on `2925986` explained as a math-learning FP (`edusoshum`), zero prior resolution found.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1608.06130"`, `"1404.0606"`, `"18452/17719"`, `"3344514"`, `"Frochaux"`, `"monadic datalog"`, `"mDatalog"` -> `0 lines across 0/386 files`.
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"1608.06130"`, `"1404.0606"`, `"Frochaux"`, `"monadic datalog"`, `"mDatalog"` -> `counts={}`; `"unranked tree"` -> `1` unrelated (`IIS-C-1747` duplication–loss histories).

## 2. Citation Graph Exhaustion (**ALL 6 `S2` Endpoints `200 OK next=None`!**)
- **Semantic Scholar (`/citations`, `limit=100`):**
  - **`ARXIV:1608.06130` (closed `watch-1`/`audit-2` `429`!):** `1/1 next=None` (`10.18452/17719`, Frochaux 2017 thesis).
  - **`ARXIV:1404.0606` (closed `audit-2` `429`!):** `5/5 next=None` (`10.18452/17719`, `1608.06130`, Mazowiecki thesis, `MOW15` `1505.02444`, `MMW14/16` `10.1145/2925986`).
  - **`DOI:10.18452/17719` (closed `watch-1` `429`!):** `2/2 next=None` (Triebel 2018 distributed systems `10.18452/19590`, `1608.06130`).
  - **`DOI:10.1145/2925986` (closed `watch-1` `429`!):** `4/4 next=None` (`10.52366/edusoshum.v6i3.682` 2026 math-learning FP [explaining `OA 2026:1`!], `Frontiers of tractability`, `10.1007/978-3-662-47666-6_34` *Containment via Bounded Clique-Width* 2015, `MOW15`).
  - **`DOI:10.1145/3344514` (`BBGS19`):** `5/5 next=None` (`2508.12805`, `10.1145/3572836`, `2108.00433`, `2003.05898`, `b978-0-12-809372-6.00082-7` FP).
  - **`DOI:10.1007/978-3-662-48057-1_31` (`MOW15`, closed `watch-1` `429`!):** `2/2 next=None` (`Frontiers of tractability`, `10.1145/2925986`).
- **OpenAlex Single-Work (`200` on all 6):** `10.18452/17719` (`W2595716911`, `c=1`), `10.1145/2925986` (`W2471850623`, `c=1`), `10.1145/3344514` (`W2979988222`, `c=8`), `10.1007/978-3-662-48057-1_31` (`W1900847447`, `c=2`), `10.1007/978-3-031-43264-4_39` (*EUMAS 2023*: *Decidability Borders of Verification of Communicating Datalog Agents*), `10.1007/978-3-662-47666-6_34` (*2015*: *Containment of Monadic Datalog Programs via Bounded Clique-Width*).
- **OpenCitations v2 (`/citations`, `200` on all 4):** `10.18452/17719` (`0`), `10.1145/2925986` (`0`), `10.1145/3344514` (`3`: `2508.12805`, `EUMAS 2023`, `2108.00433`), `10.1007/978-3-662-48057-1_31` (`1`).
- **Direct `.tex` scan (`tools/arxiv_fetch.py eprint --extract`):** `2508.12805` (*From Interpolating Formulas to Separating Languages*): `0` hits for `1608.06130`/`1404.0606`/Frochaux/unranked/descendant emptiness (only IEP `coN2ExpTime`/`2ExpTime` complexity).

## 3. Registries, Repositories & Web Sweeps (**ALL `200 OK`!**)
- **GitHub `search/issues` (unquoted):** `1608.06130` (`0`), `1404.0606` (`0`), `monadic datalog unranked emptiness` (`0`), `Frochaux Schweikardt datalog` (`0`), `monadic datalog descendant 2EXPTIME` (`1`: `facebookresearch/atlas-lean#50466`, UNFP roadmap docs inspected in G2).
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `datalog` -> `0` in both.
- **GitHub `search/repositories` (unquoted):** `1608.06130` (`0`), `monadic datalog tree emptiness` (`0`), `Frochaux datalog` (`0`).
- **Palomar CC0 API (`entries`):** `1608.06130`, `1404.0606`, `Frochaux`, `monadic datalog`, `mDatalog` -> all `200/0`; `unranked tree` -> `200/1` (`PALOMAR-2026-10-29-000020` Kingman coalescent trees, distinct).
- **DataCite (`api.datacite.org/dois`):** `1608.06130` (`0`), `"10.18452/17719"` (`1`), `"monadic datalog" AND "emptiness"` (`1`: `10.18452/17719`), `"monadic datalog" AND "unranked"` (`4`: `1310.1316`, `1404.0606`, `1608.06130`, `10.18452/17719`), `"mDatalog" AND "2EXPTIME"` (`0`).
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1608.06130"`, `"1404.0606"`, `"monadic datalog" AND "emptiness"`, `"monadic datalog" AND "descendant"`, `"Frochaux" AND "datalog"` -> all `200/0`.
- **HexagonMath (`works`):** `1608.06130`, `Frochaux`, `monadic datalog`, `mDatalog` -> all `200/0`; `unranked tree` -> `200/1` (`2612.04326` Luce permutations, distinct).
- **HAL API:** `"1608.06130"` (`0`), `"monadic datalog" AND "descendant"` (`0`), `"monadic datalog" AND "emptiness"` (`1`, `ABMW13`).
- **Figshare API:** `1608.06130` (`5` unrelated), `monadic datalog unranked` (`0`), `Frochaux Schweikardt` (`0`).
- **`search_web` & `WRS`:** `"monadic datalog" "unranked" "emptiness" "2EXPTIME" Frochaux`, `"World Research State" OR "WRS-P" "monadic datalog" OR "1608.06130"` -> zero prior resolutions surfaced (note AI summary conflates `1608.06130`'s QCP hardness with emptiness).

## 4. Disclosed Residuals
- **Frochaux (2017) PhD thesis PDF (`10.18452/17719`, `edoc.hu-berlin.de`):** gated by Anubis PoW (strictly NOT bypassed; DataCite verbatim DE/EN abstracts corroborate *"A matching lower bound is proven for virtually all schemas"* / *"für fast alle Schemata"*).
- **`OA filter=cites:`:** global `HTTP 429` cooldown until `~2026-12-22T04:40Z` (`W2979988222` `c=8` vs `S2 5/5` + `OCv2 3/3`; `W2471850623` `2026:1` identified as `edusoshum` FP via `S2`).
- **`tools/arxiv_fetch.py query`:** `HTTP 429 Too Many Requests` (`watch-1` already got `4/4` matching pre-2017 preprints).
- **`DBLP` Anubis PoW** (`202`, not bypassed), **`DNB SRU 429`**, **`ACM 403`** WAF.
