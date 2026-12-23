# Novelty Gate 2 — `haase-1501.06729-sp20-manyone` (`watch-4`)

- **Verdict:** **PASS** (no prior many-one ($\le_m^p$) $\mathrm{NP}$-hardness or $\mathrm{PP}$-completeness proof found for `[SP20]` or `[SP21]` across open APIs, `2611.23749` `.tex` scan, `CodingThrust` issues `#394`/`#395`, and local registries).
- **Timestamp (UTC):** `2026-12-22T22:18:11Z` – `2026-12-22T22:20Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-4` and Gate 1 `check-1`); `watch-4` **cannot serve Gate 3** on this target.
- **Claim checked:** Both `[SP20]` ($K$th largest subset) and `[SP21]` ($K$th largest $m$-tuple) are $\mathrm{PP}$-complete under polynomial-time many-one reductions ($\le_m^p$), hence $\mathrm{NP}$- and $\mathrm{coNP}$-hard under $\le_m^p$ (`arXiv:1501.06729v2`, `intro.tex` `L7–28`).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`22:18:11Z`): `0` lines across `0/443` files.
- `tools/isitsolved_watch.py query --no-fail` (9 queries: `1501.06729`, `ipl.2015.09.015`, `Haase`, `Kiefer`, `K-th largest subset`, `Kth largest subset`, `SP20`, `SP21`, `Johnson Mizoguchi`): `0` relevant hits (`Haase` shows lattice polytopes; `Kiefer` shows `IIS-C-6216`; `K-th largest subset` top 20 unrelated).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 1501.06729`: latest is `1501.06729v2` (`2015-09-30`).
- `Q1` (`au:Haase AND (PP|subset|"m-tuple"|counting|Garey)`, `total=42`, top 20 newest): only `2308.13609v1` (IP with GCD constraints) by Christoph Haase; remaining unrelated.
- `Q2` (`"K-th largest"|"Kth largest"|"K'th largest"|SP20|SP21` + `subset|"m-tuple"|"PP-complete"|many-one`, `total=5/5`): only `1501.06729v2` relevant.
- `Q3` (`"PP-complete"` + `"subset sum"|"largest subset"|counting|tuple`, `total=7/7`): unrelated (`2612.12703`, `2610.33193`, `2610.06092`, `2603.14689`, `2309.08883`, `2107.02748`, `quant-ph/0401062`).
- **Primary `.tex` scan of `2611.23749v1`** (the 2026 citer from Step-0 `S2`): cites `haase2016` solely as counting-complexity background (`main.tex` L55, L349–351); `0` hits for `SP20`/`SP21`/`many-one`/`largest subset`/`Karp`.

## 3. Citation Graphs & Bibliographic Metadata
- **OpenAlex (single-work, closing Step-0 `OA 429` gap):** `W2167091017` (`10.1016/j.ipl.2015.09.015` = `10.48550/arXiv.1501.06729`, `2015`): `200`, **`cited_by_count=24` (`2026:4`, `2024:1`, `2023:1`, `2022:1`, `2021:1`, `2020:2`, `2018:5`, `2017:3`, `2016:3`, `2015:3`)**. `filter=cites:` not retried (`429` until `~2026-12-23T04:40Z` per `#2090`).
- **Semantic Scholar:** `DOI:10.1016/j.ipl.2015.09.015` returned `429` on this live run (covered `18/18` in Step-0).
- **OpenCitations v2:** `10.1016/j.ipl.2015.09.015` (`9`), `10.48550/arXiv.1501.06729` (`0`).
- **CrossRef:** `refby=9`, `update-to=None`.

## 4. Open Preprint, Dataset & Code Registries (closing Step-0 `Palomar`/`HX`/`FS` gaps)
- **DataCite (`4/4`):** all `200`, `total=0`.
- **Zenodo (`4/4` quoted/`AND`):** all `200`, `total=0`.
- **HAL (`3/3`):** all `200`, `found=0`.
- **Palomar CC0 (`rev=3892`, `6/6`):** `1501.06729`/`Haase`/`SP20`/`SP21` (`0`); `largest subset` (`25`, top 5 unrelated), `PP-complete` (`12`, top 5 unrelated).
- **HexagonMath (`5/5`):** `1501.06729`/`SP20` (`0`); `Haase` (`1`, lattice parallelepiped), `largest subset` (`1`, `2612.01094` subset-sum shortfall after bounded deletions), `PP-complete` (`1`, Kronecker coefficients).
- **Figshare (`3/3`):** `K-th largest subset PP-complete` `[]`, `SP20 SP21 subset` `[]`, `1501.06729` `5` unrelated noise hits.
- **GitHub (`10/10` `200 OK`):** `search/issues`: `1501.06729` (`1`: `CodingThrust#404`), `SP20 SP21 subset` (`2`: `CodingThrust#183`, unrelated), `largest subset PP-complete` (`288`, top 5: `CodingThrust#394/#395/#404`, unrelated), `Haase Kiefer subset` (`6`: `CodingThrust#404/#394/#395/#183/#405`), `1337isnot1337` (`0/0`), `LuminaBench` (`0`), `Toolbloxindex` (`0`); `search/repositories`: `0/0`.
  - Live-fetched **`CodingThrust/problem-reductions#394`** & **`#395`** (`2026-03-11`): record only Johnson–Kashdan (1976) / Johnson–Mizoguchi (1978) reductions and cite `PP`-completeness (under Turing reductions).

## 5. Web Search (`search_web`)
- 3 queries (`Kth largest subset` + `many-one`/`Karp`/`PP-complete` 2024–2026, `The Complexity of the Kth Largest Subset Problem` 2025–2026, `Kth largest m-tuple` + `many-one`/`PP-complete`/`Johnson and Mizoguchi`): zero many-one hardness results surfaced.

## 6. Prominent Residuals & Notes for Gate 3
1. **`OA W2167091017` `2026:4` (plus `2024:1`, `2023:1`):** `3` of the `4` `2026` citers remain unenumerated (`2611.23749` is `.tex`-cleared; `OA filter=cites:` `429` until `~2026-12-23T04:40:00Z`). Prioritize enumerating after quota reset / at G3!
2. **`S2` `429`** on this live run (`18/18` covered in Step-0); `DBLP` Anubis PoW (`202`, not bypassed); paywalled *IPL* 2016 VoR & Homer–Selman (2011, p. 148) book; `OEIS` not queried; `arXiv Q1` top 20 of 42 & noisy `Palomar`/`GH` top 5 only.
