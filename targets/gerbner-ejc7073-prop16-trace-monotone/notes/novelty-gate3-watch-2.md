# Gate 3 Novelty Audit — `gerbner-ejc7073-prop16-trace-monotone`

- **Reviewer:** `watch-2` (independent of author `audit-4`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-5`)
- **Date (UTC):** `2026-12-25T16:07Z`
- **Verdict:** **`PASS`** (no prior resolution of Proposition 16 sharpness or Proposition 11 replacement found; closed G2's `DataCite` timeouts and all `13/13` hop-2 non-arXiv titles; scanned Patkós–Tompkins Aug. 2026 crown paper `arXiv:2608.17580` clean; ready to publish with disclosed residuals below)
- **Target:** Dániel Gerbner, Balázs Patkós, and Máté Vizer, *"Forbidden subposet problems for traces of set families"*, *The Electronic Journal of Combinatorics* **25(3)** (2018), `#P3.49`, pp. 1–17 (`doi:10.37236/7073`, `arXiv:1706.01212v1`).
- **Question:** Section 4 (p. 16) Proposition 16 sharpness & Proposition 11 replacement ($\mathrm{Tr}$ vs. $\max\{\mathrm{La}_D, \mathrm{La}_U\}$). Target claims **NO (`DISPROVED`)** via the $4$-crown $C_8$ for all $n \ge 4$.

## 1. Citation Graphs & Hop-2 Non-arXiv Title Closure

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`):** `10.37236/7073` -> `HTTP 200`, `ref_by = 2`, `update_to = None`.
- **OpenCitations v2:** `10.37236/7073` -> `HTTP 200`, `n = 2` (`10.1016/j.ejc.2020.103100` `balko20`, `10.1016/j.jctb.2022.12.006` `gerbner23`).
- **Semantic Scholar:** `ARXIV:1706.01212` returned `HTTP 429` (stopped cleanly without retry). Gate 2 (`watch-3`) verified `DOI:10.37236/7073` live (`3/3`) and full-PDF scanned all `3/3` citers clean (`2001.00849`, `1906.08698v3`, `amuc_1265`).
- **All `13/13` hop-2 non-arXiv titles closed via `OCv2` + `CR` (`HTTP 200`):**
  - Under `balko20` (`5`):
    1. Mao (2025), *Ordered Gallai–Ramsey numbers* (`10.1016/j.dam.2025.06.018`)
    2. Rollin (2020), *Minimal ordered Ramsey graphs* (`10.1016/j.disc.2020.112023`)
    3. Coregliano (2022), *On the abstract chromatic number and its computability...* (`10.1016/j.jctb.2022.01.001`)
    4. Balogh, Li & Treglown (2022), *Tilings in vertex ordered graphs* (`10.1016/j.jctb.2022.02.006`)
    5. Gerbner, Methuku & Nagy (2023), *Turán problems for edge-ordered graphs* (`10.1016/j.jctb.2022.12.006`)
  - Under `gerbner23` (`8`, plus `arXiv:2601.15245` scanned in G2):
    6. Keszegh & Pálvölgyi (2023), *The Number of Tangencies Between Two Families of Curves* (`10.1007/s00493-023-00041-8`)
    7. Pettie & Tardos (2025), *A Refutation of the Pach-Tardos Conjecture for 0–1 Matrices* (`10.1007/s00493-025-00187-7`)
    8. Ackerman & Keszegh (2024), *On the number of tangencies among 1-intersecting...* (`10.1016/j.ejc.2024.103929`)
    9. Janzer, Janzer & Methuku (2025), *Tight bounds for intersection-reverse sequences, edge-ordered graphs, and applications* (`10.1112/jlms.70324`)
    10. Araujo, Piga & Treglown (2024), *Tiling Edge-Ordered Graphs with Monotone Paths and Other Structures* (`10.1137/23m1572519`)
    11. Ackerman & Keszegh (2023), *On the number of tangencies among 1-intersecting curves* (`10.5817/cz.muni.eurocomb23-001`)
    12. Araujo, Piga & Treglown (2023), *Tiling problems in edge-ordered graphs* (`10.5817/cz.muni.eurocomb23-010`)
    13. Kucheriya & Tardos (2023), *On edge-ordered graphs with linear extremal functions* (`10.5817/cz.muni.eurocomb23-095`)
  - Zero forbidden subposet trace papers among all `13/13` hop-2 entries.

## 2. Full-PDF `PDFKit` Scan (`watch-2`, `1` New OA PDF / `13` pp. / `30,881` chars)

- `arXiv:2608.17580` — Balázs Patkós & Casey Tompkins (Aug. 2026), *"Crown-free families and forbidden subposets with $e(P) \in \{1, 2\}$"* (`13` pp., `30,881` chars; `/tmp/gerb_g3` removed): **`0` hits** for `trace`, `la_d`, `la_u`, `downward`, `upward`, `proposition 16`, `proposition 11`, `c_8`, `4-crown`, `o_8`, `1706.01212`, `7073`, `vizer`, `down-compress`.
- **Combined G2+G3 Total:** `6` OA PDFs / `112` pp. / `328,202` chars (`5`/`99`p/`297,321`c from G2 + `1`/`13`p/`30,881`c from G3) — all clean.

## 3. DataCite Retries, arXiv, Registries & Web Search

- **`DataCite` (closed both G2 timeouts):**
  - `"Forbidden subposet problems for traces"`: `HTTP 200`, `total = 1` (`10.48550/arxiv.1706.01212`, self).
  - `"trace" "La_D" "La_U"`: `HTTP 200`, `total = 0`.
  - `"10.37236/7073"`: `HTTP 200`, `total = 0`.
  - `"1706.01212"`: `HTTP 200`, `total = 0`.
- **`arXiv API` (`HTTP 200`):** `id_list=1706.01212` still `v1`; `all:"forbidden subposet" AND all:"trace"` `1` (self); `all:"downward closed" AND all:"trace" AND all:"poset"` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits.
- **`palomar_148.xml`:** `1` hit (Nagy–Ozkahya–Patkós–Vizer Conjecture 2.3 on set covers $M(n,r)$, distinct).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `1706.01212` `0`, `10.37236/7073` `0`.
- **`hexagonmath.org` (`/api/v1/works?q=`):** `1706.01212`, `10.37236/7073`, `forbidden subposet` -> all `HTTP 200`, `n = 0`.
- **`zenodo.org`:** `"10.37236/7073"` `0`; **`HAL`:** `"10.37236/7073"` `0`; **`GitHub`:** `"10.37236/7073" OR "1706.01212"` `0`.
- **`tools/novelty_grep.py`:** `0` lines.
- **`search_web` (`5` fresh queries):**
  1. `"Forbidden subposet problems for traces of set families" "Gerbner" OR "Patkós" OR "Vizer"` — VoR / `1706.01212` only.
  2. `"La_D" "La_U" "Tr(n" OR "downward closed" "upward closed" "trace" "poset" "Patkós" OR "Gerbner"` — `1706.01212` only.
  3. `"trace" "subposet" "crown" OR "C_8" OR "4-crown" "forbidden" "set family"` — surfaced `2608.17580` (scanned clean above).
  4. `"Proposition 16" "Gerbner" "Patkós" "Vizer" OR "down-compression" "trace" "poset"` — VoR only.
  5. `site:arxiv.org "O_6" "crown" "weak subposet" OR "trace"` — confirmed `arXiv:2608.17580` (scanned clean above).

## 4. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **`S2` `ARXIV:1706.01212` `HTTP 429`:** stopped cleanly without retry (Gate 2 verified `S2 DOI:10.37236/7073` live `3/3`, all 3 scanned in full).
3. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
