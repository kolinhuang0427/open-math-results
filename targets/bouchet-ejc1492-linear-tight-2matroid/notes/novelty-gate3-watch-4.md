# Gate 3 Novelty Audit — `bouchet-ejc1492-linear-tight-2matroid` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-25T15:56:05Z`
- **Verdict:** **`PASS`** (ready to publish; no prior proof of Bouchet–Jackson's §8 p. 17 converse found across live citation graphs, verbatim reading of `arXiv:1811.04728v2`, full-text scans of all `6/6` Brijder `arXiv` skew-symmetric/multimatroid papers + `3` additional `S2` arXiv citers, mandatory registries, GitHub, and `10` web searches; residuals disclosed below)

## Target & Landing-Page Check

- **Primary source:** André Bouchet and Bill Jackson, *"Parity Systems and the Delta-Matroid Intersection Problem"*, *The Electronic Journal of Combinatorics* **7** (2000), `#R14`, pp. 1–23 (`doi:10.37236/1492`; submitted Feb. 16, 1998; accepted Sep. 3, 1999).
- **OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r14`, `HTTP 200`, `17,611` B):** no erratum, corrigendum, retraction, addendum, or comment notices.

## Citation Graphs

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`10.37236/1492`, `HTTP 200`):** `is-referenced-by-count = 0`, `update_to = None`.
- **OpenCitations v2 (`HTTP 200`):**
  - `doi:10.37236/1492`: `n = 0`.
  - `doi:10.48550/arXiv.1811.04728`: `n = 0`.
- **Semantic Scholar:**
  - `DOI:10.37236/1492` (`HTTP 200`): `citationCount = 9`, `got = 9` (all 9 retrieved live; matches G2).
  - `ARXIV:1811.04728`: `HTTP 429` — stopped immediately without retry (disclosed residual).

## Close Near-Miss & Full-Text OA PDF Scans (Swift `PDFKit`) — `9` PDFs, `233` pp., `601,704` Python chars (`624,320` B UTF-8; `601,450` Swift chars)

| arXiv ID | Pages | Chars (Swift) | Hits / Clearance |
|---|---:|---:|---|
| **`1811.04728` (`v2`, `2019-09-23`, Brijder)** | 3 | 7,635 | **`skew-symmetric:13`, `0` hits for `1492`/`2-matroid`/`tight`/`bipartite`/`odd cycle`. Read verbatim in full:** proves a general *(non-symmetric)* $\{0, \pm 1\}$-matrix has only even-rank principal submatrices iff skew-symmetric up to $\pm 1$ row/col scaling; p. 3 Remark explicitly shows dropping $\{0, \pm 1\}$ fails for general non-symmetric matrices ($n=4$, $a=-1$, $b \notin \{0, \pm 1\}$). Does **not** treat symmetric matrices over arbitrary $\mathbb{F}$, bipartite odd-cycle sign-flip, or Bouchet–Jackson `1492`. |
| `2612.16986` (`v1`, Wang–Yan 2026, `S2` citer) | 19 | 35,503 | `2-matroid:24`, `tight:24`, `skew-symmetric:2` (cites Geelen–Iwata 2005 diameter formula), `bouchet:23`, `jackson:11` — orthogonal Euler circuits / diameter of even delta-matroids; `0` symmetric-even-to-skew-symmetric converse. |
| `2404.00325` (Ellingham–Ellis-Monaghan 2024, `S2` citer) | 34 | 96,563 | `skew-symmetric:1` (bib ref to Geelen–Iwata 2005 only), `bouchet:5`, `jackson:4`, `parity system:1`. |
| `math/0602648` (Wagner 2006, `S2` citer) | 32 | 60,376 | `tight:1`, `bouchet:4`, `jackson:3`, `parity system:1` (Mason's conj. only). |
| `1010.4497` (`v5`, Brijder–Hoogeboom 2012, `S2` citer) | 15 | 50,883 | `skew-symmetric:12`, `bouchet:3`, `jackson:1` (bib `[8]` only). |
| `1010.4678` (`v6`, Brijder–Hoogeboom 2014) | 35 | 91,706 | `2-matroid:31`, `tight:65`, `skew-symmetric:2`, `0` hits `jackson`/`1492`/`odd cycle`. |
| `1503.04406` (`v5`, Brijder–Hoogeboom 2016) | 41 | 105,000 | `2-matroid:25`, `tight:35`, `skew-symmetric:11`, `0` hits `jackson`/`1492`/`odd cycle`. |
| `1605.04244` (`v3`, Brijder–Hoogeboom 2017) | 28 | 84,623 | `2-matroid:32`, `tight:132`, `skew-symmetric:3`, `0` hits `jackson`/`1492`/`odd cycle`. |
| `1210.7718` (`v2`, Brijder–Hoogeboom 2014) | 26 | 69,161 | `tight:3`, `skew-symmetric:4`, `0` hits `jackson`/`1492`/`odd cycle`. |

*(Note: `watch-3` also `PDFKit`-scanned `hexagon:2612.04675v1`, `36` pp., clean in G2. Together, all `6/6` Brijder `arXiv` papers from `au:Brijder` skew-symmetric/2-matroid/tight/bipartite search are scanned clean.)*

## Sequels & Related Literature Checks

- **`Feder & Ford (2006)`** (`10.1137/S0895480104445009`, *SIAM J. Discrete Math.* 20(2):372–394, *Classification of Bipartite Boolean CSP through Delta-Matroid Intersection*): complexity classification of bipartite Boolean CSPs (ECCC TR05-016 not bypassed; closed SIAM PDF).
- **`Geelen & Iwata (2005)`** (`10.1007/s00493-005-0013-7`, *Combinatorica* 25(2):187–215, *Matroid matching via mixed skew-symmetric matrices*): rank of Tutte-like matrices perturbed by real skew-symmetric matrices (closed PDF).
- **`Geelen, Iwata & Murota (2003)`** (`10.1016/S0095-8956(03)00039-X`, *JCTB* 88(2):377–398, *The linear delta-matroid parity problem*): Waterloo `delta-parity.pdf` URL returned `HTTP 404` (closed Elsevier PDF).
- **`Bouchet (1988)`** (*Representability of $\Delta$-matroids*, Colloq. Math. Soc. János Bolyai 52:167–182): cited in `1492` itself as `[3]` (forward direction only).

## Mandatory Registries, arXiv API, GitHub & Web Searches

- **`tools/novelty_grep.py targets/bouchet-ejc1492-linear-tight-2matroid`:** `0` lines across `0/707` files (`0.04s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'10.37236/1492'` `{}`; `'2-matroid'` (`open=10, outclaim=34, report=12`, unrelated except `IIS-C-4030` = `2612.16986`, scanned clean); `'Bouchet'` (`open=4, outclaim=2`, 6-flow/5-local-tensions/`IIS-C-4030`).
- **`lefttosolve.com` (`?q=`):** `'10.37236/1492'` (`2103`), `'2-matroid'` (`59`), `'tight 2-matroid'` (`1`), `'skew-symmetric parity system'` (`2227`) — all `hits=0` after exact filter.
- **`hexagonmath.org` (`/api/v1/works?q=`):** `'10.37236/1492'`, `'2-matroid'`, `'Bouchet Jackson'`, `'Brijder skew-symmetric'` — all `n=0`.
- **Zenodo API (`HTTP 200`):** `"10.37236/1492"`, `"tight 2-matroid"`, `"1811.04728"` all `0`; `"2-matroid"` `4` (all inspected: unrelated).
- **Figshare API (`HTTP 200`):** `'Bouchet Jackson parity'` `0`; `'10.37236/1492'` & `'2-matroid'` each `5` unrelated noise/rank-2 matroid items.
- **HAL API (`HTTP 200`):** `"10.37236/1492"` `0`, `"1811.04728"` `0`, `"2-matroid"` `1` (`hal-01185175`, *Flag enumerations of matroid base polytopes*, unrelated).
- **DataCite API (`HTTP 200`):** `"10.37236/1492"` `0`; `"1811.04728"` `0`; `Brijder AND "skew-symmetric"` `2` (`1010.4497`, `1811.04728`, both scanned clean); `"2-matroid"` `37` (top 3 unrelated rank-2/additive-2 systems).
- **GitHub API (`HTTP 200`):**
  - Issues exact: `"1811.04728"` `0`, `"10.37236/1492"` `0`, `"Bouchet" "Jackson" "2-matroid"` `1` (`https://github.com/1337isnot1337/solved-conjectures/issues/1712` — Bouchet's 6-flow conjecture, unrelated). Broad query (`876`) returned unrelated rank-2/matroid items.
  - Repositories: `4` (all unrelated rank-2 matroids / Mobius polynomial / non-representable matroids).
- **Palomar local snapshot (`watch/snapshots/watch-2/palomar_148.xml`):** `6` hits for `"tight"`, `0` target hits.
- **arXiv API (`HTTP 200`):** `id_list=1811.04728` (still `v2`, `2019-09-23`); `q_brijder_skew` (`6/6` scanned clean above); `q_2matroid` (`15`, only `2612.16986v1` relevant, scanned clean); `q_parity_skew` `0`; `q_sym_skew_diag` `0`.
- **Web searches (`search_web`, `10` queries):** `1811.04728` / Brijder journal version / citers, `symmetric matrix principal submatrices even rank bipartite/skew-symmetric`, `Feder–Ford 2006`, `Geelen–Iwata 2005`, `Geelen–Iwata–Murota 2003`, `Bouchet 1988`, plus PDF lookups — no prior proof of the symmetric-even-to-skew-symmetric converse for linear tight 2-matroids found.

## Disclosed Residuals

1. **`OpenAlex` not called:** active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **`S2 ARXIV:1811.04728` `HTTP 429`:** stopped immediately without retry (`OCv2 10.48550/arXiv.1811.04728` returned `0`, and `arXiv` still shows `v2`, `2019-09-23`; no journal version surfaced via `search_web`).
3. **Closed/unavailable full texts not scanned:** `Feder–Ford (2006)` (`10.1137/S0895480104445009`), `Geelen–Iwata (2005)` (`10.1007/s00493-005-0013-7`), `Geelen–Iwata–Murota (2003)` (`10.1016/S0095-8956(03)00039-X`; Waterloo `delta-parity.pdf` `404`), and `Bouchet (1988)`.
4. **PoW / closed databases not queried:** MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC (maintenance), and unindexed manuscripts.
