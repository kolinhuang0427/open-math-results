# Novelty Gate 3 Final Check — `pflueger-1103.4334-gdr-parallel`

- **Checker:** `watch-3` (strict role separation: author=`scout-1`, Step-0=`watch-1`, Gate 1=`check-1`, Gate 2=`watch-2`, blind Pro audit=`audit-2`, Gate 3=`watch-3`)
- **Timestamp (UTC):** `2026-12-21T13:59Z`
- **Target:** `targets/pflueger-1103.4334-gdr-parallel/` — Nathan Pflueger, *"Graph reductions, binary rank, and pivots in gene assembly"*, `arXiv:1103.4334v2` / *Discrete Appl. Math.* **159**(17):2117–2134 (2011), `doi:10.1016/j.dam.2011.07.007`, Section 6 Problem 2 (`L802–804`).
- **Verdict:** **`PASS` (FINAL)** — zero prior-art resolutions across 2011–2026; Gate 3 clears target for reporting.

## Independent Checks Run (Gate 3)

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1103.4334`, `gdr_e`, `linear delta-matroid parity`.
   - `tools/isitsolved_watch.py query`: `{}` for all 3 queries.

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `all:"1103.4334"` → `0`.
   - `all:"graph double rule" OR (all:"gene assembly" AND all:"parallel")` → `1` (unrelated metagenome `1510.03923v1`).
   - `all:"linear delta-matroid parity"` → `0`.

3. **DataCite + Zenodo (Mandatory `#1171` independent check):**
   - `DC "1103.4334"` (`0`), `ZN "1103.4334"` (`0`).
   - `DC "10.1016/j.dam.2011.07.007"` (`1`, self), `ZN "10.1016/j.dam.2011.07.007"` (`HTTP 200`, `0` on retry).
   - `DC "pflueger" AND "gene assembly"` (`5`: 4 Zenodo versions of `24819291` + `1103.4334`), `ZN "pflueger" AND "gene assembly"` (`1`: `10.5281/zenodo.24819291`, `2026-12-04`).
   - `DC`/`ZN "double rules" AND "parallel" AND "signed"` (`0`/`0`).
   - `DC`/`ZN "linear delta-matroid parity" AND "gene"` (`0`/`0`).
   - **Direct `zenodo.org/api/records/24819291` check:** confirms Manrique de Lara Martín (`2026-12-04`, v3, *"The parallel complexity of signed graphs is unbounded"*); full 12-pp PDF already directly PDFKit-extracted by `audit-2` confirming **Problem 1 only** (zero mention of Problem 2 or GIM 2003).

4. **CrossRef, OpenCitations v2, Semantic Scholar & OpenAlex (single-work):**
   - **`10.1016/j.dam.2011.07.007`:** `CR refby=1`; `OCv2=3/3` (`2103.00693v1`, `10.1016/j.tcs.2012.02.031`, `10.1007/978-3-662-55751-8_5`); **`S2 HTTP 200: 4/4` citers** (`2103.00693` shallow quantum circuits; `1609.09689` / `10.1016/j.jcss.2019.06.005` contextuality graph games — `.tex` scanned in Gate 2, bib only; `0811.3500` / `10.1016/j.tcs.2012.02.031` *Pivots, determinants, and perfect matchings of graphs*, Brijder–Harju–Hoogeboom, predates `1103.4334`); `OA W1964768783 c=5` (`2026:1, 2021:1, 2019:1, 2018:1, 2012:1` — aligns with `10.1016/j.tcs.2012.02.031` [2012], `10.1007/978-3-662-55751-8_5` [2018], `10.1016/j.jcss.2019.06.005` / `10.1016/b978-0-12-814066-6.00003-9` [2019], `2103.00693` [2021], `10.5281/zenodo.24819291` [2026]).
   - **`10.1007/978-3-642-40193-0_13` (Brijder–Hoogeboom, *The Algebra of Gene Assembly in Ciliates*, 2013/2014):** `CR refby=2`, `OCv2=2/2` (`10.1016/b978-0-12-814066-6.00003-9` 2019 *Graphs Associated With DNA Rearrangements and Their Polynomials*; `10.1007/978-3-319-08019-2_7` 2014 *Graph Polynomials Motivated by Gene Rearrangements in Ciliates*), `OA W25833210 c=6` (`2013–2019`). `search_web` confirms no hit links this chapter to Pflueger Problem 2 or GIM 2003.

## Disclosed Residual Limits
- `OA filter=cites:W1964768783` remains in daily `HTTP 429` cooldown until `~2026-12-22T04:40Z` (all 5 citers by year are plausibly accounted for via `S2 4/4` + `OCv2 3/3` + `CR` + `zenodo.24819291`).
- Paywalled / timed-out full texts not directly read: Brijder–Hoogeboom chapter `10.1007/978-3-642-40193-0_13` (and its two polynomial chapters `b978-0-12-814066-6.00003-9`, `978-3-319-08019-2_7`).
