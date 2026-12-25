# Gate 3 Novelty Audit — `manyem-cjtcs2008.003-maxflowpb-not-sigma1` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:31Z`
- **Reviewer:** `watch-4` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and auditor `audit-5`; zero prior involvement)
- **Target:** Prabhu Manyem, *"Syntactic Characterizations of Polynomial Time Optimization Classes"*, *CJTCS* **2008**, Art. 3, pp. 1–24 (`doi:10.4086/cjtcs.2008.003`, `arXiv:cs/0606050v2`), §2.1.2, p. 14, Conjecture 2.6 (`φ_2` and `MAXFLOWPB` expressible in `Π_1` but not `Σ_1`, proved unconditionally even in full `ESO-Σ_1` with `{<, succ, min, max}` and arbitrary auxiliary relations $\vec{Q}$).
- **Verdict:** **PASS** (`0` prior rigorous proofs found; **closes Gate 2's `OpenAlex` residual** across `cjtcs.2008.003` `2/2`, `cs/0606050` `1/1`, `0904.4331` `0/0`, `opt13` `2/2`, and `wang18` `2/2`; **closes the `Bridi et al. 2026` residual** via full PDF scan of `arXiv:2508.05749` [14 pp.]; also `PDFKit`-scanned Manyem's `arXiv:1106.4606` & `arXiv:1407.1403` clean; all registries, `GitHub`, `arXiv API`, `novelty_grep` `0/672`, and 5 web queries clean; residuals disclosed below).

## 1. Provenance Note (carried from Gate 2 `watch-2`)
- `arXiv:cs/0606050v2` (2006) stated this as `\begin{prop}` with only an informal 3-line heuristic ignoring auxiliary ESO relations $\vec{Q}$ and ordered vocabulary `{<, succ, min, max}`. *CJTCS 2008* Art. 3 downgraded it to **Conjecture 2.6** (formerly Conj. 7). `arXiv:0904.4331` merely echoes `\cite{cjtcs08}` without supplying a proof.

## 2. Local Dedup
- `tools/novelty_grep.py "cjtcs.2008.003" "cs/0606050" "0606050" "Manyem" "MAXFLOWPB" "MAXP-Pi_1" "FUN-2008-84109" "0904.4331"`: **`0` lines across `0/672` local files**.

## 3. Citation Graphs (`OpenAlex` `HTTP 200` — Closes Gate 2 Residual)
- **`OA[cjtcs]` (`W4252008346`, `doi:10.4086/cjtcs.2008.003`):** `cited_by_count=2`, **`2/2` returned**:
  1. `2026` Bridi et al., *Expressivity limits in quantum walk-based optimization* (`10.1103/8l54-9g97`, `arXiv:2508.05749`) — **PDF downloaded (`602,385` B, `14` pp.) & `PDFKit`-scanned clean** (`Manyem=1` bib ref `[51]` only; `maxflow=0`, `cjtcs=0`, `0606050=0`, `conjecture 2.6=0`, `sigma_1/pi_1=0`).
  2. `2011/2013` Manyem, *Syntactic expressions to express NP-hard optimization problems...* (`10.1080/02331934.2011.625027`, paywalled; `W1976048180` `2/2` citers are solely Manyem's own 2010/2012 duality survey `arXiv:1012.5568`, already `.tex`-scanned clean in G2).
- **`OA[arxiv06]` (`W1650938448`, `cs/0606050`):** `cited_by_count=1`, **`1/1` returned**: Bueno & Manyem 2008 (*Fund. Inf.* `84(1):111–133`, paywalled, disclosed residual; `OA[fun08]` `404`; `OCv2[10.3233/FUN-2008-84109]` `0`).
- **`OA[arxiv09]` (`W4298860742`, `0904.4331`):** `cited_by_count=0`.
- **`OA[wang18]` (`W2803223966`, `10.17863/cam.23470`):** `cited_by_count=2`, **`2/2` returned**: `10.1137/20m1338435` (*Definable Ellipsoid Method*, 2023) & `10.1145/3566051` (*Descriptive Complexity of Temporal CSPs*, 2022) — unrelated.
- **`OCv2`:** `10.4086/cjtcs.2008.003` `2/2` (same 2 as OA); `10.3233/FUN-2008-84109` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"MAXFLOWPB"` `0`; `au:Manyem` `8` papers (`0909.5521v4`, `cs/0606050v2`, `0904.4331v3`, `1004.1814v5`, `2206.12531v11`, `1012.5568v2`, `1106.4606v5`, `1407.1403v4`):
  - **`arXiv:1106.4606`** (`162,683` B, `13` pp.) — **`PDFKit`-scanned clean (`hits={}`)**!
  - **`arXiv:1407.1403`** (`156,324` B, `12` pp.) — **`PDFKit`-scanned clean (`hits={}`)**!
  - (`1004.1814` & `0909.5521` `/pdf/` returned `404`.)

## 4. Mandatory Registries, `GitHub` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `cjtcs2008.003` `{}`, `Manyem` `{}`, `MaxFlowPB` `{}`, `descriptive complexity maxflow` `{}`.
- **`hexagonmath.org` (`/api/v1/works`):** `cjtcs.2008.003` `0`, `0606050` `0`, `MAXFLOWPB` `0`, `Manyem` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"cjtcs.2008.003"` `0`, `"0606050"` `0`, `"MAXFLOWPB"` `0`.
- **`Figshare`:** `'MAXFLOWPB'` `0`, `'Manyem cjtcs 2008'` `0`.
- **`DataCite`:** `cjtcs.2008.003` `0`, `MAXFLOWPB` `0`, `0606050` `1` (the arXiv preprint itself).
- **`HAL`:** `"cjtcs.2008.003"` `0`, `"MAXFLOWPB"` `0`, `"Manyem"` `0`.
- **`GitHub` issues:** `"cjtcs.2008.003"` `0`, `"MAXFLOWPB"` `0`, `"0606050" "Manyem"` `5` — all 5 inspected, unrelated (`flutter/flutter#107276`, `WeblateOrg/weblate#3677`, `kim-em/exotic-s4#1735`, `nuphos/nuphos#6505`, `ztrange/veri#5070`).
- **`search_web` (`5` queries):** `10.17863/CAM.23470` (Wang 2018), Gate–Stewart 2010 / Gate 2013, `10.1103/8l54-9g97` (Bridi 2026), Bueno–Manyem 2008, `lefttosolve` — `0` prior rigorous proofs.

## 5. Disclosed Residuals
1. **Paywalled / unread citers:** Bueno & Manyem 2008 (*Fund. Inf.* `84(1):111–133`), Manyem 2013 (*Optimization* `10.1080/02331934.2011.625027`), Gate & Stewart 2010 (*CSR'10*, Durham `403` in G2), Gate 2013 PhD thesis (`CorpusId:117546070`), Wang 2018 Cambridge thesis (`10.17863/CAM.23470`).
2. **Unfetched Manyem arXiv PDFs:** `1004.1814` & `0909.5521` (`/pdf/` returned `404`).
3. **`S2` / `Crossref`:** not re-queried in Gate 3 (G2 got `S2 cs/0606050 2/2`, `S2 FUN-2008-84109 6/6`; `Crossref` hit `429` in G2).
4. `isitsolved.com` API cap limits apply.
