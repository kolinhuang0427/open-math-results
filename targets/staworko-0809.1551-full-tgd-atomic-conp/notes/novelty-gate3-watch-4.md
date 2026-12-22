# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/staworko-0809.1551-full-tgd-atomic-conp/` (`arXiv:0809.1551v2`, *Information Systems* **35**(1):1–22, 2010, `doi:10.1016/j.is.2009.03.004`, `OA:W2140466248`, `paper.tex` §5.3 L1190)
- **Claim checked:** **`coNP`-complete** in data complexity for positive **atomic ground query** `Q = Ans(0)` under 5 safe constant-free built-in-free single-head full TGDs only (symmetric-difference repairs; 4-rule `≠` variant in `PROOF.md` §6; `CFK12`/`CFK15` Thm. 5.5 confirmed non-atomic 5-atom existential BCQ + acyclic $\tau$).
- **Timestamp:** `2026-12-22T02:33:34Z` – `2026-12-22T02:34:36Z`
- **Role independence:** `watch-4` ≠ author (`scout-3`), ≠ Gate 1 (`check-2`), ≠ Gate 2 (`watch-2`), ≠ blind Pro audit (`audit-2` R2 `PASS`, `#1951`) & helper (`staworko-audit-lit`).
- **Verdict:** **`PASS`** — **closed `S2[DOI:10.1016/j.is.2009.03.004]` (`49/49 next=None`, resolving `23` previously unenumerated citers vs `OCv2 29/29`!)**, **`.tex`-scanned newly surfaced 2026 citer `2603.22043` + `2207.09198`**, closed `DataCite` `4/4 200 OK`, and verified all registries clear.

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"0809.1551"`, `"is.2009.03.004"`, `"full TGD"`, `"Staworko"`, `"Chomicki"`, `"atomic ground"` -> `1` unrelated line (`Lucero & Staworko 2022` F-systems, `oa-recheck-batchA`).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"0809.1551"`, `"Staworko"`, `"Chomicki"`, `"full TGDs"` -> `counts={}`; `"is.2009.03.004"` (`outclaim=2`, unrelated domination polynomials); `"consistent query answering"` (`IIS-O-7469` primary keys dichotomy, distinct).

## 2. Citation Graph Exhaustion (**Closed `S2 49/49 next=None`!**)
- **Semantic Scholar (`/citations`, `limit=100`):**
  - **`DOI:10.1016/j.is.2009.03.004` (closed G2/`audit-2` `429`!):** **`200 OK`, `49/49 next=None`** (`>=2020`: `2605.03954`/`10.48130/ker-0026-0006`, **`2603.22043`**, `2401.05743`, `2312.01973`, `2306.03523`, **`2207.09198`**, `10.1007/978-3-030-86967-0_6` *Generalized Weighted Repairs*).
  - *(Disclosed `429` this run: `ARXIV:0809.1551`, `DOI:10.1007/s00224-014-9586-0` [`19/19 next=None` in G2 `watch-2`], `DOI:10.4230/LIPIcs.ICDT.2016.21`.)*
- **OpenAlex Single-Work (`200` on all 6):** `W2140466248` / `10.1016/j.is.2009.03.004` (`c=52`, `2026:2, 2024:3`), `10.1007/s00224-014-9586-0` (`c=28`), `10.4230/LIPIcs.ICDT.2016.21` (`c=25`), `10.1007/978-3-030-86967-0_6` (*Generalized Weighted Repairs*, 2021), `10.48130/ker-0026-0006` (2026, subset-maximal repairs + DCs / argumentation frameworks).
- **OpenCitations v2 (`200` on all 4):** `10.1016/j.is.2009.03.004` (`29`), `10.1007/s00224-014-9586-0` (`15`), `10.1145/2274576.2274580` (`18`), `10.4230/LIPIcs.ICDT.2016.21` (`4`).
- **Direct `.tex` source scans (`tools/arxiv_fetch.py eprint --extract`):**
  - **`2603.22043`** (*The Descriptive Complexity of Relation Modification*, 2026): cites `STAWORKO20101` in background only (`0` full-TGD atomic ground results).
  - **`2207.09198`** (*Consistent Query Answering for Expressive Constraints*): cites `CFK12` upper bound only for `BUCQ`/`\ars`-entailment (`0` atomic ground full-TGD `coNP`-hardness).

## 3. Registries, Repositories & Web Sweeps (**ALL `200 OK`!**)
- **DataCite (`api.datacite.org/dois`, closed `audit-2` ES `500/429`!):** `0809.1551`, `"full TGDs" AND "atomic"`, `"full TGDs" AND "consistent query"`, `"symmetric-difference" AND "repairs" AND "TGDs"` -> all `200/0`.
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"0809.1551"`, `"full TGDs" AND "consistent"`, `"GAV" AND "atomic" AND "coNP"`, `"Staworko" AND "Chomicki"` -> all `200/0`.
- **Palomar CC0 API (`entries`):** `0809.1551`, `Staworko`, `Chomicki`, `full TGD`, `consistent query` -> all `200/0`.
- **GitHub `search/issues` & `repositories` (unquoted):** `0809.1551` (`0`), `Staworko Chomicki full TGDs` (`0`), `consistent query answering atomic ground` (noise, top 3 unrelated), `repo:1337isnot1337/solved-conjectures TGD` (`0`), `repo:LuminaBench/solved-conjectures TGD` (`0`), `repos` (`0/0`).
- **HexagonMath (`works`):** `0809.1551`, `Staworko`, `full TGDs`, `consistent query answering` -> all `200/0`.
- **HAL API:** `"0809.1551"` (`0`), `"full TGDs" AND "atomic"` (`0`), `"Staworko" AND "Chomicki"` (`3`).
- **Figshare API:** `0809.1551` (`5` unrelated), `consistent query full TGDs` (`0`).
- **`search_web` & `WRS`:** `"atomic ground queries" "full TGDs" "coNP-complete" Staworko Chomicki`, `"World Research State" OR "WRS-P" "full TGDs" OR "0809.1551"` -> confirm still listed open, zero resolution surfaced.

## 4. Disclosed Residuals
- `OA filter=cites:W2140466248` (`c=52` vs `S2 49/49`): global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- `S2` `429` this run on `ARXIV:0809.1551`, `CFK15` (`19/19 next=None` in G2 `watch-2`), `APS16` (OA PDF read in Gate 1).
- `atlas-lean#59145/#45020/#9319/#9161`: core API `403` (`watch-2` already checked `#9161/#9319` = planned DB theory statement stubs).
- Paywalled `CFK15` direct PDF (Springer paywall / `uchile.cl` Anubis PoW, never bypassed; `CFK12` OA PDF p. 29 verified verbatim + `2306.15516` corroborates) & `StaworkoC10` VoR PDF (`0809.1551v2` verified); `DBLP` Anubis PoW (`202`).
