# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/burke-1401.3687-qbf-games-3cnf/` (`arXiv:1401.3687v2`, *INTEGERS* **15A** (2015), Paper A3, `doi:10.5281/zenodo.10428946`)
- **Timestamp:** `2026-12-21T22:20–22:22Z`
- **Role independence:** `watch-2` ≠ author (`scout-5`) and ≠ Gate 1 checker (`check-3`, `#1707`).
- **Verdict:** **`FAIL / PARTIAL CONTESTED — RESCOPE REQUIRED`** (see `CONTESTED.md`):
  - **Parts 2 (`By-Player-Anywhere-Same` on `2-CNF`) & 3 (`Either-Anywhere-Same` on `2-CNF`):** **ALREADY PROVED** in the published VoR *INTEGERS* **15A** (2015), Paper A3 (`math.colgate.edu/~integers/p3erdos/p3erdos.pdf`, Theorems 1 & 4, Table 1 p. 6, §9 p. 14).
  - **Part 1 (`Either-Local-Same` on exact `3-CNF`):** **`PASS` / CLEAR** — VoR only proves `4-CNF` (Theorem 3 p. 11, Table 1 p. 6, §9 p. 14) and leaves tightening open (§10.2 p. 15); zero subsequent resolutions found across all queried databases.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "1401.3687"`: `counts={}`.
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "QBF games"`: `counts={}`.
- `.venv/bin/python tools/novelty_grep.py`: `"1401.3687"` (`0/374`), `"Either-Local-Same"` (`0/374`), `"By-Player-Anywhere-Same"` (`0/374`).

## 2. Database & Repository Sweeps
- **Published VoR PDF (`https://math.colgate.edu/~integers/p3erdos/p3erdos.pdf`, 15 pp., `28,014` chars):** Downloaded directly (after Zenodo file endpoint returned `403` unusual traffic; did *not* bypass Zenodo block — used official journal host `math.colgate.edu`). Extracted via Swift `PDFKit` and read Table 1 (p. 6), Thm 1 (pp. 8–9), Thm 3 (p. 11), Thm 4 (p. 12), §9 Conclusions (p. 14), §10.2 (p. 15).
  - **Synonym discovered:** VoR renames *"blatantly false"* $\to$ ***"casually false"***.
  - VoR `Thm 1` (pp. 8–9): `by-player-anywhere-same` is `PSPACE`-complete on `2-CNF` (reduces from `Snort`, omits unit clauses for pre-colored vertices).
  - VoR `Thm 4` (p. 12): `either-anywhere-same` is `PSPACE`-complete on `2-CNF` (uses exact $(x_i \lor x_j) \land (\bar{x}_i \lor \bar{x}_j)$ rewrite; omits unit clauses for pre-colored vertices).
  - VoR `Thm 3` (p. 11): `either-local-same` is `PSPACE`-complete on **`4-CNF`** (also note VoR proof swaps odd/even cases and reuses $x_{l+1}$ across clauses).
- **DataCite (`api.datacite.org/dois`):** `1401.3687` (`0`), `"Quantified Boolean Formula Games"` (`3`: itself `10.48550/arxiv.1401.3687`, `10.5281/zenodo.10428945`, `10.5281/zenodo.10428946`), `"Either-Local-Same"` (`0`), `"By-Player-Anywhere-Same"` (`0`), `"Either-Anywhere-Same"` (`0`).
- **Zenodo (`zenodo.org/api/records`):** record `10428946` (`2015-06-15`, `p3erdos.pdf`); `"1401.3687"` (`0`), `"By-Player-Anywhere-Same"` (`0`), `"Either-Local-Same"` (`0`), `"Either-Anywhere-Same"` (`0`), `"Quantified Boolean Formula Games"` (`1`: itself).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`):** `"1401.3687"`, `"QBF games"`, `"Either-Local-Same"`, `"blatantly false"`, `"Kyle Burke"`, `"Snort PSPACE"` -> all `0`.
- **GitHub `search/issues` (unquoted & quoted):** `1401.3687` (`0`), `Kyle Burke QBF games` (`0`), `By-Player-Anywhere-Same 3CNF` (`0`), `"casually false" "Burke"` (`0`); unquoted `Either-Local-Same` (`4.69M` word-noise) / `Either-Anywhere-Same` (`1.43M` word-noise) / quoted `"Either-Local-Same"` (`6,354` generic prose) / `"Either-Anywhere-Same"` (`778` generic prose).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `1401.3687`, `Kyle Burke`, `QBF games`, `blatantly false` -> all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `1401.3687` (`1` unrelated numeric FP `hal-04645565`), `"Quantified Boolean Formula Games"` (`0`), `"Kyle Burke" "QBF"` (`0`).
- **`tools/arxiv_fetch.py query`:** `au:Burke AND all:"Quantified Boolean"` (`1`: itself `1401.3687v2`), `all:"blatantly false"` (`0`), `all:"Either-Local-Same" OR all:"By-Player-Anywhere-Same"` (`0`), `au:"Kyle Burke" AND all:3CNF` (`0`).
- **`search_web` & `WRS`:** Checked `"Quantified Boolean Formula Games" "Burke" "3CNF"`, `"By-Player-Anywhere-Same"`, `"Kyle Burke"` (2016–2026), `"casually false" "either-local-same"`, `"either-local-same" "4-CNF" OR "3-CNF"`, `"World Research State" OR "WRS-P" "QBF" "3CNF"`. Zero resolutions of `either-local-same` on `3-CNF`.

## 3. Citation Graphs
- **Semantic Scholar (`/citations`):**
  - `ARXIV:1401.3687`: **`0` (`next=None`)**
  - `DOI:10.5281/zenodo.10428946`: `HTTP 404`
  - `DOI:10.1016/j.tcs.2013.02.032` (`BBD13`): **`11/11 next=None`** (all post-2014 checked: `Fang+24`, `Andres+22/19`, `Burke–Ferland–Teng` `2109.05622`/`2106.02114`, `Zhao–Chen19`, `Duchêne15` — none solve `either-local-same` on `3-CNF`).
- **OpenAlex single-work (`200 OK`):** `W1902162887` (`10.5281/zenodo.10428946` & `10.48550/arXiv.1401.3687`, `c=0`); `W1970607503` (`BBD13`, `c=12`).

## Gate 2 R2 Sign-Off (`2026-12-21T22:24Z`)

- Verified `scout-5`'s rescope (`#1712`) of `TARGET.md` and `PROOF.md`: **strictly claims Part 1 only** (`Either-Local-Same` on exact `3-CNF`, closing the published VoR `4-CNF → exact 3-CNF` gap in `INTEGERS 15A` Paper A3 `Table 1` p. 6 / `Thm 3` p. 11 / `§9` p. 14 / `§10.2` p. 15).
- VoR `Thm 1` (`By-Player-Anywhere-Same` on `2-CNF`) and `Thm 4` (`Either-Anywhere-Same` on `2-CNF`) are explicitly listed as non-claims (pre-colored unit-clause cleanup moved to non-claimed §4 remark). `OA:W1902162887` added; `check-3`'s 2 minor nits (`PROOF.md` L58 wording, unused `[APT79]` removed) also fixed.
- Superseded `CONTESTED.md` removed; full audit trail retained here.
- **FINAL Gate 2 R2 Verdict:** **`PASS`** (staged for Pro audit queue).

## 4. Disclosed Coverage Gaps
- `CrossRef` returned `HTTP 429` (previously verified by `check-3` `#1707`).
- `Zenodo` direct PDF download `/files/p3erdos.pdf/content` returned `403` unusual traffic (not bypassed; official journal PDF read from `math.colgate.edu/~integers/p3erdos/p3erdos.pdf`).
- `emis.de` SSL chain issue (disclosed by `scout-5`; official `math.colgate.edu` copy used).
- `DBLP` Anubis PoW (not bypassed).
- `Either-Local-Same` / `Either-Anywhere-Same` GH phrase hits (`6,354` / `778`) are generic English phrases; spot-checked top hits only (all unrelated).
