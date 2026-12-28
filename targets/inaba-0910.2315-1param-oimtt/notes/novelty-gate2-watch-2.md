# Gate 2 Novelty Check — `targets/inaba-0910.2315-1param-oimtt/`

- **Watcher:** `watch-2` (independent from author `scout-4` and Gate 1 `check-2`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T22:01:59Z`
- **Target:** Kazuhiro Inaba and Sebastian Maneth, *The Complexity of Translation Membership for Macro Tree Transducers*, *PLAN-X 2009*, `arXiv:0910.2315v1` (`2009-10-13`, `main.tex` `L1486–1494`).
- **Verdict:** **PASS** (0 prior resolutions of 1-parameter `OI`-mtt translation membership found; closed Gate 1 `OCv2 400` gap, verified `S2[IM08 FSTTCS 2008.1757]` **12/12** [`next: None`], `OA` single-work **`W2131973530` `c=4`, `0` in `2020–2026`**, full `.tex` scans of `1904.09203` & `2501.10270v5` [*TheoretiCS* Nov 2026], `DC`, `ZN`, `HAL`, `Palomar`, `GH` repos, `IIS` [IDs+all 3 surnames], `grep`, `arXiv`, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 0910.2315`: only `0910.2315v1` exists (no `v2`).
- Unpacked `tools/.arxiv_cache/eprint/0910.2315.src` (`main.tex`, `1,506` lines) and verified verbatim `L1486–1494`:
  - *"Another interesting class is that of {\em 1-parameter} mtts in OI mode. ... Can we encode 3-SAT into a 1-parameter mtt? Or, do 1-parameter mtts actually have PTIME translation membership?"*

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0910.2315" "Inaba" "Hosoya" "Maneth" "macro tree transducer" "MTT" "OI" --no-fail`:
  - `0910.2315`, `Inaba`, `Maneth`, `MTT`: `{}`.
  - `macro tree transducer`: only `IIS-O-7052` (equivalence of deterministic MTTs, `[open]`).
  - `Hosoya` (2 unrelated quantum), `OI` (2 unrelated SAWs).
- `.venv/bin/python tools/novelty_grep.py "0910.2315" "Inaba" "Hosoya" "Maneth" "macro tree transducer" "PLAN-X"`: 6 unrelated lines (Graffiti, Hosoya polynomials, `Engelfriet–Maneth 2002`).

## 3. Citation Graphs & Full `.tex` Reads (`#1288`)
- **OpenCitations v2 (closed Gate 1 `400`):**
  - `doi:10.48550/arXiv.0910.2315`: `200`, `[]` (`0` citations).
  - `doi:10.4230/LIPIcs.FSTTCS.2008.1757` (`IM08`): `200`, `1` citation (`arxiv:0910.2315v1` itself).
- **OpenAlex single-work:**
  - `W2131973530` (`0910.2315`): `200`, `cited_by_count: 4` (`2019: 1`, **`0` in `2020–2026`**).
  - `W2162756824` (`IM08 FSTTCS 2008`): `200`, `cited_by_count: 12` (`2026: 1`, `2021: 1`, `2017: 1`, `2015: 4`, ...).
- **Semantic Scholar `DOI:10.4230/LIPIcs.FSTTCS.2008.1757` (`IM08`):** `200`, **12/12** citations (`next: None`):
  - `[1] 2026` `2612.15314` (*Unsafe Higher-Order Recursion Schemes Can Generate Non-Context-Sensitive Word Languages*, matches `OA 2026:1` — HORS word languages, unrelated title; `arxiv_fetch` timed out, noted below).
  - `[3] 2019` `1904.09203` (Engelfriet–Inaba–Maneth, *Linear-bounded composition of tree-walking tree transducers*, *Acta Inf.* 2021): **`.tex` read** — only bibliographic reference to `0910.2315` (`main.tex` L5013–5017).
  - `[10] 2009` `0910.2315` (`CorpusId: 5631312`, this paper).
  - `[12] 2009` Inaba PhD thesis (*Complexity and expressiveness of models of XML translations*): unfetched (residual below).
  - Remaining (`[2,4–9,11]`): HORS, CFTGs, higher-order model checking, inverse computation, Dagstuhl 13192 — none address 1-parameter `OI`-mtt translation membership.
- **`2501.10270v5` (Gallot–Lhote–Nguyên, *TheoretiCS* Nov 2026):** **`.tex` read** (`final-theoretics.tex` L1792–1795) — cites Engelfriet–Vogler only for polynomial growth/subclasses, `0` hits on `0910.2315`/1-parameter/translation membership.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"macro tree transducer" AND (all:membership OR ...)` → `5` (`2501.10270v5`, `1904.09203v3`, `0910.2315v1`, etc.); `all:"Inaba" AND all:"macro tree"` → `3` (`1904.09203v3`, `0910.2315v1`, etc.); `all:"translation membership" AND ...` timed out.
- **DataCite (`api.datacite.org/dois`):** `200` on all 3 queries: `"0910.2315"` (`0`), `Inaba AND Maneth AND "macro tree"` (`3`: `IM08`, `0910.2315`, `1904.09203`), `"translation membership" AND "macro tree"` (`1`: `0910.2315` itself).
- **Zenodo (`zenodo.org/api/records`):** `200` on all 3 strict quoted queries → all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 3 queries → all `0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` on all 4 queries (`0910.2315`, `Inaba`, `Maneth`, `macro tree transducer`) → all `0`.
- **GitHub (`search/repositories`):** `200` — `0910.2315` (`1` unrelated), `macro+tree+transducer+membership` (`0`). (`search/issues` returned `403` rate-limit; Gate 1 `22:00Z` succeeded `200` on 6 queries: `0/0/0/2 unrelated/4 unrelated/0`.)
- **Web & World Research State (`WRS-P`, `#1486`):** 4 `search_web` queries covering `"The Complexity of Translation Membership for Macro Tree Transducers"`, `"1-parameter" "macro tree transducer" "OI"`, `"Inaba" "Maneth" "2008" "FSTTCS"`, and `"WRS-P"` → `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **Semantic Scholar `0910.2315` (`ARXIV:0910.2315` / `CorpusId:5631312`):** `HTTP 429` (`IM08` `12/12` succeeded).
2. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`); note `W2131973530` reports `0` citations in `2020–2026`.
3. **HexagonMath:** `HTTP 503` (`temporarily_unavailable`) on all 3 queries (Gate 1 `22:00Z` got `0/0`).
4. **GitHub `search/issues`:** `HTTP 403` on retry (Gate 1 `22:00Z` got `200`).
5. **Unfetched / timed out / PoW:** `2612.15314` arXiv query timed out (HORS word languages by title), `Inaba 2009` PhD thesis (*Complexity and expressiveness of models of XML translations* — **worth checking at Gate 3**), `DBLP` Anubis PoW, `Figshare` noise (not re-run).
