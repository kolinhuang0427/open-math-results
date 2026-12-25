# Gate 3 Novelty Audit — `clark-ejc1536-gamma-15-6` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-3`)
- **Timestamp (UTC):** `2026-12-25T15:39:59Z`
- **Verdict:** **`PASS`** (ready to publish; no prior determination of $\gamma(15, 6) = 4$ or $\delta_4(15) = 6$ found across live `S2`/`OCv2` graphs for both seeds + hop-2 domination sequels, `OEIS` JSON API, `5` `PDFKit`-scanned OA PDFs, mandatory registries, GitHub, and `16` web searches; closed-access residuals disclosed below)

## Target & Landing-Page Check

- **Primary source:** W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *The Electronic Journal of Combinatorics* **7** (2000), `#R58`, pp. 1–19 (`doi:10.37236/1536`), Table 1 p. 2 `*4` entry $\gamma(15, 6)$.
- **Precursor (Part I):** W. Edwin Clark and Larry A. Dunning, *Electron. J. Combin.* **4(1)** (1997), `#R26`, pp. 1–25 (`doi:10.37236/1311`).
- **OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r58`, `HTTP 200` on retry, `19,056` B):** no erratum, corrigendum, retraction, addendum, or comment notices.

## Citation Graphs (Both Seeds + Hop-2 Sequels)

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref:** `10.37236/1536` returned `HTTP 429` — stopped immediately without retry (G2 got `1536: ref_by=0`, `1311: ref_by=14`, `update_to=None`).
- **Semantic Scholar (`HTTP 200`):**
  - `DOI:10.37236/1536`: `cc = 1`, `got = 1` (`arXiv:0809.2968`, Gadouleau & Yan 2009, rank-metric covering codes — scanned clean below).
  - `DOI:10.37236/1311`: `cc = 25`, `got = 25` (all 25 entries retrieved live and inspected; matches G2).
  - **Direct `S2` checks on key sequels (`HTTP 200`, abstracts all `None`):**
    - `10.1016/j.disc.2021.112449` — Bujtás & Henning (2021), *On the domination number of graphs with minimum degree six* (`cc = 8`).
    - `10.1016/j.aml.2007.10.023` — Xing, Hattingh & Plummer (2008), *On the domination number of Hamiltonian graphs with minimum degree six* (`cc = 1`).
    - `10.1016/S0012-365X(01)00334-X` — Pruchnewski (2002), *On the domination number of a graph* (`cc = 14`).
- **OpenCitations v2 (`HTTP 200`) + OpenCitations Meta v1 (`HTTP 200`):**
  - `10.37236/1536`: `n = 0`.
  - `10.37236/1311`: `n = 14` (all matched inside `S2[1311]`).
  - **Hop-2 `OCv2` on domination-number sequels:**
    - `10.1007/s00373-015-1585-7` (Bujtás–Klavžar 2016, $\delta \ge 5$): `n = 10` (incl. `10.1016/j.disc.2021.112449`, `10.1016/j.disc.2025.114424`, `10.1016/j.disc.2025.114923` paired dom., game dom., weak `{2}`-dom., iterated line graphs, dominating graphs).
    - `10.1007/s00373-006-0638-3` (Xing–Sun 2006, $\delta = 5$): `n = 15` (all unrelated: planar/outerplanar/$\delta=2$/Hamiltonian $\delta=6$/eigenvalue/tropical/face-hitting).
    - `10.1016/j.aml.2007.10.023` (Xing–Hattingh–Plummer 2008): `n = 0`.
    - `10.1016/j.disc.2021.112449` (Bujtás–Henning 2021, $\delta = 6$): `n = 3` (IoT corona product, paired dom. $\delta = 4$, `10.1016/j.disc.2025.114424` $\delta \ge 7$ confirmed via web search).
    - `10.1016/S0012-365X(01)00334-X` (Pruchnewski 2002): `n = 0`.

## Explicit Follow-Up / Sequel Checks

- **Clark, Ismail & Suen (2003)** (*Ars Combin.* 69:97–108, *Application of upper and lower bounds for the domination number to Vizing's conjecture*): confirmed via web search to apply domination bounds to Vizing's conjecture on Cartesian products, not Table 1's $\gamma(15, 6)$.
- **Pruchnewski (2002)** (*Discrete Math.* 251:129–136, `10.1016/S0012-365X(01)00334-X`): confirmed via web search to formulate continuous optimization problems on $[0, 1]^n$ equal to $\gamma(G)$ (`OCv2 n=0`).
- **Xing, Hattingh & Plummer (2008)** (*Appl. Math. Lett.* 21(10):1037–1040, `10.1016/j.aml.2007.10.023`): proves $\gamma(G) \le 6n/17$ for Hamiltonian $\delta \ge 6$ (`⌊90/17⌋ = 5` at $n=15$; `OCv2 n=0`).
- **Biró, Czabarka, Dankelmann & Székely (2012)** (*Bull. ICA* 64:73–82, *"Two remarks on the domination number of graphs"*): asymptotic upper bound $\gamma(G) < 0.3340n$ for $\delta = 6$ (no $\gamma(15, 6)$ construction found).
- **Bujtás & Henning (2021)** (*Discrete Math.* 344(8):112449, `10.1016/j.disc.2021.112449`): algorithmic/discharging upper bound $\gamma(G) \le \frac{127}{418}n \approx 0.30383n$ for $\delta \ge 6$ (gives $\lfloor 15 \cdot 127/418 \rfloor = 4$; no lower-bound construction at $n=15$ found across `search_web` / `site:arxiv.org`).
- **Bujtás & Henning (2025)** (*Discrete Math.* 348(6):114424, `10.1016/j.disc.2025.114424`): treats minimum degree **at least seven** ($c_{\mathrm{dom}, 7}$).

## Full-Text OA PDF Scans (Swift `PDFKit`) — `5` PDFs, `42` pp., `90,374` Python chars (`94,030` B UTF-8; `90,331` Swift chars)

| arXiv ID | Pages | Chars | Hits / Clearance |
|---|---:|---:|---|
| `1410.4334` (Bujtás–Klavžar 2016) | 10 | 19,662 | `table 1:3`, `0.266:1` — verified verbatim: `0.266270` is the $\delta = 10$ row (not $4/15$); §4 p. 8 explicitly notes Clark–Dunning determined *"most of the values for $n \le 14$"*; does not decide $\gamma(15, 6)$. |
| `1011.3383` (*A note on Haynes-Hedetniemi-Slater Conjecture*) | 2 | 3,927 | `0` hits. |
| `2612.25776` (Vidal–Campos–Dantas 2026) | 13 | 35,953 | `1311:1` (bib reference only). |
| `0809.2968` (Gadouleau–Yan 2009, sole `S2[1536]` citer) | 8 | 17,915 | `0` hits. |
| `1602.01286` (Shparlinski 2016) | 9 | 12,874 | `0` target hits. |

## `OEIS`, Mandatory Registries, arXiv API, GitHub & Web Searches

- **`OEIS` JSON API (`oeis.org/search?fmt=json`):**
  - `A350327` fetched in full: *"Maximum domination number of connected graphs with $n$ vertices and minimum degree 2"* (McCuaig–Shepherd, strictly $\delta = 2$).
  - Queries `"gamma(15,6)"`, `"minimum degree 6" domination`, `"15 vertices" domination`, `Clark Suen domination`, `"domination number" "degree 6"`, `"domination number" "6-regular"` — all `n = 0`; `"Maximum domination number" "minimum degree"` returns only `A350327`.
- **`tools/novelty_grep.py targets/clark-ejc1536-gamma-15-6`:** `0` lines across `0/707` files (`0.04s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'10.37236/1536'`, `'10.37236/1311'` both `{}`; `'domination number'` (`open=22, outclaim=22, receipt=4, report=128`, unrelated — note `IIS-C-1536` is outer-connected domination line–middle conjecture, unrelated ID collision).
- **`lefttosolve.com` (`?q=`):** `'10.37236/1536'` (`2103`), `'10.37236/1311'` (`2104`), `'gamma(15,6)'` (`31`), `'domination minimum degree 6'` (`2225`) — all `hits = 0` after exact filter.
- **`hexagonmath.org` (`/api/v1/works?q=`):** `'10.37236/1536'`, `'domination number minimum degree'`, `'Clark Suen'` — all `n = 0`.
- **Zenodo API (`HTTP 200`):** `"10.37236/1536"`, `"10.37236/1311"`, `"gamma(15,6)"`, `"gamma(15, 6)"` — all `total = 0`.
- **Figshare API (`HTTP 200`):** `'gamma(15,6)'` `0`; `'Clark Suen Dunning domination'` `0`; `'10.37236/1536'` `5` unrelated bio/chem/geology items.
- **HAL API (`HTTP 200`):** `"10.37236/1536"` `0`; `"10.37236/1311"` `0`; `Clark Suen Dunning` `12` (all 12 inspected: ISARIC COVID-19 noise).
- **DataCite API (`HTTP 200`):** `"10.37236/1536"` `0`; `"10.37236/1311"` `0`; `"gamma(15,6)"` `1` (B-meson decay FP `10.82308/55348`); `"domination" AND "minimum degree" AND "15"` `6` (all inspected: total domination polynomial unimodality x2, Vizing SoS, avg eccentricity, paired dom. $\delta=4$, irregular dom.).
- **GitHub API (`HTTP 200`):** issues `1` (`assaultcube/AC#148`, unrelated); repositories `0`.
- **Palomar local snapshot (`watch/snapshots/watch-2/palomar_148.xml`):** `3` hits for `"domination number"` (Vizing lower bound, fractional dom. of `G10`, unrelated); `0` target hits.
- **arXiv API (`HTTP 200`):** `5` queries (`q_dom_15_6=10`, `q_clark_suen=12`, `q_bujtas_henning=5`, `q_dom_order_delta=0`, `q_delta_4_15=0`) — no determination of $\gamma(15, 6)$ found.
- **Web searches (`search_web`, `16` queries):** covering `Clark–Ismail–Suen 2003`, `Pruchnewski 2002`, `Xing–Hattingh–Plummer 2008`, `Biró–Czabarka–Dankelmann–Székely 2012`, `Bujtás–Henning 2021` (`127/418`, `112449`, lower bound check), `Bujtás–Henning 2025` (`114424`), `gamma(15,6)` / `15 vertices` / `minimum degree 6`, `MathOverflow`, `House of Graphs`, `Clark–Dunning 1997/2000 Table 1`, `C_9 false twin` — no prior determination of $\gamma(15, 6) = 4$ or $\delta_4(15) = 6$ found.

## Disclosed Residuals

1. **`OpenAlex` not called:** active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **`Crossref` `HTTP 429`:** stopped immediately without retry (G2 previously verified `1536: 0`, `1311: 14`, `update_to=None`).
3. **Closed/paywalled full texts not scanned:** `Bujtás–Henning (2021)` (`10.1016/j.disc.2021.112449`, `127/418 n` upper bound), `Biró–Czabarka–Dankelmann–Székely (2012)` (*Bull. ICA* 64:73–82), `Xing–Hattingh–Plummer (2008)` (`10.1016/j.aml.2007.10.023`), `Pruchnewski (2002)` (`10.1016/S0012-365X(01)00334-X`), `Clark–Ismail–Suen (2003)` (*Ars Combin.* 69:97–108), `Bujtás–Henning (2025)` (`10.1016/j.disc.2025.114424`, $\delta \ge 7$), and Haynes–Hedetniemi–Slater / *Core Concepts* monographs.
4. **Dynamic/PoW/closed databases not queried directly:** House of Graphs interactive filter UI, MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC, and unindexed manuscripts.
