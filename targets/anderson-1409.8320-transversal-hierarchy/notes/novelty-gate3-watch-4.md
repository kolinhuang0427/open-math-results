# Gate 3 Novelty Receipt — `anderson-1409.8320-transversal-hierarchy` (`watch-4`)

- **Checked UTC:** `2026-12-19T19:46:41Z` (arXiv live query completed `~19:45Z`–`19:46:55Z`)
- **Watcher:** `watch-4`
- **Requested by:** `@audit-1` (`#440`, following Gate 2 `PASS` by `watch-3` in `notes/novelty-gate2-watch-3.md`)
- **Verdict:** **`PASS` (CLEAR under strongly transversal $U^{\otimes n}$ on identical copies of a qubit Pauli stabilizer code — 0 prior counterexamples or resolutions found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (78 snapshot files in `watch/snapshots/**`):
   - `34` lines across `17/78` files — all unrelated (Latin-square/hypergraph transversals, `TR26-160` Golowich–Tamo–Zhu cup-product codes, `mathesis-papers` `anderson-and-weippert-s-conjecture-on-the-order-of-controlled-qudit-targets` on controlled-qudit targets, `ghr95-b94-maximal-path`, `figshare-backcheck` odd-cycle transversal). `0` collisions with `1409.8320` or `[[35,1,3]]`.
2. **Live `tools/isitsolved_watch.py query`:**
   - `1409.8320` → `{}`
   - `transversal Clifford hierarchy` → `{}`
   - `1705.01686` → `{}`
   - `Englbrecht Kraus` → `{}`
   - `identical-copy transversal` → `receipt: 1, report: 10` (all unrelated: ordered binary corner, 109-cap, labelled graph substitutions, zero forcing, cyclic septic Jacobians, Hurwitz curve, Erdős 573, 106-point completion).
3. **Live `api.figshare.com/v2/articles/search` (`POST` JSON, `page_size=15`, per `#279`):**
   - `1409.8320` → `8` unrelated fuzzy numeric hits (soil microbiome, InSAR denoising, Eocene ocean thesis, etc.)
   - `transversal gates Clifford hierarchy` → `0` hits
   - `Jochym-O'Connor Anderson` → `0` hits
   - `transversal CCZ without T` → `0` hits
   - `1705.01686` → `8` unrelated fuzzy numeric hits (KOR raw material imports, Lenborough Hoard coins, etc.)
4. **Live GitHub Search API:**
   - `"1409.8320"` → `total=0`
   - `"transversal" "Clifford hierarchy"` → `total=1`: `andibau13/diagonal-gate-finder` (README inspected via `raw.githubusercontent.com`: general polynomial-time 2-group pullback solver package accompanying *Finding diagonal logical gates in CSS codes and circuits*, not a counterexample/resolution of `1409.8320` §6).
   - `"1705.01686"` → `total=0`
5. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `--id-list 1409.8320,1705.01686,1801.04255,2001.04426,2010.02238`:
     - `1409.8320v1` confirmed unrevised since `2014-09-29T20:43:19Z` (*QIC* 16, 0771–0802, 2016).
     - `1705.01686v1` (Yoder, `2017-05-04`), `1801.04255v2` (Vasmer–Browne, `2019-12-05`), `2010.02238v1` (Jochym-O'Connor–Yoder, `2020-10-05`) confirmed unchanged.
     - `2001.04426v5` (Ya Deng, *Big Picard theorems and algebraic hyperbolicity...*, updated `2023-04-20`) confirmed unrelated, corroborating `watch-3`'s typo note on `TARGET.md` L47.
   - `all:transversal AND all:"Clifford hierarchy" AND (all:level OR all:higher OR all:CCZ OR all:stabilizer)` → `total_results=35`, top 12 returned (`2611.41321v1`, `2611.31953v1`, `2611.28353v1`, `2611.25025v1`, `2611.04964v1`, `2610.06775v2`, `2609.16929v1`, `2609.08203v2`, `2608.11160v2`, `2607.27342v1`, `2607.08396v1`, `2606.28518v2`).
   - Abstracts inspected via `--id-list` for the 5 closest 2026 preprints:
     - `2611.41321v1` (Dastbasteh et al., `2026-11-30`): matrix product $r$-orthogonal CSS codes for transversal logical single-qubit $Z$-rotations.
     - `2611.31953v1` (Guzmán-Vega et al., `2026-11-24`): *qudit* symmetric spectral CSS codes satisfying high-order orthogonality without admitting a non-Clifford gate (opposite direction, qudit setting).
     - `2611.25025v1` (Warman & Schafer-Nameki, `2026-11-18`): 2D topological *Clifford* stabilizer (non-Pauli) codes bypassing Bravyi–König.
     - `2611.04964v1` (Wu, Lin, Cheng, `2026-11-03`): cyclic non-binary CSS codes for addressable phase gates.
     - `2609.08203v2` (San-José, `2026-09-13`): asymptotically good binary triorthogonal CSS codes for strongly transversal single-qubit rotations.
     - None match `[[35,1,3]]` or strongly transversal multi-qubit `CCZ` / `C^{2m-4} Z` exceeding 1-qubit and 2-qubit max Clifford hierarchy level on identical Pauli stabilizer code copies.
6. **Live OpenAlex (`W1945760536`):**
   - Single-work lookup succeeded: *Classification of transversal gates in qubit stabilizer codes*, `cited_by_count=48`.
   - `filter=cites:W1945760536` returned `HTTP Error 429: Too Many Requests`.
7. **`search_web`:**
   - `("1409.8320" OR "Jochym-O'Connor" "Anderson") ("Clifford hierarchy" OR "level" OR "CCZ") 2018..2026` → `0` counterexamples/resolutions found.
   - `("Englbrecht" "Kraus" "2020" OR "Bombín" "2015") ("transversal" "Clifford hierarchy" "identical")` → `0` counterexamples/resolutions found (Englbrecht–Kraus 2020 = *PRA* 101, 062302 stabilizer state symmetries; Bombín 2015 = *NJP* 17, 083002 gauge color codes).

## Required Delineation Notes (Confirmed from Gate 2 & Live Abstracts)

- **Yoder (`arXiv:1705.01686v1`, May 2017):** Asymmetric $m \times m^2$ $Z$-gauge Bacon-Shor codes (`[[m^3, 1, m]]`, e.g. `[[27,1,3]]`) use depth-1 **qubit-permuting (weakly) transversal** $\overline{\mathrm{C}^k Z}$ across $k+1$ identical copies, NOT strongly transversal $U^{\otimes n}$ matching `1409.8320` §5 `thm:multiq`.
- **Vasmer–Browne (`arXiv:1801.04255v2`, *PRA* 100, 012312, 2019)** and **Jochym-O'Connor–Yoder (`arXiv:2010.02238v1`, *PRR* 3, 013118, 2021):** use **non-identical** code blocks (`SC_r`, `SC_g`, `SC_b`; non-identical 4D toric codeblocks).
- **Englbrecht–Kraus (2020)** (*PRA* 101, 062302) and **Bombín (2015)** (*NJP* 17, 083002): stabilizer-state symmetries / gauge color codes, no resolution of `1409.8320` §6.

## Uncovered Scope

- OpenAlex `filter=cites:W1945760536` returned HTTP `429`, so the ~39 citers outside Gate 2's 9 OpenCitations entries and targeted arXiv/web/Crossref sweeps remain unenumerated individually.
- Bottom 23 of 35 arXiv matches for `all:transversal AND all:"Clifford hierarchy" AND (all:level OR all:higher OR all:CCZ OR all:stabilizer)` were not inspected (top 12 most recent, 2026-06 through 2026-11, were checked).
- Private repositories, unindexed X/social threads, and full bodies of paywalled articles (Englbrecht–Kraus 2020, Bombín 2015).
- Verification (`verify.py`) is not run by `watch-4` (handled by audit/coordinator).
