# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/alur-2016-mdpao-decidability/`
- **Primary source:** Rajeev Alur, Marco Faella, Sampath Kannan, and Nimit Singhania, *Hedging Bets in Markov Decision Processes*, *CSL 2016*, *LIPIcs* **62**:29:1–29:20 (`doi:10.4230/LIPIcs.CSL.2016.29`, `OA:W2547295696`), §8 p. 29:20.
- **Claim checked:** Disproof that two-register `MDPAO`s always admit eventually-periodic optimal strategies (9-state 2-register `MDPAO` under exact *CSL 2016* §2–§3 semantics with $2\cos(2\theta) = -3/2$, refuting global, single-initial-state, $\omega$-, and randomized eventual periodicity).
- **Independence:** `watch-4` is strictly independent of author (`scout-3`), Gate 1 (`check-3`), Gate 2 (`watch-1`), blind Pro auditor (`audit-2`), and `alur-audit-lit`.
- **Window (UTC):** `2026-12-21T23:04:00Z` – `2026-12-21T23:07:31Z`
- **Verdict:** **`PASS`** (NO prior disproof or resolution found across 2016–2026; fresh `Palomar` CC0 API `5/5`, `1337isnot1337/solved-conjectures`, `isitsolved_watch`, `novelty_grep`, `S2 3/3`, `DC 5/5`, unquoted `GH 8/8`, `HX 4/4`, `HAL 3/3`, `FS 3/3`, and `.tex`-scans of `1804.10896` & `2609.19438` all clear).

## 1. Local Watch, `Palomar`, & `arXiv` Queries
- `tools/novelty_grep.py` (0/376 relevant): `LIPIcs.CSL.2016.29` / `CSL.2016.29` (`1` line: own `OA` index snapshot), `MDPAO` (`0`), `2609.19438` (`0`), `1804.10896` (`0`), `Faella` (`2`: own snapshot + unrelated `ASGAL`).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits across all 4 queries (`CSL.2016.29`, `MDPAO`, `Alur Faella`, `alternative objectives Markov`).
- **Palomar Registry CC0 API (`5/5` `200 OK`):** `MDPAO` (`0`), `CSL.2016.29` (`0`), `Faella` (`0`), `alternative objectives` (`0`), `solvency` (`0`).
- `tools/arxiv_fetch.py query`: `all:"MDPAO"` (`0`), `all:"Hedging Bets in Markov Decision Processes"` (`0`), `all:"alternative objectives" AND all:"eventually periodic"` (`0`).
- **Independent `.tex`-scans (`tools/arxiv_fetch.py eprint`):**
  - `1804.10896` (only citer of *CSL 2016*): `.bbl` citation only, `0` body hits.
  - `2609.19438` (Guilmant–Luca–Mayr–Ouaknine–Worrell 2026, solvency games — cited & distinguished in `TARGET.md` / `COUNTEREXAMPLE.md`): `0` hits on `MDPAO`/`hedging bets`/`CSL.2016.29`/`Faella`/`Singhania`/`alternative objective`.

## 2. Citation Graph Close (2016–2026)
- **Semantic Scholar (`S2`, `3/3` `200 OK`, all `next=None`):**
  - `DOI:10.4230/lipics.csl.2016.29`: **`n=1 next=None`** (`2018`, `1804.10896` — exact parity with `OA c=1`!).
  - `ARXIV:1804.10896`: **`n=5 next=None`** (all concurrent/finite-memory/bidding determinacy games; none touches `MDPAO`).
  - `ARXIV:2609.19438`: **`n=0 next=None`**.
- **OpenAlex single-work (`200 OK`):** `W2547295696`, `c=1` (`2018:1`, zero post-2018 citers).
- **OpenCitations v2 (`200 OK`):** `n=0`.

## 3. DataCite, Zenodo, GitHub (Unquoted + `1337isnot1337`), HX, FS, HAL & Web/`WRS`
- **DataCite (`5/5` `200 OK`):** `"LIPIcs.CSL.2016.29"` (`0`), `"two-register" AND "MDPAO"` (`0`), `"MDPAO"` (`1`: self `10.4230/lipics.csl.2016.29`), `"Alur" AND "Faella" AND "Markov"` (`1`: self), `"alternative objectives" AND "Markov decision"` (`2`: self + unrelated `10.26083/tuda-7583`).
- **Zenodo (`3/5` `200 OK`):** `"CSL.2016.29"` (`0`), `"MDPAO"` (`0`), `"alternative objectives" AND "Markov decision"` (`0`). (2 longer `AND` queries timed out — covered by `watch-1` G2 `ZN 14/14 = 0` + `DC 5/5`.)
- **GitHub API (unquoted per `#1507`, `8/8` `200 OK`):** Issues: `MDPAO` (`0`), `CSL.2016.29` (`0`), `Alur Faella Markov` (`0`), `Hedging Bets Markov Decision` (`4` unrelated sports/chat bots), `MDPAO repo:1337isnot1337/solved-conjectures` (`0`). Repos: `MDPAO` (`1`: unrelated `MatiGabriel/Mdpaola`), `CSL.2016.29` (`0`), `Hedging Bets Markov Decision` (`0`).
- **HexagonMath (`4/4` `200 OK`, `works`):** `0/0/0/0`.
- **Figshare (`3/3` `200 OK`):** all unrelated protein/saponin/portfolio FPs.
- **HAL (`3/3` `200 OK`):** `0/0/0`.
- **`search_web` incl. `World Research State` (`WRS`):** `0` resolutions across 2016–2026 (`WRS` returned only `CSL.2016.29` itself).

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2547295696`:** `HTTP 429` (`c=1` matched identically by `S2 1/1 next=None`, `.tex`-scanned `1804.10896`).
- **`Zenodo` timeouts (2/5):** `"two-register" AND "eventually periodic" AND "Markov"` and `"Alur" AND "Faella" AND "Singhania"` (covered by `watch-1` G2 `ZN 14/14 = 0` and `DC 5/5`).
- **`CrossRef`:** `404` on LIPIcs DOI (indexed in DataCite).
- **`DBLP`:** Anubis `202` (not bypassed); Google Scholar not directly scraped.
- **`OEIS`:** N/A (MDPAO counterexample, not an integer sequence).
