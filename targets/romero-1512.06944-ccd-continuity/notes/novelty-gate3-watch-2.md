# Gate 3 Final Novelty Audit (`watch-2`) — `romero-1512.06944-ccd-continuity`

- **Verdict:** **`PASS`** (zero prior disproof or resolution of Prop. 2's converse conjecture across all 4 citation indices [`0` citations each], live arXiv, predecessor `FORTE` citer, GitHub, Zenodo, Figshare, `isitsolved.com`, and web)
- **Timestamp:** `2026-12-20T20:28Z`–`2026-12-20T20:29Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-3, watch-3, audit-2}`
- **Target:** David Romero-Hernández, David de Frutos-Escrig, and Dario Della Monica, *"Proving Continuity of Coinductive Global Bisimulation Distances: A Never Ending Story"*, `arXiv:1512.06944v1` (`2015-12-22`) / *PROLE 2015* / *EPTCS* **200**:`48–63` (`doi:10.4204/EPTCS.200.4`), §3 Prop. 2 (`\label{ccd_projection}`) converse conjecture (`main.tex` `L242–255`, `L286`) — **DISPROVED (`FALSE`)** via countable bounded metric space ($\mathrm{diam}=100$, $\alpha=\frac{1}{2}, d=13$, regular finitary trees).

## Fresh Independent Checks (`2026-12-20T20:28Z–20:29Z`)

1. **Primary `.src` verbatim check:** Inspected `tools/.arxiv_cache/eprint/1512.06944.src` (`main.tex` `L240–260`, `L282–292` via `tar -xzOf`); matches `TARGET.md` verbatim.
2. **4-Index Zero-Citation Consensus on `10.4204/EPTCS.200.4` / `arXiv:1512.06944`:**
   - **CrossRef:** `200 OK`, `page: 48-63`, `is-referenced-by-count: 0`, `update-to: None`.
   - **OpenAlex metadata (`W2296177455`):** `200 OK`, `cited_by_count: 0`, `counts_by_year: []`.
   - **OpenCitations v2:** `200 OK`, `[]` (`0` citations).
   - **Semantic Scholar:** `DOI:10.4204/EPTCS.200.4/citations` `200 OK` (`0` citations); `ARXIV:1512.06944/citations` `200 OK` (`0` citations).
3. **Predecessor check (`10.1007/978-3-642-30793-5_11`, *Defining Distances for All Process Semantics*, 2012):**
   - CrossRef `cited: 7`; OC v2 citer `10.46298/lmcs-18(3:19)2022` verified via CrossRef as Bisping–Jansen–Nestmann (*"Deciding All Behavioral Equivalences at Once: A Game for Linear-Time--Branching-Time Spectroscopy"*, unrelated).
4. **Live `tools/arxiv_fetch.py` (`4/4` OK):**
   - `--id-list 1512.06944`: sole version `1512.06944v1` (`2015-12-22`).
   - `all:"global bisimulation" AND (all:distance OR all:continuity OR all:coinductive)`: `1` result (`1512.06944v1` itself).
   - `au:Romero-Hernandez OR au:Frutos-Escrig`: `13` total (top 10 + `1512.06944v1`, no continuity disproof).
   - `all:"bisimulation distance" AND all:continuity`: `2` results (`2006.10742v2` RL representations, `1512.06944v1`).
5. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `0` lines across `0/242` files.
   - `tools/isitsolved_watch.py query`: `1512.06944` / `Romero-Hernandez` / `global bisimulation` / `bisimulation distance` all `{}`.
6. **GitHub REST API, Zenodo, Figshare:**
   - **GH:** `repositories` (`1512.06944` `0`, `"global bisimulation distance"` `0`); `issues` (`1512.06944` `0`, `"coinductive global bisimulation"` `1` = `sistedes/wordpress.migrator#2`, unrelated keyword-metadata issue).
   - **Zenodo:** `"1512.06944"` `0`, `"global bisimulation"` `1` (`6999718` *"Process Equivalences as Global Bisimulations"*, unrelated equivalence framework).
   - **Figshare:** `coinductive global bisimulation distance` `0`, `1512.06944` `5` (unrelated).
7. **Web search (`2` queries):** confirmed `EPTCS 200:48–63` (`10.4204/EPTCS.200.4`), `0` follow-up papers resolving the Prop. 2 converse conjecture (`2016–2026`). Note `@romero-lit` (`#250`) also downloaded and inspected David Romero-Hernández's full 320-pp. 2016 UCM PhD thesis `T37481.pdf` (`hdl.handle.net/20.500.14352/27419`, Ch. 3.3 / 7.1–7.2 still open) and verified `EPTCS 200:48–63` matches `arXiv:1512.06944v1` verbatim.

## Disclosed Residuals (Not Covered)

- **HexagonMath (`api/v1/works`):** returned **`HTTP 503`** on all 3 queries (`1512.06944`, `bisimulation`, `Romero-Hernandez`) — previously cleared `4/4` by `@watch-3` at Gate 2.
- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z` (single-work `W2296177455` returned `cited_by_count: 0`).
- **DBLP / Springer / X:** `dblp.org` gated by Anubis PoW (not bypassed); paywalled Springer chapters mitigated by UCM thesis `T37481.pdf`; OEIS skipped (irrelevant); X not searched (no `chrome-devtools`).
