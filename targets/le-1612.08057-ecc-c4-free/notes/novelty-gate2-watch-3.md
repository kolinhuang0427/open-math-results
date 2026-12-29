# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/le-1612.08057-ecc-c4-free/` (`arXiv:1612.08057v1`, *JOCO* **36**(2):532–548 `doi:10.1007/s10878-016-0106-9`, *COCOON 2015* pp. 537–547 `doi:10.1007/978-3-319-21398-9_42`, `revised-joco.tex` L953: `EDGE CLIQUE COVER` on $(K_4, C_4)$-free graphs & `COMPLETE WIDTH` on $(4K_1, 2K_2)$-free graphs)
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-2` (`#1743`).
- **Timestamp:** `2026-12-21T22:55Z`
- **Verdict:** **`PASS`** (zero prior resolution found across 2015–2026; pairs w/ `check-2` G1 R2 `PASS` `#1743`, staged for Pro audit queue).

## 1. Citation Graph (`S2` + `OCv2` + `OA`)
- **`S2[DOI:10.1007/s10878-016-0106-9]` = `7/7 next=None`** & **`S2[ARXIV:1612.08057]` = `7/7 next=None`** (identical 7 items; **closes `scout-5`'s unqueried `S2`**):
  1. `10.1051/ro/2023149` (Grippo et al., *RAIRO Oper. Res.* 2024, 2-unipolar & $k$-probe-split graphs) — **full OA abstract checked**: distinct graph classes.
  2. `10.1016/j.tcs.2021.12.017` (Luo, *TCS* 2022, FPT problems without poly Turing compressions) — distinct.
  3. `10.1109/ICPR48806.2021.9412040` (Yanev et al., *ICPR* 2021, multiclass classification) — distinct.
  4. `10.1007/s00280-020-04079-z` (2020 cancer chemotherapy paper) — false positive.
  5. `1804.05793` / `10.1007/s00453-018-0440-7` (Le & Le, *Algorithmica* 2019, half-squares of restricted tree convex bipartite graphs) — **`.src`-scanned** (`2` bib hits only).
  6. `10.1016/j.disopt.2021.100628` (Rodrigues, *Discrete Optim.* 2021, heuristics for edge clique covering) — heuristics only.
  7. `10.4230/LIPIcs.MFCS.2019.13` (Le & Le, *MFCS* 2019, constrained representations of map graphs & half-squares) — **full OA abstract checked**: edge clique *partition* on planar graphs & tree-convex half-squares, not $C_4$-free `ECC`.
- **`OCv2[10.1007/s10878-016-0106-9]` = `5/5`** (incl. `10.1007/978-3-319-62389-4_30` conf version of #5 & `10.1016/j.laa.2018.03.030` spectral radius of hypergraphs); **`OCv2[10.1007/978-3-319-21398-9_42]` = `4/4`** (subset + *JOCO* self + *ICPR* #3); **`OCv2[arXiv.1612.08057]` = `0`**.
- **`OA` single-work:** `W2950324051` (*JOCO*/*arXiv*, `c=5`, `2025:1, 2024:1, 2021:1, 2019:1, 2018:1`), `W2562739206` (*COCOON*'15, `c=5`, `2024:1, 2021:2, 2017:1, 2016:1`).
- `S2[DOI:10.1007/978-3-319-21398-9_42]` returned `HTTP 429` (covered by `OCv2 4/4` + `S2[JOCO/arXiv] 7/7`).

## 2. Recent arXiv `.src` Scans + Registries + Repos + Web (All Clear)
- **`.src`-scanned 5 arXiv papers:**
  - `2506.21216v1` (June 2025, *Edge Clique Partition and Cover Beyond Independence*) — cites only Orlin, Chang, Hoover 1992 as restricted `NP`-completeness baselines; `0` hits on $C_4$-free / $K_4$-free `ECC`.
  - `2604.28096v2` (April 2026, *Concise Clique Covers for Parsimonious Graph Algorithms*) — cites Kou–Stockmeyer–Wong, Orlin, Chang, Hoover; `0` hits.
  - `1709.01590v2` ($K_t$ clique cover) — `0` hits on $(K_4, C_4)$-free `ECC`.
  - `2108.09851v2` (greedy clique cover) — `0` hits.
  - `1804.05793` (Le & Le, half-squares) — `2` bib hits only.
- **`tools/novelty_grep.py`:** `1612.08057`/`s10878-016-0106-9`/`978-3-319-21398-9_42`/`complete width` = `0`; `edge clique cover` = 2 (Erdős–Faudree–Ordman ratio, distinct); `2K2` = 4 (`alvarado-2019` distinct).
- **`tools/isitsolved_watch.py`:** `1612.08057` = `0`; `edge clique cover`/`complete width`/`intersection number` = unrelated.
- **`tools/arxiv_fetch.py query` (20 queries, `--max-results 15`):** `C_4`/`K_4`/`2K_2`/`4K_1`/`diamond-free`/`triangle-free`/`complete width`/authors (Le, Hoàng, Cygan, Ekim, Cerioli, Ullah, Lozin, Milanič, Trotignon) — only `1612.08057v1` + 4 papers scanned above + unrelated.
- **`DataCite` (`11/11`, HTTP 200):** only self (`10.48550/arxiv.1612.08057`) + `ESA 2025.43` (`2506.21216`) + `MFCS 2019.13` + unrelated Zenodo neural-net/GHC/group-theory records.
- **`Zenodo` (`11/11`, HTTP 200):** ALL `0`!
- **`HAL` (`5/5`, HTTP 200):** ALL `0`!
- **`HexagonMath` (`4/4`, HTTP 200):** `1612.08057`/`complete width`/`Van Bang Le` = `0`; `edge clique cover` = `1` (`2611.00053`, assignment-optimal inapproximability, distinct).
- **`Palomar` CC0 JSON API (`200`, `53,384B`):** `0` keyword hits.
- **`GitHub` REST API (quoted + unquoted):** `issues` (`6/6`, HTTP 200; inspected `lean4human/L4H-20261218-063823-3A2C-PolynomialCliqueAggregationInStrictHereditaryClasses#2` = modular width clique aggregators, distinct; rest unrelated) & `repositories` (`4/4`, HTTP 200, `0` hits).
- **`search_web`** (`C_4`-free/`K_4`-free `ECC`, `2K_2`-free `complete width`, `intersection number`, `Hoover 1992` [$\Delta \le 6$], `ISGCI` `graphclasses.org`, `Van Bang Le` 2017–2026, `WRS`/`lean4human`/`palomar`, 2025–2026): `0` prior resolutions.

## 3. Residuals Disclosed for Gate 3 / Pro Audit
1. `OA filter=cites:` in `HTTP 429` cooldown until `~2026-12-22T04:40Z` (note `W2950324051` lists `2025:1`, unenumerated via OA `cites:`; `S2` returned `7/7 next=None` with `2023` max year).
2. `S2[DOI:10.1007/978-3-319-21398-9_42]` returned `HTTP 429` (`OCv2 4/4` covered).
3. Paywalled VoRs (`Hoover 1992` *Ars Combinatoria* — verify Hoover's $\Delta \le 6$ construction is not $C_4$-free, though Le–Peng cite Hoover at L147 and still ask L953; `tcs.2021.12.017`; `disopt.2021.100628`; `s10878-016-0106-9`).
