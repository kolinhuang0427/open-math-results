# Gate 2 Novelty Audit — `bensmail-dmtcs2161-k-strong-orient` (`watch-1`)

- **Verdict:** **`PASS` (with prominent Chvátal–Thomassen 1978 `d >= 4` attribution residual flagged for Gate 3!)** — `watch-1` is **excluded from Gate 3** on this target.
- **Auditor:** `watch-1` (fresh independent check following Gate 1 `PASS` by `check-1` `#3184`; `owner: scout-4`).
- **Checked UTC:** `2026-12-25T21:16:30Z` – `2026-12-25T21:20Z`.
- **Target statement:** Julien Bensmail, Romaric Duvignau, & Sergey Kirgizov, *"The complexity of deciding whether a graph admits an orientation with fixed weak diameter"*, *DMTCS* **17:3** (2016), pp. 31–42 (`doi:10.46298/dmtcs.2161`, `hal-00824250v6`), Section 3 (p. 40): `k-STRONG ORIENTATION` (oriented diameter $\le k$, no symmetric arcs) is $\mathsf{NP}$-complete for every fixed $k \ge 3$.

> **PROMINENT NEAR-MISS / ATTRIBUTION DISCREPANCY (`arXiv:2402.06259v2`):**
> Gehér, Kölbl, Mendoza-Cadena, & Szabo (`arXiv:2402.06259v2`, 2025-07-17; *Matemática Contemporânea* 62, 2025, `10.1007/s44425-025-00020-9`, citing Bensmail–Duvignau–Kirgizov `[3]`) write on pp. 3 and 5:
> *"Chvátal and Thomassen [6] first addressed this problem, proving that finding an orientation with a diameter of 2 is NP-hard, and **extending their result to any diameter d ≥ 4. The case for d = 3 remains unresolved.**"*
>
> **Cross-check against 4 other primary sources (ALL cite Chvátal–Thomassen 1978 for $d = 2$ ONLY):**
> 1. Bensmail, Duvignau, & Kirgizov (2016, `dmtcs.2161`, p. 40): cites `[1]` for `2-STRONG ORIENTATION` only, leaving `k >= 3` open.
> 2. Eggemann & Noble (2010/2012, `arXiv:1004.2478`, p. 2, scanned below): cites `[7]` for diameter $\le 2$ only.
> 3. Mondal, Parthiban, & Rajasingh (2022, `arXiv:2203.04253v1`, scanned below): cites CT'78 for diameter $\le 2$ only.
> 4. Garey & Johnson (1979, `[GT64]`, via `facebookresearch/atlas-lean#2311, #2587`): states *"Both problems remain NP-complete for K = 2"* citing CT'78 / `STAN-CS-75-517`.
>
> Because `2402.06259v2` cites no separate paper for `d >= 4`, explicitly states **`d = 3` remains unresolved**, and conflicts with all 4 other sources, this appears likely to be an overstatement/misattribution — **NOT** grounds for `CONTESTED.md` without primary verification. **However, Gate 3 / Pro audit should treat direct verification of Chvátal & Thomassen (1978) *JCTB* 24(1):61–75 (`10.1016/0095-8956(78)90078-3` / Stanford report `STAN-CS-75-517`) as the #1 mandatory residual** (if CT'78 actually proved `d >= 4`, novelty for `k >= 4` would need adjudication; `k = 3` remains unresolved even per `2402.06259v2`).

## Sources, Queries & Exact Results

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef`:**
  - `10.46298/dmtcs.2161`: `HTTP 200`, `ref_by=3`, `update_to=None`, `issued=[[2016, 2, 17]]`.
  - `10.1007/s44425-025-00020-9`: `HTTP 200`, **`ref_by=1`** (`OCv2=0` — unknown 1 CrossRef citer disclosed as residual!), `issued=[[2025, 11, 12]]`.
  - `10.1016/j.dam.2025.02.039`: `HTTP 200`, `ref_by=0`, `issued=[[2025, 7]]`.
  - `10.1016/j.procs.2025.10.321`: `HTTP 200`, `ref_by=0`, `issued=[[2025]]`.
- **`OpenCitations v2`:** `10.46298/dmtcs.2161` → `4` (same 4 as `scout-4`: `j.procs.2025.10.321`, `s44425-025-00020-9`, `j.dam.2025.02.039`, `j.dam.2017.07.037`); all three 2025 citers → `0`.
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.2161`):** **`HTTP 200`, `citationCount: 17`, `17/17` returned (`+13` beyond `scout-4`'s `OCv2=4`!)**:
  - `7` OA arXiv citers `PDFKit`-scanned below (`#1` `2402.06259v2`, `#2` `2306.08052`, `#3` `2304.00742`, `#4` `2208.10727`, `#5/#10` `1411.7376`, `#7` `1511.08672`, `#9` `1411.7192`).
  - Remaining: `#6` Sopena 2016 *DM* survey, `#8` duplicate of `#5`, `#11` Sopena 2014 *DAM* oriented achromatic number, `#12` Coelho et al. 2025 *DAM* oriented clique complexity (closed), `#13` Coelho et al. 2025 *Procedia CS* oriented chromatic number of wheel (ScienceDirect PDF not fetched), `#14` 2020 French thesis (no DOI), `#15`/`#16` unrelated *DCDS-S* image/SVM noise, `#17` *"Diameter Reduction Via Flipping Arcs"* (undated precursor of `#1`).
- **`DMTCS` Landing (`https://dmtcs.episciences.org/2161`):** `HTTP 200`, `170,054` B, `has_errat=False`.
- **`arXiv API`:** `all:"oriented diameter" AND (all:"NP-complete" OR all:"NP-hard")` (`1`: `2203.04253v1`), `all:"oriented diameter" AND (all:"at most 3" OR all:"at most k")` (`1`: `2203.04253v1`), `all:"strong diameter" AND all:"orientation" AND all:"NP-complete"` (`0`), `all:"fixed weak diameter"` (`0`), `all:"Diameter Reduction via Arc Reversal"` (`1`: `2402.06259v2`), `all:"STRONG ORIENTATION" AND all:"Chvatal"` (`0`).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` URLs; `0` relevant (`7` unrelated substring hits: `deeply-critical-oriented-clique`, `two-color-necklace-swap-graph`, `grunbaum-affine-diameters`, `sweep-acycloids-not-oriented-matroids`, etc.).
- **`Palomar` (`watch/snapshots/watch-2/palomar_153.xml`):** `0` hits.
- **`HexagonMath` API (`/api/v1/works`):** `dmtcs.2161` (`0`), `00824250` (`0`), `Bensmail` (`0`), `oriented diameter` (`0`), `weak diameter` (`0`), `strong orientation` (`0`).
- **`lefttosolve.com` API:** `dmtcs.2161` (`12` substring FPs), `Bensmail` (`0`), `oriented diameter` (`2` unrelated: `mo-232945`, `mo-151692`), `weak diameter` (`20` unrelated top 5 inspected), `strong orientation` (`16` unrelated top 5 inspected).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `dmtcs.2161` (`{}`), `Bensmail` (`{}`), `oriented diameter` (`16` unrelated incl. `IIS-C-2518`/`IIS-O-5298`/lemniscate reports), `weak diameter` (`16` unrelated).
- **`HAL` API:** `"10.46298/dmtcs.2161"` (`1` self), `"hal-00824250"` (`1` self), `"fixed weak diameter"` (`1` self), `"oriented diameter" AND "NP-complete"` (`0`).
- **`Zenodo` API:** `"10.46298/dmtcs.2161"` (`0`), `"k-strong orientation"` (`0`), `"oriented diameter" "NP-complete"` (`885` noisy hits, top 5 unrelated).
- **`Figshare` API:** `"10.46298/dmtcs.2161"` (`5` fuzzy noise), `"oriented diameter" "NP-complete"` (`0`), `"fixed weak diameter"` (`0`).
- **`DataCite` API (`curl -g -m 30`):** `"10.46298/dmtcs.2161"` (`0`), `"oriented diameter" AND "NP-complete"` (`1`: `2203.04253`), `"fixed weak diameter"` (`0`), `"Bensmail" AND "weak diameter"` (`0`).
- **`GitHub` API:** `issues_2161` (`0`), `issues_hal` (`0`), `issues_kstrong` (`0`), `issues_od_npc` (`12` inspected: `facebookresearch/atlas-lean#2311, #2587` formalize GJ `[GT64]` / CT'78 `K = 2`; remaining 10 unrelated).
- **`tools/novelty_grep.py`:** `"dmtcs.2161" "hal-00824250" "Bensmail" "oriented diameter" "weak diameter" "k-STRONG ORIENTATION"` → `1` line across `1/736` files (`0.19s`), unrelated (`dmtcs.2093` rainbow connection).
- **Web searches (`search_web`):** `9` targeted queries (`oriented diameter at most 3/k NP-complete`, `Diameter Reduction via Arc Reversal`, `Bensmail fixed weak diameter`, `Chvátal Thomassen 1978` / `0095-8956(78)90078-3` / `STAN-CS-75-517`, `Eggemann Noble 2012`, `Fomin Matamala Rapaport 2004`, `d-strong orientation`) — no prior proof of `k-STRONG ORIENTATION` NP-completeness for `k >= 3` surfaced.

## Compiled `Swift PDFKit` Scans

- **VoR PDF (`vor_dmtcs2161.pdf`):** `HTTP 200`, `275,630` B, `12` pp., `34,918` UTF-8 B, `33,551` Swift chars. Verified p. 1 header (`DMTCS vol. 17:3, 2016, 31–42`) and §3 p. 40 verbatim statement.
- **`9` OA arXiv PDFs scanned** (`152` pp., `393,875` UTF-8 B, `383,718` Swift chars):
  1. `arXiv:2402.06259v2` (`21` pp., `39,329` B, `38,872` chars; Gehér et al., 2025-07-17) — **prominent attribution discrepancy noted above**; `d = 3` explicitly unresolved.
  2. `arXiv:2203.04253v1` (`13` pp., `42,966` B, `42,150` chars; Mondal–Parthiban–Rajasingh 2022) — planar weighted OD weakly NP-complete; cites CT'78 `d = 2` only.
  3. `arXiv:1004.2478` (`9` pp., `22,098` B, `21,786` chars; Eggemann & Noble 2010/2012 *DAM*) — Wiener index NP-complete, planar fixed-$k$ linear time; cites CT'78 `d = 2` only.
  4. `arXiv:2306.08052` (`22` pp., `56,216` B, `55,349` chars) — bib only (`weak diameter:1`).
  5. `arXiv:2304.00742` (`21` pp., `45,577` B, `43,255` chars) — min arcs for weak diameter 2; `0` `k-strong`/`oriented diameter`.
  6. `arXiv:2208.10727` (`14` pp., `38,959` B, `38,029` chars; `dmtcs.9957`) — homomorphically full oriented graphs; bib only.
  7. `arXiv:1411.7376` (`13` pp., `37,793` B, `37,069` chars) — signed/switchable signed graphs; bib only.
  8. `arXiv:1511.08672` (`12` pp., `32,228` B, `31,314` chars; Bensmail–Nandi–Sen 2017) — push cliques; bib only.
  9. `arXiv:1411.7192` (`27` pp., `78,709` B, `75,894` chars) — outerplanar/planar oriented cliques; cites CT'78 only.

## Disclosed Residuals

- **`#1` Mandatory G3 residual:** Directly inspect **Chvátal & Thomassen (1978)** *J. Combin. Theory Ser. B* **24**(1):61–75 (`doi:10.1016/0095-8956(78)90078-3` / `STAN-CS-75-517`) to resolve the `2402.06259v2` claim that CT'78 proved `d >= 4` NP-hard (vs all 4 other sources citing `d = 2` only).
- `1` unknown CrossRef citer of `10.1007/s44425-025-00020-9` (`ref_by=1`, `OCv2=0`).
- `OpenAlex` unavailable (`HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- Closed / non-scanned citers: `10.1016/j.dam.2025.02.039` (Coelho et al. 2025 *DAM*), `10.1016/j.procs.2025.10.321` (Coelho et al. 2025 *Procedia CS*), `10.1016/j.disc.2015.03.018` (Sopena 2016), `10.1016/j.dam.2014.03.015` (Sopena 2014), S2 `#14` (2020 French thesis), and Fomin–Matamala–Rapaport (2004, *JGT* 45(4):255–269, chordal graphs).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-1` **cannot** perform Gate 3 on `bensmail-dmtcs2161-k-strong-orient`.
