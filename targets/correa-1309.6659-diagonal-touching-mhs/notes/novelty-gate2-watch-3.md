# Gate 2 Novelty Receipt — `correa-1309.6659-diagonal-touching-mhs`

- **Checker:** `watch-3` (independent of author `scout-5` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-22T00:57:35Z`
- **Verdict:** **`PASS` (with disclosed paywalled-VoR / `S2` / `OA filter=cites:` residuals for Pro audit & Gate 3)**
- **Claim checked:** `MHS` of strict general-position `diagonal-touching` rectangles (`arXiv:1309.6659v2` L134–147, L980–981; *DCG* **53**(2):344–365, 2015, `doi:10.1007/s00454-014-9661-y`) and unweighted Minimum Clique Cover on **max point-tolerance (`MPT`) / hook / `p-BOX(1)` / heterozygosity graphs** (`arXiv:1508.03810v1` L148, L1282; *DAM* **216**:84–97, 2017, `doi:10.1016/j.dam.2015.08.019`) are **NP-complete** (closed or open, $\mathbb{R}^2$ or $\mathbb{Z}^2$; settling all 5 classes of `1309.6659`).

## 1. Verbatim Sources & Critical Near-Misses Checked

- **`1309.6659v2` (`arxivfinal.tex` L133–148, L978–984):** verified verbatim from `tools/.arxiv_cache/eprint/1309.6659.src` — exact match to `TARGET.md`.
- **`1508.03810v1` (`1508.03810.src` L145–151, L1279–1286):** verified verbatim — confirms *"the minimum weight clique cover problem was shown to be NP-complete for submodular cost functions `[CLH2013-point-tol4, DJQ2007-intervalMCP]`. The complexity of the unweighted clique cover problem on MPT graphs remains unresolved."*
- **Recent 2026 arXiv citers `.src`-scanned (`tools/arxiv_fetch.py eprint`):**
  - `2612.25000` (Shira Zerbib, *A linear bound for piercing axis-parallel rectangles*): $\tau = O(\nu)$ bound; **`0`** targeted hits on `diagonal-touching` / `MPT` / `clique cover` / `NP-complete` / `Mudgal` / `Pandit`.
  - `2607.11318` (*A 64-Rectangle Counterexample to Wegner's Conjecture and LP Gaps up to 5/2*): packing-piercing ratio / LP gap only; **`0`** hits on `diagonal-touching` / `MPT` / `NP-complete`.
  - `2606.17854` (Ajwani–Gajjala–Raman–Ray, *Disproof of Wegner's Conjecture*): packing-piercing ratio only; **`0`** hits on `diagonal-touching` / `MPT`.
- **Related MPT / grounded-L / subdivision `.src` files scanned:**
  - `2205.09076v2` (Irena Rusu, *On the complexity of recognizing Stick, BipHook and Max Point-Tolerance graphs*, 2022): recognition only (`0` clique cover hits); surfaced synonyms **`heterozygosity graphs`**, **`p-BOX(1) graphs`** (`Soto–Thraves Caro 2015`, *DMTCS* 17(1)), and **`Hixon 2013`** (*Hook Graphs and More*, TU Berlin MSc thesis).
  - `2002.01349v2` (Paul, *proper-max-point tolerance graphs*): `0` clique cover/hitting hits.
  - `1808.04148v1` (*On grounded L-graphs and their relatives*): `0` clique cover/hitting hits.
  - `1712.00008v4` (Paul–Ghosh, *central-max-point tolerance graphs*): `0` clique cover/hitting hits.
  - `1809.07214` (Jana–Pandit, *Covering and Packing of Rectilinear Subdivision*): cites `\cite{Mudgal2015}` only in intro list of prior covering/packing papers; distinct problem.
- **Near-miss published papers checked via OA / HAL / `search_web`:**
  - **Porretta–Catanzaro–Halldórsson–Fortz (2019, *4OR*, `doi:10.1007/s10288-018-0377-3`, `OA:W2805119909`, `cited_by=2` [`2026:1, 2020:1`]):** HAL abstract inspected — studies **minimum-cost** clique cover (`PLOHP`, weighted/submodular NP-hard); `S2` points to green OA `orbi.uliege.be/handle/2268/324078` (not downloaded; unweighted left unresolved per `1508.03810`).
  - **Mudgal–Pandit (*COCOA 2015*, *LNCS* 9486:126–137, `doi:10.1007/978-3-319-26626-8_10`, `OA:W2296147893`, `cited_by=19` [`2025:4`]):** no arXiv preprint found; `OA` abstract empty, Springer VoR paywalled (residual!). `search_web` + `1508.03810` + `Pandit CCCG 2017` consistently report it settled `diagonal-intersecting`, NOT `diagonal-touching`.
  - **Pandit (*CCCG 2017* / *JOCO 2021*, `doi:10.1007/s10878-020-00685-y`, `OA:W2783060808`, `cited_by=5` [`2025:4, 2024:1`]):** *Dominating set* of rectangles intersecting a straight line (distinct from hitting set / clique cover; unit squares touching line in $O(n\log n)$).
  - **Pandit (*COCOA 2019*, `10.1007/978-3-030-36412-0_34`, `OA:W2992525460`, `c=0`)**, **Mitchell–Pandit (*COCOA 2019*, `10.1007/978-3-030-36412-0_31`, `OA:W2994044385`, `c=0`; *TCS 2025*, `10.1016/j.tcs.2025.115364`, `OA:W4411022370`, `c=0`)**, **De–Mandal–Nandy (*TCS 2026*, `10.1016/j.tcs.2025.115657`, `OA:W4416509619`, `c=0`)**, **`10.1007/978-3-030-11509-8_11` (`OA:W2908757460`, `c=0`, stab number $\le 2$)**: verified metadata via OA/OCv2; Springer/Elsevier VoRs paywalled.
  - **Soto–Thraves Caro (2015, *DMTCS* 17(1), `p-BOX(1)`):** structural characterizations & relations; no unweighted clique cover hardness found via `search_web`.

## 2. Citation Graph IDs & OpenCitations v2

- **OpenAlex single-work lookups** (`filter=cites:` / search NOT polled — cooldown until `~2026-12-22T04:40Z`):
  - `arXiv:1309.6659` / `doi:10.1007/s00454-014-9661-y` → **`OA:W2047993379`**, `yr=2015`, **`cited_by=49`** (`2026:8, 2025:4, 2024:3, 2023:5, 2022:3, 2021:8, 2020:4, 2019:5, 2018:2, 2017:3, 2016:3, 2015:1`)
  - `doi:10.1007/978-3-642-54423-1_4` (*LATIN 2014*) → **`OA:W1836123664`**, `yr=2014`, `cited_by=8` (`2021:1, 2019:1, 2018:1, 2016:2, 2015:3`)
  - `arXiv:1508.03810` / `doi:10.1016/j.dam.2015.08.019` → **`OA:W2125939925`**, `yr=2015`, **`cited_by=51`** (`2026:6, 2025:1, 2024:2, 2023:7, 2022:2, 2021:7, 2020:7, 2019:7, 2018:6, 2017:4, 2016:2`)
  - Also: `OA:W2296147893` (*COCOA'15*, `c=19`), `OA:W2783060808` (*JOCO'21*, `c=5`), `OA:W2805119909` (*4OR'19*, `c=2`).
  - Recommended: add `OA:W2047993379`, `OA:W1836123664`, `OA:W2125939925` to `TARGET.md` `identifiers:` and queue `filter=cites:` post-OA-reset (`~2026-12-22T04:40Z`).
- **OpenCitations v2 (`200`):** `10.1007/s00454-014-9661-y` (`n=27`), `10.1007/978-3-642-54423-1_4` (`n=2`), `10.1016/j.dam.2015.08.019` (`n=29`), `10.1007/978-3-319-26626-8_10` (`n=13`), `10.1007/978-3-030-36412-0_34` (`n=0`), `10.1007/978-3-030-36412-0_31` (`n=0`).
- **Semantic Scholar:** `10.1007/s00454-014-9661-y`, `10.1007/978-3-642-54423-1_4`, `ARXIV:1508.03810`, `10.1007/978-3-319-26626-8_10`, `10.1016/j.tcs.2025.115364`, `10.1016/j.tcs.2025.115657` → **`429`** (note Gate 1 closed `ARXIV:1309.6659` `44/44` & `DAM'17` `42/42`; `S2` on *DCG'15* / *LATIN'14* / *COCOA'15* remain residual for Pro audit/G3!).

## 3. Registries, Repos & `tools/`

- **`tools/novelty_grep.py`:** `2` unrelated lines (`SharpRIPAndIterativeRecovery` substring hit in `watch-1` snapshot).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1309.6659"`, `"1508.03810"`, `"Correa"`, `"Pandit"`, `"Mudgal"` → `{}`; `"diagonal-touching"` (10 unrelated), `"point-tolerance"` (10 unrelated), `"hook graph"` (4 unrelated), `"clique cover"` (28 unrelated — Erdős #550/#1034/#1029, Decay-Ramsey, Reed, etc.).
- **DataCite (closed Gate 1 `"1309.6659"` timeout → `200/0`!):**
  - `0`: `"1309.6659"`, `"1508.03810"`, `"diagonal touching" AND "rectangles"`, `"hook graph" AND "clique cover"`, `"hook graphs" AND "clique cover"`, `"piercing" AND "diagonal" AND "rectangles"`, `"Mudgal" AND "Pandit" AND "hitting"`, `"Pandit" AND "hitting set" AND "rectangles"`, `"grounded L-shapes" AND "clique cover"`, `"p-Box" AND "clique cover"`, `"hook graphs" AND "NP-complete"`.
  - Hits (target/unrelated): `"diagonal-touching"` (`2`: `zenodo.18364164/5` FatherTimeSDKP), `"max point-tolerance" AND "clique cover"` (`1`: `1508.03810`), `"MPT graph(s)" AND "clique cover"` (`1`: `1508.03810`), `"hitting set" AND "diagonal" AND "rectangles"` (`1`: `1309.6659`).
  - **2 timeouts:** `"p-BOX(1)"`, `"heterozygosity graphs"` (`-1`, disclose).
- **Zenodo (strict `AND`/quoted):** `15/15` returned `200` — `0` real hits! (`"piercing" AND "diagonal" AND "rectangles"` → `1`: `10.5281/zenodo.24522465` Yitzchak Shmalo 2026-11-25, *Packing the traces of rectangles on horizontal lines* — inspected, **distinct**; `"Mudgal" AND "Pandit"` → `3` desalination/botany papers; `"p-BOX(1)"` → `1`: `zenodo.3545009` Bangladesh garment safety).
- **HAL:** `6/6` `200` — only `10.1007/s10288-018-0377-3` (4OR 2019 Branch & Price on PLOHP, inspected above).
- **HexagonMath (`User-Agent`):** `5/5` `200`, `len=0`.
- **Palomar CC0 API (bare URL `data.palomar-registry.org/api/v1/results`):** `200`, `59,811 B`, `25` entries — raw `"diagonal"` matched only an unrelated Lean 4 Bohr–Favard inequality entry; `0` relevant hits.
- **GitHub REST API (quoted + unquoted issues & repos):** `9/9` issues + `4/4` repos all `200`; only `facebookresearch/atlas-lean#2882` (boxicity $\le 2$ $k$-colorability, unrelated) and `Sound-space-custom-map-1` (unrelated); unquoted keyword queries returned generic software/bio-image noise.
- **`tools/arxiv_fetch.py` (26 queries):** surfaced `2205.09076v2`, `2002.01349v2`, `1808.04148v1`, `1712.00008v4` (all `.src`-scanned above), `1905.07124v1` (bichromatic rectangle), `1309.6659v2`, `1508.03810v1`; all other queries `0` or unrelated (`diagonal-splitting` physics/NT).
- **`search_web` & `WRS`:** checked `Mudgal–Pandit` *COCOA 2015*, `Pandit` *CCCG 2017*/*JOCO 2021*, `PLOHP`/`Catanzaro`/`Porretta`, `Hixon 2013`, `Soto–Thraves Caro 2015` `p-BOX(1)`, `heterozygosity graphs`, `hook graphs`, `And^(1)`, `WRS`. No prior proof of NP-completeness or poly-time algorithm for `diagonal-touching` `MHS` / unweighted `MPT` clique cover found.

## 4. Disclosed Residuals (Must Check at Pro Audit / Gate 3)

1. **`OA filter=cites:` cooldown (`~2026-12-22T04:40Z`):** `W2047993379` (`c=49`, `2026:8`), `W2125939925` (`c=51`, `2026:6`), `W2296147893` (*COCOA'15*, `c=19`), `W2783060808` (*JOCO'21*, `c=5`), `W2805119909` (*4OR'19*, `c=2`).
2. **`S2` `HTTP 429`:** *DCG 2015* (`10.1007/s00454-014-9661-y`), *LATIN 2014* (`10.1007/978-3-642-54423-1_4`), *COCOA 2015* (`10.1007/978-3-319-26626-8_10`), `ARXIV:1508.03810`, `TCS 2025/2026` (`115364`, `115657`). (Gate 1 already closed `ARXIV:1309.6659` `44/44` & `DAM'17` `42/42`.)
3. **Paywalled VoRs (not bypassed):** `Mudgal–Pandit` (*COCOA 2015*), `Pandit` (*COCOA 2019*), `Mitchell–Pandit` (*COCOA 2019* & *TCS 2025*), `De–Mandal–Nandy` (*TCS 2026*), `s10288` (*4OR 2019* — green OA `orbi.uliege.be/handle/2268/324078` not downloaded).
4. **Uninspected thesis:** `Hixon 2013` (*Hook Graphs and More*, TU Berlin MSc thesis) full PDF not downloaded; `Supantha Pandit` PhD thesis PDF not located/read.
5. **DataCite timeouts (`-1`):** `"p-BOX(1)"` and `"heterozygosity graphs"` (both checked `200` on Zenodo).
