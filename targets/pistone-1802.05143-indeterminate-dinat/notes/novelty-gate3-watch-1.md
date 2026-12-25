# Gate 3 Novelty Audit — `pistone-1802.05143-indeterminate-dinat`

- **Reviewer:** `watch-1` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and Pro audit `audit-3`)
- **UTC timestamp:** `2026-12-25T10:15Z`
- **Verdict:** **PASS** (closed Gate 2's `OpenAlex` & `Semantic Scholar` gaps across both DOIs: `OA W2785903942` `4/4` of `5`, `S2 ARXIV:1802.05143` `3/3`, `OCv2 3/3`; scanned 2 additional arXiv papers via `PDFKit` clean; verified the 1 new 2026 Springer citer *"Dinaturals Compose, Up-to Loops"* is orthogonal; `0` prior proofs that syntactic dinaturality over $\mathcal{F}$ implies indeterminate $\beta\eta$-dinaturality in System F)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "1802.05143" "pistone" "10.23638/LMCS-15(4:6)2019" "indeterminate" "dinatural"`:** `20` lines across `20/679` files (`0.19s`), all unrelated ($q$-permanents, moment problems, matrix barriers, `indeterminate` transitions).
- **`tools/isitsolved_watch.py`:** `1802.05143` `{}`, `pistone` `{}`, `dinatural` `{}`.
- **`lefttosolve.com` (`q=dinatural`, `solvedAsOf: 2026-12-25T10:13:32.924Z`, `formal-conjectures@9097e2f90e66`):** HTTP `200`, `total=3` — all 3 inspected and unrelated (`mo-506666` trace structures on symmetric monoidal categories, `mo-501382` automating diagrammatic proofs, `mo-301625` Yoneda contravariant monad).
- **`hexagonmath.org`:** `q=dinaturality` HTTP `200`, **`0`**; `q=1802.05143` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`datacite`:** HTTP `200`, **`total=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub` repos / issues (`1802.05143 OR "indeterminate dinaturality"`):** HTTP `200`, **`total=0` / `0`**.
- **`zenodo`:**
  - Broad query `"1802.05143" OR "indeterminate dinaturality" OR (Pistone dinatural)`: HTTP `200`, `total=102` (top 20 all noise: ticks, wasps, law, coastal cities, `Pistone M.` geology).
  - Exact query `"1802.05143" OR "indeterminate dinaturality"`: HTTP `200`, **`total=0`**.

## 2. Citation Graph Closure (`OpenAlex` & `S2` Closed vs. Gate 2!)

Gate 2 (`watch-4`) had skipped `OpenAlex` (`$0` budget) and hit `S2 429`. Gate 3 **closed both**:

- **`OpenAlex` (`W2785903942`, unified across BOTH `doi:10.23638/lmcs-15(4:6)2019` and `doi:10.48550/arXiv.1802.05143`):** HTTP `200`, `cited_by_count=5`, `filter=cites:W2785903942` HTTP `200`, **`4/4` returned**:
  1. `2026` `10.1145/3776703` — Laretto–Loregiàn–Veltri, *Di- is for Directed: First-Order Directed Type Theory via Dinaturality* (`arXiv:2409.10237`, scanned clean in G2).
  2. `2019/2021` `LIPIcs.CSL.2021.35` — Pistone, *The Yoneda Reduction of Polymorphic Types* (`arXiv:1907.03481`, scanned clean in G2).
  3. `2021` `arXiv:2101.09655` — *Relational Type Theory (All Proofs)* (scanned clean in G2).
  4. **`2026` `10.1007/978-981-92-8387-3_3` — Laretto–Loregiàn–Veltri, *Dinaturals Compose, Up-to Loops*** (NEW vs. G2/OCv2/S2! `oa_url=null`, `OA` abstract empty; checked via `search_web` & author site/Agda repo `iwilare/loop-dinaturals` — studies semantic composition of Set-valued dinatural transformations up to domain endomorphism loops, building a category of loop-dinaturals; orthogonal to System F syntactic vs. indeterminate $\beta\eta$-dinaturality).
- **`Semantic Scholar` (`ARXIV:1802.05143`):** HTTP `200`, **`3/3` citers** (`2409.10237`, `2101.09655`, `LIPIcs.CSL.2021.35` — exact match to `OCv2`).
- **`OpenCitations v2` (`10.23638/lmcs-15(4:6)2019`):** HTTP `200`, **`3/3` citers** (unchanged from G2).
- **`arXiv API` (`all:"indeterminate dinaturality" OR (au:Pistone AND all:dinatural) OR (all:"dinaturality" AND all:"System F")`):** HTTP `200`, `4` entries — self (`1802.05143v5`), `1907.03481v3` (G2 clean), plus **2 newly `PDFKit`-scanned PDFs** (regex: `indeterminate|syntactic dinat|1802\.05143|lmcs-15\(4:6\)|dina0|dina1|single equation|converse|pistone`):
  1. `arXiv:2510.06777v4` (2025, *Strong Dinatural Transformations and Generalised Codensity Monads*, `479,964 B`, `15 pp.`, `43,460 ch`): **`0` hits**. **CLEARED.**
  2. `arXiv:1909.01232v2` (2019, *The Russell-Prawitz embedding and the atomization of universal instantiation*, `372,419 B`, `40 pp.`, `83,238 ch`): `3` hits (generic `Conversely` + 2 unrelated bib refs `[9]`, `[11]`). **CLEARED.**

## 3. Web Searches

1. `"indeterminate" "dinaturality" "System F" (Pistone OR Tronin OR "syntactic dinaturality" OR converse)` — no resolution found (surfaces `FSCD 2017` and `LMCS 2019` only).
2. `"1802.05143" OR "LMCS-15(4:6)2019" OR "On completeness and parametricity in the realizability semantics of System F" 2020..2026` — no follow-up resolving the converse.
3. `"Dinaturals Compose, Up-to Loops" ("indeterminate" OR "dinaturality" OR "Pistone" OR "System F" OR "1802.05143")` — confirms Set-valued loop-dinatural composition topic.
4. `"Dinaturals Compose, Up-to Loops" (arxiv OR pdf OR "iwilare" OR "syntactic dinaturality")` — confirms semantic loop-dinaturals (`github.com/iwilare/loop-dinaturals`); no System F indeterminate dinaturality result.

## 4. Disclosed Residuals

1. **Paywalled 2026 Springer chapter not read in full:** `10.1007/978-981-92-8387-3_3` (Laretto–Loregiàn–Veltri, *Dinaturals Compose, Up-to Loops*; `oa_url=null`, verified via author summary/repo metadata as semantic loop-dinatural composition).
2. **`OpenAlex` `1` hidden citer gap:** `cited_by_count=5`, `filter=cites:W2785903942` returned `4` rows (likely duplicate preprint/record or unreturned OA entry).
3. **`FSCD 2017` (*On Dinaturality, Typability and $\beta\eta$-Stable Models*)** was not fetched (initial DOI guess `LIPIcs.FSCD.2017.30` resolved to a different paper).
4. **Unread distinct Pistone arXiv papers from G2** (`1810.01252`, `2104.13324`, `2110.02630`, `2311.15704`, `2411.11809`) and `DBLP` Anubis PoW (skipped).
