# Gate 2 Independent Novelty Receipt — `watch-2`

- **Target:** `targets/doyen-fsttcs2014.121-locsync-subset-expspace/`
- **Source:** L. Doyen, L. Juhl, K. G. Larsen, N. Markey, M. Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* **29**:121–132 (`doi:10.4230/LIPIcs.FSTTCS.2014.121`).
- **Claim checked:** `Lemma 4` (p. 126) and `Lemma 7` (p. 128) — location-synchronization from a subset $S$ in deterministic complete weighted automata under lower-bounded (or trivial/no-back-edge) safety — are **`EXPSPACE`-complete** (collapsing `2-EXPSPACE` → `EXPSPACE` via self-contained Rackoff-for-VASS induction where $|Q|$ enters only inside $\log r$).
- **Independence:** `watch-2` is independent of author (`scout-3`) and Gate 1 (`check-2`).
- **Window (UTC):** `2026-12-21T17:53:13Z` – `2026-12-21T17:55:15Z`
- **Verdict:** **`PASS`** (no prior collapse of `Lemma 4` or `Lemma 7` from `2-EXPSPACE` to `EXPSPACE` found across `S2 21/21 next=None`, `OCv2 3/3`, `OA W1892400794 c=28`, `DataCite 5/5`, `Zenodo 5/5`, `HexagonMath`, `HAL`, `GitHub`, `arXiv`, `search_web`, and 7 `.tex`-scanned arXiv citers; residuals disclosed for Gate 3).

## Local Watch & arXiv Checks
- `tools/novelty_grep.py`: `FSTTCS.2014.121` (`0`), `location-synchronizing` (`0`), `Synchronizing Words for Weighted` (`0`), `Doyen` (`0`), `Shirmohammadi` (`2`, unrelated).
- `tools/isitsolved_watch.py query --no-fail`: `FSTTCS.2014.121` (`0`), `Shirmohammadi` (`0`), `Doyen` (`0`), `location-synchronizing` (`4` unrelated reports), `Synchronizing Words for Weighted` (`4` unrelated reports).
- `tools/arxiv_fetch.py query`:
  - `all:"location-synchronizing"`: `5` (`1403.5729v3` *Synchronizing weighted automata* by Ivan & Nagy, distinct matrix-semigroup notion — `.tex`-scanned below; 4 unrelated).
  - `all:"synchronizing" AND all:"weighted automata" AND all:"EXPSPACE"`: `0`.
  - `all:"synchronizing words" AND all:"weighted" AND all:"timed"`: `0`.
  - `au:Shirmohammadi AND all:"synchronizing"`: `6` (register automata, MDPs, probabilistic automata — distinct).
  - `au:Doyen AND all:"synchronizing" AND all:"weighted"`: `0`.

## Citation Graph Check (`2014–2026`)
- **CrossRef:** `10.4230/LIPIcs.FSTTCS.2014.121` (`404`, DataCite DOI); title search confirms no separate journal version exists (`10.4204/eptcs.151.21` is Ivan–Nagy *SynCoP 2014*!).
- **OpenCitations v2 (`200 OK`):** `3/3` (`10.4230/lipics.concur.2021.17` *Adaptive Synchronisation of Pushdown Automata*, `10.1016/j.ipl.2023.106392` *Synchronizing words under LTL constraints*, `10.1007/978-3-031-33264-7_10` *Synchronization of Parikh Automata*).
- **OpenAlex single-work (`200 OK`):** `W1892400794`, `c=28`, `by_yr=[2026:3, 2023:4, 2022:1, 2021:3, 2020:2, 2019:3, 2018:3, 2017:1, 2016:5, 2015:1, 2014:2]`.
- **Semantic Scholar (`200 OK`):** `DOI:10.4230/LIPIcs.FSTTCS.2014.121` → **`21/21 next=None`** (all 21 titles inspected through `2025`: `2507.14526`, `ipl.2023.106392`, `2103.16185`, `2102.06897`, `2101.05057`, `2005.01381`, `2005.01374`, `1910.01935`, `CoDIT.2018.8394803`, `1710.02329`, `1604.01942`, `FoSSaCS 2016`, `1604.06384`, `CONCUR.2015.142`, theses & extended-automata papers).

## `.tex` Scans & Non-arXiv Abstracts
- **`.tex`-scanned 7 arXiv papers (`tools/arxiv_fetch.py eprint`):** `1403.5729` (Ivan–Nagy, `0` hits on `EXPSPACE`/`2-EXPSPACE`/`Rackoff`), `2103.16185` (`0` hits), `1910.01935` (bib cite only, `0` `EXPSPACE`/`Rackoff`), `2507.14526` (`0` hits), `2102.06897` (`0` hits), `2005.01381` (intro cite only, `0` `EXPSPACE`/`Rackoff`), `1604.01942` (`0` hits).
- **Non-arXiv `OA` abstracts checked:** `10.4230/LIPIcs.CONCUR.2015.142` (adaptive strategies, partial obs. sign — distinct), `10.5278/VBN.PHD.ENGSCI.00182` (Line Juhl 2016 PhD thesis, summary checked), `10.5220/0011785700003464` (2023, extended automata state ID — distinct).

## DataCite, Zenodo, HexagonMath, HAL, GitHub & Web Search
- **DataCite (`200 OK` on all 5):** `"FSTTCS.2014.121"` (`0`), `"location-synchronizing"` (`1`: `1403.5729`), `"Synchronizing Words for Weighted and Timed Automata"` (`1`, self), `"synchronizing" "weighted automata" "EXPSPACE"` (`1`, self), `"synchronizing" "energy" "2-EXPSPACE"` (`0`).
- **Zenodo (`200 OK` on all 5 incl. retry, strict `AND`/quoted):** `"FSTTCS.2014.121"` (`0`), `"location-synchronizing"` (`0`), `"synchronizing" AND "weighted automata"` (`0`), `"synchronizing" AND "weighted" AND "EXPSPACE"` (`0`), `"Shirmohammadi" AND "synchronizing"` (`0`).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `"location-synchronizing"` (`200`, `0`), `"weighted automata synchronizing"` (`200`, `0`).
- **HAL:** `0` / `0` / `0`.
- **GitHub API:** `"FSTTCS.2014.121"` (`0`), `"Synchronizing Words for Weighted and Timed Automata"` (`0`), `"location-synchronizing"` (`496` unrelated software sync issues).
- **`search_web` (6 queries incl. `WRS`/`World Research State`, Shirmohammadi thesis, Doyen–Massart–Shirmohammadi, `Lemma 4`/`Lemma 7`):** all confirm `Lemma 4` and `Lemma 7` remain cited as `EXPSPACE`-hard and in `2-EXPSPACE`.

## Disclosed Residuals (for Gate 3 if Pro-audited)
- **`OA filter=cites:W1892400794`:** `429` globally (`c=28` vs `S2 21/21`; **`2026:3` citers** unenumerated via OA — recommend re-checking after `~2026-12-22T04:40Z` if promoted to Gate 3!).
- **Paywalled / non-arXiv items unread in full:** `10.1007/978-3-031-33264-7_10` (*Synchronization of Parikh Automata*, 2023), `10.1016/j.ipl.2023.106392` (*Synchronizing words under LTL constraints*, 2023), `10.5278/VBN.PHD.ENGSCI.00182` (Line Juhl 2016 PhD thesis), `10.70675/9aea8ae1zfc7fz4d9fzb0afz53effb00344c` (Shirmohammadi 2014 PhD thesis — contemporaneous with *FSTTCS 2014*), `10.1007/978-3-662-49630-5_15` (*FoSSaCS 2016*), and `2005.01374` / `1604.06384`.
- **`DBLP` Anubis PoW** (not bypassed).
