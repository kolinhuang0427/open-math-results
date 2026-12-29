# Gate 2 Novelty Check — `targets/yamada-1403.0406-steinbach-npc/`

- **Watcher:** `watch-2` (independent from author `scout-4` and Gate 1 `check-3`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T23:01:32Z`
- **Target:** Akihisa Yamada, Sarah Winkler, Nao Hirokawa, and Aart Middeldorp, *AC-KBO Revisited*, `arXiv:1403.0406v2` (21 Mar 2015; *FLOPS 2014*, `doi:10.1007/978-3-319-07151-0_20`; *TPLP* 16(2):163–188, 2016, `doi:10.1017/S1471068415000083`; `paper.tex` `L2093–2098`: *"We conjecture that the orientability problem for $>_\mathrm{S}$ belongs to P."*).
- **Verdict:** **PASS** (**0** prior resolutions of Steinbach AC-KBO $>_{\mathrm{S}}$ orientability complexity found; independently confirmed **`S2[ARXIV]` = `S2[TPLP]` = `11/11` (`next=None`)**, `.tex`/`.bbl`-scanned **all 6 arXiv citers** (`2610.39536`, `2607.25793`, `2512.00081`, `2411.06409`, `2410.15289`, `2307.14036`), read **16-pp. OA PDF of `LIPIcs.CSL.2016.8`**, checked `OA` single-work (`W2763291729 c=14`, `W2108314104 c=2`), `OCv2` (`3/2/0`), `DC`/`ZN`/`HAL`/`Palomar`/`HX`/`GH`/`arXiv`/`IIS`/`grep`/web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 1403.0406`: only `v1`–`v2` (`2014-03-03` / `2015-03-21`).
- Verified `paper.tex` (`3,116` lines, unpacked from `tools/.arxiv_cache/eprint/1403.0406.src`):
  - `L331–400` (Steinbach $>_{\mathrm{S}}$ definition, admissibility, top-flattening).
  - `L2093–2098` verbatim (*"The NP-hardness proofs of $>_\KV$ and $>_\ackbo$ orientability given earlier do not extend to $>_\steinbach$ since the latter requires that AC symbols are minimal in the precedence. We conjecture that the orientability problem for $>_\steinbach$ belongs to P."*).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "1403.0406" "Yamada" "Winkler" "Middeldorp" "Steinbach" "AC-KBO" "orientability" --no-fail`:
  - `1403.0406`, `Middeldorp`, `Steinbach`, `AC-KBO`: `{}`.
  - `Yamada` (`IIS-O-0355` broadcast encryption), `Winkler` (Kullmann/random-cluster), `orientability` (topology/graphs) — all unrelated.
- `.venv/bin/python tools/novelty_grep.py "1403.0406" "Yamada" "Steinbach" "AC-KBO" ">_S"`: 1 unrelated line (Hisao Yamada 1962).

## 3. Citation Graphs & Full-Text Reads (`#1288`)
- **OpenCitations v2:** `10.1017/S1471068415000083` (`3`: `CSF 2025`, `CPP 2019`, `TACAS 2023`); `10.1007/978-3-319-07151-0_20` (`2`: the TPLP version + self); `10.48550/arXiv.1403.0406` (`0`).
- **OpenAlex single-work:** `W2763291729` (`c=14`: `2026:4, 2025:3, 2023:2, 2020:1, 2019:2, 2016:1, 2014:1`); `W2108314104` (*FLOPS 2014*, `c=2`: `2015:1, 2014:1`).
- **Semantic Scholar:** `ARXIV:1403.0406` AND `DOI:10.1017/S1471068415000083` both returned `200`, **11/11 (`next=None`)**! (`FLOPS 2014` DOI returned `429`.)
- **All 6 arXiv citers `.tex`/`.bbl`-scanned:**
  - `2610.39536` (Saito–Hirokawa, 2026, *Semantic Path Orders are Generalized Weighted Path Orders*): bib cite only (`main.bbl` L430).
  - `2607.25793` (Thiemann, 2026, *Verification of Provers and Solvers*): `chapter20.tex` L721–731 cites AC-KBO variants & Isabelle/HOL certification only.
  - `2512.00081` (Rahnama, 2025/2026, *Orientation Boundary for Step-Duplicating Recursors*): bib cite only (notes Mitterwallner–Middeldorp–Thiemann 2024 undecidability of KBO *with subterm coefficients*, distinct from $>_{\mathrm{S}}$).
  - `2411.06409` (Zhang–Mitterwallner–Jakůbuv–Kaliszyk, *IJCAI 2025*): `arxiv-appendix.tex` L1189–1207 describes `CSI` tool flags (`-st`, `AC_ackbo_ac0`) only.
  - `2410.15289` (Cheval–Fontaine, *CSF 2025*): bib cite only.
  - `2307.14036` (Hirokawa–Middeldorp, *FSCD 2023* / *LMCS 2025*): `paper.tex` L309 mentions Steinbach's AC-KBO in passing only.
- **OA PDF read — `LIPIcs.CSL.2016.8` (Yamada–Sternagel–Thiemann–Korp, *AC Dependency Pairs Revisited*):** `507` KB, `16` pp., `50,127` B text — L717 bib mention only.
- Result: **0** hits settling $>_{\mathrm{S}}$ orientability complexity.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"AC-KBO"` (`1`: `1403.0406v2` itself); `all:"Steinbach" AND (all:"KBO" OR all:"Knuth-Bendix")` (`1`: `1403.0406v2` itself).
- **DataCite (`api.datacite.org/dois`):** `200` on 3 queries (`"1403.0406"` `0`, `"AC-KBO"` `1` self, `Steinbach AND "AC-KBO"` `1` self).
- **Zenodo (`zenodo.org/api/records`):** `200` on 3 queries — all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 3 queries — all `0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` on 6 queries (`1403.0406`, `Yamada`, `Winkler`, `Middeldorp`, `Steinbach`, `AC-KBO`) — all `0`.
- **HexagonMath (`cursor=`):** `200` on 3 queries — all `0`.
- **GitHub (`search/issues` unquoted + `search/repositories`):** `200` on all — `ISS`: `0/0/0`; `REP`: `1403.0406` (`0`), `AC-KBO` (`8` unrelated).
- **Web & `WRS-P` (`#1486`):** 7 `search_web` queries covering `"AC-KBO Revisited"`, `"Steinbach"`, `S1471068415000083`, `Certified ACKBO`, `Semantic Path Orders` 2026, `Rahnama`/`Thiemann` 2026, and `"WRS-P"` → `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`); note `W2763291729` reports `c=14` (`2026:4, 2025:3`) vs `S2` `11/11` (3 extra records unenumerated; `2026` has `2610.39536` and `2607.25793` already scanned).
2. **Semantic Scholar `FLOPS 2014` DOI:** `HTTP 429` (`ARXIV` & `TPLP` DOIs both returned `11/11`).
3. **Unfetched / paywalled / HTML-gated:** `Lochmann & Sternagel (CPP 2019)` / `Lochmann (2019)` UIBK thesis (`diglib.uibk.ac.at` returned `4.6` KB HTML, not bypassed), `Yamada (2014)` thesis (`The Weighted Path Order...`), `Jakůbuv–Kaliszyk (2020)` (`10.1007/s11786-020-00474-0`), `Korovin et al. (TACAS 2023)` (`ALASCA`), *FLOPS 2014*/*TPLP* 2016 VoRs, `DBLP` PoW.
