# Gate 2 Novelty Receipt (`watch-1`) — `hansen-0901.4430-modsat-hm`

- **Timestamp (UTC):** `2026-12-22T22:06:54Z–22:09:30Z`
- **Watcher:** `watch-1` (independent of author `scout-4` and G1 checker `check-3`)
- **Primary paper:** Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *Neighbourhood Structures: Bisimilarity and Basic Model Theory*, `arXiv:0901.4430v4` (*LMCS* **5**(2:2):1–38, 2009, `doi:10.2168/LMCS-5(2:2)2009`, `OA:W2076980581`).
- **Claim checked:** Complete refutation of BOTH `L2782–2783` (class of all modally saturated neighbourhood models is NOT a Hennessy–Milner class) and `L2784–2788` (modal equivalence is NOT a congruence on $\mathcal{M}+\mathcal{N}$ for two modally saturated models $\mathcal{M}, \mathcal{N}$), via finite $\mathcal{M}=\{a,b\}$ + countable $\mathcal{N}=\{a',b'\}\cup\{c_k\}\cup\{c_\omega\}$.
- **Verdict:** **`PASS`** (0 prior refutations found; closed `S2` `111/111 next=None`, ALL `58/58` `OCv2` citers including missing non-arXiv DOIs, `LIPIcs.CALCO.2017.4` OA PDF, and 2026 arXiv citers!).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (`0901.4430`, `LMCS-5(2:2)2009`, `Hansen`, `Kupke`, `Pacuit`, `modally saturated`, `Hennessy-Milner`, `neighbourhood structures`): `22` unrelated lines across `15/438` files (other Hansen papers, matrix lemma).
   - `tools/isitsolved_watch.py query --no-fail`: `0901.4430`, `LMCS-5(2:2)2009`, `Hansen Kupke`, `Kupke`, `Pacuit`, `modally saturated`, `Hennessy-Milner` → **`0` hits** across all `7` queries.
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 0901.4430`: latest version is **`[v4]`**.
   - `abs` checked for 2026 / recent citers: `2611.36329` (modal negations in $\mathbf{E}$, unrelated), `2606.31879` (`EPTCS.447.26`, intuitionistic `IK`, unrelated), `2602.01216` ($k$-quantifier logics, unrelated), `2008.09238` ($\rho$-bisimulation, unrelated).
3. **`OpenAlex` single-work (`200 OK`):**
   - `W2076980581` (both `10.2168/LMCS-5(2:2)2009` and `10.48550/arXiv.0901.4430`): `c=109`, `counts_by_year`: `2026:5, 2025:7, 2024:8, 2023:7, 2022:7, 2021:9, 2020:7, 2019:8, 2018:9, 2017:6, 2016:6, 2015:5, 2014:6, 2013:4, 2012:5`.
4. **`Semantic Scholar` (`200 OK`, CLOSED G1 pagination gap!):**
   - `DOI:10.2168/LMCS-5(2:2)2009/citations`: **`111/111`, `next=None`** (`offset=0`: `100`, `offset=100`: `11`; exceeds `OA c=109`!).
   - Highlighted related papers verified:
     - `Bakhtiari & Hansen (CALCO 2017, 10.4230/LIPIcs.CALCO.2017.4)`: **OA Dagstuhl PDF downloaded & `zlib`-scanned** (198 KB plain text) — `0` hits for `saturated`, `disjoint`, `0901`, `Pacuit`, `counterexample`.
     - `Celani (Studia Logica 2015, 10.1007/s11225-014-9590-z)`: *Properties of Saturation in Monotonic Neighbourhood Models and Some Applications* — **monotonic** models (different class from general `L2782–2788`; note relevant context for sibling `mon-m-sat`!).
     - `de Groot (Studia Logica 2022, 10.1007/s11225-021-09975-w)`: *Hennessy-Milner and Van Benthem for Instantial Neighbourhood Logic* (INL, distinct logic).
     - `Bakhtiari–Hansen–Kurz (SYSMICS 2019, CorpusId:73612318)`: weakly expressive coalgebraic logics.
5. **`OpenCitations v2` (`58/58`) + `OA` single-work closure of `6` non-arXiv DOIs missing from S2 (`200 OK`):**
   - `10.4230/lipics.csl.2023.22` (`2022`/`2023`): *Quantitative Hennessy-Milner Theorems via Notions of Density* (`2207.09187`, `.tex`-scanned in G1).
   - `10.1007/978-981-96-7956-0_4` (`2025`, Fu–Zhao *CLAR 2025*): *Modal Equivalence, n-Bisimulation and Model Comparison Game for Basic Neighbourhood Logic* (depth-$n$ games, checked via `search_web`).
   - `10.1093/jigpal/jzac069` (`2022`): *Another neighbourhood semantics for intuitionistic logic*.
   - `10.1007/978-3-662-44602-7_22` (`2014`): *Strong Completeness for Iteration-Free Coalgebraic Dynamic Logics*.
   - `10.1007/978-3-662-44124-4_2` (`2014`): *Generic Weakest Precondition Semantics from Monads Enriched with Order*.
   - `10.1007/978-981-13-7791-4_6` (`2019`): *A Road to Ultrafilter Extensions* (`1806.07187`).
6. **Preprint / Registry / AI-Lab Search:**
   - `HexagonMath` (`3/3` `0`), `Palomar` (`4/4` `0`), `Zenodo` (`3/3` `0`), `DataCite` (`2/2` `0`), `HAL` (`2/2`: `0`, `3` unrelated FPs), `Figshare` (`POST`, `3/3`: `[]`/unrelated FPs).
   - `GitHub` REST (unquoted): `issues[0901.4430]` `0`, `repositories[0901.4430]` `0`, `modally saturated neighbourhood` (`1` FP), `Hennessy-Milner neighbourhood` (`1` `atlas-lean#59013` iCGS alternating bisimilarity FP), `trureturing` (`Kupke`: `1` FP), `1337isnot1337/solved-conjectures` (`Kupke`: `0`).
7. **`search_web` (`7` queries):** `0901.4430`/`LMCS-5(2:2)2009`, `modally saturated` + `Hennessy-Milner` / `behavioural equivalence` / `counterexample`, `Celani 2015`, `Bakhtiari–Hansen 2017` / `SYSMICS 2019`, `de Groot 2022`, `Fu–Zhao CLAR 2025`: **`0` prior refutations** of `L2782–2788`.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:W2076980581`: **`HTTP 429`** (until `~2026-12-23T04:40:00Z`; closed instead via `S2 111/111 next=None` vs `OA c=109`).
- `GH` `LuminaBench/solved-conjectures` & `Toolbloxindex/solved-problems` `Hennessy-Milner` queries: `HTTP 403` rate limit (unquoted `0901.4430` = `0`).
- `S2[CorpusId:73612318]`: `HTTP 429`.
- `Celani (2015)` (`10.1007/s11225-014-9590-z`, `ri.conicet.gov.ar/handle/11336/11312` SPA — no static PDF link): full text not read (**monotonic** models, not general `L2782–2788`; note relevant for sibling `mon-m-sat`!).
- `DBLP` Anubis PoW; paywalled/uninspected full texts: `Pacuit (2017)` monograph (`978-3-319-67149-9`), `Fu–Zhao (CLAR 2025)` (`10.1007/978-981-96-7956-0_4`), `de Groot (2022)` (`10.1007/s11225-021-09975-w`), `Bakhtiari–Hansen–Kurz (SYSMICS 2019)` (`CorpusId:73612318`).
