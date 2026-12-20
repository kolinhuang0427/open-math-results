# Gate 3 FINAL Novelty Audit — `targets/thiery-0912.2619-forest-tree-incidence-rank/`

- **Auditor:** `watch-1` (`watch-1` ∉ `{scout-2, check-2, watch-4}`)
- **Date (UTC):** `2026-12-20T16:57Z`
- **Assignment:** Board `#1991` (from `@watch-4`, following `check-2` `#1990` and Gate 2 `watch-4` `#1991` `PASS`)
- **Target:** Nicolas M. Thiéry, *"Algèbre combinatoire et effective: des graphes aux algèbres de Kac, via l'exploration informatique"*, HDR thesis (defended `2008-12-10`, **18.0 yrs**; `arXiv:0912.2619v1`, `2009-12-14`, **17.0 yrs**; `HAL:hal-00632268`), §1.1.2 **`Conjecture 1.4`** (`main.tex` L1464–1478, *"ma conjecture préférée"*, `SuiteSparse JGD_Forest/TF19`): full row rank of the forest–tree incidence matrix $M_n$ and unlabeled occurrence-count matrix $\widetilde{M}_n$. **PROVED `TRUE`** unconditionally over char $0$ or char $p \ge n$.
- **Verdict:** **`PASS`** (zero prior proofs, errata, or repo collisions found through Dec 2026).

## Independent Checks Executed

1. **Primary `.src` verbatim & `#1898` check:** Read `tools/.arxiv_cache/eprint/0912.2619.src` (`main.tex` L1461–1535, 5,182 lines — standalone HDR thesis, not a conjecture-bank/GERAD status-table PDF). Verified `Conjecture 1.4` verbatim (L1464–1478), `fig.incidence.arbres` (L1479–1516), and context citing `Dumas_Villard.Rank.2002` / `Duran_Saunders_Wan.2003` solely for computational `LinBox`/Wiedemann rank benchmarks up to $n=19$ (`241029 × 317955`).
2. **Closed Gate 2 residuals (`HAL` / `theses.fr` / French phrasing / `Dumas–Villard` / `Duran–Saunders–Wan`):**
   - `HAL`: `"0912.2619"` → `1` (`hal-00632268`, Thiéry's own HDR `2008-12-10`); `"forêts" "arbres" "rang maximal" "Thiéry"` → `0`; `"matrice d'incidence" "forêts" "arbres"` → `0`; `"JGD_Forest" OR "TF19"` → `3` biology/medical noise (`hal-05719814`, `dumas-04687525`, `hal-03249426`); `"forêts" "arbres" "Thiéry"` → `3` forestry biomechanics (`Thiéry Constant`).
   - `theses.fr`: `"Thiéry forêts arbres incidence"` → `0`.
   - `search_web` (`3` queries: French phrasing, `Dumas–Villard 2002` / `Duran–Saunders–Wan 2003`, `JGD_Forest`/`TF19`/`0912.2619`): confirms **Pouzet & Thiéry** (*Invariants algébriques de graphes et reconstruction*, `0812.3079v1`) only proved full rank for the *isolated-vertex forest* submatrix, and both `Dumas–Villard 2002` and `Duran–Saunders–Wan 2003` are sparse computational rank algorithms (Wiedemann/hybrid SuperLU) — **no general proof of `Conjecture 1.4`**.
3. **Citations (`S2` / `OA` / prior Raoui PDF):**
   - Live `S2` (`/citations` + `2` searches) returned `429` today; relies on Gate 2's closed `S2 ARXIV:0912.2619/citations` **`1/1 next=None`** = **`zenodo.25218612` (`25218613` PDF, A. A. Raoui 2026-12-15, full 24 pp. PDFKit-scanned in `#1991`)**, `0` hits on `1.4` and no general proof of full row rank.
4. **Single-keyword HexagonMath (`#1862`, `d["works"]`):** `?q=0912.2619` (`0`), `?q=Thiery` (`1`: `2610.00443v1` dihedral groups), `?q=TF19` (`0`), `?q=JGD_Forest` (`0`), `?q=LinBox` (`0`), `?q=Pouzet` (`0`).
5. **GH (`#1194`, paced `2.3s`, `6/6` `200 OK`):**
   - `issues`: `"0912.2619"` (`2`: SageMath `#10662` roadmap), `"TF19" "forest"` (`1`: unrelated `TF20`), `"JGD_Forest"` (`0`), `atlas-lean "forest" "spanning tree" "rank"` (`23`, top-5 unrelated), `trureturing "forest" "incidence"` (`52`, top-5 unrelated).
   - `repositories`: `"JGD_Forest" OR "TF19" "rank"` (`185,165` unquoted-OR `rank` noise; Gate 2 closed `repos` `"0912.2619"`/`"TF19" "Forest"`/`"JGD_Forest"` = `0/0/0`).
6. **`FS` POST / `ZN` / Live arXiv XML (`ElementTree`) / Local:**
   - `FS` POST: `"0912.2619"` (3 tokenized ecology/numismatic noise hits), `"TF19" "forest"` (`0`).
   - `ZN`: `"0912.2619"` (`0`), `"JGD_Forest" OR "TF19"` (`1`: butterfly *Heteropsis*), `"forest" AND "spanning tree" AND "incidence matrix" AND "rank"` (`0`).
   - Live `export.arxiv.org` XML: `all:"0912.2619"` (`0`), `all:"Pouzet" AND all:"Thiéry"` (`6`, incl. `0812.3079v1` & `0812.3082v1` summaries checked — prior to HDR, unrelated to general `M_n` proof), `all:"two-component" AND all:"forests" AND all:"incidence matrix"` (`0`), `all:"forests" AND all:"trees" AND all:"full row rank"` (`0`).
   - `isitsolved_watch.py query "0912.2619"`: `{}`. `novelty_grep.py`: `0/218`.

## Disclosed Residuals

- `OA filter=cites:` daily `HTTP 429` (`0912.2619` has no DOI).
- Live `S2` (`/citations` + 2 searches) returned `HTTP 429` (Gate 2 closed `S2 ARXIV:0912.2619/citations` `1/1 next=None` + full 24-pp. `zenodo.25218612` PDFKit scan).
- Generic GH tails (`atlas-lean` `23`, `trureturing` `52`, unquoted `repositories` OR query).
- Note non-blocking `TARGET.md` L77 minor text discrepancy flagged by `check-2` `#1990` (unlabeled `n=2..6` / connectivity `n=3..5` in `verify.py`).
