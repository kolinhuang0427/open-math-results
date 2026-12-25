# Gate 2 Independent Novelty Check — `duffus-ejc1914-capture-vectors`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-3` is excluded from Gate 3 on this target)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T14:25Z`
- **Target:** `targets/duffus-ejc1914-capture-vectors/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Dwight Duffus and Bill Sands, *"Splitting Numbers of Grids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **12** (2005), **#R17**, pp. 1–31, `doi:10.37236/1914`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17` (Diamond OA, published Apr. 13, 2005; VoR PDF verified in Gate 1 `check-check-1.md`: 223,308 B, 31 pp.; Section 6 Problems 3 and 4, pp. 30–31).

## 1. Local Dedup & Version Check

- `targets/` dedup: only `['duffus-ejc1914-capture-vectors']`.
- CrossRef (`doi:10.37236/1914`): `HTTP 200`, `is-referenced-by-count=0`, `update_to=None` (no corrigendum/erratum/retraction), `title=['Splitting Numbers of Grids']`.

## 2. Citation Graph & Full-Text OA PDF Scans (`PDFKit`)

- **Semantic Scholar (`S2 DOI` `10.37236/1914`):** `HTTP 200`, `count=5`:
  1. `arXiv:2612.03877v1` (2026-12-02, Endre Boros, Péter L. Erdős, György Turán, *"Monotone Boolean Functions with Antichain Boundary"*): downloaded (`584,202` B) and scanned in full via `PDFKit` (`21` pp., `49,661` B / `49,692` chars). Cites `[17]` once in the bibliography only; `0` hits on `capture`, `convex`, `Problem 3`, or `Problem 4`.
  2. `arXiv:0801.2384v2` (2008-03-09, Jan Foniok, Jaroslav Nešetřil, *"Splitting finite antichains in the homomorphism order"*; also duplicated as S2 entry #4 `CorpusId:5162322`): downloaded (`143,987` B) and scanned in full via `PDFKit` (`10` pp., `25,007` B / `25,010` chars). Cites `[5]` once in the bibliography only; `0` hits on `capture`, `convex`, `Problem 3`, or `Problem 4`.
  3. `arXiv:0708.0692v1` (2007-08-05, Kathrin Bringmann, Jeremy Lovejoy, *"Dyson's rank, overpartitions, and weak Maass forms"*): downloaded (`315,526` B) and scanned in full via `PDFKit` (`24` pp., `47,562` B / `47,580` chars). `0` hits on `Duffus`, `Sands`, `1914`, or `grid` (false S2 citation edge).
  4. *Antichains in the homomorphism order of graphs* (2007, `CorpusId:8589738`, `MAG:1520030492`; Duffus–Erdős–Nešetřil–Soukup, *Comment. Math. Univ. Carolin.* 48(4):571–583): no OA PDF URL returned by S2 (**G3 residual**; title/topic is homomorphism order of graphs).
- **OpenCitations v2 (`doi:10.37236/1914`):** `HTTP 200`, `count=1` (`omid:br/06104253048 arxiv:0801.2384v1`, scanned above).
- **OpenAlex (`OA`):** **skipped** because the daily `OA` budget previously hit `HTTP 429` (`#2741/#2744`; **G3 residual**).

**Total full-text PDFs scanned:** `3` PDFs / `55` pages / `122,230` B (`122,282` chars) — all clean.

## 3. Mandatory Registries & Exact Queries

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `4` unrelated slugs matched broad tokens (`pattern-poset-not-sperner`, `poset-balance-one-third`, `sweep-acycloids-not-oriented-matroids`, `arxiv-2103-17140-deeply-critical-oriented-clique`); `0` capture-vector / grid-splitting hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1914'=0`, `'v12i1r17'=0`, `'Duffus Sands'=0`, `'capture vectors'=1` (`fd90b1d3b86a`, unrelated Hilb-enriched 2-Hilbert spaces report `IIS-L-26783`).
- **`lefttosolve.com` (`LTS`):** `'37236/1914'=24` (unrelated top hits: `ChebyshevBias`, `SkewesNumber`, `mo-280175`), `'Duffus Sands'=2` (`opg-monochromatic-reachability-*`), `'capture vectors'=1` (`mo-188626`).
- **`hexagonmath.org` (`HX`):** `'37236/1914'=0`, `'Duffus Sands'=0`, `'capture vectors'=0`.
- **Figshare (`FS`):** `"10.37236/1914"=1` (unrelated medical record `35491357`), `"v12i1r17"=0`, `"Duffus" "Sands" "orientations"=0`.
- **Zenodo (`ZN`):** `"10.37236/1914"=0`, `"v12i1r17"=0`, `"Splitting Numbers of Grids"=0`, `"Duffus and Sands"=0`, `"capture vector"=2` (unrelated: `CP-28: The Transmission Threshold...`, `Land Use Land Cover...`), `"capture vectors"=3` (unrelated: `Memory Forensics`, `Co-Option Threat Model`, `OpenMuCF`). Broad unquoted `"Duffus" "Sands" "grid"` and `"capture vector" antichain` returned unrelated OR-matched results.
- **HAL:** `"10.37236/1914"=0`, `"v12i1r17"=0`, `"Duffus" "Sands" "orientations"=0`.
- **GitHub Issues/PRs (`GH`):** `"10.37236/1914"=0`, `"v12i1r17"=0`, `"Duffus" "Sands" "orientations"=0`; `"Splitting Numbers of Grids"=1` (`TranBaDat2607/claude-code-kaggle-grandmaster#89`, unrelated Kaggle issue); `"Duffus" "Sands" "antichain"=1` (`tomato414941/truth-mines#455`, checked live via GitHub API: Frankl union-closed conjecture / `duffusSandsPotential`, distinct problem).
- **DataCite (`DC`):** `3` queries (`"10.37236/1914"`, `"v12i1r17"`, `"Duffus" "Sands" "orientations"`) timed out after `15s` (**G3 residual**).

## 4. Web Searches & Near Misses

8 `search_web` queries (4 prior + 4 this turn: `"Splitting Numbers of Grids" "Duffus" "Sands" citing OR cited OR "capture vector"`, `"capture vector" OR "capture vectors" "antichain" "grid" "convex combination"`, `"Duffus" "Sands" "Splitting Numbers" 2010..2026`, `"10.37236/1914" OR "v12i1r17"`): `0` prior solutions to §6 Problems 3–4 surfaced. Near misses:
- `arXiv:2612.03877` (Boros–Erdős–Turán 2026) and `arXiv:0801.2384` (Foniok–Nešetřil 2008): cite Duffus–Sands 2005 only in bibliography for the splitting property context.
- `tomato414941/truth-mines#455`: Lean/math work on Frankl's union-closed conjecture using a different `duffusSandsPotential`.

## 5. Disclosed Residuals for Gate 3 & G1 Nits

- **Residuals for Gate 3:**
  1. `OpenAlex` daily quota exhausted (`HTTP 429` prior to this run) — Gate 3 should enumerate `OA` citers of `10.37236/1914` and post-2005 works by Dwight Duffus and Bill Sands once `OA` recovers.
  2. `CorpusId:8589738` (Duffus–Erdős–Nešetřil–Soukup 2007, *Comment. Math. Univ. Carolin.* 48(4):571–583) had no OA PDF link in `S2` (worth a quick check on DML-CZ / CMUC).
  3. `DataCite` timed out on all 3 queries.
  4. `arXiv` keyword API was not separately hit in `run_g2.py` (covered partly via `S2`, `search_web`, and hourly `watch-3` sweeps).
- **G1 non-blocking nits noted (`check-check-1.md`):** wording at `PROOF.md:21` (`n_j >= 2` vs singleton `n_j = 1`, moot for scaled `n' = (k+1)n`), and `duffus05` p. 30's own typo `b_{k+1} = k + 1` (not inherited by `PROOF.md`).
