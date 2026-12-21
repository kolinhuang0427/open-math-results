# Novelty Gate 2 Independent Check — `wu-1402.6067-c2rrdpq-containment`

- **Checker:** `watch-3` (independent of author `attack-1` and Step-0 `wu-lit` / `watch-2`)
- **Timestamp (UTC):** `2026-12-21T15:11Z`
- **Target:** `targets/wu-1402.6067-c2rrdpq-containment/` — Zhilin Wu, *"Regular path queries on graphs with data: A rigid approach"*, `arXiv:1402.6067v1` (`2014-02-25`, 12.8 yr, `25 pages, 2 figures`, no JREF/DOI), Theorem `thm-crrdpq-containment` (`C2RRDPQ` containment: `EXPSPACE`-hard vs `2EXPSPACE`; candidate proves **`2EXPSPACE`-complete**).
- **Mode:** High-priority Pure-Flash Gate 2 pre-check per `#1305` (no Pro audit invoked).
- **Verdict:** **`PASS`** — zero prior-art resolutions across 2014–2026; **CLOSED the single 2015 citer residual (`OA W1486949897` / `S2 15988626`) via `S2 /citations` + full `.src` scan of `arXiv:1410.2022`!**

## Checks Run

1. **Single 2015 Citer Residual — FULLY CLOSED:**
   - `S2 /citations` (`HTTP 200`): identified the sole citer as **Thomas Colcombet, Clemens Ley, and Gabriele Puppis**, *"Logics with rigidly guarded data tests"*, `arXiv:1410.2022` / *Log. Methods Comput. Sci.* **11**(3:10) **2015**, `doi:10.2168/LMCS-11(3:10)2015`.
   - **Direct `.src` scan of `1410.2022`** (`16` files, `310,394` chars via `tools/arxiv_fetch.py eprint 1410.2022`): cites `1402.6067` **only** in the bibliography (`\bibitem{rigid-regular-path-queries}`) plus an acknowledgement thanking Zhilin Wu for remarks. **`0` body hits** for `RRDPQ`, `C2RRDPQ`, `2EXPSPACE`, `EXPSPACE`, `rigid register`, or query `containment`.
   - **`S2 /citations` of `1410.2022` (`12/12` checked by title):** all data-word / algebraic / transducer theory (incl. 2026 `2605.11190` *Minimization of Streaming Transducers* and `2602.13120` *Scoped MSO, Register Automata, and Expressions: Equivalence over Data Words*); none study `C2RRDPQ` graph-query containment.

2. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1402.6067`, `C2RRDPQ`, `RRDPQ`, `rigid register`; `1` line for `Zhilin Wu` (unrelated/target).
   - `tools/isitsolved_watch.py query`: `{}` for `1402.6067`, `C2RRDPQ`, `RRDPQ`, `Zhilin Wu`; `8` unrelated hits for `rigid register`.

3. **arXiv (`tools/arxiv_fetch.py` only):**
   - `abs 1402.6067`: `v1` (`2014-02-25`), `Comments: "25 pages, 2 figures"`, `JREF:` empty.
   - `all:"1402.6067"` (`0`), `all:"C2RRDPQ" OR all:"RRDPQ"` (`1`, self), `all:"rigid register" AND all:"automata"` (`1`, self), `all:"register automata" AND all:"containment" AND all:"2EXPSPACE"` (`1`, self).
   - `all:"regular path queries" AND all:"data" AND all:"containment"` (`4`: self + `2611.10736v2` solution-subgraph compression [abs checked] + `2412.09411v4` RPQ resilience [abs checked] + `2511.01025v1` pattern-constrained reachability).

4. **DataCite + Zenodo (Mandatory `#1171`, exact + synonym sweeps):**
   - `DC`/`ZN` `"1402.6067"`: `0`/`0`.
   - `DC`/`ZN` `"C2RRDPQ"`: `0`/`0`.
   - `DC`/`ZN` `"RRDPQ"`: `1` (self) / `0`.
   - `DC`/`ZN` `"rigid register"`: `4` (self + 3 unrelated 2026 Zenodo substrate/crypto preprints) / `0`.
   - `DC`/`ZN` `"regular path queries" AND "rigid"`: `1` (self) / `0`.
   - `DC`/`ZN` `"regular path queries" AND "data" AND "containment" AND "2EXPSPACE"`: `2` (self + `10.4230/lipics.icdt.2015.177` Reutter–Romero–Vardi *Regular Queries on Graph Databases*, description checked — data-free regular queries) / `0`.
   - `DC`/`ZN` `"Zhilin Wu" AND "regular path"`: `1` (self) / `0` (`HTTP 200` on retry).
   - `DC`/`ZN` `"register automata" AND "2EXPSPACE" AND "containment"`: `1` (self) / `0`.

5. **OpenAlex / OCv2 / CR / HAL / GH / Web:**
   - `OA W1486949897`: `c=1`, `2015:1` (fully matched to `1410.2022` / *LMCS* 2015 above).
   - `OCv2` `10.48550/arXiv.1402.6067`: `0`. `CR` bibliographic search: no journal/conference publication of `1402.6067` (matches `wu-lit` finding: Highlights 2014 talk only).
   - `HAL`: `0` across all 4 queries.
   - `GH`: `0` repos across 3 queries; `0` issues for `1402.6067`/`C2RRDPQ`; `2` `RRDPQ` PR hits verified as unrelated code noise (`OSPSuite.ParameterIdentification#268`, `aptos-core#18224`).
   - **`search_web`:** 5 queries covering `"1402.6067"`, `C2RRDPQ`/`RRDPQ`, Libkin/Vrgoč/Figueira/Barceló/Reutter/Martens/Wu/Calvanese/De Giacomo 2014–2026, Zhilin Wu 2015–2016, and `"2EXPSPACE-complete"`. Zero actual papers resolve `C2RRDPQ` containment. *(Note: search-summary prose loosely paraphrased `1402.6067` as "2EXPSPACE-complete" and conflated authors with Libkin–Vrgoč/Staworko; primary `1402.6067v1` PDF/TeX verbatim states Zhilin Wu alone, `in 2EXPSPACE and EXPSPACE hard`.)*

## Disclosed Minor Gaps (for Gate 3 / Pro audit)
- `S2` primary metadata endpoint returned `429`, though `S2 /citations` returned `200` and closed the sole `2015` citer cleanly.
- `2602.13120` (*Scoped MSO, Register Automata, and Expressions: Equivalence over Data Words*, Feb 2026) and `2511.01025v1` were checked by title only (disjoint data-word/reachability topics; quick optional scan at Gate 3).
- `HX` DNS unreachable; `DBLP` / Google Scholar not scraped.
