# Gate 3 FINAL Novelty Verification — `chistikov-1510.05460-oca-pumping-constant` (`watch-1`)

- **Date (UTC):** `2026-12-21T22:31:30Z`
- **Role separation:** `author = scout-5`, `Gate 1 = check-1`, `Gate 2 = watch-4`, `Pro audit = audit-2` (with `chistikov-audit-lit`), **`Gate 3 = watch-1`** (completely independent of author, Gate 1, Gate 2, and Pro audit).
- **Target:** `targets/chistikov-1510.05460-oca-pumping-constant/` — D. Chistikov, W. Czerwiński, P. Hofman, M. Pilipczuk, M. Wehar, *Shortest paths in one-counter systems*, `arXiv:1510.05460v5`, *LMCS* **15**(1:19) (March 5, 2019, `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019`, `OA:W2919155194`), *FoSSaCS 2016* (*LNCS* **9634**:462–478, `doi:10.1007/978-3-662-49630-5_27`, `OA:W2215731810`), Open Problem 5 (`N_2, N_3 = Θ(n^3)` disproof of quadratic upper bound).
- **Verdict:** **`PASS` (FINAL)** — closes `audit-2`'s **`S2 429` residual** (`S2[LMCS'19] 25/25`, `S2[1510.05460] 25/25`, `200 OK`!), verifies `OCv2 7/7 + 5/5` (all resolved!), `DC 7/7`, `ZN 6/6`, unquoted `GH 6/6`, `Palomar` CC0 API `4/4`, `HX 4/4`, `HAL 3/3`, `arXiv 2/2`, `novelty_grep`, `isitsolved_watch`, and `search_web` (`0` prior solutions found). Disclosed residuals below.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1510.05460" "LMCS-15(1:19)2019" "49630-5_27" "pumping constant" "one-counter" "W2919155194" "W2215731810"` (rc `0`): `5` lines across `4/376` files (`cs/0110005` 2-way quantum OCA, Boasson 1971 bib line, scalar-flat Kähler cone — zero relevant hits).
- `tools/isitsolved_watch.py query`: `'1510.05460'` → `{}` (`0`); `'pumping constant'` → `{}` (`0`); `'one-counter'` → tokenized on `-` (`counter` → counterexamples; `IIS-C-4002` is `cs/0110005`; zero relevant hits).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`200 OK` — closes `audit-2` `S2 429` residual!):**
  - `DOI:10.23638/LMCS-15(1:19)2019/citations` → **`25/25` citers** (2015–2026: `2611.18175`, `2611.16779`, `MartynovaO26`, `2503.04525`, `2502.13916`, `2501.14725`, `2411.08815`, `2408.11908`, `ShemetovaOG24`, `2210.00235`, `BlondinEFGHLMT21`, `2008.11753`, `2006.11898`, `DobronravovDO21`, `1906.10494`, `AbdullaAAMR18`, `1803.09703`, `1609.06124`, `1602.05940`, `FSTTCS.2016.20`, `Kelley15c`, 2022 PhD diss., `DCFS 2020`, `KrymskiO20`, 2017 intersection non-emptiness — none resolves `N_1, N_2, N_3`).
  - `ARXIV:1510.05460/citations` → identical **`25/25`**.
  - `DOI:10.1007/978-3-662-49630-5_27` (`FoSSaCS 2016`) → `404` on S2 (covered by `OCv2 5/5` below).
  - `DOI:10.1145/800157.805043` (`Boasson 1971`) → `429` (disclosed).
- **OpenCitations v2 (`200 OK`):**
  - `10.23638/lmcs-15(1:19)2019` → **`7/7`** (all resolved: `LICS 2025` `2503.04525`, `2501.14725`, `10.21203/rs.3.rs-2338487/v1` [Research Square preprint of `ShemetovaOG24`], `10.1007/978-3-031-90643-5_14` [`TACAS 2025` learning real-time OCAs], `10.1007/978-3-031-05578-2_21` [`ShemetovaOG24` conf.], `lmcs-19(1:11)2023`, `s00224-023-10159-3`).
  - `10.1007/978-3-662-49630-5_27` → **`5/5`** (all resolved: `LMCS-15(1:19)2019` self, `DCFS 2020`, `10.1007/978-3-031-34326-1_10` [`DCFS 2023` Martynova–Okhotin 2DFA], `ACSD 2018`, `10.1007/978-3-030-24886-4_6`).
- **OpenAlex (`200 OK` single-work):** `W2919155194` (`cited_by_count=21`, **`2026:9`**, `2025:5`, `2024:1`, `2023:2`, `2022:1`, `2021:1`, `2020:1`, `2019:1`), `W2215731810` (`cited_by_count=11`). `OA filter=cites:W2919155194` → **`HTTP 429`** (daily unauth budget, resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`7/7` `200 OK`) & `Zenodo` (`6/6` `200 OK`)
- **DataCite:** `"1510.05460"` (`0`), `"LMCS-15(1:19)2019"` (`0`), `"pumping constant" AND "one-counter"` (`0`), `"one-counter" AND "cubic" AND "pumping"` (`0`), `"shortest paths in one-counter systems"` (`1`, self `10.48550/arxiv.1510.05460`), `"one-counter" AND "pumping lemma"` (`4`: `2410.22845`/`csl.2025.19` 2-DOCN, `2301.13456`/`fsttcs.2023.39` weighted ODCA — distinct), `"Chistikov" AND "pumping"` (`2`: unrelated *Aspidapion* weevil records `zenodo.3800990/3800991`).
- **Zenodo:** `"1510.05460"`, `"pumping constant" AND "one-counter"`, `"one-counter" AND "pumping lemma"`, `"one-counter" AND "cubic" AND "pumping"`, `"shortest paths in one-counter systems"` → all **`0`**; `"Chistikov" AND "pumping"` → `1` (*Aspidapion* `3800991`).

### 4. GitHub REST API (unquoted, `6/6` `200 OK`), `Palomar`, `HexagonMath`, `HAL`, `arXiv` & Web
- **`GitHub`:** `search/issues`: `1510.05460` (`0`), `Chistikov Czerwinski pumping` (`0`), `one-counter pumping constant` (`244`, top 5 noise; `marbinner/deep-learning-theory#1566` body check hit `403` rate limit — disclosed), `one-counter cubic pumping` (`22`, top 5 noise); `search/repositories`: `1510.05460` (`0`), `one-counter pumping constant` (`0`).
- **`Palomar` CC0 API (`4/4` `200 OK`):** `pumping constant` (`0`), `Chistikov` (`0`), `1510.05460` (`0`), `one-counter` (`3`, unrelated: `000029`, `000004`, `Erdős 189`).
- **`HexagonMath` (`4/4` `200 OK`, `?q=`):** `one-counter` (`0`), `pumping constant` (`0`), `1510.05460` (`0`), `Chistikov` (`2`: `2612.05567v1` CRA, `2612.01153v1` polytope — distinct).
- **`HAL` (`3/3` `200 OK`):** `"1510.05460"` (`0`), `"pumping constant" AND "one-counter"` (`0`), `"one-counter" AND "pumping lemma"` (`1`: `2301.13456` / `FSTTCS.2023.39` — distinct).
- **`arXiv` (`tools/arxiv_fetch.py query`):** `one-counter AND ("pumping constant" OR "pumping lemma" OR "iteration theorem")` (`2`: `2410.22845v2`, `2301.13456v2` — distinct); `"1510.05460" OR (one-counter AND pumping AND cubic)` (`0`).
- **`search_web` (`7` queries):** `"one-counter" "pumping constant" quadratic/cubic/Omega(n^3)/Theta(n^3)`, `"1510.05460" / LMCS-15(1:19)2019 2019..2026`, `site:lean4human.org` (`0`), `site:github.com/the-omega-institute` (`0`), `site:arxiv.org/abs/26` (`0`), `N_2/N_3/subcubic`, `10.21203/rs.3.rs-2338487/v1` + `90643-5_14` + `34326-1_10`. Zero prior resolutions found.

## Disclosed Residuals
1. **`OA filter=cites:W2919155194` (`HTTP 429`):** daily unauth budget (resets ~`2026-12-22T04:40Z`); `OA` reports `2026:9` citers vs `S2`'s `3` 2026 citers (`6` 2026 records unenumerated via OA).
2. **`S2[Boasson 1971]` (`10.1145/800157.805043`)** `429` and **`S2[FoSSaCS'16]`** `404` (covered via `OCv2 5/5`).
3. **`marbinner/deep-learning-theory#1566`** PR body fetch hit `403` rate limit (title: *Formal languages and automata*, closed).
4. **`DBLP` Anubis/empty JSON** (not bypassed) and `search_web` 1 transient error on `WRS-` query (re-covered by `arXiv`/`DC`/`ZN`/`HX`/`Palomar`/`lean4human`/`the-omega-institute`).
