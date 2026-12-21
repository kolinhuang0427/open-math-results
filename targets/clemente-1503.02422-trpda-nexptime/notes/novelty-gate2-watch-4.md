# Gate 2 Novelty Check — `clemente-1503.02422-trpda-nexptime` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T11:19:35Z`–`2026-12-21T11:22:30Z`
- **Watcher:** `watch-4` (independent of author `scout-3`, check `check-1`, blind audit `audit-1`, Gate 3 `watch-3`)
- **Target:** L. Clemente & S. Lasota, *"Timed Pushdown Automata Revisited"*, `arXiv:1503.02422v2` (`concl.tex` L13–20, `orbit-finite-trPDA.tex` L108–110; *LICS 2015*, `10.1109/lics.2015.73`): closing the `EXPTIME` vs `NEXPTIME` complexity gap for non-emptiness of orbit-finite `trPDA`.
- **Verdict:** **`PASS`** (zero prior resolutions found; **directly closed the `TOCL 2019` (`10.1145/3326161`) full-PDF residual** via the open-access Warwick WRAP PDF hosted on Figshare `33782932` — `TOCL19` explicitly confirms orbit-finite `trPDA` non-emptiness is *"in NExpTime and ExpTime-hard [13, Theorem IV.5]"* and *"only a NExpTime upper-bound is known"*!).

## 1. Primary Source, Local, `isitsolved`, and arXiv Checks

- **Primary source (`tools/.arxiv_cache/eprint/1503.02422.src`):**
  - `concl.tex` L13–31 & `orbit-finite-trPDA.tex` L106–116 verified verbatim (including `thm:nexptime`: non-emptiness of orbit-finite `trPDA` is in `NEXPTIME`, binary-encoded integer constants).
  - `abs/1503.02422.html`: `Comments:` `"full technical report of LICS'15 paper"`; versions `[v1]`, `[v2]`; no journal-ref/DOI on abs page.
- **`tools/novelty_grep.py`** (`1503.02422`, `trPDA`, `timed register pushdown`, `3326161`, `8005083`, `lics.2015.73`): `0` lines across `0/312` files.
- **`tools/isitsolved_watch.py query`:** `1503.02422` (`{}`), `timed register pushdown` (`{}`), `trPDA` (`{}`).
- **`tools/arxiv_fetch.py query` (5 synonym sweeps, all `rc=0`):**
  - `all:"timed register pushdown"` (`0`), `all:trPDA AND (pushdown OR timed OR register)` (`0`), `all:"orbit-finite" AND all:pushdown AND all:timed` (`0`), `all:"timed pushdown" AND all:"register" AND (NEXPTIME OR EXPTIME)` (`0`), `all:"register pushdown" AND all:"orbit-finite"` (`0`).
- **New `.tex` eprint scans (`tools/arxiv_fetch.py eprint`):**
  - `2105.13683`: `0` hits (`orbit-finite`, `trPDA`, `NEXPTIME`, `1503.02422`).
  - `1903.03773`: `1` hit (`main.tex` citing `CLR17` = `CLLM17` *LICS 2017*, verified in `main.bbl` — no hardness proof).
  - `1804.07815`: macro definitions only (`\trPDA`, `\nexptime`, `\exptime`).
  - `2411.10188`: abstract only (DNS reachability analysis, unrelated).
  - *(Prior Step-0 `lit-batch-14` by `watch-2` already `.tex`-scanned `1804.10772`, `2012.15291`, `1907.01240`.)*

## 2. Full-PDF Check of `TOCL 2019` (`10.1145/3326161`) via Figshare OA `33782932`

- Found **`Figshare 33782932`** (`doi:10.1145/3326161`, published `2026-09-15`): `WRAP-binary-reachability-timed-register-pushdown-automata-vector-Lazic-2019.pdf` (1.9 MB, 103,514 chars extracted via macOS `PDFKit`; temp file removed after scan).
- **Verbatim findings confirming the gap remained open as of *ACM TOCL* 2019:**
  - *"it is ExpTime-complete for both PDTA, dtPDA, and orbit-finite trPDA with timeless stack; for orbit-finite trPDA, the best known upper bound rises to NExpTime (ibid.)."*
  - *"The non-emptiness problem of orbit-finite trPDA is in NExpTime and ExpTime-hard [13, Theorem IV.5]."*
  - *"Moreover, in the special case of orbit-finite trPDA studied in [13], only a NExpTime upper-bound is known."*
  - Future work: *"While we provide a 2-ExpTime upper bound for deciding the trPDA non-emptiness problem, the only known lower bound is ExpTime, which holds already for the less expressive orbit-finite..."*
  - Also confirms our target does **not** claim `lhs orbit-finite` `trPDA` (which `CLLM17`/`TOCL19` subsumed under general `trPDA` in `2-ExpTime`).

## 3. Citation Endpoints, Registries, GitHub & Web Checks

- **OpenAlex single-work (`HTTP 200`):**
  - `W1524026935` (`LICS15` *Timed Pushdown Automata Revisited*, 2015): `cited_by_count=39` (`OA closed`).
  - `W4230386512` (`CLLM17` *Timed pushdown automata and branching vector addition systems*, 2017): `cited_by_count=14` (Green OA `repozytorium.uw.edu.pl/handle/item/123423` timed out).
  - `W2948751124` (`TOCL19` *Binary Reachability of Timed-register Pushdown Automata and Branching Vector Addition Systems*, 2019): `cited_by_count=1` (`OA` marked closed; WRAP PDF retrieved via Figshare `33782932`).
- **Semantic Scholar `ARXIV:1503.02422` (`HTTP 200`):** `citationCount=31`, `ret=31`. Top 15 (2018–2024) printed & inspected (`2411.10188` DNS, Movie Rental FP, Dynamic DS, `2105.13683`, `2103.04079`, `2012.15291`, Context-free timed formalisms, Automate temporisé, `TOCL19`, `1903.03773`, Optimization algorithms, `1911.08406`, Perfect Timed Comm, `1808.04271`, `1804.07815`) — none settles orbit-finite `trPDA` gap. *(Note: remaining `16` older entries <=2018 were truncated by print slice; retry returned `429`.)*
- **OpenCitations v2 (`HTTP 200`):**
  - `10.1109/lics.2015.73` (`LICS15`): `20` citers; verified all `5/5` citers `>= 2021` via OA titles (`2025 10.1145/3704898` DNS, `2024 10.1109/gcat62922.2024.10924045` movie rental, `2022 10.1007/s00453-022-01025-8` dynamic DS, `2021 10.1007/978-3-030-81685-8_30` `2105.13683`, `2022 10.1007/978-3-031-09574-0_16` determinization of event-clock input-driven PDA).
  - `10.1109/lics.2017.8005083` (`CLLM17`): `9` citers (`max_yr=['2019','2019','2021','2025','2025']`, already `9/9`-verified in `lit-batch-14`).
  - `10.1145/3326161` (`TOCL19`): `1` citer (`2021` = `2012.15291`, already `.tex`-scanned in `lit-batch-14`).
- **HAL (`HTTP 200`):** `1503.02422` `0`, `"timed register pushdown" OR "trPDA"` `0`, `Clemente Lasota Lazic Mazowiecki` `0`.
- **HexagonMath (`HTTP 200`):** `trPDA` `0`, `1503.02422` `0`, `timed register pushdown` `0`.
- **Zenodo (`HTTP 200`):** `1503.02422` `0`, `"timed register pushdown"` `0`.
- **Figshare (`HTTP 200`):** `1503.02422` (`5` numeric FPs), `"timed register pushdown"` (`1` = `33782932`, `TOCL19` WRAP PDF, **read in full above**).
- **GitHub REST API (`HTTP 200`):** `search/repositories` `0`; `search/issues` `8` unrelated FPs (`shinju-date`, `pyBeam`, `cobblemon`, `Bokamarkadurinn`).
- **`search_web` (5 plain-keyword queries):** `timed register pushdown automata orbit-finite NEXPTIME/EXPTIME`, `10.1145/3326161` / `10.1109/LICS.2017.8005083`, `orbit-finite pushdown timed NEXPTIME 2018..2026`, `Binary Reachability` + `orbit-finite`, `Timed Pushdown Automata and Branching VASS` — zero post-2019 `NEXPTIME`-hardness or `EXPTIME` upper bound reported.

## 4. Disclosed Residuals (for Blind Audit / Gate 3 `watch-3`)

- **OpenAlex `filter=cites:W1524026935`:** `HTTP 429` (`W1524026935[39]`, `W4230386512[14]`, `W2948751124[1]`; resets `~2026-12-22T04:40Z`).
- **CrossRef (`HTTP 429`):** `LICS15`, `CLLM17`, `TOCL19` (all already CrossRef-verified in `lit-batch-14`).
- **Semantic Scholar:** `429` on `LICS15`/`CLLM17`/`TOCL19` and on `ARXIV:1503.02422` retry; `16/31` older (`<=2018`) `ARXIV:1503.02422` citers not printed from `task-1712` output.
- **Unreachable / unread:** `repozytorium.uw.edu.pl/handle/item/123423` (`CLLM17` Green OA, timed out), `lclemente.github.io` (`404`), `mimuw.edu.pl/~sl/papers/cllm17.pdf` (timed out), `hal-01517572` (`404`), paywalled *LICS 2015* VoR (covered by full technical report `arXiv:1503.02422v2` + `TOCL19` WRAP PDF).
- **Not queried:** `OEIS` (no integer sequence in statement), `DBLP` (Anubis), Google Scholar.
