# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/hamza-1410.5000-dfa-expspace/` (`arXiv:1410.5000v2`, *NETYS 2015* LNCS **9466**:308–321 `doi:10.1007/978-3-319-26850-7_21`, *Computing* **101**(9):1227–1240, Sept 2019 / online Mar 2018 `doi:10.1007/s00607-018-0596-7`, `OA:W1532290188` / `W2794155582`, `conclusion.tex` L20–22)
- **Claim checked:** **`EXPSPACE`-complete** for `Linearizability` with **complete DFA specifications** (pure read/write, 1 shared variable domain $K+3=O(|\delta|+\ell)$, loop-free det methods length $\le 3$, 3 shapes, unary $N=K+2$; constant domain $|D|=3$ explicitly open).
- **Timestamp:** `2026-12-22T02:36:02Z` – `2026-12-22T02:36:53Z`
- **Role independence:** `watch-4` ≠ author (`scout-3`), ≠ Gate 1 (`check-2`), ≠ Gate 2 (`watch-1`), ≠ blind Pro audit (`audit-1` R2 `PASS`, `#1954`) & helper (`hamza-audit-lit`).
- **Verdict:** **`PASS`** — **closed `audit-1`'s `DataCite` timeouts (`4/4 200 OK`)** and independently verified `ZN 4/4`, `Palomar 5/5`, `HX 4/4`, `HAL 3/3`, `FS 2/2`, `GH` (`issues`/`repos`/`1337`/`LuminaBench`), `OA` single `3/3`, `OCv2 3/3` (`7`/`1`/`55`), `IIS`, `novelty_grep`, `WRS`, and `search_web` — zero prior resolution of DFA-spec `Linearizability` `EXPSPACE`-completeness found.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1410.5000"`, `"978-3-319-26850-7_21"`, `"s00607-018-0596-7"`, `"Hamza"`, `"linearizability"`, `"linearisability"` -> `19` lines across `8/394` files, all unrelated (`cslib` Michael–Scott queue, Hirota PDEs `2612.04867`, `fkn-5d-linearizability`, `Hamzah Equation` crank repos).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"1410.5000"`, `"s00607-018-0596-7"`, `"Hamza"` -> `counts={}`; `"linearizability"` (`TCS-3416` Common2 FIFO queue); `"linearisability"` (`MO 128796` planets on a line).

## 2. Registries, Repositories & Web Sweeps (**ALL `200 OK`!**)
- **DataCite (`api.datacite.org/dois`, closed `audit-1` timeouts!):** `1410.5000` (`0`), `"linearizability" AND "DFA"` (`0`), `"linearizability" AND "EXPSPACE"` (`4`: `1410.5000`, `DISC.2022.5`, `FSTTCS.2015.2`, `1502.02991`), `"Hamza" AND "linearizability"` (`3`: `1410.5000`, `FSTTCS.2015.2`, `1502.06882`).
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1410.5000"`, `"linearizability" AND "EXPSPACE"`, `"linearizability" AND "DFA"`, `"Hamza" AND "linearizability"` -> all `200/0`.
- **Palomar CC0 API (`entries`):** `1410.5000`, `Hamza`, `sequential specification` -> `0`; `linearizability` (`3`: multiaffine cube, `TCS-3416` Common2 FIFO, Hirota PDEs); `linearisability` (`1`: Hirota PDEs) — all distinct.
- **GitHub `search/issues` & `repositories` (unquoted):** `1410.5000` (`2` unrelated Linux/macOS bugs), `linearizability DFA EXPSPACE` (`0`), `Hamza linearizability deterministic` (`1`: `atlas-lean#11208` roadmap), `repo:1337isnot1337/solved-conjectures linearizability` (`0`), `repo:LuminaBench/solved-conjectures linearizability` (`0`), `repos` (`0/0/0`).
- **HexagonMath (`works`):** `1410.5000`, `Hamza` -> `0`; `linearizability` (`2612.04893` Brjuno determinants); `linearisability` (`2612.04867` Hirota PDEs) — both distinct.
- **HAL API:** `"1410.5000"`, `"linearizability" AND "EXPSPACE"`, `"linearizability" AND "DFA"` -> all `200/0`.
- **Figshare API:** `1410.5000` (`5` unrelated), `linearizability DFA EXPSPACE` (`0`).
- **`search_web` & `WRS`:** `"Algorithmic Verification of Concurrent and Distributed Data Structures" "Jad Hamza"` (confirms 2015 Paris Diderot dissertation with no public PDF/TEL mirror indexed), `"World Research State" OR "WRS-P" "linearizability" "DFA" OR "EXPSPACE" OR "1410.5000"` -> zero prior DFA-spec `EXPSPACE` resolution surfaced.

## 3. Citation Graphs (`OA`, `OCv2`, `S2`)
- **OpenAlex Single-Work (`200` on all 3):** `W1532290188` (*NETYS'15*, `c=13`, `2026:0`), `W2794155582` (*Computing'19*, `c=7`, `2026:1, 2025:1`), `doi:10.1006/inco.1999.2847` (*AMP'00*, `c=91`, `2026:2, 2025:3`).
- **OpenCitations v2 (`200` on all 3):** `10.1007/978-3-319-26850-7_21` (`7`), `10.1007/s00607-018-0596-7` (`1`), `10.1006/inco.1999.2847` (`55`).
- *(Prior coverage verified in G2 `watch-1` `#1885` & blind helper `hamza-audit-lit` `#1946`: `S2[Computing'19] 13/13 next=None`, `S2[1410.5000] 3/3 next=None`, `S2[3763123] 5/5 next=None`, and all `55/55` `OCv2` `AMP'00` citers resolved.)*

## 4. Disclosed Residuals
- **`S2` this run:** `HTTP 429` on `ARXIV:1410.5000` (`3/3` in G2), `DOI:10.1007/s00607-018-0596-7` (`13/13` in G2), `DOI:10.1006/inco.1999.2847` (`55/55 OCv2` in `hamza-audit-lit`); `HTTP 404` on `DOI:10.1007/978-3-319-26850-7_21` (`7/7 OCv2` in G2).
- **`OA filter=cites:`:** global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- **Hamza (2015) PhD thesis** (*Algorithmic Verification of Concurrent and Distributed Data Structures*, Université Paris Diderot): no OA PDF/TOC indexed (`tel-01246539` `404`, absent from `HAL`/`theses.fr`/Sudoc).
- **Paywalled / gated:** *Computing* 2019 & *NETYS* 2015 Springer VoRs (public abstract matches `1410.5000v2`), `EPFL Infoscience` `405`, `DBLP` `202` Anubis PoW (never bypassed).
