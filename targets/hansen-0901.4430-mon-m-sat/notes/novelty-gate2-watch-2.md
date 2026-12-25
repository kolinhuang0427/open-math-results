# Gate 2 Novelty Check — `targets/hansen-0901.4430-mon-m-sat/`

- **Watcher:** `watch-2` (independent from author `scout-4` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T22:12:38Z`
- **Target:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *Neighbourhood Structures: Bisimilarity and Basic Model Theory*, *LMCS* **5**(2:2):1–38 (Apr. 9, 2009), `doi:10.2168/LMCS-5(2:2)2009`, `arXiv:0901.4430v4` (`final-lmcs.tex`, `L2825–2836`, `Remark rem:mon-m-saturation`).
- **Verdict:** **PASS** (0 prior resolutions of whether monotonic modal saturation and neighbourhood modal saturation coincide in all monotonic models found; closed Gate 1 `S2` gap with **111/111** S2 citers [`next=None`], downloaded & read the **25-pp. green OA PDF of Celani (2014/2015)** [*Studia Logica*, `doi:10.1007/s11225-014-9590-z`], which **explicitly confirms `Remark 4.8` remained open in 2015**, `.tex`-scanned 12 arXiv citers, reconciled all 9 `OCv2`-not-`S2` DOIs, and cleared `DC`/`ZN`/`HAL`/`Palomar`/`HX`/`GH`/`IIS`/`grep`/`arXiv`/web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 0901.4430`: only `v1`–`v4` exist (no `v5`).
- Unpacked `tools/.arxiv_cache/eprint/0901.4430.src` (`final-lmcs.tex`, `5,120` lines) and verified verbatim:
  - `L707`: $\mathrm{At} = \{p_j \mid j \in \omega\}$ fixed countably infinite set of atoms.
  - `L2674–2683` (`defi:m-saturation`), `L2791–2837` (`rem:mon-m-saturation`): `(m1-mon)` and `(m2-mon)` match `TARGET.md`, and `L2825–2836` matches verbatim (*"However, it is not clear whether monotonic modal saturation and (neighbourhood) modal saturation coincide in all monotonic models. ... Unfortunately, at the moment we have no examples that confirm these intuitions."*).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0901.4430" "Hansen" "Kupke" "Pacuit" "neighborhood" "neighbourhood" "monotonic" "m-saturation" "modal saturation" --no-fail`:
  - `0901.4430`, `Kupke`, `Pacuit`, `modal saturation`: `{}`.
  - `Hansen`: unrelated (Anders C. Hansen, Navier–Stokes, Aouchiche–Hansen, Hansen–Podolskii).
  - `neighborhood` / `neighbourhood` / `monotonic`: unrelated (Seymour SNC, rh-lean-roadmap, etc.).
  - `m-saturation`: `62` substring/tokenized hits in first query (unrelated; second standalone query returned `{}`).
- `.venv/bin/python tools/novelty_grep.py "0901.4430" "Hansen" "Kupke" "Pacuit" "m-saturation" "monotonic modal saturation" "rem:mon-m-saturation"`: 22 lines across 15/438 files — all unrelated (includes `2612.21201v1` *Thin Coalgebras* by Chernev–Cîrstea–Hansen–Kupke, Dec. 2026, unrelated topic).

## 3. Citation Graphs & Full-Text Reads (`#1288`)
- **OpenCitations v2:** `10.2168/LMCS-5(2:2)2009` → `200`, `58` citations (`49` distinct DOIs); `10.48550/arXiv.0901.4430` → `200`, `0`.
- **OpenAlex single-work:** `W2076980581` (`cited_by_count=109`; `2026:5, 2025:7, 2024:8, 2023:7, 2022:7, 2021:9, 2020:7`).
- **Semantic Scholar (`DOI:10.2168/LMCS-5(2:2)2009`, closed Gate 1 `429`):** `200`, **111/111** citations (`100` + `11`, `next=None`). (`ARXIV:0901.4430` returned `429`.)
- **Key direct full-text read — Celani (2014 online / 2015), *Properties of Saturation in Monotonic Neighbourhood Models and Some Applications*, *Studia Logica* (`doi:10.1007/s11225-014-9590-z`):**
  - Retrieved green OA PDF (`CONICET_Digital_Nro.11511.pdf`, `478,652` B, `25` pp., CC-BY-NC-SA) via CONICET DSpace 7 REST API for `http://hdl.handle.net/11336/11312` and extracted full text (`51,197` B).
  - §3 compares Celani's topological saturation (Def. 8, from *Rev. UMA* 2008) against Hansen (2003) / Pauly (1999) — NOT against `0901.4430`'s neighbourhood modal saturation (`defi:m-saturation`).
  - **§7 Conclusions (p. 23, lines 856–865):** *"On the other hand, in [12, Definition 4.4], other notion of m-saturation for neighbourhood models, called neighbourhood modal saturation, is defined. **However, it is not clear whether monotonic modal saturation and neighbourhood modal saturation coincides in all monotonic models (see Remark 4.8 in [12, Definition 4.4]).** Neither is it clear whether Definition 8 and neighbourhood modal saturation coincides in all monotonic models."* → Explicitly confirms `Remark rem:mon-m-saturation` was still open in 2015.
  - Celani (2015) citers: `S2` `0`; `OCv2` `1` (`10.18778/0138-0680.2023.26` = Celani 2023, *Some Logics in the Vicinity of Interpretability Logics*, *Bull. Sect. Logic* 53(2), OA verified via landing page, unrelated topic).
- **12 newly unpacked & `.tex`/`.bbl`-scanned arXiv citers** (in addition to `scout-4`'s `6`: `2512.15496`, `2507.13746`, `2301.11634`, `2308.14581`, `1903.08837`, `2207.09187`):
  - `1904.12997` (Yamamoto, *Studia Logica* 2020 — first-order $\aleph_0$-saturation only, bib cite only)
  - `1810.08585` (Celani–Menchón, *Order* 2018 — duality, bib cite only)
  - `1806.07187` (Fan, *CLAR* 2018 — quotes Pauly/Hansen `m-saturation` Def. 4.32 & `ue(M)` only, `L476–568` read directly; does not compare with `defi:m-saturation`)
  - `2611.36329` (Jain, 2026 — modal negations in logic **E**, no saturation)
  - `2008.09238` (de Groot–Hansen–Kurz, *AiML* 2020 — bib cite only)
  - `2404.05574` (Ding–Manoorkar–Panettiere–Wang, *AiML* 2024 — polarity-based LE-models only)
  - `1802.02291` (Fan, 2018 — bib cite only)
  - `1803.10953` (Liu–Wang–Ding, *LORI* 2018 — commented-out line `L674` only)
  - `1412.4586` (Enqvist–Sourabh — bib cite only)
  - `1307.1277` (van Benthem–Fernández-Duque–Pacuit, *APAL* 2013 — bib cite only)
  - `2606.31879` (de Groot–Marcos–Stefanes, *AiML* 2026 — IK birelational modal saturation only)
  - `2208.11354` (de Groot, *JLC* 2022 — lattice-logic meet-compactness only)
  - Result: **0** hits on `(m1-mon)`/`(m2-mon)`/`rem:mon-m-saturation` or separating examples.
- **All 9 `OCv2`-not-`S2` DOIs reconciled:**
  - `10.1007/978-3-031-24117-8_5` (Kurz–Moshier–Jung = S2 `1912.08418`), `10.1007/978-3-662-44124-4_2` (Hasuo = S2 `[066]`), `10.1007/978-3-662-44602-7_22` (Kupke–Hansen–Leal = S2 `[109]`), `10.1007/978-3-662-60292-8_12` (Liu–Wang–Ding = S2 `1803.10953`, scanned), `10.1007/978-981-13-7791-4_6` (Fan = S2 `1806.07187`, scanned), `10.1007/978-981-96-7956-0_4` (Fu–Zhao, *CLAR* 2025, basic non-monotonic neighbourhood logic $n$-bisimulation/games), `10.1093/jigpal/jzac069` (Moniri–Maleki 2022/2024, intuitionistic logic), `10.4230/lipics.csl.2023.22` (Forster et al. = S2 `2207.09187`, scanned), `10.46298/lmcs-8(2019:2)2022` (Bezhanishvili–de Groot–Venema = S2 `1903.08837`, scanned).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **arXiv (`tools/arxiv_fetch.py query`):** all 3 queries returned `1` hit (`0901.4430v4` itself).
- **DataCite (`api.datacite.org/dois`):** `200` on 4 queries — `"0901.4430"` (`0`), `"monotonic modal saturation"` (`0`), `Hansen AND Kupke AND Pacuit AND neighbourhood` (`1`: `0901.4430` itself), `Hansen AND "modal saturation"` (`1`: `0901.4430` itself).
- **Zenodo (`zenodo.org/api/records`):** `200` on 5 strict quoted queries — all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 4 queries — all `0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` on all 7 queries (`0901.4430`, `Hansen`, `Kupke`, `Pacuit`, `modal saturation`, `m-saturation`, `neighbourhood`) — all `0`.
- **HexagonMath (`cursor=`):** `200` on 3 queries (`0901.4430`, `monotonic modal saturation`, `neighbourhood modal saturation`) — all `0`.
- **GitHub (`search/issues` unquoted + `search/repositories`):** `200` — `issues`: `0901.4430` (`0`), `Hansen+Kupke+Pacuit` (`0`), `monotonic+modal+saturation` (`732` generic non-math top hits), `m2-mon` (`13321` generic milestone noise); `repos`: `0901.4430` (`0`), `monotonic+modal+saturation` (`0`), `neighborhood+modal+saturation` (`0`).
- **Web & `WRS-P` (`#1486`):** 9 `search_web` queries covering `"monotonic modal saturation"`, `"m1-mon"`, `"m2-mon"`, `"rem:mon-m-saturation"`, `"Hansen" "Kupke" "Pacuit"`, `Pacuit (2017)`, `Celani (2008/2014/2015)`, `Hansen (2009)` thesis, `2016–2026` comparisons, and `"WRS-P"` → **0** separating examples found.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:` & search:** `HTTP 429` (`~2026-12-23T04:40Z`). (`W2076980581` single-work succeeded: `c=109`.)
2. **Semantic Scholar `ARXIV:0901.4430`:** `HTTP 429` (`DOI:10.2168/LMCS-5(2:2)2009` **111/111** succeeded).
3. **CrossRef `429`:** 3 of 9 missing-DOI title lookups hit `429` (all resolved via `search_web` / S2 / `OCv2`).
4. **Unfetched / paywalled / non-OA:** `Pacuit (2017)` Springer monograph (`10.1007/978-3-319-67149-9`), `Celani (2008)` *Rev. UMA* PDF (`scielo.org.ar` returned `404` on direct PDF link; pre-dates `0901.4430`), `Hansen (2009)` PhD thesis, `de Groot (2022)` *Studia Logica* (`10.1007/s11225-021-09975-w`), `Liu–Ding–Wang (2022)` *JLLI*, `Bezhanishvili–Henke (2020)` *JLC*, `Santocanale–Venema (2010)` *AiML*, `DBLP` PoW, and `Celani (2023)` BSL PDF body (topic unrelated by title).
5. **Other S2 arXiv citers not `.tex`-scanned:** `2602.01216`, `2312.14573`, `2204.06720`, `2005.05578`, `2004.05802`, `1912.08418`, `1906.04981`, `1903.11342`, `1810.04722`, `1803.03483`, `1802.00478`, `1707.08742`, `1705.06214`, `1701.03773`, `1207.2732` (off-topic by title: generalized quantifiers, inquisitive logic, atomic/molecular, spatial closure, TBA, Stone duality, sequent calculi, fuzzy/probabilistic/DL/CPL, etc.).
